"""March physical periodic positions from a registered parabolic circle of the frozen R9009 metric."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline, CubicSpline
from scipy.optimize import brentq

from matched_center import cauchy, dot, original


def spectrum(x, order, derivative=0):
    coefficients=np.fft.rfft(x,axis=0)
    frequencies=np.arange(len(coefficients))
    coefficients[frequencies>order]=0
    factor=(1j*frequencies)**derivative
    return np.fft.irfft(coefficients*factor[:,None],n=len(x),axis=0)


def stagger(x, order, derivative, size, phase):
    n=len(x)
    coefficients=np.fft.rfft(x,axis=0)[:order+1]
    frequencies=np.arange(len(coefficients))
    factor=(1j*frequencies)**derivative*np.exp(1j*frequencies*phase*2*np.pi/size)
    return np.fft.irfft(coefficients*factor[:,None],n=size,axis=0)*(size/n)


class OriginalMetric:
    def __init__(self,field,xi,u,width):
        self.field=field
        self.u=u
        lo,hi=xi-width-.00025,xi+width+.00025
        ys=np.unique(np.r_[np.linspace(lo,hi,int((hi-lo)/.000022)+2),
                           np.arange(np.ceil(256*lo),np.floor(256*hi)+1)/256,xi,.5])
        rows=np.asarray([self.literal(y) for y in ys])
        e,r,ey,ry,K=rows.T
        self.e=CubicHermiteSpline(ys,e,ey)
        self.r=CubicHermiteSpline(ys,r,ry)
        # The fixed splines have radial knots; K is used only in C2 Hermite endpoint jets.
        self.K=CubicSpline(ys,K)
        self.ys=ys

    def literal(self,y):
        return original(self.field,y,np.asarray([0.]),self.u)[1]

    def at(self,y):
        e,r=float(self.e(y)),float(self.r(y))
        ell=np.sqrt(e)
        return r,float(self.r(y,1))/ell,ell,float(self.e(y,1))/(2*ell),float(self.K(y))


def geometry(X,order):
    u=spectrum(X,order,1);w=spectrum(X,order,2)
    speed=np.linalg.norm(u,axis=1)
    T=u/speed[:,None]
    C=(w-T*dot(T,w)[:,None])/speed[:,None]**2
    curvature=np.linalg.norm(C,axis=1)
    N=C/curvature[:,None];B=np.cross(T,N)
    return w,speed,T,C,curvature,N,B


class Characteristic(ValueError):
    pass


def velocity(X,y,metric,order,acceleration=False):
    r,p,ell,ell_y,K=metric.at(y)
    kg=-p/r
    w,speed,T,C,kap,N,B=geometry(X,order)
    gap=kap**2-kg**2
    if np.min(gap)<=0:
        i=int(np.argmin(gap))
        raise Characteristic((float(y),i,float(gap[i])))
    c=-np.sqrt(gap)
    unprojected=(kg*N+c[:,None]*B)*(ell/kap)[:,None]
    V=spectrum(unprojected,order)
    if not acceleration:
        return V,float(np.min(-c))
    v1=spectrum(V,order,1);v2=spectrum(V,order,2)
    ds=dot(T,v1)
    dT=(v1-T*ds[:,None])/speed[:,None]
    dC=(v2-dT*dot(T,w)[:,None]-T*(dot(dT,w)+dot(T,v2))[:,None])/speed[:,None]**2
    dC-=2*C*(ds/speed)[:,None]
    dk=dot(N,dC);dN=(dC-N*dk[:,None])/kap[:,None]
    dB=np.cross(dT,N)+np.cross(T,dN)
    dkg=ell*(K+kg**2)
    dc=(kap*dk-kg*dkg)/c
    acc=(ell_y/ell-dk/kap)[:,None]*unprojected
    acc+=(ell/kap)[:,None]*(dkg*N+kg*dN+dc[:,None]*B+c[:,None]*dB)
    return V,spectrum(acc,order),float(np.min(-c))


def step_size(distance):
    if distance<.0003:return 1e-6
    if distance<.001:return 3e-6
    if distance<.004:return 1.5e-5
    if distance<.015:return 5e-5
    return 1.5e-4


class March:
    def __init__(self,metric,xi,X,order,extent,scale):
        self.segments=[]
        self.minimum_c=float("inf");self.failure=None
        self.order=order
        target=xi+extent;sign=np.sign(extent);y=xi;cap=1.
        X=spectrum(X,order)
        while sign*(target-y)>2e-13:
            h=sign*min(abs(target-y),step_size(abs(y-xi))*scale,cap)
            try:
                V,A,mc=velocity(X,y,metric,order,True)
                k2=velocity(X+h*V/2,y+h/2,metric,order)[0]
                k3=velocity(X+h*k2/2,y+h/2,metric,order)[0]
                k4=velocity(X+h*k3,y+h,metric,order)[0]
                X1=X+(h/6)*(V+2*k2+2*k3+k4)
                V1,A1,mc1=velocity(X1,y+h,metric,order,True)
            except Characteristic as error:
                cap=abs(h)/2
                if cap<2e-9:
                    self.failure=list(error.args[0])
                    break
                continue
            # Shared nodal acceleration makes the literal radial polynomial C2.
            z=(X1-X)/h-V-h*A/2
            v=V1-V-h*A
            a=h*(A1-A)
            coef=(X,V,h*A/2,10*z-4*v+a/2,-15*z+7*v-a,6*z-3*v+a/2)
            self.segments.append((y,h,coef))
            X=X1;y+=h;cap=min(cap*1.3,1.)
            self.minimum_c=min(self.minimum_c,mc,mc1)
        self.sign=sign;self.end=float(y)
        self.starts=np.asarray([sign*row[0] for row in self.segments])

    def jets(self,y,size,phase):
        j=int(np.clip(np.searchsorted(self.starts,self.sign*y,side="right")-1,0,len(self.starts)-1))
        start,h,(X,V,A,B,C,D)=self.segments[j]
        t=(y-start)/h
        assert -.00001<t<1.00001
        value=X+h*t*(V+t*(A+t*(B+t*(C+t*D))))
        first=V+t*(2*A+t*(3*B+t*(4*C+t*5*D)))
        second=(2*A+t*(6*B+t*(12*C+t*20*D)))/h
        take=lambda x,k:stagger(x,self.order,k,size,phase)
        return take(value,0),take(first,0),take(value,1),take(second,0),take(first,1),take(value,2)


def audit(march,metric,xi,extent,checks):
    size=2*(2*march.order+5)+1
    radius=abs(march.end-xi)
    if radius<1e-7:return {}
    locations=np.unique(np.r_[np.linspace(0,radius,checks),
                              radius*(np.arange(checks)+.371)/checks,
                              np.geomspace(min(radius,5e-7),radius,checks)])
    bounds={"gram":[0.],"curvature":[0.],"old_displacement":[0.]}
    for d in locations:
        y=xi+march.sign*d
        e,r,*_=metric.literal(y)
        X,Y,T,YY,YT,TT=march.jets(y,size,.357)
        E,F,G=dot(Y,Y),dot(Y,T),dot(T,T)
        P,Q,R=E/e-1,F/(np.sqrt(e)*r),G/r**2-1
        gram=abs(P+R)/2+np.hypot((P-R)/2,Q)
        n=np.cross(Y,T);area=np.linalg.norm(n,axis=1);n/=area[:,None]
        a,b,c=dot(YY,n),dot(YT,n),dot(TT,n)
        H=(G*a-2*F*b+E*c)/(2*area**2)
        K=(a*c-b*b)/area**2
        kap=abs(H)+np.sqrt(np.maximum(0,H**2-K))
        angles=2*np.pi*(np.arange(size)+.357)/size
        old=original(metric.field,y,angles%(2*np.pi),metric.u)[0][0]
        disp=np.linalg.norm(X-old,axis=1)
        for name,values in (("gram",gram),("curvature",kap),("old_displacement",disp)):
            i=int(np.argmax(values))
            if values[i]>bounds[name][0]: bounds[name]=[float(values[i]),float(y),i]
    return bounds


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    p.add_argument("--reference-order",type=int,default=768);p.add_argument("--checks",type=int,default=53)
    p.add_argument("--extent",type=float,default=.008);p.add_argument("--c0",type=float,nargs="+",default=[.0015,.002])
    p.add_argument("--orders",type=int,nargs="+",default=[16,22,28]);args=p.parse_args()
    sys.path.insert(0,str(args.source))
    from meridian_piecewise_evaluator import activate
    from window_fixed_fit import WindowField
    activate();field=WindowField(args.source)
    u=2*np.pi*np.arange(args.reference_order)/args.reference_order
    xi=brentq(lambda y:original(field,y,np.asarray([0.]),u)[1][-1],.50004154983,.50008154983,xtol=5e-15)
    metric=OriginalMetric(field,xi,u,args.extent)
    e,r,_,ry,_=metric.literal(xi)
    for c0 in args.c0:
        for order in args.orders:
            N=3*(order+8)
            theta=2*np.pi*np.arange(N)/N
            old=original(field,xi,theta,u)[0][0]
            x,radial,_,_,B=cauchy(r,ry/np.sqrt(e),theta,c0,.1)
            x[:,2]+=old[:,2].mean()
            for sign in (-1,1):
                scale={16:1.,22:.75,28:.5}.get(order,.65)
                front=March(metric,xi,x,order,sign*args.extent,scale)
                print(json.dumps(dict(c0=c0,B=B,center=xi,angles=N,order=order,scale=scale,
                                      signed_extent=sign*args.extent,actual_end=front.end,
                                      min_abs_normal=front.minimum_c,failure=front.failure,
                                      intervals=len(front.segments),
                                      independent_audit=audit(front,metric,xi,args.extent,args.checks))),
                      flush=True)


if __name__=="__main__":
    main()
