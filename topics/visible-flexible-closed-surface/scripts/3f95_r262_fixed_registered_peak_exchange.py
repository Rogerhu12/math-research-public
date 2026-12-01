"""Full registered-grid pricing for a finite set of physical fixed-metric directions.

The first four complete grids price the exchange. A different subsequent
consumer evaluates the proposed archive on those four grids and on the
independent fifth grid, with all the physical acceptance gates.
"""
from fractions import Fraction
from importlib import import_module
from pathlib import Path
from collections import defaultdict
import argparse, hashlib, json, sys, tempfile
import numpy as np
P=import_module('3f95_r262_registered_fixed_peak_price')
G,M=P.G,P.M

def frame(ref,six):
    dv,du=ref[1:3]
    e=G.dot(dv,dv);f=G.dot(dv,du);g=G.dot(du,du)
    l=1/np.sqrt(e);m=1/np.sqrt(g-f*f/e);n=-m*f/e
    v=l[...,None]*six[1];w=n[...,None]*six[1]+m[...,None]*six[2]
    c=np.stack((G.dot(v,v)-1,G.dot(v,w),G.dot(w,w)-1),axis=-1)
    return v,w,c,(l,n,m)

def direct(basis,c,factors,wh):
    dv,du=basis.jets(c,factors,((1,0),(0,1)))
    l,n,m=wh
    return l[...,None]*dv,n[...,None]*dv+m[...,None]*du

def values(c,v,w,dv,dw):
    A=c+np.stack((2*G.dot(v,dv),G.dot(v,dw)+G.dot(w,dv),2*G.dot(w,dw)),axis=-1)
    Q=np.stack((G.dot(dv,dv),G.dot(dv,dw),G.dot(dw,dw)),axis=-1)
    pos,lo,theta=G.extremes((A+Q).reshape(-1,3))
    _,neg,a=G.extremes(A.reshape(-1,3))
    return np.maximum(pos,-neg),np.maximum(pos,-lo),theta,a

def collect(f,b,gs,c,n=24):
    best=[];peak=0.;per=np.zeros(len(gs))
    for loc,x,u,h,ref,six in P.times(f,gs):
        k,j,ih=loc
        v,w,c0,wh=frame(ref,six);fac=b.factors(j,x,u,h)
        dv,dw=direct(b,c,fac,wh);price,actual,th,a=values(c0,v,w,dv,dw)
        imax=int(np.argmax(price));peak=max(peak,float(price[imax]));per[k]=max(per[k],float(actual.max()))
        # Keep distinct observations from the actual registered factors.
        # This list seeds cuts; every subsequent price visits all sites again.
        ix,iu=np.unravel_index(imax,c0.shape[:2])
        best.append((float(price[imax]),loc,ix,iu,float(x[ix]),float(u[iu]),float(h)))
    best.sort(reverse=True)
    return best[:n],peak,per

def chart_sample(f,rec):
    _,(k,j,ih),ix,iu,x,u,h=rec
    xx,uu=np.array([x]),np.array([u])
    return j,xx,uu,h,f.six(j,xx,uu,0.),f.six(j,xx,uu,h)

def key(r):
    return r[1],r[2],r[3]

def aims(f,b,seed,records,peak):
    cols=[seed];table=[]
    for rec,a in records:
        j,x,u,h,ref,six=chart_sample(f,rec)
        fact=b.factors(j,x,u,h)
        original=six.copy()
        dv,du=b.jets(seed,fact,((1,0),(0,1)))
        original[1]+=a*dv;original[2]+=a*du
        _,gv,gu=M.rows(ref,original)
        grad=b.pull(fact,gv,gu)
        field=-b.smooth(grad,.00015,.012,.012)
        slope=-np.vdot(grad,field)
        if slope<=0 or not np.isfinite(slope):raise ValueError('nonpositive full row metric')
        field*=peak/slope
        cols.append(field)
        table.append(dict(grid=rec[1][0],chart=j,x=float(x[0]),angle=float(u[0]),h=float(h),seed_scale=a))
    return np.asarray(cols),table

def main():
    p=argparse.ArgumentParser()
    for nm in ('definition','seed','out'):p.add_argument('--'+nm,type=Path,required=True)
    for nm in ('inputs','earlier-definition','earlier-direction'):p.add_argument('--'+nm,nargs='+',type=Path,required=True)
    p.add_argument('--expected-parent',required=True);p.add_argument('--rounds',type=int,default=9)
    a=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        sys.argv=[sys.argv[0],'--out',tmp]
        f=G.P.C.load_family(a.definition,*a.inputs)
    f=G.extend(f,a.earlier_definition,a.earlier_direction)
    if f.physical!=a.expected_parent or f.original.metric_id!='2340801b43ca697fed059cdf1247e59e1eb596681376b4a208643ea56f1756b1':
        raise ValueError('wrong fixed parent')
    with np.load(a.seed,allow_pickle=False) as z:
        seed=z['control'];nt,n,k,_=seed.shape;b=M.Basis(f,n,(k-1)//2,nt)
        tag,meta=b.identity(seed)
        if str(z['field'])!=tag or json.loads(str(z['identity']))!=meta:raise ValueError('wrong physical seed')
    gs=P.grids(f,False)
    active={};chosen=[];seen=set()
    zeros=np.zeros_like(seed);basepeak=None
    for scale,c in ((0.,zeros),(.75,.75*seed)):
        records,up,per=collect(f,b,gs,c,30)
        if scale==0:basepeak=up
        active.update((key(row),row) for row in records)
        for row in records:
            if key(row) not in seen:
                chosen.append((row,scale));seen.add(key(row))
                if len(chosen)==(3 if not scale else 6):break
        print(json.dumps(dict(stage='full registered seed',seed_scale=scale,peak=up,per_grid=per.tolist())),flush=True)
    cols,labels=aims(f,b,seed,chosen,basepeak)
    best=basepeak;accepted=None
    for round_id in range(a.rounds):
        # Normalize columns only from these active rows. Record their true
        # scales, and independently price the resulting full position below.
        rays=G.Rays(b,cols,lambda:(chart_sample(f,row) for row in active.values()),basepeak)
        candidate,report=rays.solve(6.,loops=32,count=30)
        newest,up,per=collect(f,b,gs,candidate,50)
        if up<best:
            best=up;accepted=candidate.copy()
            sha,identity=b.identity(accepted)
            np.savez_compressed(a.out,control=accepted,field=sha,identity=json.dumps(identity,sort_keys=True))
        fresh=[q for q in newest if key(q) not in active]
        print(json.dumps(dict(stage='registered full candidate',round=round_id,points=536304,columns=len(cols),
            model_ratio=report['cone_upper'],numerical_full_ratio=up/basepeak,actual_peaks=per.tolist(),
            active_sites=len(active),new_sites=len(fresh),best_full=best,physical_column_sites=labels,
            saved=(accepted is not None))),flush=True)
        if up/basepeak<=report['cone_upper']+2e-6 or not fresh:break
        active.update((key(r),r) for r in fresh)
    if accepted is None:print(json.dumps(dict(stage='no lower full-grid cone found',physical_parent=f.physical)))

if __name__=='__main__':main()
