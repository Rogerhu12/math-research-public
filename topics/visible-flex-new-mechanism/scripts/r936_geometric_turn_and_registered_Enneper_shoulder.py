"""Numerically evaluate the R936 first shoulder and its common material-arclength registration."""
from math import acos, asinh, cos, hypot, pi, sin, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np

L=47/40
EPS=1/2048
WIDTH=.1
END=EPS+WIDTH/2
HORIZONTAL_SPAN=L-2*END
T=.75
R=1/32
RM=R-1/2048
SCALE=(6/5)/(R+R**3)
C0=(1-R*R)/(1+R*R)
D0=2*R/(1+R*R)
D=1/1024


def integral(f,start,end):
    if start==end:return 0.
    return quad(f,start,end,epsabs=2.e-12,epsrel=2.e-12,limit=80)[0]


def smooth7(x):
    a=min(1.,max(0.,x))
    return a**4*(35+a*(-84+a*(70-20*a)))


def continued(x):
    if x<=EPS:return x,1.
    if x>=EPS+WIDTH:return END,0.
    y=(x-EPS)/WIDTH
    return EPS+WIDTH*(y-y**4*(2.5-3*y+y*y)),1-y**3*(10+y*(-15+6*y))


def radius(target):
    # Inverse r+r^3/3, on the same physical Enneper branch.
    return 2*np.sinh(asinh(1.5*target)/3)


def enneper(r,phi,tilted):
    c,s=cos(phi),sin(phi)
    cc,ss=cos(2*phi),sin(2*phi)
    c3,s3=cos(3*phi),sin(3*phi)
    x=r*c-r**3*c3/3; y=r*s+r**3*s3/3; z=r*r*cc
    dx=c-r*r*c3;dy=s+r*r*s3;dz=2*r*cc
    if tilted:
        return (np.array([SCALE*(C0*x+D0*z),SCALE*y,4/25+SCALE*(-D0*x+C0*z)]),
                SCALE*np.array([C0*dx+D0*dz,dy,-D0*dx+C0*dz]))
    return np.array([x,y,z]),np.array([dx,dy,dz])


def bump(v):
    y=6*(v-2/3)
    if not 0<y<1:return 0.,0.
    q=4*y*(1-y)
    return q**4,96*q**3*(1-2*y)


class Shoulder:
    """One angular meridian. Independent angles use the same periodic surface formulas."""
    def __init__(self,phi,deformation=1.):
        if not np.isfinite([phi,deformation]).all() or not 0<=deformation<=1:
            raise ValueError("finite angle and deformation in [0,1] required")
        self.phi=phi%(2*pi)
        axis=int(self.phi/(pi/2))
        omega=axis*pi+pi*smooth7((self.phi-axis*pi/2-.25)/(pi/2-.5))
        self.cosine,self.sine=cos(omega),sin(omega)
        # Use the exact constant branch on the lower plateau.
        x=abs(cos(self.phi))
        self.blend=deformation*smooth7((.12-x)/(.12-1/64)) if sin(self.phi)>0. else 0.
        if sin(self.phi)>0. and x<=.12:self.cosine,self.sine=-1.,0.
        self.raw_edges=[0.,EPS,EPS+WIDTH,L-EPS-WIDTH,L-EPS,L]
        def mass(b):
            return sum(integral(lambda s:hypot(*self.original(s,b)[1]),l,r)
                       for l,r in zip(self.raw_edges,self.raw_edges[1:]))
        self.b=brentq(lambda b:mass(b)-L,.01,5.,xtol=2.e-13)
        self.mu=0.;self.deficit=0.
        self.edges=self.raw_edges.copy()
        if self.blend>0.:self.install_turn()
        self.cumulative=[0.]
        for lo,hi in zip(self.edges,self.edges[1:]):
            self.cumulative.append(self.cumulative[-1]+integral(self.speed,lo,hi))
        self.total=float(self.cumulative[-1])
        if abs(self.total-L)>5.e-9:raise ArithmeticError("finite continuous-length integration failed")

    def profiles(self,x):
        left,dl=continued(x);right,dr=continued(L-x)
        rl=radius(T+T**3/3+1/200+left)
        rr=radius(RM+RM**3/3-right/SCALE)
        A,Ar=enneper(rl,self.phi,False);B,Br=enneper(rr,self.phi,True)
        v=(x-left+right-END)/HORIZONTAL_SPAN
        dv=(1-dl-dr)/HORIZONTAL_SPAN
        if x<=EPS:v,dv=0.,0.
        if x>=L-EPS:v,dv=1.,0.
        return A,B,Ar*(dl/(1+rl*rl)),Br*(dr/(SCALE*(1+rr*rr))),v,dv

    def original(self,x,b):
        A,B,dA,dB,v,dv=self.profiles(x)
        P=A+v*(B-A);V=(1-v)*dA+v*dB+dv*(B-A)
        p=4*v*(1-v)
        c=self.cosine+1.5*sqrt(3)*(2*v-1)*self.sine
        P[2]+=b*p*c
        V[2]+=b*dv*(4*(1-2*v)*c+p*3*sqrt(3)*self.sine)
        return P,V

    def install_turn(self):
        A,B,_,_,_,_=self.profiles(L/2)
        self.h=hypot(*(B[:2]-A[:2]));c=B[2]-A[2]
        if not (.484<self.h<.514 and .70<c<.749 and .322<self.b<.44):
            raise ArithmeticError("the numerical section missed the proved angular enclosure")
        self.v0=.5-c/(8*self.b)
        self.a=8*self.b/self.h**2;self.u=self.h*(self.v0-.05)
        self.left=(1-D)*self.u;self.right=(1-D/2)*self.u
        tail_mass=integral(lambda r:self.weight(r)*self.raw_rate(r),self.left,self.right)
        self.k=(self.raw_tangent(self.left)+tail_mass)/(self.left+integral(self.weight,self.left,self.right))
        if self.blend==1. and not self.k<8.1:raise ArithmeticError("unexpected cap derivative")
        def excess(t):
            return self.length_factor(self.raw_tangent(t))-self.length_factor(self.tangent(t))
        self.deficit=2*(integral(excess,0.,self.left)+integral(excess,self.left,self.right))
        if self.deficit < -1.e-12:raise ArithmeticError("negative turn length deficit")
        def change(mu):
            def difference(v):
                _,dH=bump(v);slope=c+8*self.b*(v-.5)
                # Rationalize the subtraction to preserve small changes.
                a=-mu*dH
                return a*(2*slope+a)/(hypot(self.h,slope+a)+hypot(self.h,slope))
            return integral(difference,2/3,5/6)
        if self.deficit>0.:
            top=.1
            while change(top)<self.deficit:top*=2.
            self.mu=brentq(lambda m:change(m)-self.deficit,0.,top,xtol=2.e-14)
        marks=[.05,self.v0,2*self.v0-.05,2/3,5/6]
        marks.extend(self.v0+sgn*t/self.h for sgn in (-1,1) for t in (self.left,self.right))
        self.edges=sorted(set(self.edges+[END+HORIZONTAL_SPAN*v for v in marks]))

    def weight(self,t):return 1.-smooth7((t-self.left)/(self.right-self.left))
    def raw_tangent(self,t):return (self.a*t)/hypot(1.,self.a*t)
    def raw_rate(self,t):return self.a/hypot(1.,self.a*t)**3
    @staticmethod
    def length_factor(s):return 1./sqrt((1.-s)*(1.+s))

    def tangent(self,t):
        if t>=self.right:return self.raw_tangent(t)
        if t<=self.left:flat=self.k*t
        else:
            flat=self.k*self.left+integral(lambda r:self.weight(r)*self.k
                  +(1.-self.weight(r))*self.raw_rate(r),self.left,t)
        return (1.-self.blend)*self.raw_tangent(t)+self.blend*flat

    def displacement(self,t):
        v=abs(t)
        if v>=self.right:return 0.,0.
        def diff(r):
            s=self.tangent(r);r0=self.raw_tangent(r)
            return r0*self.length_factor(r0)-s*self.length_factor(s)
        mid=max(v,self.left)
        height=(integral(diff,v,self.left) if v<self.left else 0.)+integral(diff,mid,self.right)
        return height,-float(np.sign(t))*diff(v)

    def raw(self,x,position=True):
        P,V=self.original(x,self.b)
        if self.blend and EPS+WIDTH<x<L-EPS-WIDTH:
            v=(x-END)/HORIZONTAL_SPAN
            t=self.h*(v-self.v0)
            if abs(t)<self.right:
                if position:
                    dz,ds=self.displacement(t);P[2]+=dz
                else:
                    s=self.tangent(abs(t))
                    ds=float(np.sign(t))*s*self.length_factor(s)-self.a*t
                V[2]+=ds*self.h/HORIZONTAL_SPAN
            H,Hp=bump(v)
            P[2]-=self.mu*H
            V[2]-=self.mu*Hp/HORIZONTAL_SPAN
        return P,V

    def speed(self,x):return hypot(*self.raw(x,position=False)[1])

    def material(self,s):
        if not 0<=s<=L:raise ValueError("material radius outside the first bridge")
        if s<=EPS:x=s
        elif s>=L-EPS:x=s
        else:
            i=int(np.searchsorted(self.cumulative,s,side="right")-1)
            lo,hi=self.edges[i:i+2]
            target=s-self.cumulative[i]
            x=brentq(lambda u:integral(self.speed,lo,u)-target,lo,hi,xtol=1.e-13)
        pos,der=self.raw(x)
        return pos,der/hypot(*der)


if __name__=="__main__":
    import argparse,json
    parser=argparse.ArgumentParser()
    parser.add_argument("--angle",type=float,default=pi/2)
    parser.add_argument("--deformation",type=float,default=1.)
    parser.add_argument("--samples",type=int,default=17)
    args=parser.parse_args()
    if args.samples<2:parser.error("--samples must be at least two")
    shoulder=Shoulder(args.angle,args.deformation)
    rows=[np.r_[s,*shoulder.material(float(s))].tolist() for s in np.linspace(0.,L,args.samples)]
    print(json.dumps(dict(angle=shoulder.phi,length=shoulder.total,initial_arch=shoulder.b,
        compensation=shoulder.mu,deficit=shoulder.deficit,central_rate=getattr(shoulder,"k",None),
        s_position_and_unit_tangent=rows,whole_shell_qualified=False),allow_nan=False))
