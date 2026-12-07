"""Enclose the true amplitude column and its first two time derivatives on the negative band."""
import decimal,struct
from bisect import bisect_left,bisect_right
import numpy as np
from r508_material_scalar import Ball
from r508_material_inner import J

def lo(x):return float(np.nextafter(x.c-x.r,-np.inf))
def hi(x):return float(np.nextafter(x.c+x.r,np.inf))
def exp_neg(a):
    ctx=decimal.Context(prec=47)
    l=ctx.next_minus(ctx.exp(decimal.Decimal.from_float(lo(a))));r=ctx.next_plus(ctx.exp(decimal.Decimal.from_float(hi(a))))
    return Ball.endpoints(np.nextafter(float(l),-np.inf),np.nextafter(float(r),np.inf))
def zero():return J(0)
def jet_hull(v):
    return J(*[Ball.endpoints(min(lo(z.a[j]) for z in v),max(hi(z.a[j]) for z in v)) for j in range(3)])
def step_inside(y):
    # These three derivatives are taken in the dimensionless switch coordinate.
    one=Ball(1.)
    y1=y.recip();y2=(one-y).recip();z=y2-y1
    if z.c<=0:
        e=exp_neg(z);q=e/(one+e)
    else:q=(one+exp_neg(-z)).recip()
    zp=y1*y1+y2*y2;zpp=2*(y2*y2*y2-y1*y1*y1)
    return J(q,q*(1-q)*zp,q*(1-q)*(zpp+(1-2*q)*zp*zp)/2)
def switch(t,aa,bb):
    w=bb-aa;y=t/w-aa/w
    a,b=lo(y),hi(y)
    if b<=0:return J(0)
    if a>=1:return J(1)
    tails=[];cut=1/64
    if a<=cut:
        # y^{-j}exp(-1/y) increases to its value at 1/64 for 0<y<=1/64, j<=4.
        tails.append(J(Ball(0.,1e-27),Ball(0.,1e-23),Ball(0.,1e-19)))
    if b>=1-cut:tails.append(J(Ball(1.,1e-27),Ball(0.,1e-23),Ball(0.,1e-19)))
    if b>=cut and a<=1-cut:tails.append(step_inside(Ball.endpoints(max(a,cut),min(b,1-cut))))
    z=jet_hull(tails);return J(z.a[0],z.a[1]/w,z.a[2]/(w*w))

def gethex(h):return Ball(struct.unpack('>d',bytes.fromhex(h))[0])
class Chart:
    def __init__(self,a):
        P=[[gethex(h) for h in r] for r in a['knots']];self.P=P
        self.co=[];self.windows=[]
        for i in range(len(P)-1):
            t,u,p,d=P[i];tt,uu,pp,_=P[i+1];h=tt-t
            b=p*h;v=uu-u
            self.co.append((t,h,[u,b,3*v-2*b-pp*h,-2*v+b+pp*h]))
        for i,(t,u,p,d) in enumerate(P):
            aa=t-d if i else t;bb=t+d if i+1<len(P) else t
            if i==a['seam']:
                if a['weakLeft']:aa=t+d/5
                else:bb=t-d/5
            self.windows.append((aa,bb))
        self.ends=[hi(b) for _,b in self.windows]
        self.bstart=lo(gethex(a['bump'][0]))
    def poly(self,i,z):
        t,h,c=self.co[i];x=J((z-t)/h,h.recip(),0.)
        v=J(c[-1])
        for ci in c[-2::-1]:v=v*x+ci
        return v
    def at(self,z):
        zl,zh=lo(z),hi(z)
        if zl<=hi(self.windows[0][1]) or zh>=min(self.bstart,lo(self.windows[-1][0])):raise ValueError('negative bridge outside pure cubic charts')
        i=max(1,bisect_left(self.ends,zl));out=[]
        while i<len(self.windows):
            a,b=self.windows[i]
            lz,rz=lo(a),hi(b)
            if zl<=hi(a):out.append(self.poly(i-1,Ball.endpoints(zl,min(zh,hi(a)))))
            if zh>=lz and zl<=rz:
                d=Ball.endpoints(max(zl,lz),min(zh,rz));q=switch(d,a,b)
                p0=self.poly(i-1,d);p1=self.poly(i,d)
                out.append(p0+q*(p1-p0))
            if zh<=rz:break
            zl=max(zl,lo(b));i+=1
        return jet_hull(out)
class Amplitude:
    def __init__(self,data):
        self.minus=Chart(data['amplitude']['minus']);self.plus=Chart(data['amplitude']['plus'])
        self.t0=Ball.endpoints(4.631767316312725,4.631767316312727)
    def at(self,t):
        z=t-self.t0
        if hi(z)>2:raise ValueError('northern amplitude cutoff')
        return (self.plus.at(z)-self.minus.at(z))*switch(z,Ball(1/64),Ball(1/16))*16384
