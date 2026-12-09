"""Pull back a new meridian arclength by a smooth monotone map that preserves both old ends."""
import numpy as np
from scipy.interpolate import BSpline
from r940_continue_the_complete_flat_cap_world_with_local_periodic_physical_splines_and_the_analytic_full_tensor_derivative import (
    bfun, material_basis, pencil, first_jet_rows
)
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import surfaces

def arclength(x,L0,L1):
    a=.040*L0;b=.90*L0;du=1/(b-a)
    t=np.clip((x-a)*du,0.,1.)
    h=t**3*(10+t*(-15+6*t))
    hp=30*t*t*(1-t)**2*du
    hpp=60*t*(1-t)*(1-2*t)*du**2
    return x+(L1-L0)*h,1+(L1-L0)*hp,(L1-L0)*hpp

def tensor(ss,uu,A,k,p,profile):
    th,ts,tu,rv,rs,ru=material_basis(ss,uu,k,p)
    x=A.t.L*ss+rv
    y,v,vv=arclength(x,A.t.L,A.target_length)
    if min(y)<-1e-9 or max(y)>A.target_length+1e-9 or min(v)<=0:
        raise ArithmeticError('material meridian coordinate has left the reference disk')
    xx=np.clip(y/A.target_length,0.,1.)
    B=BSpline(A.t.kt,profile,5);C=B(xx);Cp=B(xx,nu=1)/A.target_length
    Jx=np.c_[A.t.L+rs+ru*ts,ru*tu];Ju=np.c_[ts,tu]
    H=(v[...,None,None]**2*Jx[:,:,None]*Jx[:,None,:]+
       C[...,None,None]**2*Ju[:,:,None]*Ju[:,None,:])
    return H,(C,Cp,Jx,Ju,th,ts,tu,ru,v,vv),xx

def physical_price(W,ss,uu,A,k,p,profile):
    tang=W[:,1:3];G=tang@tang.swapaxes(1,2)
    H,_,_=tensor(ss,uu,A,k,p,profile);e,_=pencil(G,H)
    plus,minus,point,support,area,*_=surfaces(W,9.50,A.A)
    if np.min(area)<=1e-7:raise ValueError('loss of physical rank')
    return np.c_[e[:,1]-1,1-e[:,0],plus,minus,point,-support]

def world_rows(W,ss,uu,A,k,p,profile):
    kernel,_,_,_=first_jet_rows(W,ss,uu,A,k,p)
    tang=W[:,1:3];G=tang@tang.swapaxes(1,2)
    H,aux,xx=tensor(ss,uu,A,k,p,profile);lam,Z=pencil(G,H)
    for j,i,sign in ((0,1,1.),(1,0,-1.)):
        z=Z[:,:,i];direction=np.einsum('ni,nid->nd',z,tang)
        kernel[:,j,:,1:3]=2*sign*direction[:,:,None]*z[:,None,:]
    return kernel,lam,Z,aux,xx

def comparison_columns(s,u,k,p,eigenvectors,eigenvalues,aux,free):
    C,Cp,Jx,Ju,th,ts,tu,rt,v,vv=aux
    B=bfun(k,3);base=B(s)[:,3:-3];slope=B(s,nu=1)[:,3:-3];n=base.shape[1]
    R,T=[a.reshape(n,-1) for a in np.split(p,2)];m=R.shape[1];freq=2*np.arange(m)
    Rst=-(slope@R*np.sin(th[:,None]*freq))@freq
    Rtt=-(base@R*np.cos(th[:,None]*freq))@(freq**2)
    rv=np.zeros((len(s),2,len(free)))
    for c,j in enumerate(free):
        block,idx=divmod(int(j),n*m);i,l=divmod(idx,m);b=base[:,i];bs=slope[:,i]
        if block==0:
            a=2*l;co=np.cos(a*th);si=np.sin(a*th)
            dx=b*co;dxs=bs*co-a*b*si*ts;dxu=-a*b*si*tu
            dts=0.;dtu=0.
        else:
            a=2*l+2;co=np.cos(a*u);si=np.sin(a*u)
            dt=b*si;dts=bs*si;dtu=a*b*co
            dx=rt*dt;dxs=(Rst+Rtt*ts)*dt+rt*dts;dxu=Rtt*tu*dt+rt*dtu
        for which,idx,sgn in ((0,1,-1.),(1,0,1.)):
            z=eigenvectors[:,:,idx];v0=z[:,0];v1=z[:,1]
            an=np.sum(Jx*z,axis=1);at=np.sum(Ju*z,axis=1)
            dh=2*(v*v*an*(v0*dxs+v1*dxu)+v*vv*an**2*dx+C*Cp*v*dx*at**2+C**2*at*(v0*dts+v1*dtu))
            rv[:,which,c]=sgn*eigenvalues[:,idx]*dh
    return rv

