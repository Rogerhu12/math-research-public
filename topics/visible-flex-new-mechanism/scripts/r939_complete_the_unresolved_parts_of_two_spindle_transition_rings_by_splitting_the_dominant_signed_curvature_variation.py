"""Resume only the unproved parts of both full mixed rings and split the dominant signed-form variation."""
import json
import multiprocessing
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r939_bound_both_signed_shape_form_deficits_on_complete_angular_and_temporal_rings_inside_the_two_spindle_transition_belts as ring


def children(addr,d):
    side,ep,ri,l,r,ti,ui,dt,du=addr
    if d==0:return [(side,ep,ri,l,r,ti*2+j,ui,dt+1,du) for j in (0,1)]
    if d==2:return [(side,ep,ri,l,r,ti,ui*2+j,dt,du+1) for j in (0,1)]
    m=(l+r)/2
    return [(side,ep,ri,x,y,ti,ui,dt,du) for x,y in ((l,m),(m,r))]


def worker(addr):
    side,ep,ri,l,r,ti,ui,dt,du=addr
    nt,nu=cfg0['nt']*2**dt,cfg0['nu']*2**du
    a,b=data.ts[ep:ep+2]
    t=(a+(b-a)*ti/nt,a+(b-a)*(ti+1)/nt)
    left=2*arb.pi()*ui/nu;right=2*arb.pi()*(ui+1)/nu
    u=(F.from_float(np.nextafter(float(left.lower()),-np.inf)),F.from_float(np.nextafter(float(right.upper()),np.inf)))
    if not(ring.av(u[0])<left and ring.av(u[1])>right):raise ArithmeticError('angle')
    H,M,half=data.setup(side,ep,ri,t,(l,r),u)
    if H is None or M is None:return 2 if 1/nu>1/nt/16 else 0
    B=ring.av(F('1.38749'));scores=np.zeros(3);bad=False
    for sign in (-1,1):
        slopes=[(g*B+sign*h).d for g,h in zip(*H)]
        center=[g.v*B+sign*h.v for g,h in zip(*M)]
        A=[v+ring.mixed.normbox(sum(abs(d)*w for d,w in zip(g,half))) for v,g in zip(center,slopes)]
        if A[0]>0 and A[2]>0 and A[0]*A[2]-A[1]**2>0:continue
        bad=True
        for j in range(3):
            m=[float((abs(g[j])*half[j]).upper()) for g in slopes]
            scores[j]=max(scores[j],m[1]+max(m[0],m[2]))
    return int(np.argmax(scores)) if bad else -1


def encode(x):return [*x[:3],str(x[3]),str(x[4]),*x[5:]]


def decode(x):return tuple([*x[:3],F(x[3]),F(x[4]),*x[5:]])


def run(cfg,out):
    global cfg0,data
    ctx.prec=120;cfg0=cfg;data=ring.Data()
    good=[decode(s) for s in json.loads(Path('previous/proved.json').read_text())]
    old=[decode(s) for s in json.loads(Path('previous/remaining.json').read_text())]
    if (len(good),len(old))!=(3986,12398):raise ValueError('wrong stored frontier')
    jobs=[c for o in old for c in children(o,2)]
    report=dict(parent=47512339356,old_proved=len(good),old_remaining=len(old),rounds=[])
    with ProcessPoolExecutor(max_workers=cfg['workers'],mp_context=multiprocessing.get_context('fork')) as pool:
        for k in range(cfg['rounds']):
            if not jobs:break
            remaining=[];child=[];counts=[0,0,0];proved=0
            for box,d in zip(jobs,pool.map(worker,jobs,chunksize=12)):
                if d<0:good.append(box);proved+=1
                else:
                    counts[d]+=1;remaining.append(box);child.extend(children(box,d))
            (out/'proved.json').write_text(json.dumps([encode(b) for b in good]))
            (out/'remaining.json').write_text(json.dumps([encode(b) for b in remaining]))
            (out/'new-children.json').write_text(json.dumps([encode(b) for b in child]))
            report['rounds'].append(dict(level=k,tested=len(jobs),proved=proved,remaining=len(remaining),directions=counts,
                side_counts=[sum(b[0]==s for b in remaining) for s in (-1,1)]))
            (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
            print('RESOLVED_WHOLE_SIGNED_RING',json.dumps(report['rounds'][-1]),flush=True)
            if len(child)>cfg['max_next']:break
            jobs=child


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
