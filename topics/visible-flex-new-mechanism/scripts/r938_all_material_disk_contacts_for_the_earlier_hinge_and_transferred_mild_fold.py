"""Both ordered signs and opposed centers against the entire new marked two-bend lower disk."""
from functools import lru_cache
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import R,RAD,MAXANGLE,MUMIN,START,profile,EXT
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import disk_jet as original_disk
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import A,B,ANGLE,turn,differences

def disk_jet(u,v,t):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float));X,N=original_disk(u,v,0.)
    if not t:return X,N
    ((dx,dx1,_),(j,j1,_)),th,_,_=turn(X[...,0],t)
    c=np.cos(th);s=np.sin(th);z=X[...,2]+1
    Y=np.stack((X[...,0]+dx+z*s,v,-1-j+z*c),axis=-1)
    # The marks all lie strictly before A. In the two outer regions the change is rigid.
    n=np.stack((c*N[...,0]+s*N[...,2],N[...,1],-s*N[...,0]+c*N[...,2]),axis=-1)
    bend=(u>A)&(u<B)
    f=np.hypot(1+dx1,j1)
    n=np.where(bend[...,None],np.stack((-j1/f,np.zeros_like(u),-(1+dx1)/f),axis=-1),n)
    return Y,n

@lru_cache(maxsize=192)
def enclosure(t,depth):
    a=differences(float(t));b=profile(RAD,MAXANGLE,MUMIN)[1]
    vmax=1.;turnmax=0.
    for j,pp in enumerate((a,b)):
        V=np.stack([p.derivative().c for p in pp],axis=-1).copy()
        if j==0:V[...,0]+=1.
        J=np.stack([p.derivative(2).c for p in pp],axis=-1)
        e=V[0]+V[-1];e/=np.linalg.norm(e,axis=-1,keepdims=True)
        lo=np.min(np.einsum('kji,ji->kj',V,e),axis=0)
        if np.min(lo)<=0:raise ValueError('nonpositive generating derivative hull')
        vmax=max(vmax,float(np.linalg.norm(V,axis=-1).max()))
        turnmax=max(turnmax,float(np.max(np.linalg.norm(J,axis=-1)/lo[None,:])))
    knots=np.unique(np.r_[np.linspace(-np.pi/2,np.pi/2,32*(1+depth)+1),
                          np.arcsin(a[0].x/R),np.arcsin((START+b[0].x)/R)])
    u=R*np.sin(knots);rad=np.maximum(0,R*np.cos(knots))
    # Compute the unmarked central line, then remove the marks in the continuous comparison only.
    X,N=disk_jet(u,np.zeros_like(u),t)
    left=u<=A;X[left,0]=u[left];X[left,2]=-1.;N[left]=[0.,0.,-1.]
    return knots,u,rad,X,N,vmax,turnmax

def whole_disk(P,t,delta,depth):
    ang,u,rad,X,N,speed,spin=enclosure(float(t),depth);C=X+delta*N
    maxdist=R*np.hypot(speed+abs(delta)*spin,1.)*np.diff(ang)
    out=[[] for _ in range(4)]
    for i in range(0,len(P),176):
        p=P[i:i+176];y=p[:,1,None];v=np.clip(y,-rad,rad)
        ds=np.sqrt((p[:,0,None]-C[:,0])**2+(y-v)**2+(p[:,2,None]-C[:,2])**2)
        floor=np.min(np.maximum(0.,(ds[:,:-1]+ds[:,1:]-maxdist)/2),axis=1)-1.e-8
        k=np.argmin(ds,axis=1);ii=np.arange(len(p));lo=ang[np.maximum(k-1,0)];hi=ang[np.minimum(k+1,len(ang)-1)]
        su=u[k];sv=v[ii,k];xx,nn=disk_jet(su,sv,t);best=np.linalg.norm(p-xx-delta*nn,axis=1)
        for _ in range(3):
            phase=lo[:,None]+(hi-lo)[:,None]*np.linspace(0.,1.,7)
            uu=R*np.sin(phase);vv=np.clip(y,-R*np.cos(phase),R*np.cos(phase))
            xx,nn=disk_jet(uu,vv,t);d=np.linalg.norm(p[:,None]-xx-delta*nn,axis=-1);k=np.argmin(d,axis=1)
            take=d[ii,k]<best;su=np.where(take,uu[ii,k],su);sv=np.where(take,vv[ii,k],sv);best=np.minimum(best,d[ii,k])
            lo=phase[ii,np.maximum(k-1,0)];hi=phase[ii,np.minimum(k+1,6)]
        for a,b in zip(out,(best,floor,su,sv),strict=True):a.append(b)
    return tuple(np.concatenate(a) for a in out)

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

def hard_disks(mesh,t,packet,tau,depth=1):
    Y,n,G,_,_,_,_,_,pos,norms=packet
    ii=np.r_[np.flatnonzero(np.repeat(mesh.s<=EXT,mesh.na)),len(Y)]
    X=pos[ii];N=norms[ii];data={}
    for sg in (-1,1):
        for name,source,delta,r in [('lower source',0,sg*tau,tau),('upper source',sg,0,tau),('opposed disks',sg,-sg*tau,2*tau)]:
            distance,lower,u,v=whole_disk(X+source*tau*N,t,delta,depth);k=np.argmin(distance)
            data[name+str(sg)]=dict(penetration=float(r-distance[k]),lower_comparison=float(r-np.min(lower)),
                upper_material=mesh.label(ii[k]),lower_material=[float(u[k]),float(v[k])])
    return data
