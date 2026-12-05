"""Physical local dilations and a single positive metric selected from the complete measured time family."""
import numpy as np
from scipy.special import logsumexp

import r939_move_all_six_spherical_material_frame_parameters_and_keep_the_full_relative_metric_spectrum as mobius


def patch_jets(T,A,tau,parameters):
    """Six derivatives in the ORIGINAL two polar coordinates of each smooth compactly supported packet."""
    T,A=np.broadcast_arrays(T,A);tc,ac,wt,wa,peak,window=np.asarray(parameters).T
    dt=T[...,None]-tc;da=A[...,None]-ac
    q=(dt/wt)**2+2*(1-np.cos(da))/wa**2
    u=np.maximum(1-q,0.);weight=np.maximum(1-((tau-peak)/window)**2,0.)**4
    v=weight*u**4;f=-4*weight*u**3;ff=12*weight*u**2
    x=2*dt/wt**2;y=2*np.sin(da)/wa**2
    return np.stack([v,f*x,f*y,ff*x*x+2*f/wt**2,ff*x*y,ff*y*y+2*f*np.cos(da)/wa**2])


def columns(jets,bump,centers):
    """Finite displacement is linear in the amplitudes. Output (six jets, ..., XYZ, packet)."""
    P,T,A,TT,TA,AA=jets;b,bt,ba,btt,bta,baa=bump
    delta=P[...,None]-np.asarray(centers).T
    def c(w):return w[...,None,:]
    def v(X):return X[...,None]
    return np.stack([
        c(b)*delta,
        c(bt)*delta+c(b)*v(T),
        c(ba)*delta+c(b)*v(A),
        c(btt)*delta+2*c(bt)*v(T)+c(b)*v(TT),
        c(bta)*delta+c(bt)*v(A)+c(ba)*v(T)+c(b)*v(TA),
        c(baa)*delta+2*c(ba)*v(A)+c(b)*v(AA)])


def eigen_data(jets,T,A):
    """Return log stretches relative to the round sphere and their intrinsic scalar gradients."""
    T,A=np.broadcast_arrays(T,A);R=1/np.cosh(T);n=mobius.from_cylinder(T,A)
    x,v,w,vv,vw,ww=jets
    P=np.stack([v,w],axis=-1)
    Q=P.swapaxes(-1,-2)@P;l,U=np.linalg.eigh(Q)
    if np.min(l)<=0:raise ValueError('The physical polar derivatives lost rank')
    def column(a,b):
        d=np.stack([a,b],axis=-1)
        return 2*np.einsum('...ik,...ij,...jk->...k',U,P.swapaxes(-1,-2)@d,U,optimize=True)/l
    LT=column(vv,vw)+2*n[...,2,None]
    LA=column(vw,ww)
    *_,north,east=mobius.tangent_basis(n)
    grad=(LT[...,None]*north[...,None,:]+LA[...,None]*east[...,None,:])/R[...,None,None]
    return np.log(l/R[...,None]**2),grad,P,U,l


def world_directions(P,U,l,K):
    """Log-eigenvalue response to all physical Cartesian columns of the patch field."""
    # K has shape (6,...,3,npatch); D orders tangent index before patch index.
    D=np.stack([K[1],K[2]],axis=-2)
    return 2*np.einsum('...ik,...di,...djc,...jk->...kc',U,P,D,U,optimize=True)/l[...,None]


def transformed(logs,grad,y,inv_lorentz):
    """At the common material y use n=M^{-1}y; gradients initially live at n."""
    n,ell=mobius.move(inv_lorentz,y);c=inv_lorentz[0,1:]
    den=np.exp(-ell)
    J=(inv_lorentz[1:,1:]-n[...,None]*c)/den[...,None,None]
    pull=np.einsum('...di,...kd->...ki',J,grad,optimize=True)-2*c/den[...,None,None]
    pull-=np.sum(pull*y[...,None,:],axis=-1)[...,None]*y[...,None,:]
    response=np.concatenate([-pull+2*y[...,None,:],-np.cross(y[...,None,:],pull)],axis=-1)
    return logs+2*ell[...,None],response


def common_scale(log_spectrum,power=1400):
    """Use one global positive round multiple at every time, including any independently tested times."""
    n=np.asarray(log_spectrum);flat=np.moveaxis(n,0,-2).reshape(n.shape[1:-1]+(-1,))
    if power is None:
        hi=flat.max(axis=-1);lo=flat.min(axis=-1)
    else:
        hi=logsumexp(power*flat,axis=-1)/power
        lo=-logsumexp(-power*flat,axis=-1)/power
    return np.logaddexp(hi,lo)-np.log(2.)


def spectral_range(log_spectrum):
    lo=log_spectrum[...,0].min(axis=0);hi=log_spectrum[...,1].max(axis=0)
    return np.tanh(.5*(hi-lo)),lo,hi
