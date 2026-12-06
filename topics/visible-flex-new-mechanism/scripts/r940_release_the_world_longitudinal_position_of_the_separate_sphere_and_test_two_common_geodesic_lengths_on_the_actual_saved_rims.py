"""Construct complete monotone planar half-meridians by smooth bounded turns and nonnegative straight dwells, testing the two real rims at a common core center in every phase."""
import json
import sys
import time
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
import os
import r940_close_both_true_mirror_geodesics_to_the_new_moving_hemisphere_with_a_shared_material_length_and_uniform_bernstein_curvature_controls as geom

R=geom.R
K=1/.997
Ramp=.008
z,w=np.polynomial.legendre.leggauss(20)
z=(z+1)/2
w=w/2

def primitive(z):
    return z**4*(2.5-3*z+z*z)

def direction(a):
    return np.stack([np.cos(a),np.sin(a)],axis=-1)

def integral(a):
    return w@direction(a)

@lru_cache(maxsize=None)
def turn(a,b):
    # Two C2 acceleration intervals and an exact constant-curvature arc.
    D=b-a
    if abs(D)<1e-14:return np.zeros(3)
    k=np.copysign(K,D);width=min(Ramp,abs(D)/K)
    cruise=abs(D)/K-width
    first=a+k*width*primitive(z)
    start=a+k*width/2
    middle=start+k*cruise*z
    end=b-k*width/2
    last=end+k*width*(z-primitive(z))
    return np.r_[cruise+2*width,width*integral(first)+cruise*integral(middle)+width*integral(last)]

def profiles(lam,plane):
    delta,g,k,xy,v=geom.endpoints(lam,plane*np.pi/2)
    assert abs(k)<1e-8
    aend=Ramp/(2*R)
    tail=np.r_[Ramp,Ramp*integral(aend-Ramp/R*primitive(z))]
    ends=np.unique(np.r_[np.linspace(-1.55,1.55,29),-1.567,1.567])
    headings=[]
    paths=[]
    for a in ends:
        for b in ends:
            if abs(a-b)<.05:continue
            nodes=(g,a,(a+b)/2,b,aend)
            paths.append(tail+sum((turn(x,y) for x,y in zip(nodes,nodes[1:])),start=np.zeros(3)))
            headings.append(nodes)
    v=direction(np.asarray(headings))
    return dict(xy=xy,delta=delta,angle=g,v=v,head=np.asarray(headings),base=np.asarray(paths))

def candidate_ranges(d,L):
    B=d['base'];elapsed=L-B[:,0];Y=R-d['xy'][1]-B[:,2]
    v=d['v'];low=np.full(len(B),np.inf);high=-low.copy()
    # An extremum on the simplex at prescribed vertical displacement has at most two nonzero dwells.
    for a in range(v.shape[1]):
        for b in range(a):
            diff=v[:,a,1]-v[:,b,1]
            frac=np.divide(Y-elapsed*v[:,b,1],diff,out=np.full(len(B),np.nan),where=abs(diff)>1e-14)
            ok=(frac>=0)&(frac<=elapsed)
            x=d['xy'][0]+B[:,1]+frac*v[:,a,0]+(elapsed-frac)*v[:,b,0]
            low=np.minimum(low,np.where(ok,x,np.inf));high=np.maximum(high,np.where(ok,x,-np.inf))
    return low,high

def merged(lo,hi,lower,upper):
    good=np.flatnonzero((hi>lower)&(lo<upper)&(hi>=lo))
    if len(good)==0:return []
    lo=np.maximum(lo[good],lower);hi=np.minimum(hi[good],upper)
    intervals=[]
    for k in np.argsort(lo):
        x,y=lo[k],hi[k]
        if intervals and x<=intervals[-1][1]:
            intervals[-1][1]=max(intervals[-1][1],y)
        else:intervals.append([x,y])
    return intervals

def overlap(a,b):
    best=(-np.inf,0)
    for u,v in a:
        for x,y in b:
            length=min(v,y)-max(x,u)
            if length>best[0]:best=(length,(min(v,y)+max(x,u))/2)
    return best

def main(cfg,out):
    start=time.perf_counter();out.mkdir(exist_ok=True);phases=cfg['phases']
    retained={}
    for p in (0,1):
        with np.load(Path(os.environ['RUNNER_TEMP'])/'registered'/f'mirror-physical-tangent-{p}-0.991.npz') as f:
            for l,pos,de,co in zip(f['phase'],f['start'],f['goal_delta'],f['coeff']):
                a=co[0];retained[(round(float(l),7),p)]=(de,a,0.,pos,direction(a))
    geom.endpoints=lambda l,b:retained[(round(float(l),7),int(round(b/(np.pi/2))))]
    for p in (0,1):
        print('ACTUAL_FRAME_DATA',p,[(l,retained[(round(float(l),7),p)][3].tolist(),float(retained[(round(float(l),7),p)][1])) for l in phases],flush=True)
    data=[[profiles(l,p) for l in phases] for p in (0,1)]
    lengths=np.arange(4,14.00001,.025)
    # A center up to .39 behind the proved schedule retains the entire all-part x gap above 1.61;
    # the certificate actually needs 1.982. Use .39 below earlier c-X>2.4052773.
    windows=[(4.6,6.25) if j==0 else (max(d[j]['xy'][0] for d in data)+.06,12.5) for j,l in enumerate(phases)]
    tables=[]
    for p,D in enumerate(data):
        table=[]
        for length in lengths:
            table.append([merged(*candidate_ranges(d,length),*w0) for d,w0 in zip(D,windows)])
        tables.append(table)
        print('LENGTH_WINDOWS_EACH_PHASE',p,[(j,[float(lengths[a]) for a in (min(q),max(q))] if q else []) for j in range(len(phases)) for q in [[n for n,rr in enumerate(table) if rr[j]]]],flush=True)
        print('EACH_INDIVIDUAL_PLANE',p,[(float(L),T[0]) for L,T in zip(lengths,table) if all(T)][::10],flush=True)
    best=(-np.inf,None)
    for i,row in enumerate(tables[0]):
        if not all(row):continue
        for j,col in enumerate(tables[1]):
            if not all(col):continue
            values=[overlap(a,b) for a,b in zip(row,col)];worst=min(a for a,_ in values)
            score=min(worst,.12)-.0005*(lengths[i]+lengths[j])
            if score>best[0]:best=(score,(i,j,values))
    report=dict(length_counts=[sum(all(x) for x in t) for t in tables],centers=None)
    if best[1] is not None:
        i,j,values=best[1];C=np.array([c for a,c in values]);Ls=lengths[[i,j]]
        report.update(overlap=float(min(a for a,_ in values)),shared_lengths=Ls.tolist(),candidate_center=C.tolist())
        if best[0]>0:
            witnesses=[]
            for p,D in enumerate(data):
                for idx,(d,c) in enumerate(zip(D,C)):
                    lo,hi=candidate_ranges(d,Ls[p]);k=int(np.argmax(np.minimum(c-lo,hi-c)))
                    B=d['base'][k];v=d['v'][k]
                    A=np.row_stack([np.ones(v.shape[0]),v.T]);target=np.r_[Ls[p],np.array([c,R])-d['xy']]-B
                    # Maximize the minimum dwell, giving a strict full-rank interior cone for exact closure.
                    mat=np.column_stack([-np.eye(len(v)),np.ones(len(v))])
                    result=linprog(np.r_[np.zeros(len(v)),-1.],A_ub=mat,b_ub=np.zeros(len(v)),A_eq=np.column_stack([A,np.zeros(3)]),b_eq=target,bounds=(0,None),method='highs')
                    assert result.success
                    witnesses.append(dict(plane=p,lam=phases[idx],center=c,start=d['xy'].tolist(),head=d['head'][k].tolist(),turn_integrals=B.tolist(),duration=result.x[:-1].tolist(),positive_min=result.x[-1],closure=float(np.max(abs(A@result.x[:-1]-target)))))
            report.update(centers=C.tolist(),witnesses=witnesses)
    report['seconds']=time.perf_counter()-start
    (out/'summary.json').write_text(json.dumps(report)+'\n')
    (out/'all-attainable-center-intervals.json').write_text(json.dumps(dict(length=lengths.tolist(),windows=windows,intervals=tables))+'\n')
    print('COMMON_LENGTH_AND_CORE',json.dumps({k:v for k,v in report.items() if k!='witnesses'}),flush=True)
    if report.get('witnesses'):
        print('TEN_WITNESSES',[(q['plane'],q['lam'],q['positive_min'],q['closure']) for q in report['witnesses']],flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
