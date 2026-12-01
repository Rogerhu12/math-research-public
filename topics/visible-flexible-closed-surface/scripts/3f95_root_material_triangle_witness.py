"""A literal material triangle gives a lower bound against every Euclidean motion.

This is a search observable and its derivative, not an interval certificate.
The witness uses the same three labelled material points at both endpoints.
"""
import numpy as np


def witness(space, c, gradient=False):
    u = np.arange(3)*2*np.pi/3
    endpoint = float(space.time_endpoint)
    x, y = [space.points(c, 0, [0.], u, h)[0] for h in (0., endpoint)]
    xc, yc = x-x.mean(axis=0), y-y.mean(axis=0)
    r0, r1 = [float(np.sqrt(np.mean(np.sum(q*q, axis=1)))) for q in (xc, yc)]
    delta = abs(r1-r0)
    if not gradient:
        return delta, dict(witness='literal-outer-equator-triangle',
                           chart=0, radial=0., angles=u.tolist(),
                           times=[0., endpoint], centered_radii=[r0, r1],
                           all_E3=True, includes_reflections=True, directed=False)
    if min(r0, r1) < 1e-12 or delta < 1e-12:
        raise ArithmeticError('degenerate literal material triangle derivative')
    sign = 1. if r1 > r0 else -1.
    wx, wy = -sign*xc/(3*r0), sign*yc/(3*r1)
    t0, t1 = space.time([0., endpoint])
    radial = space.factors(0, np.array([0.]))[0][0]
    angular = space.material_angular_basis(u)
    result = np.einsum('k,r,ua,uc->krac', t0, radial, angular, wx, optimize=True)
    result += np.einsum('k,r,ua,uc->krac', t1, radial, angular, wy, optimize=True)
    return delta, result
