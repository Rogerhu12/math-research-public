"""R1176. The fixed finite three-lobe waist on the R1172 closed atlas.

evaluate('belt', angle, z, phase, eta=...) and evaluate('top'/'bottom',
x, y, phase, eta=...) return six jets of one finite Cartesian map. eta is a
single fixed cap input, independent of resolution. The waist depth .12015
is fixed in both initial_metric and every phase. This reconstructs the
thick comparison field, including its true side strain.
"""
import numpy as np

import r1172_two_moving_complete_graph_caps as base


def waist(z):
    z = np.asarray(z, dtype=float)
    p, dp, dd = (np.zeros_like(z) for _ in range(3))
    left = -2.80
    for h in (.25, .90, .25):
        mass = .15*(h-.01)
        active = (z > left) & (z < left + 4.*h)
        local = np.clip(z-left, 0., 4.*h)
        index = np.minimum(np.floor(local/h).astype(int), 3)
        u = local-h*index
        sign = np.array((1., -1., -1., 1.))[index]
        prefix = mass*h*np.array((0., .5, 1., .5))[index]
        velocity = mass*np.array((0., 1., 0., -1.))[index]
        a = base.primitive(u)
        b = base.primitive(u-h+.01)
        curve = prefix+u*velocity+.15*sign*(a[0]-b[0])
        speed = velocity+.15*sign*(a[1]-b[1])
        accel = .15*sign*(a[2]-b[2])
        p += np.where(active, curve, 0.)
        dp += np.where(active, speed, 0.)
        dd += np.where(active, accel, 0.)
        left += 4.*h
    return p, dp, dd


def fixed_labels(chart, a, u):
    if chart != 'belt':
        return base.fixed_labels(chart, a, u, 0.)
    if np.any(np.abs(u.v)>3.55+1.e-12):
        raise ValueError('outside the R1176 belt chart')
    rad, grad, hess, _ = base.vertical(np.maximum(np.abs(u.v)-base.C, 0.))
    p, dp, dd = waist(u.v)
    level = base.R2-u.chain(rad+p, np.sign(u.v)*grad+dp, hess+dd)
    cs, sn = base.cosine(a), base.sine(a)
    low, high = np.zeros_like(a.v), np.full_like(a.v, 4.)
    for _ in range(55):
        mid = .5*(low+high)
        below = (base.horizontal(mid*cs.v, base.A)[0]
                 +base.horizontal(mid*sn.v, base.B)[0] < level.v)
        low = np.where(below, mid, low)
        high = np.where(below, high, mid)
    radius = base.jet.Jet(.5*(low+high))
    # The value has converged. Two implicit Newton jet updates transmit the
    # first derivatives and then their full second derivatives at the root.
    for _ in range(3):
        x, y = radius*cs, radius*sn
        gx, gpx = base.potential(x, base.A)
        jy, jpy = base.potential(y, base.B)
        radius = radius-(gx+jy-level)/(gpx*cs+jpy*sn)
    return radius*cs, radius*sn, u


def evaluate(chart, a, u, phase, *, eta, cells=256):
    if not 0. <= phase <= 1. or eta < 0. or cells < 8:
        raise ValueError('invalid phase, cap amplitude or primitive resolution')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float), np.asarray(u, dtype=float))
    x, y, z = fixed_labels(chart, base.jet.Jet(av, a=1.), base.jet.Jet(uv, u=1.))
    if phase == 0.:
        fields = x, y, z
    else:
        ay, az, xp, yp = base.tables(float(phase), float(eta), int(cells))
        theta, k, kp = base.angle_at(z.v, .83*phase**2)
        phi = z.chain(theta, k, kp)
        cs, sn = base.cosine(phi), base.sine(phi)
        lam = 1.+eta*phase**2
        delta = -(2.*base.smooth_jet((z+1.)*.5)-1.)*(
            (lam-1.)*base.potential(x, base.A)[0]+(1./lam-1.)*base.potential(y, base.B)[0])
        yy = base.apply_table(y, yp)+base.NEUTRAL
        fields = (base.apply_table(x, xp),
                  base.apply_table(z, ay)+yy*cs-base.NEUTRAL+delta*sn,
                  base.apply_table(z, az)-base.BEND-yy*sn+delta*cs)
    return {name:np.stack([np.broadcast_to(v.parts()[i], av.shape) for v in fields], axis=-1)
            for i, name in enumerate(base.KEYS)}


def initial_metric(chart, a, u):
    data = evaluate(chart, a, u, 0., eta=0.)
    fa, fu = data['Fa'], data['Fu']
    return np.stack((np.sum(fa*fa, axis=-1), np.sum(fa*fu, axis=-1),
                     np.sum(fu*fu, axis=-1)), axis=-1)
