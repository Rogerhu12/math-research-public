"""Alternate finite tangent-matrix projections with one integrable Cartesian deformation of the full sphere movie."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import factorized

import r939_spread_the_physical_radial_curvature_correction_over_a_whole_spindle_sector_at_the_old_and_new_focal_witnesses as previous

field = previous.patch.field
core = previous.core
tr = previous.T


def clocks(t):
    # Nonnegative Bernstein weights; their sum is (2t-1)^2, including an exact middle-frame zero.
    return (2*t-1)**2 * np.array([(1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3])


class SpatialBasis:
    def __init__(self, model, s, u, cfg):
        base = core.five.outer_basis(model.base, s, u, cfg['plan'])
        fields = [[a] for a in base.fields]
        self.blocks = [base.n]
        for radial, angular, ds, du in cfg['sectors']:
            # Every compact support lies outside the exact open polar caps.
            if max(abs(np.asarray(radial))) + 2*ds >= model.pole-.62*model.S:
                raise ValueError('a compact spatial field reaches a hard polar cap')
            origin = (angular[0]+angular[-1])/2
            theta = origin + (u-origin+np.pi)%(2*np.pi)-np.pi
            ids = np.flatnonzero((s>radial[0]-2*ds)&(s<radial[-1]+2*ds)&
                                 (theta>angular[0]-2*du)&(theta<angular[-1]+2*du))
            rs = previous.axis_basis(s[ids],np.asarray(radial),ds)
            us = previous.axis_basis(theta[ids],np.asarray(angular),du)
            n = len(radial)*len(angular)
            for j,(i,k) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                val=(rs[i][:,:,None]*us[k][:,None,:]).reshape(len(ids),n)
                r,c=np.nonzero(val)
                fields[j].append(sparse.csr_matrix((val[r,c],(ids[r],c)),shape=(len(s),n)))
            self.blocks.append(n)
        self.fields = [sparse.hstack(f,format='csr') for f in fields]
        self.n = self.fields[0].shape[1]

    def jets(self,t,control):
        co = np.tensordot(clocks(t),control,axes=(0,0))
        return np.stack([a@co for a in self.fields])

    def bound(self,control):
        # Each distinct spatial block is a nonnegative partition or subpartition.
        cuts=np.cumsum([0,*self.blocks])
        return np.sum([np.max(np.linalg.norm(control[:,a:b],axis=-1),axis=1)
                       for a,b in zip(cuts[:-1],cuts[1:])],axis=0)


class Frame:
    def __init__(self,t,s,u,Y,H,basis,p=None,n=None):
        self.t,self.s,self.u,self.Y,self.H,self.B,self.p,self.n=t,s,u,Y,H,basis,p,n
        self.C=tr(np.linalg.inv(np.linalg.cholesky(H)))
        self.P=core.cap.tangent(Y)
        self.metric=core.fast_metric(Y,H)
        self.clock=clocks(t)

    def derivatives(self,ids):
        A,B=self.B.fields[1][ids], self.B.fields[2][ids]
        C=self.C[ids]
        out=[]
        for k in range(2):
            mat=A.multiply(C[:,0,k,None])+B.multiply(C[:,1,k,None])
            out.append(sparse.hstack([mat*x for x in self.clock],format='csr'))
        return out

    def scan(self,c,r,balls):
        Y=self.Y+self.B.jets(self.t,c)
        val=core.fast_metric(Y,self.H)
        ev=core.prev.shape.principal(Y)[0]
        i,j=np.unravel_index(np.argmax(abs(ev)),ev.shape)
        gap=None if self.p is None or not balls else float(core.prev.prev.pair_gap(Y,self.p,self.n,r))
        q=int(np.argmax(val))
        return dict(e=float(val[q]),k=float(abs(ev[i,j])),ball=gap,
                    k_point=[float(self.t),float(self.s[i]),float(self.u[i]),float(ev[i,j])],
                    e_point=[float(self.t),float(self.s[q]),float(self.u[q])])


def assemble(frames,cfg):
    d=[[],[]];W=[];weights=[]
    for index,f in enumerate(frames):
        if f.t==.5:continue
        fac=cfg['stride'] if f.p is not None else cfg['sector_stride']
        coarse=np.arange(index%fac,len(f.s),fac)
        ids=np.unique(np.r_[coarse,np.argsort(f.metric)[-cfg['ray_count']:]])
        m=f.derivatives(ids)
        for k in (0,1):d[k].append(m[k])
        W.append(tr(f.P[ids]@f.C[ids]))
        weights.append(1+cfg['top_weight']*np.minimum(1.,f.metric[ids]/cfg['peak_scale'])**8)
    # M0/M1 act on the same three spatial coordinate fields.
    return [sparse.vstack(a,format='csr') for a in d],np.concatenate(W),np.concatenate(weights)


def project_band(m,epsilon):
    # The Euclidean closest matrix with both singular values in the prescribed interval.
    U,s,Vh=np.linalg.svd(m,full_matrices=False)
    clipped=np.clip(s,np.sqrt(1-epsilon),np.sqrt(1+epsilon))
    return (U*clipped[:,None,:])@Vh


def project_controls(c,limits):
    lens=np.linalg.norm(c,axis=2)
    factor=np.minimum(1.,limits/np.maximum(lens,1e-30))
    return c*factor[:,:,None]


def directions(frames,cfg,out):
    D,W,weight=assemble(frames,cfg)
    n=frames[0].B.n
    # Each disjoint local block receives its own share of the uniform position budget.
    limits=np.asarray(cfg['motion'])[:,None]*np.concatenate(
        [np.full(k,share) for k,share in zip(frames[0].B.blocks,cfg['block_shares'])])[None,:]
    if limits.shape!=(4,n) or abs(sum(cfg['block_shares'])-1)>1e-10:
        raise ValueError('inconsistent control bounds')
    rho=cfg['ridge']
    # A consensus variable for the convex coefficient balls uses the same coefficient units.
    masses=sum(m.T@m.multiply(weight[:,None]) for m in D).tocsc()
    metric_diagonal=masses.diagonal()
    alpha=np.maximum(rho,np.sqrt(np.maximum(metric_diagonal,0.))*cfg['consensus'])
    solve=factorized((masses+sparse.diags(alpha)).tocsc())
    record=[];candidates=[]
    for epsilon in cfg['band_choices']:
        E=np.zeros_like(W);U=np.zeros((4*n,3));c=U.copy();dual=U.copy()
        for it in range(1,cfg['sweeps']+1):
            old=np.stack([m@c for m in D],axis=1)
            Z=project_band(W+old+E,epsilon)
            b=sum(D[k].T@(weight[:,None]*(Z[:,k]-W[:,k]-E[:,k])) for k in (0,1))
            c=solve(b+alpha[:,None]*(U-dual))
            delta=np.stack([m@c for m in D],axis=1)
            E+=W+delta-Z
            projected=project_controls((c+dual).reshape(4,n,3),limits).reshape(4*n,3)
            dual+=c-projected;U=projected
            if it in cfg['retain']:
                cu=U.reshape(4,n,3).copy()
                g=W+np.stack([m@U for m in D],axis=1)
                ev=np.linalg.eigvalsh(g@tr(g))
                record.append(dict(band=float(epsilon),iteration=it,
                    trained_peak=float(np.max(abs(ev-1))),primal_rms=float(np.sqrt(np.mean((W+delta-Z)**2))),
                    coefficient_residual=float(np.linalg.norm(c-U))))
                candidates.append(cu)
                np.savez_compressed(out/'physical-polar-directions.npz',controls=np.stack(candidates),limits=limits)
        print('FINITE_TANGENT_PROJECTION',record[-1],flush=True)
    return np.asarray(candidates),record,len(weight),int(sum(m.nnz for m in D))
