"""R851 whole-period unit tangents, fixed tetrahedral directions, and curvature-reserve controls."""
import numpy as np
from numpy.polynomial import chebyshev as cheb
import periodic_tail_lip_field as periodic

L=.72
H=.40
YMAX=.35


def size(sp):
    return periodic.size(sp)


def lift(z,sp):
    return periodic.lift(z,sp)


def gate(s):
    # Four transverse reserves, including true end neighborhoods. There is
    # no reserved angular interval on either lip.
    size=np.asarray(s).shape
    value=np.ones(size)
    deriv=np.zeros(size)
    for center in (0.,.38,.62,1.):
        d=s-center
        a=np.clip((abs(d)-.002)/.026,0.,1.)
        h=a**3*(10+a*(-15+6*a))
        hp=30*a**2*(1-a)**2*np.sign(d)/.026
        deriv=deriv*h+value*hp
        value*=h
    return value,deriv


def radial(s,n):
    g,dg=gate(s)
    v=cheb.chebvander(2*s-1,n-1)
    dv=np.zeros_like(v)
    for i in range(1,n):
        k=np.zeros(i+1);k[-1]=1.
        dv[...,i]=2*cheb.chebval(2*s-1,cheb.chebder(k))
    return g[...,None]*v,dg[...,None]*v+g[...,None]*dv


def smoothstep(a):
    a=np.clip(a,0.,1.)
    return a**4*(35+a*(-84+a*(70-20*a))),140*a**3*(1-a)**3


def base_angles(s,theta):
    def turn(t):
        t=np.clip(t,0.,1.)
        return (1-(1-t)**5*(1+5*t)),30*t*(1-t)**4
    left=s<=.38;right=s>=.62
    f,df=turn(np.where(left,s/.38,(1-s)/.38))
    phi=np.where(left,np.pi/2*f,np.where(right,np.pi-np.pi/2*f,np.pi/2))
    phis=np.where(left|right,np.pi/2*df/.38,0.)
    h,dh=smoothstep((s-.38)/.24)
    eta=theta*(1-2*h)
    etas=-2*theta*dh/.24
    return phi,phis,eta,etas


class Angles:
    def __init__(self,s,theta,word,derivative):
        phi,phis,eta,etas=base_angles(s,theta)
        u,v,q=np.moveaxis(word,-1,0)
        us,vs,_=np.moveaxis(derivative,-1,0)
        a=np.tanh(u);ap=1-a*a
        b=np.tanh(np.arctanh(eta/YMAX)+v);bp=1-b*b
        self.log_base=2.4*np.tanh(q)
        self.log_der=2.4*(1-np.tanh(q)**2)
        self.phi=phi+np.sin(phi)*a
        self.eta=YMAX*b
        self.phis=phis*(1+np.cos(phi)*a)+np.sin(phi)*ap*us
        speed=etas/(YMAX*(1-(eta/YMAX)**2))+vs
        self.etas=YMAX*bp*speed
        self.pu=np.sin(phi)*ap
        self.psu=phis*np.cos(phi)*ap-2*np.sin(phi)*a*ap*us
        self.ev=YMAX*bp
        self.esv=-2*YMAX*b*bp*speed
        P=self.phi;E=self.eta
        self.T=np.stack((np.cos(P),np.sin(P)*np.cos(E),np.sin(P)*np.sin(E)),axis=-1)
        self.tp=np.stack((-np.sin(P),np.cos(P)*np.cos(E),np.cos(P)*np.sin(E)),axis=-1)
        self.te=np.stack((0*P,-np.sin(P)*np.sin(E),np.sin(P)*np.cos(E)),axis=-1)
        self.ts=self.tp*self.phis[...,None]+self.te*self.etas[...,None]
        self.speed=np.sqrt(self.phis**2+(np.sin(P)*self.etas)**2+1e-10)
        self.kp=np.sin(P)*np.cos(P)*self.etas**2/self.speed
        self.kps=self.phis/self.speed
        self.kes=np.sin(P)**2*self.etas/self.speed

    def forward(self,x,xs):
        u,v,q=np.moveaxis(x,-1,0);us,vs,_=np.moveaxis(xs,-1,0)
        dp=self.pu*u;de=self.ev*v
        ds=self.psu*u+self.pu*us;es=self.esv*v+self.ev*vs
        return self.tp*dp[...,None]+self.te*de[...,None],self.log_der*q,self.kp*dp+self.kps*ds+self.kes*es

    def transpose(self,t,log,speed):
        p=(t*self.tp).sum(axis=-1)+speed*self.kp
        e=(t*self.te).sum(axis=-1)
        ps=speed*self.kps;es=speed*self.kes
        x=np.stack((self.pu*p+self.psu*ps,self.ev*e+self.esv*es,self.log_der*log),axis=-1)
        xs=np.stack((self.pu*ps,self.ev*es,0*ps),axis=-1)
        return x,xs


def quadrature(sp,level):
    n=max(24,round(sp["radial_quadrature"]*level)*4)
    points=[0.,1.]
    for x in (0.,.38,.62,1.):
        points.extend(np.clip(x+np.array([-.028,-.002,0.,.002,.028]),0.,1.).tolist())
    s=np.unique(np.round(np.r_[np.linspace(0.,1.,n+1),points],14))
    ds=np.diff(s)
    w=np.zeros_like(s);w[:-1]+=ds/2;w[1:]+=ds/2
    return s,w


def clock(t):
    old,oldp,oldpp=periodic.core.clock(t)
    factor=(L-1)/(periodic.core.L-1)
    return t+factor*(old-t),1+factor*(oldp-1),factor*oldpp
