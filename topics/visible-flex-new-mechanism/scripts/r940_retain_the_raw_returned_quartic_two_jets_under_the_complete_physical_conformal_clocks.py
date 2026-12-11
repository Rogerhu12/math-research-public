"""Change the complete isoperiodic quartic torus by three physical conformal parameters."""
from pathlib import Path
import numpy as np
import geometry as E
import exact_periods as hp
from affine_prior import D
from density_mob import data
from harmonic_world import grid
from mobius import coordinates, extrema, image
from normal_density import transform
from true_density import hloads

R = .266501
DCAP = 2.66501


def norm(x):
    return np.linalg.norm(x, axis=-1)


class Phase:
    """All pole-dependent terms use the same old, area-normalized physical surface."""
    def __init__(self, fam, t, params, shape, ref, keep_raw=False):
        z = grid(*shape).reshape(-1, 2)
        # The old material clock is the same translation on positions, tangents and test forms.
        w = E.Basis(z + params[3:], 81, 89, 2).jets(fam.at(t))
        T = w[:, 1:3]
        def periods(L):
            return hp.Periods((T @ L.T).reshape(*shape, 2, 3))
        def response(o, directions):
            raw = hloads(o).reshape(2, -1, 2, 3)
            return np.einsum('apki,pkj,bij->ab', raw, T, directions, optimize=True)
        o = periods(np.eye(3))
        target = o.H[0].copy() if ref is None else ref[0]
        J = response(o, D)
        right = J.T @ np.linalg.inv(J @ J.T)
        directions = np.einsum('ka,kij->aij', right, D)
        c = np.zeros(2)
        for it in range(8):
            L = np.eye(3) + np.einsum('a,aij->ij', c, directions)
            if it:
                o = periods(L)
            residue = o.H[0] - target
            if np.max(abs(residue)) <= 2e-12:
                break
            c -= np.linalg.solve(response(o, directions), residue)
        if np.max(abs(residue)) > 3e-10:
            raise ArithmeticError('quadrature of the two old harmonic-period roots')
        mapped = transform(w @ L.T, params[:3])
        oldj = norm(np.cross(mapped[:, 1], mapped[:, 2]))
        area = oldj.mean() if ref is None else ref[1]
        old_scale = np.sqrt(area / oldj.mean())
        if keep_raw:
            self.spline_jets=w;self.return_matrix=L;self.return_directions=directions
            self.old_scale=float(old_scale);self.old_pole=params[:3].copy()
            self.raw_periods=o;self.material_shift=params[3:].copy();self.original_spline=fam.at(t)
        mapped *= old_scale
        j, n, g, curvature, _ = data(mapped)
        self.ref = (target, area, g.copy()) if ref is None else ref
        white = np.linalg.inv(np.linalg.cholesky(self.ref[2]))
        self.lam = np.linalg.eigvalsh(white @ g @ white.swapaxes(1, 2))
        self.X = mapped[:, 0]; self.J = j
        self.N = n; self.curv = curvature
        self.contacts = extrema(self.X, n, curvature)
        # Flat harmonic area has mass one. Fix the additive period lift at the true first material site.
        harm = o.U.reshape(-1, 2)
        angle = 2 * np.pi * ((harm-harm[0]) @ np.array([1., -1.]))
        self.wave = np.column_stack((np.cos(angle), np.sin(angle)))
        self.second_angle = 4*np.pi*(harm[:,0]-harm[0,0])
        self.d = np.linalg.det(o.D).ravel()
        if self.d.min() <= 0 or abs(self.d.mean()-1) > 1e-6:
            raise ArithmeticError('sampled harmonic chart measure')
        self.d /= self.d.sum()
        self.xn = (self.X*self.N).sum(1)
        self.error = float(np.max(abs(residue)))
        self.t = float(t)

    def at(self, b, deriv=False):
        w, dw = coordinates(b, self.X)
        logw = dw / w[:, None]
        un = self.J / w**2
        mass = un / un.sum()
        scale = np.sqrt(self.ref[1]/un.mean())
        logscale = mass @ logw
        root = np.sqrt(mass*self.d)
        obs = np.r_[root.sum(), mass @ self.wave]
        factor = (scale/w)**2
        lower = 1 - self.lam[:, 0]*factor
        upper = self.lam[:, 1]*factor - 1
        rn = 2*((b@b)*self.xn - self.N@b)
        signs = np.array([1., -1.])
        signed = R*(self.contacts*w[:, None]+rn[:, None]*signs)/scale
        focal = R*abs(self.curv*w[:, None]+rn[:, None])/scale
        out = dict(obs=obs, spectrum=np.array([lower.max(),upper.max()]),
                   balls=signed.max(0), focal=float(focal.max()), scale=float(scale))
        if not deriv:
            return out
        # d log(mass_i) = 2 (d log(scale) - d log(w_i)).
        q = logscale-logw
        jobs = np.vstack((root @ q, (2*mass[:, None]*self.wave).T @ q))
        il = np.argsort(lower)[-18:]; iu = np.argsort(upper)[-18:]
        spec = np.r_[lower[il], upper[iu]]
        jspec = np.vstack((-2*(1-lower[il,None])*q[il],2*(1+upper[iu,None])*q[iu]))
        x, k = np.unravel_index(np.argsort(signed.ravel())[-40:], signed.shape)
        drn = 4*self.xn[x,None]*b - 2*self.N[x]
        jb = R*(self.contacts[x,k,None]*dw[x]+signs[k,None]*drn)/scale-signed[x,k,None]*logscale
        return out, jobs, spec, jspec, signed[x,k], jb

    def positions(self, b):
        return self.at(b)['scale']*image(self.X, b)
