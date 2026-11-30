"""Distance to marked straight and curved pieces of the entire actual cylindrical lower disk."""
from functools import lru_cache
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    R,START,RAD,MAXANGLE,MUMIN,MARKS,profile)
from r938_complete_planar_end_segment_and_both_orders_of_shoulder_contact import flat_panel,nearest

@lru_cache(maxsize=128)
def generator(t):
    mu=MUMIN+(1-MUMIN)*t;ell,pol=profile(RAD,MAXANGLE,mu)
    return mu,ell,[(p,p.derivative(),float(p(0.))) for p in pol]

def disk_jet(u,v,t):
    mu,ell,pol=generator(t)
    u,v=np.broadcast_arrays(u,v);x=u-START;w=np.clip(x,0.,ell)
    pos=[];vel=[]
    for (p,dp,origin),pre,post in zip(pol,(1.,0.),(np.cos(mu*MAXANGLE),np.sin(mu*MAXANGLE)),strict=True):
        pos.append(p(w)-origin+np.minimum(x,0.)*pre+np.maximum(x-ell,0.)*post)
        vel.append(np.where(x<=0.,pre,np.where(x>=ell,post,dp(w))))
    C,J=pos;c,j=vel;h=np.zeros_like(v);hu=h.copy();hv=h.copy()
    for cx,cy,r,g,amp in (MARKS if np.any(u<START) else ()):
        xx=(u-cx)/r;yy=(v-cy)/r;l=xx*xx+yy*yy;z=np.clip(l,0.,1.);power=1+g/2
        h-=amp*(1-z)**4*(1+z**power)
        der=amp*(4*(1-z)**3*(1+z**power)-(1-z)**4*power*z**(power-1))
        hu+=der*2*xx/r;hv+=der*2*yy/r
    X=np.stack((START+C,v,-1-J+h),axis=-1)
    N=np.stack((hu-j,c*hv,-c),axis=-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    return X,N

@lru_cache(maxsize=512)
def partition(t,depth):
    mu=MUMIN+(1-MUMIN)*t;ell,pol=profile(RAD,MAXANGLE,mu);knots=pol[0].x
    frac=np.arange(2**depth)/2**depth
    u=START+np.r_[(knots[:-1,None]+np.diff(knots)[:,None]*frac).ravel(),ell]
    d=np.stack([p.derivative().c for p in pol],axis=-1)
    dd=np.stack([p.derivative(2).c for p in pol],axis=-1)
    direction=d[0]+d[-1];direction/=np.linalg.norm(direction,axis=-1,keepdims=True)
    speed_floor=np.min(np.einsum('ijk,jk->ij',d,direction),axis=0)
    if np.min(speed_floor)<=0.:raise ValueError('finite generator speed lower hull crosses zero')
    speed=np.max(np.linalg.norm(d,axis=-1),axis=0)
    turn=np.max(np.linalg.norm(dd,axis=-1),axis=0)/speed_floor
    x=np.maximum(abs(u[:-1]),abs(u[1:]));vy=x/np.sqrt(R**2-x*x)
    X,N=disk_jet(u,np.zeros_like(u),t)
    return u,X,N,np.repeat(speed,2**depth),np.repeat(turn,2**depth),vy

def whole_disk(P,t,delta,depth):
    u,X,N,speed,turn,vy=partition(t,depth);C=X+delta*N
    maxdist=np.hypot(speed+abs(delta)*turn,vy)*np.diff(u)
    radius=np.sqrt(R*R-u*u);best=[];floor=[];us=[];vs=[]
    for start in range(0,len(P),192):
        p=P[start:start+192];y=p[:,1,None];v=np.clip(y,-radius,radius)
        ds=np.sqrt((p[:,0,None]-C[:,0])**2+(y-v)**2+(p[:,2,None]-C[:,2])**2)
        # A Lipschitz lower comparison for distance at every continuous clipped ordinate on every cell.
        low=np.min(np.maximum(0.,(ds[:,:-1]+ds[:,1:]-maxdist)/2),axis=1)
        k=ds.argmin(axis=1);ix=np.arange(len(k));su=u[k];sv=v[ix,k];dist=ds[ix,k]
        lo=u[np.maximum(0,k-1)];hi=u[np.minimum(len(u)-1,k+1)]
        for _ in range(3):
            candidates=lo[:,None]+(hi-lo)[:,None]*np.linspace(0.,1.,7)
            vr=np.sqrt(np.maximum(0.,R*R-candidates**2));vv=np.clip(y,-vr,vr)
            xx,nn=disk_jet(candidates,vv,t)
            dd=np.linalg.norm(p[:,None,:]-xx-delta*nn,axis=-1)
            z=dd.argmin(axis=1);better=dd[ix,z]<dist
            su=np.where(better,candidates[ix,z],su);sv=np.where(better,vv[ix,z],sv);dist=np.minimum(dist,dd[ix,z])
            lo=candidates[ix,np.maximum(0,z-1)];hi=candidates[ix,np.minimum(6,z+1)]
        # The right part is an exact clipped planar disk. On the left evaluate the true marked
        # surface at the planar minimizer and compare the whole bent mark by its displacement bound.
        O,T,Ns,cut=flat_panel(t);unit=T/np.linalg.norm(T)
        Xc,Nc=disk_jet(np.array([cut]),np.array([0.]),t)
        frame=(Xc[0]-cut*unit,unit,Nc[0],cut)
        right_proj,ru,rv=nearest(p-delta*Nc[0],frame)
        right_bound=np.linalg.norm(p-right_proj-delta*Nc[0],axis=1)-(R-cut)*abs(np.linalg.norm(T)-1.)
        rr=np.hypot(p[:,0],p[:,1]);f=np.minimum(1.,R/np.maximum(rr,1.e-300))
        lu=p[:,0]*f;lv=p[:,1]*f;ld=lu>START
        lu=np.where(ld,START,lu);lv=np.where(ld,np.clip(p[:,1],-np.sqrt(R*R-START**2),np.sqrt(R*R-START**2)),lv)
        for sign,uu,vv in [('right',ru,rv),('left',lu,lv)]:
            xx,nn=disk_jet(uu,vv,t);d=np.linalg.norm(p-xx-delta*nn,axis=-1)
            if sign=='left':
                flat=np.stack((uu,vv,np.full(len(uu),-1.-delta)),axis=-1)
                bound=np.linalg.norm(p-flat,axis=-1)-1.e-8
            else:
                bound=right_bound
            low=np.minimum(low,bound);b=d<dist
            su=np.where(b,uu,su);sv=np.where(b,vv,sv);dist=np.minimum(dist,d)
        best.append(dist);floor.append(low);us.append(su);vs.append(sv)
    return tuple(map(np.concatenate,(best,floor,us,vs)))

def measure(mesh,q,t,tau,rows=False,depth=1,count=14):
    _,packet=mesh.sample(q,t,tau);Y,n,G=packet[:3];idx=mesh.moving
    XX=Y[idx,0];nn=n[idx];rec={};A=[];b=[]
    dual=np.linalg.solve(G[idx],Y[idx,1:3]) if rows else None
    for tag,source,delta,rad in ((f'{name} {sg}',a*sg,d*sg,r*tau) for sg in (-1,1)
        for name,a,d,r in [('disk source',0,tau,1),('free source',1,0,1),('opposed centers',1,-tau,2)]):
        P=XX+source*tau*nn;dist,low,u,v=whole_disk(P,t,delta,depth);ix=np.argsort(dist)[:count]
        j=ix[0];rec[tag]=dict(physical_penetration=float(rad-dist[j]),upper_comparison=float(rad-min(low)),
            material=mesh.label(idx[j]),disk=[float(u[j]),float(v[j])],squared_margin=float(dist[j]**2-rad**2))
        if not rows:continue
        X,N=disk_jet(u[ix],v[ix],t);E=P[ix]-(X+delta*N)
        for k,j in enumerate(ix):
            if dist[j]>rad+.001:continue
            direction=E[k]/dist[j] if dist[j]>0 else -N[k]
            i=idx[j];D=mesh.covector(t,i,0,direction)
            if source:
                D-=source*tau*(mesh.covector(t,i,1,nn[j])*(direction@dual[j,0])
                            +mesh.covector(t,i,2,nn[j])*(direction@dual[j,1]))
            A.append(D);b.append(float(rad-dist[j]))
    return rec,A,b
