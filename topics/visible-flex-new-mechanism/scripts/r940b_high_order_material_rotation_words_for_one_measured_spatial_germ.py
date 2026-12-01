"""Finite words of material rotations matching measured spatial Taylor coefficients.

The independent variable for Taylor coefficients in this file is x=tan(theta/2).
Every target rotation is computed from the supplied physical position gradients.
All finite iterations use a single update rule at every material label.
"""
from functools import lru_cache
from math import comb
import numpy as np
from r935_the_finite_cayley_rotation_of_the_actual_projective_cartesian_taylor_jet import frame_coefficients


def pure_product(q,axis):
    """Hamilton product q*(0,axis) with bilinear extensions for complex directions."""
    return np.concatenate((-np.sum(q[...,1:]*axis,axis=-1,keepdims=True),
         q[...,:1]*axis+np.cross(q[...,1:],axis)),axis=-1)


def axes_of_order(parameters):
    """Two opposite-axis words. Gradient zero is the identity for all real times."""
    n,dimension=parameters.shape
    if not dimension or dimension%4:
        raise ValueError('the two rotation words require four scalars per order')
    k=dimension//4
    parameters=parameters.reshape(n,2,k,2)
    axes=[]
    basis=np.eye(3)
    for row,(e,u,v) in enumerate(((basis[2],basis[0],basis[1]),(basis[0],basis[1],basis[2]))):
        p=parameters[:,row]
        a=e+p[:,:,:1]*u+p[:,:,1:]*v
        a=a/np.sqrt(np.sum(a*a,axis=-1,keepdims=True))
        inv=np.broadcast_to(-e,(n,k,3))
        axes.extend((a,inv))
    return np.concatenate(axes,axis=1)


def word_jets(parameters):
    """True ordinary coefficients of 2 Im q in the physical half-angle variable x."""
    n,dimension=parameters.shape;k=dimension//4
    axes=axes_of_order(parameters)
    q=np.zeros((n,k+1,4),dtype=parameters.dtype);q[:,0,0]=1
    for axis in axes.swapaxes(0,1):
        q[:,1:]+=pure_product(q[:,:-1],axis[:,None,:])
    # All 4k rotations use the same unit normalization (1+x^2)^(-2k).
    v=np.zeros((n,k,3),dtype=q.dtype)
    for j in range(1,k+1):
        for r in range(j//2+1):
            v[:,j-1]+=2*((-1)**r)*comb(2*k+r-1,r)*q[:,j-2*r,1:]
    return v.reshape(n,3*k)


@lru_cache(maxsize=8)
def section_at_identity(order):
    """Constant small matrix shared by every label; rank is also known analytically."""
    if int(order)!=order or not 1<=order<=8:
        raise ValueError('this finite implementation supports orders one through eight')
    k=int(order);n=4*k;eps=1.e-22
    perturb=1j*eps*np.eye(n)
    jac=word_jets(perturb).imag.T/eps
    left,s,right=np.linalg.svd(jac,full_matrices=False)
    if len(s)!=3*k or s[-1]<=np.finfo(float).eps*max(jac.shape)*s[0]:
        raise ArithmeticError('numerical right inverse unresolved at this order')
    inv=(right.T/s)@left.T
    return inv,s,float(np.linalg.norm(jac@inv-np.eye(3*k),ord=2))


def measured_target(tangents,scale):
    """2 Im q of the true row-polar germ, after half-angle clock s=scale*x."""
    k=len(tangents)-1
    co=frame_coefficients([t*scale**j for j,t in enumerate(tangents)])
    # co is Im q / Re q. Expand 2 co / sqrt(1+co.co) without choosing an axis.
    n=co.shape[1];mu=np.zeros((k+1,n),dtype=co.dtype)
    for j in range(2,k+1):
        mu[j]=sum(np.sum(co[i]*co[j-i],axis=-1) for i in range(1,j))
    fac=np.zeros_like(mu);fac[0]=1
    power=fac.copy();binomial=1.
    for r in range(1,k//2+1):
        new=np.zeros_like(power)
        for j in range(2*r,k+1):
            new[j]=sum(power[j-i]*mu[i] for i in range(2,j+1))
        power=new;binomial*=(-.5-r+1)/r;fac+=binomial*power
    return np.stack([2*sum(co[j-i]*fac[i,:,None] for i in range(j))
                     for j in range(1,k+1)],axis=1).reshape(n,3*k)


def fit_word(tangents,scale,rounds=7,relaxation=.85):
    """A smooth fixed-iteration proposal. Its returned residual is measured on every supplied label."""
    k=len(tangents)-1
    if not (np.isfinite(scale) and 0<scale and 0<relaxation<=1 and 1<=rounds<=32):
        raise ValueError('invalid common material iteration or clock')
    inverse,s,identity_error=section_at_identity(k)
    wanted=measured_target(tangents,scale)
    z=np.zeros_like(wanted)
    for _ in range(rounds):
        got=word_jets(z@inverse.T)
        z+=relaxation*(wanted-got)
        if not np.isfinite(z).all():raise ArithmeticError('rotation word iteration overflow')
    par=z@inverse.T
    err=word_jets(par)-wanted
    return axes_of_order(par),dict(order=k,axis_count=4*k,clock_scale=scale,iterations=rounds,
            section_singular_values=s.tolist(),identity_error=identity_error,
            largest_error_per_order=np.linalg.norm(err.reshape(-1,k,3),axis=-1).max(axis=0).tolist(),
            largest_target_per_order=np.linalg.norm(wanted.reshape(-1,k,3),axis=-1).max(axis=0).tolist())


def rotated(axes,theta,tangents):
    """Evaluate Q1 Q2 ... Q4k times both original physical tangents in this order."""
    c=np.cos(theta);s=np.sin(theta);Y=tangents.copy()
    for a in axes[:,::-1].swapaxes(0,1):
        a=a[:,None,:]
        Y=c*Y+s*np.cross(a,Y)+(1-c)*np.sum(a*Y,axis=-1,keepdims=True)*a
    return Y
