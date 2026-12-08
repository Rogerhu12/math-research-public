"""Recover the relative area gauge directly from the stored polar rays and the entire physical flat collar."""
import numpy as np
from scipy.integrate import cumulative_simpson
from registered_seat import angular,smooth


def primitive(v):
    n=v.shape[-1]
    y=np.fft.rfft(v,axis=-1)
    mode=np.arange(y.shape[-1],dtype=float)
    y[...,0]=0
    y[...,1:]/=1j*mode[1:]
    if n%2==0:y[...,-1]=0
    return np.fft.irfft(y,n=n,axis=-1)


def evaluate(R,reg,nrad=1400,transition_width=.16):
    x=np.unique(np.r_[np.linspace(0,reg.L0,nrad+1),reg.join,
                      np.linspace(reg.join-transition_width,reg.join,41)])
    J=np.array([R.W.target_j(v) if v<=R.W.target_length else R.R*R.j(reg.join-v)[0] if v<reg.join else R.R for v in x])
    omega=np.arange(reg.n)*2*np.pi/reg.n
    def prefix(y):return cumulative_simpson(y,x=x,initial=0)
    A=prefix(J)
    mats=[f.antiderivative() for f in reg.functions]
    M_e=np.array([(q(l)-q(0.))*t for q,l,t in zip(mats,reg.L,reg.thetap)])
    c0,c0p=smooth(x,.10,.35);c0=1-c0;c0p=-c0p
    c1,c1p=smooth(x,reg.join-transition_width,reg.join)
    cm=1-c0-c1;cmp=-c0p-c1p
    soft_weight=prefix(cm*J)[-1]
    gamma=1+(M_e.mean()-A[-1])*cm/soft_weight
    if gamma.min()<=0:raise ArithmeticError('target and physical soft masses cannot use this radial distribution')
    da=gamma*J;a=prefix(da);z=a-a[-1]
    k0=reg.thetap;k1=reg.beta_p
    tilt=reg.si/(reg.co*R.R**2);tilt_p=angular(tilt)
    S0=prefix(c0*da);S1=prefix(c1*da);Sz=prefix(c1*z*da);Sm=prefix(cm*da)
    core=(M_e-S0[-1]*k0-S1[-1]*k1-Sz[-1]*tilt_p)/Sm[-1]
    mix=lambda t,v:t[:,None]*v[None,:]
    k=mix(c0,k0)+mix(c1,k1)+mix(c1*z,tilt_p)+mix(cm,core)
    kx=mix(c0p,k0)+mix(c1p,k1)+mix(c1p*z+c1*da,tilt_p)+mix(cmp,core)
    M=mix(S0,k0)+mix(S1,k1)+mix(Sz,tilt_p)+mix(Sm,core)
    if k.min()<=0:raise ArithmeticError('positive angular conditional mass failed')
    tmean=np.mean(reg.theta-omega)
    phix=(c1p*z+c1*da)*np.mean(tilt)
    bx=primitive(kx)+phix[:,None]
    phi=omega+primitive(k-1)+(tmean+c1*z*np.mean(tilt))[:,None]
    guess=x[:,None]*reg.L[None,:]/reg.L0
    ell=guess.copy()
    for i,(anti,f,L,t) in enumerate(zip(mats,reg.functions,reg.L,reg.thetap)):
        knots=f.x
        knots_mass=t*(anti(knots)-anti(0.))
        if np.any(np.diff(knots_mass)<=0):raise ArithmeticError('nonmonotone stored radial mass')
        ell[:,i]=np.interp(M[:,i],knots_mass,knots)
        for _ in range(4):
            loc=ell[1:-1,i]
            loc-=(t*(anti(loc)-anti(0.))-M[1:-1,i])/(t*f(loc))
            loc[:]=np.clip(loc,0.,L)
        ell[-1,i]=L
    j=np.column_stack([f(ell[:,i])*t for i,(f,t) in enumerate(zip(reg.functions,reg.thetap))])
    ew=np.array([angular(row) for row in ell])
    mask=x>0
    ex=da[mask,None]*k[mask]/j[mask]
    Jt=J[mask,None];bw=k[mask];bx1=bx[mask];ew=ew[mask];jr=j[mask]
    def gram(bx1):
        P=ex-ew*bx1/bw;U=ew/(Jt*bw);V=-jr*bx1/bw;Q=jr/(Jt*bw)
        G0=P*P+V*V;G1=P*U+V*Q;G2=U*U+Q*Q
        tr=G0+G2;det=(P*Q-U*V)**2
        hi=.5*(tr+np.sqrt(np.maximum(0,tr*tr-4*det)));lo=det/hi
        f=np.maximum(abs(np.log(hi)),abs(np.log(lo)))
        weights=np.gradient(x[mask])[:,None]*Jt*bw
        return dict(log=float(f.max()),gram=[float(lo.min()),float(hi.max())],rms=float(np.sqrt(np.sum(f*f*weights)/weights.sum())),
                    determinant_transfer_error=float(abs(np.sqrt(det)-gamma[mask,None]).max()),
                    literal_waist_numerical_log=float(f[x[mask]>=reg.join].max())),G1
    baseline,shear=gram(bx1)
    # b_x has one unconstrained angular constant per latitude. Vanishing net phase
    # keeps both the pole and the prescribed material meridian on the open waist.
    w=Jt*bw
    C=(ew**2+jr**2)/(Jt*bw*bw)
    den=np.sum(w*C*C,axis=1);num=np.sum(w*C*shear,axis=1)
    nu=cm[mask];allowed=nu>1e-12
    dw=np.gradient(x[mask])
    correction=np.zeros_like(nu)
    penalty=np.maximum(den,1e-10)
    multiplier=np.sum(dw[allowed]*nu[allowed]*num[allowed]/penalty[allowed])/np.sum(dw[allowed]*nu[allowed]**2/penalty[allowed])
    correction[allowed]=nu[allowed]*(num[allowed]-multiplier*nu[allowed])/penalty[allowed]
    adjusted,_=gram(bx1+correction[:,None])
    return dict(original=baseline,shear_adjusted=adjusted,gamma=[float(gamma.min()),float(gamma.max())],
                angular_jacobian=float(k.min()),radial_jacobian=float(ex.min()),mean_mass_error=float(abs(k.mean(1)-1).max()),
                phase_integral=float(sum(dw*correction)),transverse_mass_floor=float(core.min()),
                physical_ray_area=float(M_e.mean()*2*np.pi),target_area=float(A[-1]*2*np.pi),
                angle_at_equator_error=float(abs(phi[-1]+reg.shift-reg.beta).max()),
                cut_width=transition_width),dict(x=x,ell=ell,physical_angular_label=phi,ell_x=ex,alpha_omega=k,
                    alpha_x=bx,additional_angular_phase_rate=correction,radial_area_ratio=gamma,physical_cumulative_ray_mass=M)
