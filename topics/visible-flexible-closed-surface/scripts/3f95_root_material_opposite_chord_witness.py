"""Literal material chord bound and derivative against every Euclidean motion.

If a labelled chord changes length by d, at least one of its endpoints has
registration error at least |d|/2 under every orthogonal map and translation.
This is a numerical observable, not an interval certificate.
"""
import numpy as np


def witness(space,c,gradient=False):
    angles=np.array([0.,np.pi])
    endpoint=float(space.time_endpoint)
    x,y=[space.points(c,0,[0.],angles,h)[0] for h in (0.,endpoint)]
    d0,d1=x[1]-x[0],y[1]-y[0]
    l0,l1=float(np.linalg.norm(d0)),float(np.linalg.norm(d1))
    delta=abs(l1-l0)/2
    if not gradient:
        return delta,dict(witness='literal-outer-equator-opposite-chord',
            chart=0,radial=0.,angles=angles.tolist(),times=[0.,endpoint],
            chord_lengths=[l0,l1],all_E3=True,includes_reflections=True,directed=False)
    if min(l0,l1)<1e-12 or delta<1e-12:
        raise ArithmeticError('degenerate literal opposite-chord derivative')
    sign=1. if l1>l0 else -1.
    wx=sign*np.stack((d0,-d0))/(2*l0)
    wy=sign*np.stack((-d1,d1))/(2*l1)
    t0,t1=space.time([0.,endpoint])
    radial=space.factors(0,np.array([0.]))[0][0]
    angular=space.material_angular_basis(angles)
    result=np.einsum('k,r,ua,uc->krac',t0,radial,angular,wx,optimize=True)
    result+=np.einsum('k,r,ua,uc->krac',t1,radial,angular,wy,optimize=True)
    return delta,result
