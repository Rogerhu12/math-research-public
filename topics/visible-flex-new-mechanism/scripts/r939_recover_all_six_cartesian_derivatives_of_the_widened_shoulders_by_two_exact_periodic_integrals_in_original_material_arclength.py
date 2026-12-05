"""Recover a C2 spatial shoulder from all of its saved Gauss--Codazzi states in fixed material arclength."""
import numpy as np
from scipy.interpolate import BPoly,PPoly

PER=2*np.pi


def data(theta,u,r,rtheta,data,clock):
    p,v,pp,q=data['metric'];s=float(data['s'])
    X,T,e,N=data['frame'];c,Y=data['state'];ell,m,n=data['shape_lmn']
    D=1-(r*v)**2;cb=r/np.sqrt(D);C=cb+c
    k=np.arange(len(u)//2+1);ik=1j*k;ik[-1]=0.
    deriv=lambda a:np.fft.irfft(np.fft.rfft(a)*ik,n=len(u))/r
    project=lambda a:np.fft.irfft(np.fft.rfft(a)*(k<=len(u)//3),n=len(u))
    d=(s/clock.R)**4/64
    qo=np.sqrt(3/16)*s/(clock.R**2*np.sqrt(1+d))
    q1=np.sqrt(3/16)*(1-d)/(clock.R**2*(1+d)**1.5)
    if s>=clock.plateau:q1=0.
    elif s>clock.floor:
        z=(s-clock.floor)/(clock.plateau-clock.floor)
        logit=-1/z+1/(1-z)
        w=1/(1+np.exp(-np.clip(logit,-700,700)))
        wp=w*(1-w)*(1/z**2+1/(1-z)**2)/(clock.plateau-clock.floor)
        q1=(1-w)*q1+wp*(clock.rise-qo)
    ppp=q*q*v+2*q*q1*p
    G=deriv(c)+(rtheta/r)/D**1.5;Yu=deriv(Y)
    cb_s=v*pp*cb**3
    cb_ss=(pp*pp+v*ppp)*cb**3+3*(v*pp)**2*cb**5
    c_s=project((Y*G-C*Yu)/p**2+v*pp*(C**3-cb**3)-v*C*Y**2/p**3)
    Y_s=project(-p*pp*C*G+Y*Yu/p**2+(v*pp*C**2-v*Y**2/p**3)*Y)
    C_s=c_s+cb_s;G_s=deriv(c_s)+3*r*r*v*pp*(rtheta/r)/D**2.5
    C_ss=cb_ss+project((Y_s*G+Y*G_s-C_s*Yu-C*deriv(Y_s))/p**2
             -2*v*(Y*G-C*Yu)/p**3+(pp*pp+v*ppp)*(C**3-cb**3)
             +3*v*pp*(C**2*C_s-cb**2*cb_s)
             -(pp*C*Y**2+v*C_s*Y**2+2*v*C*Y*Y_s)/p**3+3*v*v*C*Y**2/p**4)
    ellp=1/C;ellp_s=-C_s/C**2;ellp_ss=2*C_s**2/C**3-C_ss/C**2
    m_s=Y_s/(p*p*C)-m*(2*v/p+C_s/C)
    n_s=2*Y*Y_s/(p**3*C)-Y**2/(p**3*C)*(3*v/p+C_s/C)-ppp*C-pp*C_s
    col=lambda v:v[:,None]
    Ts=col(n)*N;es=col(m)*N;Ns=-col(n)*T-col(m)*e
    Tss=col(n_s)*N+col(n)*Ns;Nss=-col(n_s)*T-col(n)*Ts-col(m_s)*e-col(m)*es
    F=-v*T+col(ellp)*N
    Fs=-pp*T-v*Ts+col(ellp_s)*N+col(ellp)*Ns
    Fss=-ppp*T-2*pp*Ts-v*Tss+col(ellp_ss)*N+2*col(ellp_s)*Ns+col(ellp)*Nss
    source=np.stack((p*F,v*F+p*Fs,pp*F+2*v*Fs+p*Fss))
    mean=linear_mean(u,np.stack((X,T,Ts)))
    return source,mean


def linear_mean(u,values):
    v=np.asarray(values);w=np.diff(np.r_[u,u[0]+PER])
    return ((v+np.roll(v,-1,axis=-2))*(w/2)[:,None]).sum(axis=-2)/PER


class ArclengthPrimitive:
    """Exact integral of a continuous piecewise affine angular source, for all three radial traces."""
    def __init__(self,u,sources,means):
        self.u0=u[0];self.end=u[0]+PER;grid=np.r_[u,self.end]
        self.means=means;self.sources=sources;self.closure=linear_mean(u,sources)
        # PPoly's first value dimension is the angular cell. Both other axes are carried together.
        centered=(sources-self.closure[:,None,:]).transpose(1,0,2)
        width=np.diff(grid);slope=(np.roll(centered,-1,axis=0)-centered)/width[:,None,None]
        value=PPoly(np.stack((slope,centered)),grid)
        for j in (0,1):
            value=value.antiderivative()
            value.c[-1]-=value.integrate(self.u0,self.end)/PER
            if j==1:value.c[-1]+=means
        self.poly=value
        self.closure_error=[float(np.max(abs(value(self.end,d)-value(self.u0,d)))) for d in (0,1,2)]

    def at(self,u):
        theta=self.u0+(u-self.u0)%PER
        return np.stack([self.poly(theta,k).transpose(1,0,2) for k in range(3)],axis=1)


class ReconstructedShoulder:
    """Quintic interpolation in physical radial arclength, commuting with both angular primitives."""
    def __init__(self,u,stations,source,means):
        self.u=u;self.stations=np.array(stations);self.source=source;self.means=means
        self.radial=BPoly.from_derivatives(stations,source)
        self.center=BPoly.from_derivatives(stations,means)

    def traces(self,s):
        d=np.stack([self.radial(s,k) for k in (0,1,2)])
        means=np.stack([self.center(s,k) for k in (0,1,2)])
        return ArclengthPrimitive(self.u,d,means)
