"""Eliminate every terminal displacement direction on the attained Hu cap for a specified macro distance."""
from fractions import Fraction as Q
from pathlib import Path
import itertools
import json
import sys
import numpy as np

MAG=1<<25
UNIT=1<<13
K2=Q(1000001,999999)
TOL=Q(1,100000000)
CHILD=np.array(list(itertools.product((-1,1),repeat=3)),np.int64)

def halfspaces(x,anchors,lengths,delta,height):
    # Every stored binary coordinate is interpreted as its exact rational.
    # TOL is an explicit allowance on each stored physical distance to a stored anchor.
    u=list(map(Q,map(float,x)));C=[];H=[]
    for a,l in zip(anchors,lengths):
        d=[a0-a1 for a0,a1 in zip(u,a)]
        rows=[MAG*2*delta*t for t in d];C.append([v.numerator//v.denominator for v in rows])
        bound=MAG*(K2*(Q(float(l))+TOL)**2-delta**2-sum(t*t for t in d))
        # Three scalar down-roundings on [-1,1]^3 each lose less than one.
        H.append(-((-bound.numerator)//bound.denominator)+3)
    C.append([0,0,-int(MAG*delta)])
    # Last component was truncated toward zero. One extra unit encloses its error.
    b=MAG*(u[2]+TOL-height);H.append(-((-b.numerator)//b.denominator)+1)
    C=np.asarray(C,np.int64);H=np.asarray(H,np.int64)
    if np.max(abs(C))*6*UNIT>2**61 or np.max(abs(H))*UNIT>2**61:raise OverflowError('integer halfspace scaling')
    return C,H

def exclude(C,H):
    # Every surviving integer box intersects the exact unit-sphere shell and all the directional halfspaces separately.
    s=np.sum(abs(C),axis=1);c=np.zeros((1,3),np.int64);rad=UNIT;nbox=0
    for depth in range(14):
        nbox+=len(c)
        d=abs(c);lo=np.maximum(d-rad,0);hi=d+rad
        ok=(np.sum(lo*lo,axis=1)<=UNIT**2)&(np.sum(hi*hi,axis=1)>=UNIT**2)
        c=c[ok]
        if len(c):
            c=c[(C@c.T<=((H*UNIT+rad*s)[:,None])).all(axis=0)]
        if not len(c):return True,nbox,None
        if depth>=3:
            norm=np.linalg.norm(c,axis=1);nz=norm>0
            if np.any(nz):
                e=c[nz]/norm[nz,None]
                m=H[:,None]-C@e.T
                j=np.where(np.min(m,axis=0)>8)[0]
                if len(j):return False,nbox,e[j[0]].tolist()
        if rad<=1 or len(c)>30000:return False,nbox,None
        rad//=2;c=(c[:,None,:]+rad*CHILD).reshape(-1,3)
    raise AssertionError('unreachable')

def main(inp,out):
    p=next(Path(inp).rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz'))
    saved=np.load(p);X=saved['xyz'];A=[[Q(float(x)) for x in a] for a in X[saved['anchors']]];L=saved['distances']
    q=saved['material'];out=Path(out);out.mkdir(exist_ok=True,parents=True)
    report=[];dest=out/'complete-displacement-sphere-exclusions-at-the-hu-material-stations.json'
    for floor,deltas in ((Q(278,1000),('0.81','0.805','0.80','0.79','0.78')),(Q(27,100),('0.81',))):
        todo=np.arange(len(X));smallest=np.full(len(X),np.inf)
        for s in deltas:
            delta=Q(s);passed=[];examples=[];boxes=0
            for i in todo:
                C,H=halfspaces(X[i],A,L[i],delta,floor)
                ok,n,e=exclude(C,H);boxes+=n
                if ok:passed.append(int(i));smallest[i]=float(delta)
                elif len(examples)<12:examples.append(dict(i=int(i),q=q[i].tolist(),outer_witness=e))
            # Smaller distance tests are necessary only where the previous distance has been excluded.
            report.append(dict(height=float(floor),distance=float(delta),excluded=len(passed),tested=len(todo),
                          boxes=int(boxes),unresolved_examples=examples,total_labels=len(X)))
            print('ALL DISPLACEMENT DIRECTIONS AT THE STORED SPATIAL STATIONS',report[-1],flush=True)
            dest.write_text(json.dumps(report,separators=(',',':')));todo=np.array(passed,int)
        np.savez_compressed(out/('open-material-neighborhood-upper-budgets-floor-%03d.npz'%round(float(floor)*1000)),
            material=q,initial=X,smallest_excluded=smallest,covered_intrinsic_radius=np.maximum(0.,(.81-smallest)/(1+np.sqrt(float(K2)))))
if __name__=='__main__':main(*sys.argv[1:])
