"""Treat the remaining distant pairs using the true first-harmonic plane, with the full third-dimensional remainder."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
import proof


def aabs(z):
    return (z.real**2+z.imag**2).sqrt()


def check(c,rad,L,r,cfg,t):
    C=proof.Curve(c,rad,L,r,cfg,t)
    X=C.X;a=[2*z.real for z in X[1]];b=[-2*z.imag for z in X[1]]
    baseA=[2*proof.rat(z.real) for z in c[1]];baseB=[-2*proof.rat(z.imag) for z in c[1]]
    e=[v/proof.dot(baseA,baseA).sqrt() for v in baseA]
    ff=proof.plus(baseB,e,-proof.dot(baseB,e));f=[v/proof.dot(ff,ff).sqrt() for v in ff]
    aa=proof.dot(a,a);bb=proof.dot(b,b);ab=proof.dot(a,b)
    sing=C.scale*((aa+bb-((aa-bb)**2+4*ab**2).sqrt())/2).sqrt()
    tail=C.scale*sum((2*sum(aabs(z)**2 for z in row).sqrt() for j,row in X.items() if j>=2),arb(0))
    # These projections contain only the actual small out-of-plane harmonics.
    def spectral_max(axis):
        pp={k:sum(x*w for x,w in zip(v,axis)) for k,v in C.C.items()}
        return abs(pp[0].real)+2*sum((aabs(v) for k,v in pp.items() if k>0),arb(0))
    projected=(spectral_max(e)**2+spectral_max(f)**2).sqrt()
    cz=None
    for i in range(C.n):
        co,si=C.trigs(i,C.n);v=proof.ev(C.polys[1],co,si).sqrt()
        cz=v.lower() if cz is None or v.lower()<cz else cz
    bp=projected/cz
    drift=bp+C.q
    # Choose a fixed angular cut for the certified contiguous near range.
    best=None
    for j in range(170,241):
        d=arb(j)*arb.pi()/240
        near=(arb.pi()*r)**2-L**2-(C.speed*d+2*L*C.q)**2
        far=2*sing*(d/2).sin()-2*tail-2*L*drift-2*r
        room=min(proof.lo(near),proof.lo(far))
        if best is None or best[0]<room:best=(room,j,proof.lo(near),proof.lo(far))
    return dict(pass_all=bool(best[0]>0 and proof.rat(C.curvature)*r<1 and C.jac>0),
                cut_over_pi=[best[1],240],near_squared_room=best[2],far_chord_room=best[3],
                min_first_singular=proof.lo(sing),nonlinear_radius=proof.hi(tail),
                projected_binormal=proof.hi(bp),maximum_q=proof.hi(C.q),
                curvature=C.curvature,J=C.jac)


def run(cfg,previous,curves,out):
    out.mkdir(parents=True,exist_ok=True);ctx.prec=110
    rows=json.loads(next(previous.rglob('all-five-actual-periodic-strips.json')).read_text())
    _,B,_,_=proof.base.turn(arb.pi()/2,416,12);rad=proof.rat(cfg['nose_scale'])*B[-1];L=proof.rat(cfg['length']);r=proof.rat(cfg['r'])
    reports=[]
    for old in rows:
        if old['coverage'].get('remaining',1)==0:continue
        t=old['time'];b=np.load(next(curves.rglob(f'true-isometric-flat-band-and-its-two-real-sleeves-{t:.8f}.npz')))['b']
        i=old['amplitude_cell'];n=old['amplitude_denominator'];todo=[(i,n)]
        while todo:
            j,m=todo.pop();v=check(b,rad,L,r,cfg,(arb(j)/m).union(arb(j+1)/m))
            row=dict(time=t,amplitude_cell=j,amplitude_denominator=m,original_pending=old['coverage']['remaining'],**v)
            if not v['pass_all'] and m<32:todo.extend([(2*j,2*m),(2*j+1,2*m)])
            else:
                reports.append(row);print('COMPLETE_OPPOSITE_GENERATORS_FROM_THE_TRUE_PERIODIC_SHAPE',json.dumps(row),flush=True)
    (out/'complete-nonplanar-cylinder-normal-and-antipodal-gaps.json').write_text(json.dumps(reports,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),Path(sys.argv[4]))
