"""Improve full base curvature while solving the five coherent reflection equations."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk, Shoot, action
from r940_continue_the_complete_reflected_disk_through_its_fifth_order_load_with_free_turning_positions import geometry


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('cfg')
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    cfg=json.loads(Path(args.cfg).read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    a,R=cfg['a'],cfg['R']
    seed=np.array(cfg['q'])
    widths=np.diff(cfg['d'])
    count=len(widths)
    block=np.arange(count)*6//count
    cap=PolarDisk(a,R,17,5)
    check=PolarDisk(a,R,23,5)
    upper=np.r_[np.full(count,2.1),np.full(6,.7)]
    lower=np.r_[-np.full(count,2.1),-np.full(6,.7)]
    anchor=np.r_[seed[1:],np.zeros(6)]
    w=np.array([.03,.03,.1,.03,.3])
    history=[]

    def evaluate(x,p,steps):
        q=np.r_[seed[0],x[:count]]
        knot=np.r_[0.,np.cumsum(widths*np.exp(x[count:][block]))]
        values,heights,ma=Shoot(p,knot,steps)(q)
        values[3]=action(knot,q)-2*np.pi/13
        D,k,supp,fmin,parts=geometry(a,R,knot,q,steps)
        polar_max=p.B/((1-a*a)**2*np.sqrt(1-2*a*a))
        ratios=D/10*np.r_[parts,polar_max]
        return q,knot,values,ratios,D,k,supp,fmin,heights,ma

    for target in cfg['requested']:
        base=anchor.copy()
        def residual(x):
            q,knot,e,b,D,k,support,fmin,hs,ma=evaluate(x,cap,24)
            # Each physical half span contributes its own maximum. The final entry is
            # the exact rotational polar disk's largest curvature; include all spans.
            focal=12*np.maximum(b-target,0)
            reserve=8*np.maximum([D/10+.06-support,1.3-fmin],0)
            return np.r_[e/w,focal,reserve,.00004*(x-base)]
        opt=least_squares(residual,anchor,bounds=(lower,upper),x_scale='jac',
                          ftol=8e-10,xtol=8e-10,gtol=8e-10,max_nfev=cfg['maxevaluations'])
        for p,steps in [(cap,24),(check,70)]:
            q,d,e,b,D,k,supp,fmin,hs,ma=evaluate(opt.x,p,steps)
            rec=dict(request=target,substeps=steps,q=q.tolist(),d=d.tolist(),
                     five=e.tolist(),D=float(D),kmax=float(k),ratio=float(D*k/10),
                     support=float(supp),minradius=float(fmin),heights=hs,
                     polar_ma=ma,worst_halfspans=np.argsort(-b)[:5].tolist(),nfev=opt.nfev)
            history.append(rec)
            print('FIVE_REFLECTION_EQUATIONS_AND_FULL_FOCAL_RATIO',json.dumps(rec),flush=True)
            (args.out/'summary.json').write_text(json.dumps(history,indent=2))
        # A lower ratio alone does not advance the root. A failed request is saved;
        # retain the last adequate five-load state as the next search anchor.
        if np.linalg.norm(e/w,np.inf)<.025 and supp>D/10+.01:
            anchor=opt.x.copy()


if __name__=='__main__':
    main()
