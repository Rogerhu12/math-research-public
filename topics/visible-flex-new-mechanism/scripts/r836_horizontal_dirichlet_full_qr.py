"""Two full horizontal coordinates by positive material Dirichlet least squares.

Inputs are blocks of fixed physical material labels. Empty support is accepted.
All global columns, both world coordinates, all singular values and their actual
orthogonal factors are retained. No normal equations or spectral truncation.
"""
from dataclasses import dataclass

import numpy as np
from scipy.linalg import solve_triangular


def _finite(a):
    a = np.asarray(a, dtype=float)
    if not np.isfinite(a).all():
        raise ValueError("nonfinite Dirichlet data")
    return a


@dataclass
class Material:
    rr: np.ndarray
    rp: np.ndarray
    pp: np.ndarray
    ur: np.ndarray
    up: np.ndarray
    det: np.ndarray
    w: np.ndarray
    beta: np.ndarray

    @classmethod
    def from_metric(cls, e, f, h, ur, up):
        e, f, h, ur, up = np.broadcast_arrays(*map(_finite, (e,f,h,ur,up)))
        if e.ndim != 1:
            raise ValueError("each finite material block uses flattened physical labels")
        rr, rp, pp = e - ur*ur, f - ur*up, h - up*up
        det = rr*pp-rp*rp
        if np.any(pp <= 0) or np.any(det <= 0) or not np.isfinite(det).all():
            raise ValueError("the actual horizontal metric is outside the positive chart")
        return cls(rr,rp,pp,ur,up,det,pp/np.sqrt(det),-rp/pp)

    def derivative(self, de, df, dh, dur, dup):
        drr = de - 2*self.ur*dur
        drp = df - self.ur*dup-self.up*dur
        dpp = dh - 2*self.up*dup
        ddet = drr*self.pp+self.rr*dpp-2*self.rp*drp
        dlogw = dpp/self.pp-ddet/(2*self.det)
        dbeta = -(drp+self.beta*dpp)/self.pp
        return dlogw, dbeta

    def energy_rows(self, dr, dp, measure):
        dr, dp, measure = map(_finite, (dr,dp,measure))
        if (dr.shape != dp.shape or dr.ndim != 2 or measure.shape != self.w.shape
                or dr.shape[0] != len(self.w) or np.any(measure <= 0)):
            raise ValueError("require both actual derivatives and positive quadrature at each row")
        ar = np.sqrt(measure*self.w)[:,None]
        ap = np.sqrt(measure/self.w)[:,None]
        return np.vstack((ar*(dr+self.beta[:,None]*dp),ap*dp))

    def row_derivative(self, dr, dp, ddr, ddp, measure, dmeasure, dlogw, dbeta):
        """All quantities use the same material labels as energy_rows."""
        ar = np.sqrt(measure*self.w)[:,None]
        ap = np.sqrt(measure/self.w)[:,None]
        r = dr + self.beta[:,None]*dp
        gr = .5*(dmeasure/measure+dlogw)
        gp = .5*(dmeasure/measure-dlogw)
        return np.vstack((ar*(ddr+dbeta[:,None]*dp+self.beta[:,None]*ddp+gr[:,None]*r),
                          ap*(ddp+gp[:,None]*dp)))


class Leaf:
    def __init__(self, columns, A, b):
        self.cols = np.asarray(columns, dtype=int)
        self.A, self.b = _finite(A), _finite(b)
        if (self.cols.ndim!=1 or len(np.unique(self.cols))!=len(self.cols)
                or self.A.ndim!=2 or self.A.shape[1]!=len(self.cols)
                or self.b.shape!=(len(self.A),2)):
            raise ValueError("each block requires unique global columns and two real right sides")
        self.Q, self.R = np.linalg.qr(self.A,mode="reduced")


class Merge:
    def __init__(self, left, right):
        self.left, self.right = left, right
        self.cols = np.union1d(left.cols,right.cols)
        rows = len(left.R)+len(right.R)
        joined = np.zeros((rows,len(self.cols)))
        joined[:len(left.R),np.searchsorted(self.cols,left.cols)] = left.R
        joined[len(left.R):,np.searchsorted(self.cols,right.cols)] = right.R
        self.Q, self.R = np.linalg.qr(joined,mode="reduced")


def _contract(node, values):
    if isinstance(node, Leaf):
        b = values[node.index]
    else:
        b = np.vstack((_contract(node.left, values),_contract(node.right, values)))
    return node.Q.T @ b


class HorizontalSolve:
    def __init__(self, leaves, columns):
        self.leaves = list(leaves)
        if not self.leaves or columns < 1:
            raise ValueError("empty horizontal solve")
        for i,leaf in enumerate(self.leaves):
            leaf.index=i
        level = self.leaves[:]
        while len(level)>1:
            nxt = [Merge(level[i],level[i+1]) for i in range(0,len(level)-1,2)]
            if len(level)%2:
                nxt.append(level[-1])
            level = nxt
        self.root = level[0]
        if not np.array_equal(self.root.cols,np.arange(columns)):
            raise ValueError("a requested horizontal direction has no physical row")
        self.full_spectrum=np.linalg.svd(self.root.R,compute_uv=False)
        self.R = self.root.R
        self.columns=columns
        if self.R.shape!=(columns,columns) or self.full_spectrum[-1]<=0:
            raise ValueError("horizontal coordinate matrix lacks full column rank")
        self.right = _contract(self.root, [leaf.b for leaf in self.leaves])
        self.original_flux = self.R.T @ self.right

    def solve(self, calibration=None):
        if calibration is None:
            rhs = -self.right
        else:
            calibration = _finite(calibration)
            if calibration.shape != self.original_flux.shape:
                raise ValueError("incompatible source flux")
            if np.array_equal(calibration,self.original_flux):
                return np.zeros((self.columns,2))
            rhs = solve_triangular(self.R,calibration,trans="T")-self.right
        return solve_triangular(self.R,rhs)

    def variation(self, x, derivatives, dcalibration=None):
        """Original nonzero-residual optimum. Derivatives retain every global column.

        Each entry (column_ids, dA, db) can include columns which had *zero*
        rows in the base block. Keep these columns whenever they have a true
        derivative; silently equating derivative and base sparsity is invalid.
        """
        x = _finite(x)
        if x.shape!=(self.columns,2) or len(derivatives)!=len(self.leaves):
            raise ValueError("direction must cover the complete primal solution and all blocks")
        adj = np.zeros_like(x) if dcalibration is None else _finite(dcalibration).copy()
        if adj.shape!=x.shape:
            raise ValueError("wrong flux derivative")
        direct=[]
        for leaf,(ids,dA,db) in zip(self.leaves,derivatives,strict=True):
            ids=np.asarray(ids,dtype=int)
            dA,db=_finite(dA),_finite(db)
            if (ids.ndim!=1 or np.any(ids<0) or np.any(ids>=self.columns)
                    or len(np.unique(ids))!=len(ids)
                    or dA.shape!=(len(leaf.A),len(ids)) or db.shape!=leaf.b.shape):
                raise ValueError("missing actual derivative row or global column")
            residual = leaf.A@x[leaf.cols] + leaf.b
            direct.append(db+dA@x[ids])
            adj[ids] -= dA.T @ residual
        rhs=solve_triangular(self.R,adj,trans="T")-_contract(self.root,direct)
        return solve_triangular(self.R,rhs)

    def physical_flux_and_energy(self,x):
        x=_finite(x)
        flux=np.zeros_like(x)
        energy=0.
        for leaf in self.leaves:
            residual=leaf.A@x[leaf.cols]+leaf.b
            flux[leaf.cols] += leaf.A.T @ residual
            energy += .5*float(np.sum(residual*residual))
        return flux, energy


def world_six(base_horizontal, height, horizontal_basis, x):
    """Use the same positional trial, including each boundary constant-translation lift."""
    base_horizontal, height, horizontal_basis, x = map(_finite,(base_horizontal,height,horizontal_basis,x))
    if (height.shape[0]!=6 or base_horizontal.shape!=(*height.shape,2)
            or horizontal_basis.shape!=(*height.shape,len(x)) or x.shape[1:]!=(2,)):
        raise ValueError("wrong material six-jet shapes")
    return np.concatenate((base_horizontal+horizontal_basis@x,height[...,None]),axis=-1)
