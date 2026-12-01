"""The actual eight-hill reference sphere and its radial inverse, preserving the marked lower material."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    HEIGHT,Jet,jet,baseline,sext,side,RIM)
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import (
    vec_jets,height_profile,fixed_lower_relief as original_lower_relief)
from r935_differentiate_the_stadium_radial_graph_on_both_faces_and_the_full_rim import rim_polar,profile

CENTERS=[(x,y) for x in (-.46,.46) for y in (-.52,.52)]


def cap(x,y,sign,terrain):
    if terrain!='eight broad hills':raise ValueError(terrain)
    z=sum((height_profile(x,y,pt) for pt in CENTERS),jet(np.zeros_like(x.v)))
    return sign*(HEIGHT+z)


def witness_height(beta):
    return float(cap(jet(np.asarray(1-np.cos(beta))),jet(np.asarray(-np.sin(beta))),1,'eight broad hills').v)


def original(u,p,terrain):
    X=baseline(u,p)
    for sign,idx in ((1,np.flatnonzero(u<=2)),(-1,np.flatnonzero(u>=3))):
        if len(idx):
            x,y,_=vec_jets(X[idx]);X[idx,:,2]=np.stack(cap(x,y,sign,terrain).six(),axis=1)
    return X


def fixed_lower_relief(X,u,terrain):
    if terrain!='eight broad hills':raise ValueError(terrain)
    return original_lower_relief(X,u,'four wide negative rings')

def intersect(direction,terrain):
    d=direction[:,0]
    rxy=np.hypot(d[:,0],d[:,1])
    if np.min(rxy)<=0:raise ValueError('interior transformed ray is horizontal-axis singular')
    bearing=np.arctan2(d[:,1],d[:,0])
    _,radius=rim_polar(RIM,bearing)
    top=np.abs(d[:,2])*radius>=HEIGHT*rxy
    B=np.empty_like(direction)
    for sign in (-1,1):
        ids=np.flatnonzero(top&(sign*d[:,2]>0))
        if not len(ids):continue
        slopes=d[ids,:2]/(sign*d[ids,2,None])
        Z=np.full(len(ids),HEIGHT)
        x,y=(slopes*Z[:,None]).T
        active=np.minimum.reduce([(x-cx)**2+(y-cy)**2 for cx,cy in CENTERS])<=.44**2
        # Flat plane intersections are exact outside the compact supports: the radial graph is single valued.
        if active.any():
            s=slopes[active];lo=Z[active].copy();hi=lo+.13
            for _ in range(43):
                mid=(lo+hi)*.5;a,b=(s*mid[:,None]).T
                h=sign*cap(jet(a),jet(b),sign,terrain).v
                upper=mid>=h;hi=np.where(upper,mid,hi);lo=np.where(upper,lo,mid)
            Z[active]=(hi+lo)*.5
        x,y=(slopes*Z[:,None]).T
        x=Jet(x,u=1.);y=Jet(y,p=1.)
        B[ids]=sext((x,y,cap(x,y,sign,terrain)))
    ids=np.flatnonzero(~top)
    if len(ids):
        k=d[ids,2]/rxy[ids];ang=bearing[ids]
        lo=np.zeros(len(ids));hi=np.ones(len(ids))
        for _ in range(43):
            mid=(lo+hi)*.5;r,z=profile(mid);_,rho=rim_polar(r,ang)
            lower=z>k*rho;lo=np.where(lower,mid,lo);hi=np.where(lower,hi,mid)
        v=(lo+hi)*.5;r,_=profile(v);p,_=rim_polar(r,ang)
        B[ids]=side(Jet(v,u=1.),Jet(p,p=1.))
    lam=np.einsum('ij,ij->i',B[:,0],d)/np.einsum('ij,ij->i',d,d)
    error=np.linalg.norm(B[:,0]-lam[:,None]*d,axis=1)
    if not np.isfinite(error).all() or error.max(initial=0.)>1e-9 or lam.min(initial=1.)<=0:
        raise ValueError('positive ray/root inconsistent with the original physical chart')
    mat=np.stack((B[:,1],B[:,2],-d),axis=-1)
    first=np.linalg.solve(mat,lam[:,None,None]*direction[:,1:3].transpose(0,2,1)).transpose(0,2,1)
    rhs=[]
    for i,j,h in ((0,0,3),(0,1,4),(1,1,5)):
        f,g=first[:,i],first[:,j]
        form=(f[:,0]*g[:,0])[:,None]*B[:,3]+(f[:,0]*g[:,1]+f[:,1]*g[:,0])[:,None]*B[:,4]+(f[:,1]*g[:,1])[:,None]*B[:,5]
        rhs.append(lam[:,None]*direction[:,h]+f[:,2,None]*direction[:,1+j]+g[:,2,None]*direction[:,1+i]-form)
    second=np.linalg.solve(mat,np.stack(rhs,axis=-1)).transpose(0,2,1)
    rho=Jet(lam,first[:,0,2],first[:,1,2],second[:,0,2],second[:,1,2],second[:,2,2])
    return sext(tuple(rho*Jet(*direction[:,:,j].T) for j in range(3))),float(error.max(initial=0.))
