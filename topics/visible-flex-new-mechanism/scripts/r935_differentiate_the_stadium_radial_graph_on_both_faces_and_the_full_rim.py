"""Intersect true marked-stadium rays and differentiate the single intersection equation twice."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    HEIGHT, HALF, DELTA, MINOR, PARALLEL, RIM, Jet, jet, sext, side)
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import height_profile


def cap(x,y,sign,terrain):
    """A Cartesian chart on a moving face. The stationary relief is restored after the exterior rotation."""
    if terrain=='original':
        if sign<0:return jet(np.full_like(x.v,-HEIGHT))
        r=((x+.35)*(x+.35)+y*y)*(1/.24**2)
        z=np.maximum(1-r.v,0.)
        return HEIGHT+.003*r.chain(z**4,-4*z**3,12*z*z)
    if terrain!='four wide negative rings':raise ValueError(terrain)
    z=sum((height_profile(x,y,(-sign*.53,c)) for c in (-.46,.46)),jet(np.zeros_like(x.v)))
    return sign*(HEIGHT+z)


def rim_polar(r,bearing):
    # The position is e(p)+r n(p); the horizontal offset of its direction from n is small.
    p=bearing.copy()
    for _ in range(5):
        c,s=np.cos(p),np.sin(p)
        h=np.hypot(c,MINOR*s);x=c*(r+1/h);y=s*(r+MINOR**2/h)
        dr=(r+MINOR**2/h**3)*(x*c+y*s)/(x*x+y*y)
        phase=np.arctan2(y,x)-bearing
        p-=(np.arctan2(np.sin(phase),np.cos(phase)))/dr
    c,s=np.cos(p),np.sin(p);h=np.hypot(c,MINOR*s)
    return p,np.hypot(c*(r+1/h),s*(r+MINOR**2/h))


def profile(t):
    P=DELTA*(1-6*t*t+4*t**3)
    Q=280*HALF*t**3*(1-t)**3
    h=np.hypot(P,Q)
    z=HALF*(1-2*t**4*(35+t*(-84+t*(70-20*t))))+PARALLEL*P/h
    r=RIM+DELTA*(t-2*t**3+t**4)+PARALLEL*Q/h
    return r,z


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
        if terrain=='original':
            active=((x+.35)**2+y*y<=.24**2) & (sign>0)
        else:
            active=np.minimum((x+sign*.53)**2+(y-.46)**2,(x+sign*.53)**2+(y+.46)**2)<=.44**2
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
