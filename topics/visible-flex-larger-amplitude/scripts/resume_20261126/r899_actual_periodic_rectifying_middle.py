#!/usr/bin/env python3
"""R899 true space-directrix rectifying cylinder, periodic in the original material x.

The spherical frame ODE supplies nodal data. Every finite position and its two
derivatives are evaluated from the same Hermite polynomials and implicit chart.
"""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
import r899_fixed_initial_geometry_and_cartesian_profiles as ref


PEAK=.025
NORMAL0=np.array([0.,0.,-1.])
START=np.stack((np.array([1.,0.,0.]),NORMAL0,ref.EY))


def mul(a,v):
    return np.asarray(a)[...,None]*v


def skew(a,e):
    e=np.asarray(e)
    B=np.zeros(e.shape+(3,3))
    B[...,0,1]=-a;B[...,1,0]=a;B[...,1,2]=-a*e;B[...,2,1]=a*e
    return B


def planar(P,a):
    P=np.asarray(P)
    z=a*P
    T=np.stack((np.cos(z),0.*z,np.sin(z)),axis=-1)
    N=np.stack((np.sin(z),0.*z,-np.cos(z)),axis=-1)
    fr=np.stack((T,N,np.broadcast_to(ref.EY,T.shape)),axis=-2)
    H=skew(a,0.*z)
    return fr,H@fr,H@(H@fr)


class Frame:
    def __init__(self,phase):
        self.phase=phase;self.lam=ref.step(phase/.9)
        self.a=ref.A0+(ref.A1-ref.A0)*self.lam
        self.amp=PEAK*self.lam
        if self.amp:
            def fun(p,y):
                return (skew(self.a,self.eta(p)[0])@y.reshape(3,3)).ravel()
            nodes=np.linspace(0.,1.,129)
            sol=solve_ivp(fun,(0.,1.),START.ravel(),method='DOP853',t_eval=nodes,
                          max_step=1/32,rtol=3e-13,atol=3e-14)
            if not sol.success:raise ArithmeticError('spherical frame integration failed')
            nodal=sol.y.T.reshape(-1,3,3)
            e,ep,epp=self.eta(nodes)
            K=skew(self.a,e);kp=np.zeros_like(K)
            kp[:,1,2]=-self.a*ep;kp[:,2,1]=self.a*ep
            first=K@nodal;second=kp@nodal+K@first
            a0,a1,a2=planar(nodes,self.a)
            self.spline=BPoly.from_derivatives(nodes,np.stack((nodal-a0,first-a1,second-a2),axis=1))
            self.ds=self.spline.derivative();self.dds=self.ds.derivative()
        def velocity(v):
            P,P1,P2=self.clock(v)
            return self.corrections(P)[0][...,0,:]
        def acceleration(v):
            P,P1,P2=self.clock(v)
            return mul(P1,self.corrections(P)[1][...,0,:])
        self.correction=ref.Primitive(ref.P_CUTS,velocity,acceleration)
        self.end=self.correction.jet(ref.LONG)[0]

    def eta(self,p):
        return (self.amp*np.sin(np.pi*p),self.amp*np.pi*np.cos(np.pi*p),
                -self.amp*np.pi**2*np.sin(np.pi*p))

    def clock(self,v):
        return tuple(x/self.a for x in ref.angle(v,self.phase))

    def corrections(self,p):
        if not self.amp:
            z=np.zeros(np.shape(p)+(3,3));return z,z,z
        return self.spline(p),self.ds(p),self.dds(p)

    def frame(self,p):
        return tuple(x+y for x,y in zip(planar(p,self.a),self.corrections(p)))


@lru_cache(maxsize=256)
def curve(t):
    return Frame(float(t))


def labels(s):
    _,_,side,P=ref.dimensions()
    z=np.mod(s,P)
    top=z<=ref.LONG
    bot=(z>ref.LONG+side)&(z<=2*ref.LONG+side)
    right=(z>ref.LONG)&(z<=ref.LONG+side)
    v=np.where(top,z,np.where(bot,2*ref.LONG+side-z,0.))
    sg=np.where(top,1.,np.where(bot,-1.,0.))
    return v,sg,right


def eta_data(s,c):
    v,sg,right=labels(s);P,P1,P2=c.clock(v)
    e,d,dd=c.eta(P)
    return sg*e,abs(sg)*d*P1,sg*(dd*P1*P1+d*P2)


def root_coordinate(x,y,c):
    q=x.copy()
    bound=abs(y)*c.amp+1e-10
    lo=x-bound;hi=x+bound
    for _ in range(18):
        e,ep,epp=eta_data(q,c);res=q+y*e-x
        if np.max(abs(res),initial=0.)<8e-13:break
        lo=np.where(res<0,q,lo);hi=np.where(res>0,q,hi)
        cand=q-res/(1+y*ep)
        q=np.where((cand>=lo)&(cand<=hi),cand,(lo+hi)/2)
    e,ep,epp=eta_data(q,c)
    if np.max(abs(q+y*e-x),initial=0.)>5e-10 or np.min(1+y*ep,initial=1.)<=0.:
        raise ArithmeticError('full periodic rectifying inverse did not close')
    return q,e,ep,epp


def geometry(s,c):
    q,qs,qss,j,js,jss,k,kp=ref.section_jet(s,c.phase)
    v,sg,right=labels(s);P,p1,p2=c.clock(v)
    g,g1,g2=c.correction.jet(v)
    gamma=ref.xyz(q,0.)-mul(~right,c.end)+mul(abs(sg),g)
    gamma1=ref.xyz(qs,0.)+mul(sg,g1)
    gamma2=ref.xyz(qss,0.)+mul(abs(sg),g2)
    f,fp,fpp=c.frame(P)
    T=f[...,0,:];B=f[...,2,:];Tp=fp[...,0,:];Bp=fp[...,2,:]
    e,d,dd=c.eta(P)
    D=B+mul(e,T)
    Dp=Bp+mul(d,T)+mul(e,Tp)
    Dpp=fpp[...,2,:]+mul(dd,T)+2*mul(d,Tp)+mul(e,fpp[...,0,:])
    D1=mul(sg*p1,Dp)
    D2=mul(abs(sg),mul(p1*p1,Dpp)+mul(p2,Dp))
    D=np.where((sg!=0)[...,None],D,ref.EY)
    return gamma,gamma1,gamma2,D,D1,D2


def center(x,y,phase,n=None):
    x,y=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(y,dtype=float))
    c=curve(float(phase));s,e,ep,epp=root_coordinate(x,y,c)
    p,p1,p2,d,d1,d2=geometry(s,c)
    A=p1+mul(y,d1);AA=p2+mul(y,d2)
    h=1.+y*ep;X=1/h;Y=-e/h
    XX=-y*epp*X**2/h;XY=-(ep*X+y*epp*X*Y)/h
    YY=-(2*ep*Y+y*epp*Y**2)/h
    return np.stack((p+mul(y,d),mul(X,A),d+mul(Y,A),mul(X*X,AA)+mul(XX,A),
                     mul(X*Y,AA)+mul(X,d1)+mul(XY,A),
                     mul(Y*Y,AA)+2*mul(Y,d1)+mul(YY,A)),axis=-2)


def midpoint_shift(t):
    v=curve(float(t))
    return (ref.xyz(ref.direct(ref.LONG,0.)-ref.direct(ref.LONG,t),0.)-v.end)/2
