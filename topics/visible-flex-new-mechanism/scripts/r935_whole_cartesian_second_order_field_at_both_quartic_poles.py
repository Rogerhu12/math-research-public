"""The entire polar fourth harmonic as smooth Cartesian material fields, without radial-degree-eight projection."""
import numpy as np
from numpy.polynomial import Chebyshev as Cheb
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary


def radial(model,part,degree):
    b=model['b'];A=Legendre(model['A']);W=Legendre(part['fourth_angular_particular'])
    def fields(z):
        S=1-z*z;R=np.sqrt(b+(1-b)*z*z);Rp=(1-b)*z/R;Rpp=b*(1-b)/R**3
        a=A(z);ap=A.deriv()(z);app=A.deriv(2)(z)
        t=R*ap+3*Rp*a
        C=(6*z*R*a-S*t)/4
        Cp=(6*R*a+6*z*(Rp*a+R*ap)+2*z*t-S*(4*Rp*ap+R*app+3*Rpp*a))/4
        w=W(z);wp=W.deriv()(z)
        F=((9/16)*S*a*a+C*C)/R
        Fp=((-18/16)*z*a*a+(18/16)*S*a*ap+2*C*Cp-Rp*F)/R
        B=-3*z*a+S*ap
        h0p=-((5/4)*S*B*B+(-2*z*C+S*Cp)**2)/4+3*z*z*R*F-z*S*R*Fp-3*z*S*Rp*F+S*S*Rp*Fp
        h4=((9/2)*z*a*a-3*S*a*ap-4*C*Cp+(4/3)*R*Fp+4*Rp*F+20*z*R*w-S*(R*wp+15*Rp*w))/16
        return [-S*F,(3/8)*w,-F/3+(5/8)*S*w,h0p,h4]
    n=degree+1;theta=np.pi*(np.arange(n)+.5)/n;z=np.cos(theta)
    vals=np.asarray(fields(z));coeff=2*np.cos(np.arange(n)[:,None]*theta[None,:])@vals.T/n
    coeff[0]*=.5
    fs=[Cheb(a.copy()) for a in coeff.T];fs[3]=fs[3].integ(lbnd=0)
    # The reflection parities are specified exactly in the retained polynomial description.
    for j,f in enumerate(fs):f.coef[(0 if j in (3,4) else 1)::2]=0
    zz=np.linspace(-1,1,2*n+3);true=fields(zz)
    error=[float(np.max(abs((f.deriv()(zz) if k==3 else f(zz))-true[k]))) for k,f in enumerate(fs)]
    return fs,dict(degree=degree,coefficients=[f.coef.tolist() for f in fs],
                   sampled_source_value_debits=error,vertical_axis_primitive='same retained Chebyshev polynomial for values and all derivatives')


def install(C,fs):
    n=C.labels;ix=np.argmin(np.abs(n),axis=1);u=np.eye(3)[ix];u-=n*(u*n).sum(axis=1)[:,None]
    u/=np.linalg.norm(u,axis=1)[:,None];v=np.cross(n,u)
    J=np.stack((n,u,v,-n,np.zeros_like(n),-n),axis=1);x,y,z=J.transpose(2,0,1)
    Z=x+1j*y;cZ=Z.conj()
    zz=z[:,0]
    p=[unary(z,f(zz),f.deriv()(zz),f.deriv(2)(zz)) for f in fs]
    Z2=jd(Z,Z);Z4=jd(Z2,Z2);Z5=jd(Z4,Z);C3=jd(jd(cZ,cZ),cZ)
    XY=jd(p[0],Z)+jd(p[1],Z5)+jd(p[2],C3);Zout=p[3]+jd(p[4],Z4.real)
    D=np.stack((XY.real,XY.imag,Zout),axis=-1)
    C.P=np.concatenate((C.P,D),axis=2);C.dim+=9
    return C


def direct_control(dim):
    w=np.zeros(dim);w[-9:]=np.eye(3).ravel()
    return w
