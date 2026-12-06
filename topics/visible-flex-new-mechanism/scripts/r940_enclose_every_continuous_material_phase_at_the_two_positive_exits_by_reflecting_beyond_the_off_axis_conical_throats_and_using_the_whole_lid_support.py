"""Bound all continuous phases and both hard material labels using the frozen meridional enclosures."""
import json,sys
from functools import lru_cache
from pathlib import Path
from flint import arb,ctx
import numpy as np
import checked
ctx.prec=98
M=1000000
def iv(lo,hi):return (arb(int(lo))/M).union(arb(int(hi))/M)
def norm(v):
    d=sum(x*x for x in v);a=d.lower();b=d.upper()
    return (a.sqrt() if a>0 else arb(0)).union(b.sqrt() if b>0 else arb(0))
def dec(s):return arb(str(s))
def support(v,s,c,ell,g,rs,tau,side):
    # v is in the true angular frame of the input label.
    x,y,z=v;sy,cy=s
    return ((ell+dec('.0001'))*norm([x,y])+(c*(sy*x+cy*y)).max(0)
        +(-g*z).max(-(g+tau+side)*z)+(rs+2*tau)*norm(v)+tau*abs(z))
def signed(a):
    l=np.floor(np.nextafter(a.l*M,-np.inf)).astype(np.int64);h=np.ceil(np.nextafter(a.h*M,np.inf)).astype(np.int64)
    assert np.isfinite(a.l).all() and np.isfinite(a.h).all()
    return l,h
def get_source(paths,k):
    L,H,a,c,h,rad,sn,cs,e,f,g,ce=checked.geometry(k)
    low=high=None
    for path in paths:
        with np.load(path) as data:
            K=int(data['cut_count'][k]);S=int(data['support_scale']);n=int(data['angular_quadrant_count'])
            ids=data['polar_index'];pts=data['scaled_local_xyz_n'][:,:K,:3];er=data['scaled_radius_errors'][:,:K,0]
            pr=checked.sz(data['price_radius'][:K],S)
        if low is None:
            low=np.empty((n,K,3),np.int64);high=np.empty_like(low)
        x,y,z=[checked.sz(pts[:,:,i],S) for i in range(3)]
        radius=checked.sz(er,S);angle=checked.ar(arb.pi()/(4*n))
        # Change of the actual angular frame costs its horizontal radius times angular width.
        herror=L*(radius+(pr+checked.norm(x,y)+radius)*angle)
        zerror=L*(radius+pr*angle)
        for j,(v,r) in enumerate([(L*x,herror),(L*y,herror),(H-L*z,zerror)]):
            a,b=signed(checked.I((v-r).l,(v+r).h));low[ids,:,j]=a;high[ids,:,j]=b
    return low,high
def run(paths,k,slab,out):
    low,high=get_source(paths,k);n,K,_=low.shape
    cdata=checked.CASES[k]
    L,H,a,c,deg,h,*unused=cdata
    a,c,h,ell=dec(a),dec(c),dec(h)-dec('.01'),dec(a)+dec('.004')
    el=arb.pi()*deg/180;cs,sn=el.cos(),el.sin()
    rs=dec('1.002');tau=dec('.0003');side=dec('.001')
    g=rs
    def angles(lo,hi):
        t=(arb(lo)/(2*n)).union(arb(hi)/(2*n))*arb.pi()
        return t.sin(),t.cos()
    @lru_cache(maxsize=None)
    def interval(j0,j1):
        lo=low[:,j0:j1].min(axis=1);hi=high[:,j0:j1].max(axis=1)
        secondlo=lo[::-1].copy();secondhi=hi[::-1].copy()
        secondlo[:,1]=-hi[::-1,1];secondhi[:,1]=-lo[::-1,1]
        return np.tile(np.r_[lo,secondlo],(2,1)),np.tile(np.r_[hi,secondhi],(2,1))
    @lru_cache(maxsize=150000)
    def local(j0,j1,u0,u1):
        lo,hi=interval(j0,j1);a=lo[u0:u1].min(axis=0);b=hi[u0:u1].max(axis=0)
        return [iv(int(x),int(y)) for x,y in zip(a,b)]
    @lru_cache(maxsize=4096)
    def ang(u0,u1):return angles(u0,u1)
    def level(box):
        j0,j1,u0,u1,v0,v1=box
        P=local(j0,j1,u0,u1);Y=local(j0,j1,v0,v1)
        sy,cy=ang(u0,u1);e=(cs*sy,cs*cy,sn)
        delta=h-sum(x*y for x,y in zip(e,P))
        if not delta>0:return None
        V=[x-y+2*delta*ee for x,y,ee in zip(P,Y,e)]
        val=sum((x-y)*(x+y) for x,y in zip(P,Y))+4*h*delta-2*support(V,(sy,cy),c,ell,g,rs,tau,side)
        return val
    # In world coordinates the one lower support e is fixed for every source and phase.
    assert h>support([arb(0),cs,sn],(arb(0),arb(1)),c,ell,g,rs,tau,side)
    todo=[];nr=24;step=n//8
    for j in range(slab,nr,4):
        for u in range(0,4*n,step):
            for v in range(0,2*n,step):todo.append([K*j//nr,K*(j+1)//nr,u,u+step,v,v+step])
    Q=sum((b[1]-b[0])*(b[3]-b[2])*(b[5]-b[4]) for b in todo)
    yes=skip=vis=yp=sp=0;pending=[];best=np.inf;cap=850000
    while todo:
        box=todo.pop();vis+=1;j0,j1,u0,u1,v0,v1=box
        vol=(j1-j0)*(u1-u0)*(v1-v0)
        # The dephased terminal direction v=u+t is pi periodic.
        if not any(v1-u0>=2*n*j and v0-u1<=2*n*j+n for j in (-2,-1,0,1)):
            sp+=vol;skip+=1;continue
        val=level(box)
        if val is not None and val>0:
            yes+=1;yp+=vol;best=min(best,np.nextafter(float(val.lower()),-np.inf));continue
        if (j1-j0==1 and u1-u0==1 and v1-v0==1) or (val is not None and val<0) or vis>=cap:
            pending.append(box);continue
        score=[(j1-j0)/K,(u1-u0)/n,(v1-v0)/n]
        j=max((t for t in range(3) if box[2*t+1]-box[2*t]>1),key=lambda t:score[t])
        h0,h1=box[2*j:2*j+2];mid=(h0+h1)//2
        b=box.copy();b[2*j+1]=mid;todo.append(b)
        b=box.copy();b[2*j]=mid;todo.append(b)
    pp=sum((b[1]-b[0])*(b[3]-b[2])*(b[5]-b[4]) for b in pending);assert pp+yp+sp==Q
    out.mkdir(exist_ok=True,parents=True)
    dat=dict(k=k,slab=slab,valid=yp,phase_exterior=sp,pending_volume=pp,volume=Q,accepted=yes,skipped=skip,
             visited=vis,minimum=best,open_count=len(pending),open_boxes=pending)
    (out/'positive-rim-cone-paths.json').write_text(json.dumps(dat,separators=(',',':')))
    print('ALL_MATERIAL_PHASES_OF_POSITIVE_RIM_CONE',k,slab,vis,yes,skip,len(pending),pp,Q,best,flush=True)
if __name__=='__main__':
    paths=list(Path(sys.argv[1]).rglob('source.npz'));assert len(paths)==8
    run(paths,int(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]))
