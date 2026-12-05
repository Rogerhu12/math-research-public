"""Carry a sectional support, its two-jet and horizontal curvature radius to a normal parallel.

The signed offset identities are those of whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md.
The same bounded physical height is used in every component. The input function reads
(h,h_z,h_zz,h_alpha,h_zalpha,h+h_alphaalpha) on its supplied physical height interval.
"""
import numpy as np


def offset_data(B,d):
    h,p,k,u,b,rho=np.asarray(B)
    a=np.hypot(1.,p);q=p/a;E=1-d*k/a**3
    if E.min()<=0:raise ArithmeticError(f'Offset height derivative is nonpositive: {float(E.min())}')
    out=np.stack((h+d/a,p,k/E,u,b/E,rho+d/a+d*b*b/(a**3*E)))
    return out,q,E


def section(read,Z,angle,d,left,right,require_positive=True,atol=5e-11):
    """Invert Z=z-d*h_z/a on a supplied bracket, then transform the complete physical two-jet."""
    Z,angle=np.broadcast_arrays(np.asarray(Z,float),np.asarray(angle,float))
    lo=np.maximum(np.broadcast_to(left,Z.shape),Z-abs(d))
    hi=np.minimum(np.broadcast_to(right,Z.shape),Z+abs(d))
    if np.any(hi<lo):raise ValueError('The supplied physical interval misses the normal height ball')
    def calc(z):
        B=read(z,angle);V,q,E=offset_data(B,d)
        return z-d*q-Z,V,E
    fl,_,_=calc(lo);fr,_,_=calc(hi)
    if fl.max()>atol or fr.min()<-atol:
        raise ValueError(f'Offset height is outside the supplied actual donor: left {fl.max()} right {fr.min()}')
    z=np.clip(Z,lo,hi)
    for i in range(70):
        f,V,E=calc(z)
        if abs(f).max()<=atol:break
        live=abs(f)>atol;sg=f<0
        lo=np.where(live&sg,z,lo);hi=np.where(live&~sg,z,hi)
        n=z-f/E;w=.1*(hi-lo)
        valid=(n>lo+w)&(n<hi-w)&(i<14)
        z=np.where(live,np.where(valid,n,(lo+hi)/2),z)
    else:raise ArithmeticError(f'Offset height fails to close: {float(abs(f).max())}')
    if require_positive and V[5].min()<=0:raise ArithmeticError(f'Offset section has nonpositive radius: {float(V[5].min())}')
    return V,z,E


def cartesian_on_bearing(read,Z,bearing,atol=7e-11):
    """Evaluate a log planar radius and its Hessian at fixed height and physical bearing.

    Returns (logR,(logR)_Z,(logR)_bearing,(logR)_ZZ,(logR)_Zbearing,(logR)_bearingbearing)
    plus the solved normal angle. This is a regular chart away from the vertical axis.
    """
    Z,bearing=np.broadcast_arrays(np.asarray(Z,float),np.asarray(bearing,float))
    lo=bearing-np.pi/2;hi=bearing+np.pi/2;t=bearing.copy()
    for i in range(70):
        h,p,k,u,b,rho=read(Z,t)
        if min(h.min(),rho.min())<=0:raise ArithmeticError('The physical bearing chart lost its two strict support margins')
        r2=h*h+u*u;g=t-bearing+np.arctan2(u,h)
        if abs(g).max()<=atol:break
        live=abs(g)>atol;sg=g<0
        lo=np.where(live&sg,t,lo);hi=np.where(live&~sg,t,hi)
        step=t-g*r2/(h*rho);w=.10*(hi-lo)
        valid=(step>lo+w)&(step<hi-w)&(i<16)
        t=np.where(live,np.where(valid,step,(lo+hi)/2),t)
    else:raise ArithmeticError(f'Positive bearing residual {abs(g).max()}')
    v=b/h-p*u/h**2;w=-r2/h**2;c=h/rho
    return np.stack((.5*np.log(r2),p/h,u/h,k/h-(p/h)**2-c*v*v,-c*v*w,r2/h**2-c*w*w)),t
