"""Act on a genuinely computed two-pole chart by arbitrary proper Möbius maps of the round sphere."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares


def skew(w):
    x,y,z=w
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])


def lorentz(velocity):
    """The argument is (boost, rotation) in the identity component of SO(3,1)."""
    v=np.asarray(velocity);A=np.zeros((4,4))
    A[0,1:]=A[1:,0]=v[:3];A[1:,1:]=skew(v[3:])
    return expm(A)


def from_cylinder(x,a):
    x,a=np.broadcast_arrays(x,a);q=np.exp(-abs(x))
    horizontal=2*q/(1+q*q);vertical=np.sign(x)*(1-q*q)/(1+q*q)
    return np.stack([horizontal*np.cos(a),horizontal*np.sin(a),vertical],axis=-1)


def to_cylinder(n):
    radial=np.hypot(n[...,0],n[...,1])
    if np.min(radial)<=0:raise ValueError('Use the regular Cartesian pole chart for an exact pole')
    return np.arcsinh(n[...,2]/radial),np.arctan2(n[...,1],n[...,0])


def move(M,n):
    den=M[0,0]+n@M[0,1:]
    if np.min(den)<=0:raise ValueError('The Lorentz map left the future light cone')
    result=(M[1:,0]+n@M[1:,1:].T)/den[...,None]
    return result,-np.log(den)


def center(pos,weights):
    """Normalize the metric area, scalar weights in physical coordinates. The remaining group is SO(3)."""
    n=np.asarray(pos).reshape(-1,3);w=np.asarray(weights).reshape(-1);w=w/w.sum()
    def f(v):
        return w@move(lorentz(np.r_[v,[0.,0.,0.]]),n)[0]
    result=least_squares(f,[0.,0.,0.],xtol=5e-13,gtol=5e-13,ftol=5e-13,max_nfev=50)
    return lorentz(np.r_[result.x,[0.,0.,0.]]),result.fun


def round_log_scale(cyl,space,coeff,y):
    y=np.asarray(y);shape=y.shape[:-1];y=y.reshape(-1,3)
    pole=np.hypot(y[:,0],y[:,1])==0
    if np.any(pole):
        out=np.empty(len(y))
        if np.any(~pole):out[~pole]=round_log_scale(cyl,space,coeff,y[~pole])
        a0=np.tan(cyl.t0/2)*np.exp(cyl.x1)
        k0=space.blocks[0].shape[1];c=coeff[:k0]
        for side in (-1,1):
            mask=pole&(side*y[:,2]>0)
            value=[space.spline(side*space.cut,j)@space.blocks[0]@c for j in range(3)]
            out[mask]=2*np.log(cyl.S*a0)+value[0]+.75*side*value[1]+value[2]/8
        return out.reshape(shape)
    T,A=to_cylinder(y)
    # Round coordinates may be arbitrarily close to a relocated material pole.
    # Exact spherical tail gives r(T)cosh(T) without subtracting arclengths near that pole.
    T=np.asarray(T);q=np.exp(-abs(T));q0=np.tan(cyl.t0/2)*np.exp(cyl.x1)
    base=cyl.S*q0*(1+q*q)/(1+(q0*q)**2)
    inner=abs(T)<cyl.end
    if np.any(inner):
        x=T[inner];s=cyl.inverse(x)
        import r939_uniformize_the_whole_two_spindle_sphere_by_a_finite_cylinder_with_two_exact_fourier_ends as green
        base[inner]=green.b.shape(s.ravel())[1].reshape(s.shape)*np.cosh(x)
    return (2*np.log(base)+space.matrix(T,A)@coeff).reshape(shape)


def physical_spectrum(H,T,A,cyl,space,coeff,M):
    """Both eigenvalues of the actual world metric relative to the one common scalar in the new material chart."""
    n=from_cylinder(T,A);y,log_length=move(M,n)
    logcosh=np.logaddexp(T,-T)-np.log(2.)
    world_log=np.log(np.linalg.eigvalsh(H))+2*logcosh[...,None]
    return world_log-(round_log_scale(cyl,space,coeff,y)+2*log_length)[...,None],y


def tangent_basis(n):
    T,A=to_cylinder(n);c,s=np.cos(A),np.sin(A);r=np.hypot(n[...,0],n[...,1]);z=n[...,2]
    north=np.stack([-z*c,-z*s,r],axis=-1)
    east=np.stack([-s,c,np.zeros_like(c)],axis=-1)
    return T,A,r,z,north,east


def six_true_columns(n,cyl,space,coeff):
    """Derivative of the full applied log reference factor under left infinitesimal Lorentz multiplication."""
    n=np.asarray(n);shape=n.shape[:-1];n=n.reshape(-1,3)
    pole=np.hypot(n[:,0],n[:,1])==0
    if np.any(pole):
        out=np.empty((len(n),6))
        if np.any(~pole):out[~pole]=six_true_columns(n[~pole],cyl,space,coeff)
        for side in (-1,1):
            mask=pole&(side*n[:,2]>0)
            grad=np.zeros(3)
            if space.degree:
                start=space.blocks[0].shape[1];size=space.blocks[1].shape[1]
                for j in range(2):
                    c=coeff[start+j*size:start+(j+1)*size]
                    v,d,dd=[space.spline(side*space.cut,i)@space.blocks[1]@c for i in range(3)]
                    grad[j]=np.exp(space.cut)*(15*v+8*side*d+dd)/16
            out[mask,:3]=grad-2*n[mask]
            out[mask,3:]=np.cross(n[mask],grad)
        return out.reshape(shape+(6,))
    T,A,r,z,north,east=tangent_basis(n);s=cyl.inverse(T)
    import r939_uniformize_the_whole_two_spindle_sphere_by_a_finite_cylinder_with_two_exact_fourier_ends as green
    d=np.zeros_like(T);inner=abs(T)<cyl.end
    if np.any(inner):d[inner]=2*(green.b.shape(s[inner].ravel())[3].reshape(s[inner].shape)+z[inner])/r[inner]
    if np.any(~inner):
        # Algebraically remove the cancellation between r_s and tanh(T) at the two poles.
        a=np.tan(cyl.t0/2)*np.exp(cyl.x1);q=np.exp(-np.abs(T[~inner]))
        d[~inner]=2*np.sign(T[~inner])*q*(a*a-1)/(1+(a*q)**2)
    gx=d+(space.matrix(T,A,1,0)@coeff)/r
    gu=(space.matrix(T,A,0,1)@coeff)/r
    grad=gx[...,None]*north+gu[...,None]*east
    return np.concatenate([grad-2*n,np.cross(n,grad)],axis=-1).reshape(shape+(6,))
