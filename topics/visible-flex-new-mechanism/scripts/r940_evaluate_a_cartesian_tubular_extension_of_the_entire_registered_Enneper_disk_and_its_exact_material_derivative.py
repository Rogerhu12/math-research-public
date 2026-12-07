"""Cartesian material maps on the known Enneper normal tube and its complement."""
import numpy as np
from scipy.spatial import cKDTree
QH=1.075000001
OUT=1.14
WIDTH=.19


def native(a,b,v):
    w=1+a*a+b*b
    f=np.stack((a-a**3/3+a*b*b,b+a*a*b-b**3/3,a*a-b*b),axis=-1)
    n=np.stack((-2*a/w,2*b/w,(1-a*a-b*b)/w),axis=-1)
    return f+v[:,None]*n


def matrix(a,b,v):
    h=1e-25
    return np.stack([np.imag(native(a+1j*h,b,v))/h,np.imag(native(a,b+1j*h,v))/h,
                     np.imag(native(a,b,v+1j*h))/h],axis=-1)


def bump(q):
    good=q.real>0
    return np.where(good,q**4,0.)


def cutoff(a,b,v):
    s=(a*a+b*b-QH**2)/(OUT**2-QH**2)
    # Compact smoothstep with vanishing first three derivatives on both ends.
    x=np.where(s.real<=0,0.,np.where(s.real>=1,1.,s))
    radial=1-x**4*(35-84*x+70*x*x-20*x**3)
    return radial*bump(1-v*v/WIDTH**2)


def normal_coordinates(x):
    p,u=np.meshgrid(np.linspace(0,1.16,65),np.pi*np.arange(256)/128,indexing='ij')
    a,b=(p*np.cos(u)).ravel(),(p*np.sin(u)).ravel();zero=np.zeros(len(a));xyz=native(a,b,zero)
    d,j=cKDTree(xyz).query(x);ids=np.flatnonzero(d<WIDTH+.035)
    aa=a[j[ids]].copy();bb=b[j[ids]].copy();vv=np.zeros(len(aa))
    for step in range(11):
        fit=native(aa,bb,vv)-x[ids];J=matrix(aa,bb,vv)
        det=np.abs(np.linalg.det(J));mask=det>1e-10
        delta=np.zeros((len(ids),3))
        delta[mask]=np.linalg.solve(J[mask],fit[mask,:,None])[:,:,0]
        cap=np.maximum(1.,np.linalg.norm(delta,axis=1)/.15)
        aa-=delta[:,0]/cap;bb-=delta[:,1]/cap;vv-=delta[:,2]/cap
    error=np.linalg.norm(native(aa,bb,vv)-x[ids],axis=1)
    good=(aa*aa+bb*bb<OUT**2)&(np.abs(vv)<WIDTH)
    if np.any(good&(error>2e-9)):raise ArithmeticError('an active Enneper tube foot failed to converge')
    ix=ids[good];a=aa[good];b=bb[good];v=vv[good]
    inv=np.linalg.inv(matrix(a,b,v));h=1e-25
    partial=np.stack((cutoff(a+1j*h,b,v).imag/h,cutoff(a,b+1j*h,v).imag/h,cutoff(a,b,v+1j*h).imag/h),axis=-1)
    weight=np.ones(len(x));dw=np.zeros_like(x);weight[ix]=1-cutoff(a,b,v)
    dw[ix]=-np.einsum('ni,nij->nj',partial,inv)
    return dict(ix=ix,a=a,b=b,v=v,inv=inv,free=weight,dfree=dw)


def flow_coords(a,b,v,t):
    phase=t*cutoff(a,b,v)
    c=np.cos(phase);s=np.sin(phase)
    return native(a*c-b*s,a*s+b*c,v)


def whole_base(x,coords,t):
    J=np.broadcast_to(np.eye(3),(len(x),3,3)).copy();y=x.copy();i=coords['ix']
    a,b,v,inv=[coords[k] for k in ('a','b','v','inv')]
    y[i]=flow_coords(a,b,v,t)
    h=1e-25
    cm=np.stack((flow_coords(a+1j*h,b,v,t).imag/h,flow_coords(a,b+1j*h,v,t).imag/h,
                 flow_coords(a,b,v+1j*h,t).imag/h),axis=-1)
    J[i]=cm@inv
    return y,J


def tangent_frame(n):
    axis=np.eye(3)[np.argmin(abs(n),axis=1)]
    a=np.cross(n,axis);a/=np.linalg.norm(a,axis=1)[:,None]
    return np.stack((a,np.cross(n,a)),axis=1)


def radial_basis(x,free,dfree,centers,radii):
    d=x[:,None,:]-centers[None,:,:];v=np.maximum(0.,1-np.einsum('ijk,ijk->ij',d,d)/radii[None,:]**2)
    base=v**5;der=(-10*v**4/radii[None,:]**2)[:,:,None]*d
    return free[:,None]*base,free[:,None,None]*der+dfree[:,None,:]*base[:,:,None]


def choose_centers(x,weight,count):
    ids=np.flatnonzero(weight>.025);points=x[ids]
    chosen=[int(np.argmax(points[:,2]))];ds=np.full(len(points),np.inf)
    for i in range(count-1):
        d=points-points[chosen[-1]]
        ds=np.minimum(ds,np.einsum('ij,ij->i',d,d))
        chosen.append(int(np.argmax(ds)))
    return points[chosen]


def basic_velocity(a,b,v):
    w=1+a*a+b*b
    native_u=np.stack((-b+3*a*a*b-b**3,a+a**3-3*a*b*b,-4*a*b),axis=-1)
    normal_u=np.stack((2*b/w,2*a/w,0*a),axis=-1)
    return cutoff(a,b,v)[:,None]*(native_u+v[:,None]*normal_u)


def whole_velocity(x,coords):
    val=np.zeros_like(x);J=np.zeros((len(x),3,3));ids=coords['ix'];h=1e-25
    a,b,v,inv=[coords[k] for k in ('a','b','v','inv')]
    val[ids]=basic_velocity(a,b,v)
    part=np.stack((basic_velocity(a+1j*h,b,v).imag/h,basic_velocity(a,b+1j*h,v).imag/h,
                   basic_velocity(a,b,v+1j*h).imag/h),axis=-1)
    J[ids]=part@inv
    return val,J
