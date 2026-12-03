"""Accumulate the original proper-Kabsch distance to B in existing source-quadrature traversals."""
import numpy as np

from amplitude_readback import _Registration


def reference_B(block,*,verify=False):
    """Recover the supplied revolution carrier from natural A and the existing enrichment."""
    coeff=block.enrichment_coeff['revolution_minus_natural']
    i=block.enrichment.index('revolution_minus_natural')
    if len(coeff)!=i+1 or len(block.basis.extra)<len(coeff):
        raise ValueError('Missing original revolution-minus-natural carrier')
    b=block.grid.y0[0].copy()
    for c,jet in zip(coeff,block.basis.extra[:len(coeff)],strict=True):
        b+=c*jet[0]
    if verify:
        chart='shoulder' if block.grid.dq[0]<0 else 'cap'
        side=int(block.grid.side[0])
        direct=block._geom.jets(chart,block.grid.q,block.grid.u,side=side,reference='revolution')[0]
        direct=direct*(block.scale*150/block._geom.height)
        if not np.all(np.isfinite(b)) or np.max(abs(direct-b))>1e-10:
            raise ValueError('Reconstructed B position differs from the supplied material geometry')
    return b


def new_moments():
    return _Registration()


def update(moments,b,x,area_A):
    """Use supplied material A area, B position, and the physical X position, in millimetres."""
    if x.shape!=b.shape or b.shape[:-1]!=area_A.shape or b.shape[-1]!=3 or not np.all(area_A>0):
        raise ValueError('Incompatible material area weights or Cartesian position')
    moments.update(b.reshape(-1,3),(x-b).reshape(-1,3),area_A.ravel())


def packed(moments):
    return np.r_[moments.weight,moments.blocks,moments.mean_b,moments.mean_delta,
                 moments.bb.ravel(),moments.bd.ravel(),moments.dd]


def restored(data):
    v=np.asarray(data)
    if v.shape!=(27,) or not np.isfinite(v).all() or v[0]<0 or v[1]<0 or v[1]!=int(v[1]):
        raise ValueError('Invalid saved source registration moments')
    m=_Registration()
    m.weight=float(v[0])
    m.blocks=int(v[1])
    m.mean_b=v[2:5].copy()
    m.mean_delta=v[5:8].copy()
    m.bb=v[8:17].reshape(3,3).copy()
    m.bd=v[17:26].reshape(3,3).copy()
    m.dd=float(v[26])
    return m
