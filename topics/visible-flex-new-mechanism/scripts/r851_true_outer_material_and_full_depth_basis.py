"""Actual scaled R734 outer slope, physical height and all-depth radial trial functions."""
import math
import numpy as np
from scipy.interpolate import BPoly

T0=.82
RB=1.02
ZTOP=-.61
OLD_R=.22
CUT=1/512
SIM=RB/OLD_R
RATE_END=SIM*CUT/(1-T0)

def smooth(x,j=0):
    x=np.asarray(x)
    u=np.clip(x,0.,1.)
    if j==0:return u**3*(10+u*(-15+6*u))
    if j==1:return 30*u**2*(1-u)**2
    if j==2:return 60*u*(1-u)*(1-2*u)
    raise ValueError(j)

def leaf_edges(L):
    h=L/OLD_R
    return L*np.array([.5,.5+h/2,.5+h,.75-h,.75+h,1-h,1-h/2,1.])

def true_w(d,L):
    d=np.asarray(d)
    H=np.zeros_like(d)+.5
    Hp=np.zeros_like(d)
    for lower,width,factor in ((.5+L/(2*OLD_R),L/(2*OLD_R),-.5),
                               (.75-L/OLD_R,2*L/OLD_R,1.),
                               (1-L/OLD_R,L/(2*OLD_R),-.5)):
        y=(d/L-lower)/width
        H+=factor*smooth(y)
        Hp+=factor*smooth(y,1)/(L*width)
    ell=np.log(256.)-2*np.log(d)
    W=np.exp(5*np.log(d)-np.log(32.)+H*ell)
    return W,W*((5-2*H)/d+Hp*ell)

class SlopePrimitive:
    """Cubic Hermite W approximant on every true piece; finite dyadic shift gives an exact C² height."""
    def __init__(self,order,depth):
        self.order=int(order);self.depth=int(depth);self.cache={}
    def leaf(self,n):
        if n in self.cache:return self.cache[n]
        L=math.ldexp(CUT,-n)
        points=leaf_edges(L)
        groups=[]
        for k,(a,b) in enumerate(zip(points[:-1],points[1:])):
            count=self.order*(1+n//4) if k in (1,3,5) else 2
            groups.extend(np.linspace(a,b,count+1)[:-1])
        x=np.r_[groups,L];w,wd=true_w(x,L)
        p=BPoly.from_derivatives(x,np.column_stack((w,wd)))
        self.cache[n]=(p,p.antiderivative())
        return self.cache[n]
    def index(self,d):
        return max(0,math.frexp(CUT/d)[1]-1)
    def at(self,d):
        if d<=0:return 0.,0.,0.,0.,0.
        n=self.index(d);lo=math.ldexp(d,-self.depth)
        total=0.
        for j in range(n,n+self.depth+1):
            L=math.ldexp(CUT,-j);p,P=self.leaf(j)
            a=max(lo,L/2);b=min(d,L)
            if a<b:total+=float(P(b)-P(a))
        p=self.leaf(n)[0];p0=self.leaf(n+self.depth)[0]
        factor=math.ldexp(1.,-self.depth)
        v=float(p(d)-factor*p0(lo))
        v1=float(p.derivative()(d)-factor**2*p0.derivative()(lo))
        w,wp=true_w(np.array([d]),math.ldexp(CUT,-n))
        return total,v,v1,float(w[0]),float(wp[0])

def radial_data(t,order,depth,evaluator=None):
    if evaluator is None:evaluator=SlopePrimitive(order,depth)
    out=[]
    for x in t:
        d=CUT*min(1.,max(0.,(1-x)/(1-T0)))
        total,v,v1,w,wp=evaluator.at(d)
        rt=RB-RATE_END*(1-x)
        z=ZTOP-SIM*total;zt=RATE_END*v;ztt=-RATE_END**2*v1/SIM
        if x<T0:
            a=x-T0;z+=a*zt+.5*a*a*ztt;zt+=a*ztt
        out.append([rt,z,zt,ztt,w,wp,v,v1,total])
    return np.asarray(out)

def radial_grid(n,purpose,levels):
    if purpose=='work':
        x=.5*(1-np.cos(np.pi*(np.arange(n)+.5)/n))
        fractions=(.5,)
    elif purpose in ('independent','shell'):
        x=np.linspace(0.,1.,n)
        fractions=(.211324865405187,.788675134594813)
    else:raise ValueError(purpose)
    pieces=[0.,T0,1.,*(T0*x)]
    for j in range(levels):
        edges=leaf_edges(math.ldexp(CUT,-j));events=list(edges)
        for a,b in zip(edges[:-1],edges[1:]):
            events.extend(a+(b-a)*s for s in fractions)
        pieces.extend(1-(1-T0)*np.asarray(events)/CUT)
    return np.unique(np.clip(pieces,0.,1.))

class PaidOuter:
    def __init__(self,book,order,depth):
        self.book=book;self.s=SlopePrimitive(order,depth)
    def at(self,t):
        s=self.s;d=CUT*min(1.,max(0.,(1-float(t))/(1-T0)))
        if d>0:
            n=s.index(d)
            for j in range(n,n+s.depth+1):
                if j in s.cache:continue
                def build(j=j):
                    p,a=s.leaf(j)
                    return p.x,p.c,a.c
                x,c,b=self.book.unit('literal_radial_Hermite_coefficients_and_primitive',[s.order,j],build)
                s.cache[j]=BPoly(c,x),BPoly(b,x)
        return self.book.unit('true_scaled_outer_material_radial_jets',[float(t),s.order,s.depth],
                              lambda:radial_data([t],s.order,s.depth,s)[0])
