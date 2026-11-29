"""Rigid R655 grip and R680 mollified eccentric cap, in their own material frames."""
from functools import lru_cache
import math
import numpy as np
from numpy.polynomial.legendre import leggauss

A, B = .075, .22
TOP_RADIUS, LEVER, DEPTH = .285, .56, .29
EPS, LEVEL, PARALLEL = 1.e-5, .005, .04
FOLD, EASE, CYLINDER = .032, .05, .201


def direction(phi):
    return np.column_stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)))


def grip_profile():
    """Arclength quadrature split at every change of the exact R655 curvature law."""
    ex=EASE
    quarter=np.pi/2
    first_end=quarter+ex
    crown_end=quarter+ex/2
    x,w=leggauss(20)
    def first(u):
        return np.where(u<ex,u*u/(2*ex),np.where(u<=quarter,u-ex/2,quarter-(first_end-u)**2/(2*ex)))
    def crown(u):
        return quarter-np.where(u<ex,u*u/(2*ex),u-ex/2)
    def integral(a,b,angle):
        v=(b-a)*x/2+(a+b)/2
        return (b-a)/2*np.array([w@np.cos(angle(v)),w@np.sin(angle(v))])
    def append_arc(rows,breaks,counts,angle,scale):
        for lo,hi,m in zip(breaks[:-1],breaks[1:],counts):
            grid=np.linspace(lo,hi,m+1)
            for a,b in zip(grid[:-1],grid[1:]):
                dr,dz=scale*integral(a,b,angle)
                rows.append((rows[-1][0]-dr,rows[-1][1]+dz,float(angle(b))))
    rows=[(A,0.,0.)]
    append_arc(rows,[0.,ex,quarter,first_end],[4,18,4],first,FOLD)
    rc,zc,_=rows[-1]
    for u in np.linspace(0.,CYLINDER,17)[1:]:
        rows.append((rc,zc+u,quarter))
    scale=rc/(integral(0.,ex,crown)[0]+integral(ex,crown_end,crown)[0])
    append_arc(rows,[0.,ex,crown_end],[4,20],crown,scale)
    axis_error=abs(rows[-1][0])
    rows[-1]=(0.,rows[-1][1],0.)
    return np.array(rows),dict(cylinder_radius=rc,cylinder_length=CYLINDER,
        rim_radius=A,first_turn_radius=FOLD,crown_meridian_scale=scale,
        pole_radius_roundoff=axis_error,pole_height=rows[-1][1],
        exact_curvature_upper=max(1/FOLD,1/scale,1/rc))


def grip(phi):
    prof,info=grip_profile()
    e=direction(phi)
    t=prof[:,2,None,None]
    xyz=prof[:,0,None,None]*e[None]+prof[:,1,None,None]*np.array([0.,0.,1.])
    norm=np.sin(t)*e[None]+np.cos(t)*np.array([0.,0.,1.])
    return xyz,norm,info


def projection(x):
    """Euclidean projection onto the convex hull via its exact horizontal disk slices."""
    ox,oy,oz=x.T
    lo=np.zeros(len(x));hi=np.ones(len(x))
    for _ in range(42):
        h=(lo+hi)/2
        dx=ox-LEVER*h
        rho=np.hypot(dx,oy)
        radial=np.maximum(rho-TOP_RADIUS*(1-h),0.)
        der=DEPTH*(oz+DEPTH*h)+radial*(TOP_RADIUS-LEVER*dx/np.maximum(rho,1e-250))
        lo=np.where(der<0.,h,lo);hi=np.where(der>=0.,h,hi)
    h=(lo+hi)/2
    dx=ox-LEVER*h
    fac=np.minimum(1.,TOP_RADIUS*(1-h)/np.maximum(np.hypot(dx,oy),1e-250))
    return np.column_stack((LEVER*h+dx*fac,oy*fac,-DEPTH*h))


def distance(x):
    dif=x-projection(x)
    ds=np.linalg.norm(dif,axis=1)
    return ds,dif/np.maximum(ds,1e-250)[:,None]


@lru_cache(maxsize=4)
def mollifier(radial,polar,azimuth):
    xr,wr=leggauss(radial);r=(1+xr)/2;wr=wr/2
    z,wz=leggauss(polar);a=np.arange(azimuth)*2*np.pi/azimuth
    R,Z,P=np.meshgrid(r,z,a,indexing="ij")
    sphere=np.stack((np.sqrt(1-Z*Z)*np.cos(P),np.sqrt(1-Z*Z)*np.sin(P),Z),axis=-1)
    wt=wr[:,None,None]*wz[None,:,None]*np.ones_like(P)*R**2*np.exp(-1/(1-R**2))
    wt=wt.ravel();wt/=wt.sum()
    y=(EPS*R[...,None]*sphere).reshape(-1,3)
    score=(-2*R[...,None]*sphere/(EPS*(1-R[...,None]**2)**2)).reshape(-1,3)
    return y,wt,score


def convolution(x,order,hessian=False):
    y,w,score=mollifier(*order)
    us=[];gs=[];hs=[]
    for i in range(0,len(x),20):
        rows=x[i:i+20];n=len(rows)
        d,g=distance((rows[:,None,:]-y).reshape(-1,3))
        d=d.reshape(n,-1);g=g.reshape(n,-1,3)
        u=d@w;v=np.einsum("p,npj->nj",w,g)
        us.append(u);gs.append(v)
        if hessian:
            h=np.einsum("p,npi,pj->nij",w,g-v[:,None,:],score)
            hs.append((h+h.swapaxes(1,2))/2)
    return np.concatenate(us),np.concatenate(gs),(np.concatenate(hs) if hessian else None)


def level_mesh(base,n0,order):
    x=base.copy()
    for _ in range(3):
        u,g,_=convolution(x,order)
        den=np.einsum("ij,ij->i",g,n0)
        if np.any(den<=0):
            raise ArithmeticError("nonpositive directed mollified-distance derivative")
        x-=(u-LEVEL)[:,None]*n0/den[:,None]
    u,g,h=convolution(x,order,True)
    length=np.linalg.norm(g,axis=1);normal=g/length[:,None]
    pr=np.eye(3)-normal[:,:,None]*normal[:,None,:]
    principal=np.linalg.eigvalsh(pr@h@pr/length[:,None,None])
    offset_curv=principal/(1+PARALLEL*principal)
    return x+PARALLEL*normal-np.array([0.,0.,LEVEL+PARALLEL]),normal,dict(
        max_quadrature_level_equation=float(np.max(abs(u-LEVEL))),
        minimum_mollified_gradient=float(length.min()),
        maximum_sampled_offset_curvature=float(np.max(abs(offset_curv))),
        minimum_sampled_unoffset_curvature=float(principal.min()))


@lru_cache(maxsize=2)
def outer(nphi):
    """Ray parameterize the unsmoothed .005 level, solve its mollified normal graph, then offset."""
    phi=np.arange(nphi)*2*np.pi/nphi
    origin=np.array([0.,0.,-.02]);dz=LEVEL-origin[2]
    beta0=np.arctan2(B,dz)
    beta=np.unique(np.r_[np.linspace(beta0,np.pi,55),np.arctan2([B,.24,.26,.28],dz)])
    bb,pp=np.meshgrid(beta,phi,indexing="ij")
    rays=np.stack((np.sin(bb)*np.cos(pp),np.sin(bb)*np.sin(pp),np.cos(bb)),axis=-1).reshape(-1,3)
    # The last latitude is a single material pole.
    rays=rays[:-(nphi-1)];rays[-1]=[0.,0.,-1.]
    lo=np.zeros(len(rays));hi=np.ones(len(rays))
    for _ in range(43):
        r=(lo+hi)/2
        d,_=distance(origin+r[:,None]*rays)
        lo=np.where(d<LEVEL,r,lo);hi=np.where(d>=LEVEL,r,hi)
    base=origin+((hi+lo)/2)[:,None]*rays
    _,n0=distance(base)
    fine_pos,fine_n,info=level_mesh(base,n0,(7,8,12))
    coarse_pos,coarse_n,coarse=level_mesh(base,n0,(5,6,8))
    info.update(coarse_order=[5,6,8],final_order=[7,8,12],epsilon=EPS,sublevel=LEVEL,
        parallel=PARALLEL,vertical_translation=-LEVEL-PARALLEL,cap_exact_curvature_upper=1/PARALLEL,
        coarse_maximum_sampled_curvature=coarse["maximum_sampled_offset_curvature"],
        max_two_rule_world_difference=float(np.max(np.linalg.norm(fine_pos-coarse_pos,axis=1))),
        max_two_rule_normal_difference=float(np.max(np.linalg.norm(fine_n-coarse_n,axis=1))))
    # The identically flat collar is an exact part of the specified convolution.
    flat=bb.ravel()[:len(rays)]<np.pi/2
    local_radius=np.hypot(fine_pos[:,0],fine_pos[:,1])
    flat&=(local_radius<TOP_RADIUS-EPS-1e-9)&(abs(fine_pos[:,2])<2e-9)
    fine_pos[flat]=np.column_stack((dz*np.tan(bb.ravel()[:len(rays)][flat])*np.cos(pp.ravel()[:len(rays)][flat]),
        dz*np.tan(bb.ravel()[:len(rays)][flat])*np.sin(pp.ravel()[:len(rays)][flat]),np.zeros(np.count_nonzero(flat))))
    fine_n[flat]=[0.,0.,1.]
    fine_pos[:nphi]=B*direction(phi);fine_n[:nphi]=[0.,0.,1.]
    return fine_pos,fine_n,beta,info
