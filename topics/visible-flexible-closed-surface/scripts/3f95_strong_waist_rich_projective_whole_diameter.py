"""Outward diameter of an actual polar-height and reciprocal-radius image on all six charts."""
import argparse
import functools
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P = load('3f95_strong_waist_rich_projective_curvature_cells')
E = load('3f95_strong_waist_rich_projective_embedding_transfer')
F, S, T, C, I = P.F, P.S, P.T, P.C, P.I


def height_amplitude(raw):
    def norm(row):
        a, b, c, d, e = [Q(float(x)) for x in row]
        return abs(a) + E.upper_sqrt(b*b+c*c) + E.upper_sqrt(d*d+e*e)
    return max(norm(row) for side in raw['c'] for row in side)


def main():
    parser = argparse.ArgumentParser()
    for name in ('native','reference','overlay','height','ray','report'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--rad', type=int, default=128)
    parser.add_argument('--angles', type=int, nargs='+', default=[96,192,384])
    parser.add_argument('--arc', type=int, default=2048)
    parser.add_argument('--goal', default='3.70')
    o = parser.parse_args()
    family = P.R.load_family(o.native,o.reference,o.overlay,o.height,o.ray)
    T.Arc = functools.lru_cache(maxsize=1)(T.Arc)
    f = F.Family(o.native,o.reference,o.overlay,o.arc)
    with np.load(o.height, allow_pickle=False) as z:
        if list(z['ks']) != [0,3,-3,6,-6]:
            raise ValueError('unexpected height modes')
        M = C.rat(height_amplitude(z))
        left, right = float(z['left']), float(z['right'])
    with np.load(o.ray,allow_pickle=False) as z:
        center, width, amplitude, g0, g1 = [float(x) for x in z['coefficients']]
    if not (0 < width < center and amplitude > 0 and 1.02 < left < right and 1.02 < g0 < g1):
        raise ValueError('unverified support or reciprocal-radius bound')
    # The two stationary inner radial graphs have radius <=1 and height <=c*fz.
    # The two flat inner collars have radius <=1.02 and height <=c*fz+1e-7.
    # Both ambient changes vanish at these points.
    static = C.rat(Q(51,50)**2+(S.c*S.fz+Q(1,10**7))**2)
    goal = Q(o.goal)
    def corrected(r2,z):
        rho = r2.sqrt()
        zabs = I(0,np.maximum(abs(z.l),abs(z.h)))
        old = r2+z.square()
        # Conditional hull: on the active height support, the horizontal radius
        # is at most the literal right endpoint; outside the support H=0.
        possible = (rho.l < right)&(rho.h > left)
        rhi = I(0,np.minimum(rho.h,right))
        inside = rhi.square()+(zabs+M).square()
        bound = np.where(possible,np.maximum(old.h,inside.h),old.h)
        # Vertical height does not change rho. A is in [0,1] and d is in [-amp,0].
        factor = I(1)-I(amplitude)*rho
        if np.any(factor.l<=0):
            raise ValueError('reciprocal map undefined')
        return np.maximum(0.,(I(0,bound)/factor.square()).h)
    edges = sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    pending = [(u,b,h,l,r) for u in (True,False) for b in (True,False) for h in (0,1) for l,r in zip(edges,edges[1:])]
    baseline = S.F.Bound()
    polynomials = {u:F.D.flat(f.ref,u) for u in (True,False)}
    paid = Q(0)
    bound = float(static.h)
    history = []
    # The exact collar has |z| <= c*fz + vc^3/30, once its integrand bound
    # sqrt(P4/G)<1/10 is paid on the entire collar.
    zcap = C.rat(S.c*S.fz+f.v**3/30)
    for n in o.angles:
        next_rows = []
        for half in (0,1):
            cn,sn = [S.D.trig_table(n,3,w)*((-1)**half) for w in (True,False)]
            tb,tc = [T.angle_table(n,z.ks,half,0) for z in (f.orig,f.corr)]
            for upper in (True,False):
                for flat in (True,False):
                    for early in (True,False):
                        for cap in ((True,False) if flat else (False,)):
                            rows = [(l,r) for u,b,h,l,r in pending if (u,b,h,r<=S.d,flat and r<=f.v)==(upper,flat,half,early,cap)]
                            for ix in range(0,len(rows),4):
                                sub = rows[ix:ix+4]
                                good = np.ones(len(sub),dtype=bool)
                                if cap:
                                    _,G,p,_ = polynomials[upper]
                                    s = S.rows([C.box(a,b) for a,b in sub])
                                    r2 = F.D.value(G,s)
                                    rad = F.D.value(p,s)/r2
                                    good = ((rad.l>0)&(rad.h<=C.rat(Q(1,100)).l)).reshape(-1)
                                    v = corrected(r2,zcap)
                                else:
                                    ph = C.parts(baseline,sub,upper,flat,early)
                                    extra = f.jet(sub,ph,upper,flat,tb,tc)[0]
                                    r,B,z,H = ph[0],ph[6],ph[3],ph[9]
                                    ep = C.rat(S.eps)
                                    x = r-3*ep*B*cn+extra[0]
                                    y = ep*B*sn+extra[1]
                                    v = corrected(x.square()+y.square(),z+ep*H*cn+extra[2])
                                for k,(l,r) in enumerate(sub):
                                    ub = float(np.max(v[k]))
                                    if good[k] and np.isfinite(ub) and Q(ub)*4<goal*goal:
                                        paid += r-l
                                        bound = max(bound,ub)
                                    else:
                                        m=(l+r)/2
                                        next_rows.extend(((upper,flat,half,l,m),(upper,flat,half,m,r)))
        if paid+sum((r-l for u,b,h,l,r in next_rows),Q(0))!=8:
            raise ArithmeticError('incomplete meridian coverage')
        history.append(dict(angles=n,rows=len(pending),remaining=len(next_rows),paid=str(paid)))
        print(json.dumps(history[-1]),flush=True)
        pending = next_rows
        if not pending:
            break
    result = dict(physical=family.physical,target=family.original.metric_id,
        sources={name:F.sha(path) for name,path in vars(o).items() if name in ('native','reference','overlay','height','ray')},
        checker=F.sha(__file__),whole=not pending,history=history,upper_D=str(2*E.upper_sqrt(Q(bound))) if not pending else None,
        remaining=[[u,b,h,str(l),str(r)] for u,b,h,l,r in pending])
    o.report.write_text(json.dumps(result))
    print(json.dumps({k:v for k,v in result.items() if k not in ('history','remaining')}),flush=True)


if __name__ == '__main__':
    main()
