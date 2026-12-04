"""Directed terminal moments of a fixed wide radius on two independently normalized true arclengths."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial
from flint import arb
import numpy as np
import r938_resolve_every_possible_positive_curvature_interval_in_the_actual_arclengths_of_two_changed_mirrors as old

ar, hull = old.interval, old.combine


def span(xs):
    value=xs[0]
    for v in xs[1:]:value=hull(value,v)
    return value


def mul(x,y):
    n=min(len(x),len(y))
    return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(n)]


def div(x,y):
    if not abs(y[0])>0:raise ArithmeticError('Jet divisor meets zero')
    z=[]
    for k in range(min(len(x),len(y))):
        z.append((x[k]-sum(z[j]*y[k-j] for j in range(k)))/y[0])
    return z


def root(x):
    if not x[0]>0:raise ArithmeticError('A square root lost its positive branch')
    z=[x[0].sqrt()]
    for k in range(1,len(x)):
        z.append((x[k]-sum(z[j]*z[k-j] for j in range(1,k)))/(2*z[0]))
    return z


def djet(x):
    return [k*v for k,v in enumerate(x) if k]


def polynomial_jet(c,x,n):
    """Taylor coefficients at every x in the input enclosure, through order n."""
    v=[arb(0)]*(n+1)
    for a in reversed(c):
        v=[x*v[0]+a]+[x*v[j]+v[j-1] for j in range(1,n+1)]
    return v


def bezier_power(c):
    # c is exact. The returned coefficients are in increasing power order.
    n=len(c)-1
    return [comb(n,k)*sum((-1)**(k-j)*comb(k,j)*c[j] for j in range(k+1)) for k in range(n+1)]


def shifted(c,mid):
    return [ar(sum(comb(k,j)*c[k]*mid**(k-j) for k in range(j,len(c)))) for j in range(len(c))]


class Curve:
    def __init__(self,control,n):
        self.n=int(n);self.dt=Q(1,self.n);self.centers=[];self.pieces=[]
        c=[bezier_power([Q(float(x)) for x in col]) for col in zip(*control,strict=True)]
        w=[djet(poly) for poly in c];acc=[djet(poly) for poly in w]
        self.cumulative=[arb(0)];self.speed_ranges=[]
        for i in range(self.n):
            mid=(i+Q(1,2))*self.dt
            self.centers.append(mid);self.pieces.append([shifted(v,mid) for v in (*w,*acc)])
            whole=hull(ar(-self.dt/2),ar(self.dt/2))
            speed=self.speed(i,whole,6)
            self.speed_ranges.append(speed[0])
            length=self.arc_piece(i,-self.dt/2,self.dt/2,speed[-1])
            self.cumulative.append(self.cumulative[-1]+length)
        self.total=self.cumulative[-1]
        x=[s/self.total for s in self.cumulative]
        self.lo=[old.lower(q) for q in x];self.hi=[old.upper(q) for q in x]
        if not all(v>0 for v in self.speed_ranges):raise ArithmeticError('Nonregular Bezier curve')
        self.inverse_calls=0

    def speed(self,i,t,n):
        vx,vy=[polynomial_jet(c,t,n) for c in self.pieces[i][:2]]
        return root([a+b for a,b in zip(mul(vx,vx),mul(vy,vy),strict=True)])

    def arc_piece(self,i,a,b,v6=None):
        if a==b:return arb(0)
        mid=(a+b)/2;h=ar((b-a)/2)
        v=self.speed(i,ar(mid),4)
        if v6 is None:v6=self.speed(i,hull(ar(a),ar(b)),6)[6]
        return 2*h*(v[0]+h**2*v[2]/3+h**4*v[4]/5+h**6*hull(-abs(v6),abs(v6))/7)

    @lru_cache(maxsize=65536)
    def inverse(self,x):
        if x in (0,1):return ar(x)
        self.inverse_calls+=1
        left=max(0,bisect_left(self.hi,old.lower(ar(x)))-1)
        right=min(self.n-1,bisect_right(self.lo,old.upper(ar(x)))-1)
        if right<left:raise ArithmeticError('Empty inverse bracket')
        lower_t,upper_t=left*self.dt,(right+1)*self.dt
        speeds=span(self.speed_ranges[left:right+1]);target=ar(x)*self.total
        for _ in range(6):
            m=(lower_t+upper_t)/2
            j=min(self.n-1,int(m*self.n))
            value=self.cumulative[j]+self.arc_piece(j,-self.dt/2,m-self.centers[j])
            t=ar(m)+(target-value)/speeds
            lower_t=max(lower_t,Q(old.lower(t)));upper_t=min(upper_t,Q(old.upper(t)))
            if lower_t>upper_t:raise ArithmeticError('Inverse arclength validation lost its root')
            if upper_t-lower_t<Q(1,1<<44):break
        return hull(ar(lower_t),ar(upper_t))

    def f(self,a,b,n):
        lo=self.inverse(a);hi=self.inverse(b)
        lower_t=max(Q(0),Q(old.lower(lo)));upper_t=min(Q(1),Q(old.upper(hi)))
        j0=max(0,min(self.n-1,int(lower_t*self.n)))
        j1=min(self.n-1,int(upper_t*self.n))
        values=[]
        for i in range(j0,j1+1):
            l=max(lower_t,i*self.dt);h=min(upper_t,(i+1)*self.dt)
            t=hull(ar(l-self.centers[i]),ar(h-self.centers[i]))
            vx,vy,ax,ay=[polynomial_jet(c,t,n) for c in self.pieces[i]]
            speed=root([x+y for x,y in zip(mul(vx,vx),mul(vy,vy),strict=True)])
            cross=[x-y for x,y in zip(mul(vy,ax),mul(vx,ay),strict=True)]
            turn=div(cross,mul(speed,mul(speed,speed)))
            row=[]
            for k in range(n+1):
                row.append(turn[0]/factorial(k))
                if k<n:turn=[v*self.total for v in div(djet(turn),speed)]
            values.append(row)
        return [span(list(x)) for x in zip(*values,strict=True)]


def smooth(x):
    """C2 clipped quintic, with the higher-derivative flag for the active piece."""
    n=len(x);zero=[arb(0)]*n;one=zero.copy();one[0]=arb(1)
    if x[0]<=0:return zero,True
    if x[0]>=1:return one,True
    a=list(x);v=x[0]
    # Tests below preserve all branches when the true range overlaps a threshold.
    lo=v.lower() if v.lower()>0 else arb(0);hi=v.upper() if v.upper()<1 else arb(1)
    a[0]=hull(lo,hi)
    w=[6*t for t in a];w[0]-=15
    w=mul(w,a);w[0]+=10;w=mul(mul(a,a),mul(a,w))
    interior=(v>=0 and v<=1)
    if not v>0:w=[hull(i,j) for i,j in zip(w,zero,strict=True)]
    if not v<1:w=[hull(i,j) for i,j in zip(w,one,strict=True)]
    return w,interior


class Moments:
    def __init__(self,definition,field,sign_scale,blend,panels):
        self.curves=[Curve(c,panels) for c in definition['meridians']]
        self.L=ar(Q(float(definition['length'])))
        self.p0,self.v0=[ar(Q(float(t))) for t in field['physical'][0,:2]]
        self.ends=list(map(lambda x:Q(float(x)),definition['gate']))
        self.scale,self.blend=[ar(Q(float(z))) for z in (sign_scale,blend)]
        k=[Q(float(v)) for v in definition['source_knots']]
        w,q=[[Q(float(v)) for v in definition[name]] for name in ('W','Q')]
        self.cuts=sorted(set(k)|{v for v in self.ends if 0<v<1})
        self.spl=[]
        for a,b in zip(self.cuts[:-1],self.cuts[1:],strict=True):
            self.spl.append([[ar(z) for z in bezier_power(old.cubic(k,c,a,b))] for c in (w,q)])
        self.count=[0,0,0];self.unresolved=0

    @lru_cache(maxsize=65536)
    def density(self,i,a,b,n):
        l,r=self.cuts[i:i+2]
        if not l<=a<=b<=r:raise ValueError('A radius span crosses a spline break')
        X=hull(ar(a),ar(b));W,Qc=[[w/ar(r-l)**j for j,w in enumerate(polynomial_jet(c,(X-ar(l))/ar(r-l),n))] for c in self.spl[i]]
        ff=[c.f(a,b,n) for c in self.curves];F=mul(*ff)
        sq=mul(F,F);sq[0]=F[0]**2+self.scale**2
        sig=div(F,root(sq));a0,a1=self.ends
        gx=[(X-ar(a0))/ar(a1-a0)]+([1/ar(a1-a0)]+[arb(0)]*(n-1) if n else [])
        G,ok=smooth(gx)
        if b<=a0:G=[arb(0)]*(n+1);ok=True
        elif a>=a1:G=[arb(1)]+[arb(0)]*n;ok=True
        for f in ff:
            g,certain=smooth([-x/self.blend for x in f])
            G=mul(G,g);ok=ok and certain
        acc=mul(F,[v-t for v,t in zip(mul(W,sig),mul(Qc,G),strict=True)])
        weight=[1-X]+([-arb(1)]+[arb(0)]*(n-1) if n else [])
        return acc,mul(acc,weight),ok

    def integral(self,tol,maxdepth):
        def cell(i,a,b,depth):
            h=ar(b-a);m=(a+b)/2
            try:
                aa,bb,smooth_here=self.density(i,a,b,4)
                if smooth_here:
                    # Simpson's rule, abs fourth derivative / 2880.
                    pts=[self.density(i,t,t,0)[:2] for t in (a,m,b)]
                    sums=[h*(x[0]+4*y[0]+z[0])/6 for x,y,z in zip(*pts,strict=True)]
                    err=[h**5*abs(f[4])/120 for f in (aa,bb)]
                    family=0
                else:
                    aa,bb,_=self.density(i,a,b,2)
                    pts=self.density(i,m,m,0)
                    sums=[h*pts[j][0] for j in range(2)]
                    err=[h**3*abs(f[2])/12 for f in (aa,bb)]
                    family=1
                if max(old.upper(v) for v in err)<=tol*float(b-a) or depth>=maxdepth:
                    self.count[family]+=1
                    if depth>=maxdepth and max(old.upper(v) for v in err)>tol*float(b-a):self.unresolved+=1
                    return [v+hull(-e,e) for v,e in zip(sums,err,strict=True)]
            except ArithmeticError:
                if depth>=maxdepth:raise
            self.count[2]+=1
            left=cell(i,a,m,depth+1);right=cell(i,m,b,depth+1)
            return [v+w for v,w in zip(left,right,strict=True)]
        results=[cell(i,a,b,0) for i,(a,b) in enumerate(zip(self.cuts[:-1],self.cuts[1:],strict=True))]
        a,b=map(sum,zip(*results,strict=True))
        return self.p0+self.L*self.v0+self.L**2*b,self.v0+self.L*a
