"""Sampled normal support on a D2 torus with an angle-dependent reference curve.

This optimizer chooses a reference for a fixed actual field. Its output is a
finite-grid observation; a continuous enclosure and a degree computation are
separate steps in the normal-tube proof.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


def field_module():
    path = Path(__file__).with_name('3f95_strong_waist_twofold_lowered_rims.py')
    spec = importlib.util.spec_from_file_location('lowered_rims', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def harmonics(angle, modes):
    k = 2 * np.arange(1, modes + 1, dtype=float)
    arg = angle[..., None] * k
    return np.concatenate([np.ones_like(angle)[..., None], np.cos(arg), np.sin(arg)], axis=-1)


def inequalities(points, normals, phase, offsets, modes):
    # In a fixed meridional half-plane the two components of C are radial
    # and vertical. Its radial frame comes from the shifted physical point.
    on = np.sum(points * normals, axis=-1)
    for offset in offsets:
        q = points + offset * normals
        rho = np.linalg.norm(q[..., :2], axis=-1)
        if np.any(rho <= 0):
            raise ArithmeticError('offset meets the polar axis')
        angle = np.arctan2(q[..., 1], q[..., 0]) - phase
        B = harmonics(angle, modes)
        nr = np.sum(q[..., :2] * normals[..., :2], axis=-1) / rho
        row = np.concatenate([nr[..., None] * B, normals[..., 2, None] * B], axis=-1)
        yield row.reshape(-1, row.shape[-1]), (on + offset).ravel(), float(rho.min())


def grids(field, phases, rad, angles, offset, halfwidth, modes):
    u = (np.arange(angles) + offset) * (2*np.pi/angles)
    t = np.unique(np.r_[(np.arange(rad)+offset)/rad, 0., .5, 1.,
                         np.linspace(0, .08, 11), np.linspace(.92, 1, 11)])
    for j in range(6):
        # The return bands co-rotate globally; only the two material-mark
        # charts need multiple phases. A second staggered grid tests both.
        hs = phases if j in (1, 4) else phases[:1]
        for h in hs:
            P, V, U = field.six(j, t, u, h)[:3]
            n = -np.cross(V, U)
            den = np.linalg.norm(n, axis=-1)
            if den.min() <= 0:
                raise ArithmeticError('vanishing immersion normal')
            n /= den[..., None]
            for result in inequalities(P, n, h, np.linspace(-halfwidth, halfwidth, 5), modes):
                yield result


def support(rows, terms, coefficient):
    return terms - rows @ coefficient


def solve(blocks, modes):
    n = 2*modes+1
    c = np.zeros(2*n)
    c[0] = .8625
    active = set()
    last_upper = None
    for it in range(65):
        candidates = []
        for bi, (rows, terms, _) in enumerate(blocks):
            v = support(rows, terms, c)
            take = min(8, len(v))
            indices = np.argpartition(v, take-1)[:take]
            candidates.extend((float(v[i]), bi, int(i)) for i in indices)
        lower = min(x[0] for x in candidates)
        if last_upper is not None and last_upper-lower < 3e-9:
            break
        for _, bi, idx in sorted(candidates)[:72]:
            active.add((bi, idx))
        A = np.stack([blocks[i][0][j] for i, j in sorted(active)])
        b = [blocks[i][1][j] for i, j in sorted(active)]
        # l1 cap on radial oscillations via auxiliary nonnegative variables
        # ensures a(theta) stays positive between every pair of angular nodes.
        d = n-1
        mat = np.column_stack([A, np.zeros((len(A),d)), np.ones(len(A))])
        if d:
            bounds_ex = np.zeros((2*d+1, 2*n+d+1))
            for j in range(d):
                bounds_ex[2*j,j+1] = 1
                bounds_ex[2*j+1,j+1] = -1
                bounds_ex[2*j:2*j+2,2*n+j] = -1
            bounds_ex[-1,0] = -1
            bounds_ex[-1,2*n:2*n+d] = 1
            mat = np.vstack([mat,bounds_ex])
            b = np.r_[b, np.zeros(2*d), -.08]
        opt = linprog(np.r_[np.zeros(2*n+d),-1], A_ub=mat, b_ub=b,
                      bounds=[(.25,1.45)]+[(-.7,.7)]*(2*n-1)+[(0,.7)]*d+[(None,None)],
                      method='highs')
        if not opt.success:
            raise ArithmeticError(opt.message)
        c = opt.x[:2*n]
        last_upper = opt.x[-1]
    floor = min(support(a,b,c).min() for a,b,_ in blocks)
    return c, float(floor), float(last_upper), it+1


def fixture():
    u = np.arange(43) * (2*np.pi/43)
    v = np.arange(35) * (2*np.pi/35)
    U,V = np.meshgrid(u,v)
    er = np.stack([np.cos(U),np.sin(U),np.zeros_like(U)],axis=-1)
    n = np.cos(V)[...,None]*er
    n[...,2] = np.sin(V)
    p = er + .36*n
    blocks = list(inequalities(p,n,0.,[-.2,0,.2],2))
    c,low,up,_ = solve(blocks,2)
    if abs(low-.16)>2e-8 or abs(up-low)>1e-8 or abs(c[0]-1)>3e-7:
        raise ArithmeticError((c,low,up))
    print(json.dumps(dict(stage='analytic-circular-reference-fixture',sample_lower=low,lp_upper=up)))


def main():
    a=argparse.ArgumentParser()
    a.add_argument('--fixture',action='store_true')
    a.add_argument('paths',nargs='*',type=Path,metavar='FIELD_COMPONENT')
    a.add_argument('--radius',type=float,default=.36)
    a.add_argument('--modes',type=int,default=3)
    o=a.parse_args()
    if o.fixture:
        fixture()
        return
    if len(o.paths) not in (5,6):
        a.error('specify shoulder, original, yaw, contacts, lowered and optional final overlays')
    shoulder,original,yaw,contacts,lowered,*extra=o.paths
    H=field_module()
    f=H.Field(shoulder,original,yaw,contacts,-.20)
    for path in [lowered]+extra:
        f.append(*H.pair(path))
    blocks=list(grids(f,np.linspace(0,np.pi/3,3),21,53,.19,o.radius,o.modes))
    c,lo,hi,its=solve(blocks,o.modes)
    coefficient=np.zeros_like(c); coefficient[0]=.8625
    fixed=min(support(A,b,coefficient).min() for A,b,_ in blocks)
    del blocks
    vmin=rhomin=np.inf
    for A,b,r in grids(f,np.linspace(0,np.pi/3,5),33,79,.73,o.radius,o.modes):
        vmin=min(vmin,support(A,b,c).min())
        rhomin=min(rhomin,r)
    print(json.dumps(dict(stage='actual-section-dependent-offset-support',field=f.physical_id,
        radius=o.radius,modes=o.modes,cos_sin_even=c.tolist(),fit_fixed_circle_floor=float(fixed),
        fit_optimized_floor=lo,finite_lp_upper=hi,exchange_rounds=its,holdout_floor=float(vmin),
        offset_rho_holdout=float(rhomin),scope='two spatial grids and five normal offsets; degree and continuous geometry pending')),flush=True)


if __name__=='__main__':
    main()
