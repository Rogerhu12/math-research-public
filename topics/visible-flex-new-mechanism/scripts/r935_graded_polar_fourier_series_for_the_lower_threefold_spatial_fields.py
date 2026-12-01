"""Polar Fourier algebra on true Cartesian fields, with explicit radial powers and ellipse transfers."""
from functools import lru_cache
from fractions import Fraction as Q
from r935_dyadic_chebyshev_series_and_regular_polar_division import Series


class Ring:
    def __init__(self,space):
        self.g=space;self.z=space.z();self.S=1-self.z*self.z;self.pow=[space.scalar(1)]
    def power(self,n):
        while len(self.pow)<=n:self.pow.append(self.pow[-1]*self.S)
        return self.pow[n]
    def term(self,o,n,side,v):
        if not isinstance(v,Series):v=self.g.scalar(v)
        return Signal(self,o,{(n,side):v})
    def radial(self,v,o=0):return self.term(o,0,0,v)
    def zero(self,o=0):return Signal(self,o,{})


@lru_cache(None)
def product(i,t,j,u):
    def part(k,s,m):
        if k==0 and s:return None
        return abs(k),s,(-m if k<0 and s else m)
    if t==u:
        terms=[part(i-j,0,1),part(i+j,0,1-2*t)]
    elif t:
        terms=[part(i+j,1,1),part(i-j,1,1)]
    else:terms=[part(i+j,1,1),part(j-i,1,1)]
    return tuple(x for x in terms if x is not None)


class Signal:
    def __init__(self,ring,offset,coeff):
        self.R=ring;self.o=offset;self.c={k:v for k,v in coeff.items() if not (k[0]==0 and k[1])}
    def radial_power(self,n):return Signal(self.R,self.o+n,self.c)
    def align(self,o):
        if o==self.o or not self.c:return self.c
        d=self.o-o
        if d%2 or d<0:raise ValueError(('radial parity mismatch',self.o,o))
        v=self.R.power(d//2)
        return {k:u*v for k,u in self.c.items()}
    def __neg__(self):return Signal(self.R,self.o,{k:-x for k,x in self.c.items()})
    def __add__(self,y):
        if not isinstance(y,Signal):
            if y==0:return self
            y=self.R.radial(y)
        if self.R is not y.R:raise ValueError('different polar rings')
        if not self.c:return y
        if not y.c:return self
        o=min(self.o,y.o);out=dict(self.align(o))
        for k,b in y.align(o).items():out[k]=out[k]+b if k in out else b
        return Signal(self.R,o,out)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if not isinstance(y,Signal):return Signal(self.R,self.o,{k:x*y for k,x in self.c.items()})
        if self.R is not y.R:raise ValueError('different polar rings')
        out={}
        for (i,t),a in self.c.items():
            for (j,u),b in y.c.items():
                v=(a*b).scale(Q(1,2))
                for n,s,m in product(i,t,j,u):
                    x=v*self.R.power((i+j-n)//2)
                    if m<0:x=-x
                    key=n,s
                    out[key]=out[key]+x if key in out else x
        return Signal(self.R,self.o+y.o,out)
    __rmul__=__mul__
    def dz(self,R):
        z=self.R.z.shrink(R.g);S=R.S
        return Signal(R,self.o-2,{(n,t):S*v.derivative(R.g)-(n+self.o)*z*v.shrink(R.g) for (n,t),v in self.c.items()})
    def dp(self):
        return Signal(self.R,self.o,{(n,1-t):a*((2*t-1)*n) for (n,t),a in self.c.items() if n})
    def shrink(self,R):return Signal(R,self.o,{k:v.shrink(R.g) for k,v in self.c.items()})
    def component(self,n,t,o):
        v=self.c.get((n,t),self.R.g.scalar(0));d=self.o-o
        if d%2:raise ValueError(('uncancelled odd radial power',self.o,o))
        if d>=0:return v*self.R.power(d//2)
        for _ in range((-d)//2):v=v.over_S()
        return v
    def angle_mean(self):
        return self.component(0,0,0)


def dfield(v,R):return [tuple(a.dz(R) for a in v),tuple(a.dp().shrink(R) for a in v)]


def dot(v,w):return sum(x*y for x,y in zip(v,w))


def cross(v,w):
    return tuple(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3] for i in range(3))


def add(*vec):return tuple(map(sum,zip(*vec)))


def mul(v,a):return tuple(t*a for t in v)


def traced(v,P):return tuple(a*b for a,b in zip(v,P))


def shrink(v,R):return tuple(f.shrink(R) for f in v)


def tensor(fields,P):
    z=[f[0] for f in fields];p=[f[1] for f in fields]
    def pair(x,y):return -sum(dot(traced(a,P),b) for a,b in zip(x,reversed(y)))
    return pair(z,z),pair(z,p),pair(p,p)


def cartesian(R,k,F,H,Z):
    # Re[x+iy] and Im[x+iy] in the static world. The polar modes use e^{i(1-k)p}.
    hi=R.term(0,k+1,0,F);hy=R.term(0,k+1,1,F);v=R.term(0,k,0,Z)
    if k:
        lo=R.term(0,k-1,0,H);ly=R.term(0,k-1,1,H)
        return (hi+lo,hy-ly,v)
    return hi,hy,v
