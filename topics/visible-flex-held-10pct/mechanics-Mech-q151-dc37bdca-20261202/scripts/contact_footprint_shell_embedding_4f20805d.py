"""Embed compact material fields in the full shell, native observables and unchanged physical contact bands."""
from copy import copy
import numpy as np


def _native_columns(shell, foot):
    g = shell.grid
    result = np.zeros((6,len(g.q),len(g.u),3,foot.size))
    for side in (1,-1):
        rows = np.flatnonzero((g.side == side) & (g.dq < 0))
        if len(rows) and foot.support_rows('shoulder',g.q[rows],side):
            result[:,rows] = foot.cartesian_columns('shoulder',g.q[rows,None],g.u[None,:],side)
    return result


def augmented_shell(original, foot):
    shell = copy(original)
    shell.basis = copy(original.basis)
    shell.size = original.size + foot.size
    shell.s = copy(original.s)
    shell.s.basis = shell.basis
    shell.s.size = shell.size + 2
    columns = _native_columns(original,foot)
    shell.basis.extra = list(original.basis.extra) + list(np.moveaxis(columns,-1,0))
    def sample(chart,q,u,side):
        field = original.sample(chart,q,u,side)
        q,u = np.asarray(q),np.asarray(u)
        if foot.support_rows(chart,q,side):
            local = foot.cartesian_columns(chart,q[:,None],u[None,:],side)
        else:
            local = np.broadcast_to(0.,(6,len(q),len(u),3,foot.size))
        field.basis.extra = list(field.basis.extra) + list(np.moveaxis(local,-1,0))
        field.size = shell.size
        return field
    shell.sample = sample
    g = original.grid
    unit = np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    obs = []
    for trig in (np.cos,np.sin):
        f = np.zeros_like(g.y0[0])
        f[shell.rings] = unit*(2*trig(2*g.u)/(len(g.u)*len(shell.rings)))[:,None]
        obs.append(shell.position_adjoint(f))
    shell.observables = np.asarray(obs)
    if not np.array_equal(original.observables,shell.observables[:,:original.size]):
        raise ValueError('Embedding changed the old material equator observables')
    shell.gauge = shell.pose_rows(shell.registration_weights,g.yr[0])
    shell._reference = None
    return shell


class MaterialJetColumns:
    """Original dense columns and additional compact columns on the exact existing material nodes."""
    def __init__(self, original, keys, values):
        self.original = original
        self.keys = keys
        self.values = values
        self.nangular = original.shape[1]
    def __getitem__(self, pair):
        ri,ui = pair
        original = self.original[ri,ui]
        local = np.zeros(original.shape[:-1]+(self.values.shape[-1],))
        if len(self.keys):
            ids = ri*self.nangular+ui
            positions = np.minimum(np.searchsorted(self.keys,ids),len(self.keys)-1)
            present = self.keys[positions]==ids
            local[present]=self.values[positions[present]]
        return np.concatenate((original,local),axis=-1)
    def __matmul__(self, coefficients):
        n = self.original.shape[-1]
        result = self.original@coefficients[:n]
        if len(self.keys):
            result.reshape(-1,3)[self.keys] += self.values@coefficients[n:]
        return result


def augmented_contact(original, shell, foot):
    cp = copy(original)
    cp.shell = shell
    cp.bands = []
    for src in original.bands:
        band = copy(src)
        band.size = shell.size
        band.anchor_x = np.r_[src.anchor_x,np.zeros(foot.size)]
        keys,values = [],[]
        for side in (1,-1):
            ri = np.flatnonzero((src.dq<0) & (src.side==side))
            if not len(ri) or not foot.support_rows('shoulder',src.q[ri],side):
                continue
            # The integration tiles may cover all angles. Find the local support
            # in small strips, keeping the original variable quadrature weights.
            for first in range(0,len(ri),12):
                group = ri[first:first+12]
                if not foot.support_rows('shoulder',src.q[group],side):
                    continue
                scalar = foot.scalar_jets('shoulder',src.q[group,None],src.u[None,:],side)
                ii,jj = np.nonzero(np.any(scalar[0]!=0,axis=-1))
                if len(ii):
                    rows = group[ii]
                    jets = foot.cartesian_columns('shoulder',src.q[rows],src.u[jj],side)[:3]
                    keys.append(rows*len(src.u)+jj)
                    values.append(jets)
        if keys:
            keys = np.concatenate(keys)
            order = np.argsort(keys)
            keys = keys[order]
            J = np.concatenate(values,axis=1)[:,order]
            if len(keys)!=len(np.unique(keys)):
                raise ValueError('Duplicate local material contact node')
            bound = np.linalg.norm(J[0],axis=1).max(axis=0)
        else:
            keys = np.empty(0,dtype=np.int64)
            J = np.empty((3,0,3,foot.size))
            bound = np.zeros(foot.size)
        band.extra = [MaterialJetColumns(src.extra[j],keys,J[j]) for j in range(3)]
        band.extra_bound = np.r_[src.extra_bound,bound]
        cp.bands.append(band)
    return cp
