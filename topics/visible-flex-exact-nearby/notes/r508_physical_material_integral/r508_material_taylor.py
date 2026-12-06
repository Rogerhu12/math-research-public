"""Third-degree validated Taylor models on a normalized time interval.
The last component is an independent zero-order remainder. It need not have
any derivatives. Formal reciprocal/square-root coefficients always concern
the polynomial part; its product error and the separate original remainder
are both included afterwards.
"""
import numpy as np
from r508_material_scalar import Ball, EPS, TINY

P=3

def addcost(a,b):
    return (a+b)*(1+EPS)+TINY

class Taylor:
    __slots__=("a","e")
    def __init__(self,a,e=0.):
        self.a=a;self.e=e
    @staticmethod
    def const(x):
        return Taylor([x if isinstance(x,Ball) else Ball(x)]+[Ball(0.)]*P)
    @staticmethod
    def affine(mid,rad):
        return Taylor([mid if isinstance(mid,Ball) else Ball(mid),rad if isinstance(rad,Ball) else Ball(rad)]+[Ball(0.)]*(P-1))
    def __neg__(x): return Taylor([-b for b in x.a],x.e)
    def __add__(x,y):
        if not isinstance(y,Taylor):
            a=x.a.copy();a[0]=a[0]+y;return Taylor(a,x.e)
        return Taylor([a+b for a,b in zip(x.a,y.a)],addcost(x.e,y.e))
    __radd__=__add__
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return (-x)+y
    def pmag(x):
        out=0.
        for a in x.a:out=addcost(out,a.mag())
        return out
    def rng(x):
        out=x.e
        for a in x.a[1:]:out=addcost(out,a.mag())
        return Ball(x.a[0].c,addcost(x.a[0].r,out))
    def __mul__(x,y):
        if not isinstance(y,Taylor):
            b=y if isinstance(y,Ball) else Ball(y)
            return Taylor([a*b for a in x.a],addcost(0.,x.e*b.mag()))
        out=[];err=0.
        for j in range(2*P+1):
            acc=Ball(0.)
            for i in range(max(0,j-P),min(P,j)+1):acc=acc+x.a[i]*y.a[j-i]
            if j<=P:out.append(acc)
            else:err=addcost(err,acc.mag())
        err=addcost(err,x.e*y.pmag())
        err=addcost(err,y.e*x.pmag())
        err=addcost(err,x.e*y.e)
        return Taylor(out,err)
    __rmul__=__mul__
    def recip(x):
        a=x.a;p=[a[0].recip()]
        for j in range(1,P+1):
            r=Ball(0.)
            for i in range(1,j+1):r=r+a[i]*p[j-i]
            p.append(-r*p[0])
        pp=Taylor(p);res=0.
        for j in range(P+1,2*P+1):
            r=Ball(0.)
            for i in range(j-P,P+1):r=r+a[i]*p[j-i]
            res=addcost(res,r.mag())
        res=addcost(res,x.e*pp.pmag())
        return Taylor(p,addcost(0.,res*x.rng().recip().mag()))
    def __truediv__(x,y):
        return x*(y.recip() if isinstance(y,(Ball,Taylor)) else Ball(y).recip())
    def __rtruediv__(x,y):return x.recip()*y
    def sqrt(x):
        a=x.a;p=[a[0].sqrt()];rec=(2*p[0]).recip()
        for j in range(1,P+1):
            r=a[j]
            for i in range(1,j):r=r-p[i]*p[j-i]
            p.append(r*rec)
        pp=Taylor(p);res=x.e
        for j in range(P+1,2*P+1):
            r=Ball(0.)
            for i in range(j-P,P+1):r=r+p[i]*p[j-i]
            res=addcost(res,r.mag())
        den=x.rng().sqrt()+pp.rng()
        if np.any(den.c<=den.r):raise ArithmeticError("unresolved square-root branch")
        return Taylor(p,addcost(0.,res*den.recip().mag()))
    def exp(x):
        # x.a[0] is scalar. Its exact bounds use rationally enclosed exp via decimal.
        import decimal
        b=x.a[0]
        def expball(t):
            c=decimal.Context(prec=64)
            # decimal.exp is correctly rounded, and the neighboring decimal
            # numbers enclose its exact value before conversion to binary64.
            d=c.exp(decimal.Decimal.from_float(float(t)))
            return [np.nextafter(float(c.next_minus(d)),-np.inf),np.nextafter(float(c.next_plus(d)),np.inf)]
        lo=np.nextafter(b.c-b.r,-np.inf);hi=np.nextafter(b.c+b.r,np.inf)
        v=Ball.endpoints(expball(lo)[0],expball(hi)[1])
        z=Taylor([Ball(0.)]+x.a[1:],x.e);M=z.rng().mag()
        # Lagrange remainder for cubic exponential polynomial in z.
        f=((z*(Ball(1.)/6)+.5)*z+1)*z+1
        extra=expball(M)[1]*M**4/24
        f.e=addcost(f.e,extra*(1+8*EPS))
        return f*v
    def mean(x,N):
        def phi(a):
            return a.sum()/N if np.ndim(a.c) else a
        e=x.e
        if np.ndim(e):e=Ball(e).sum().mag()/N
        return Taylor([phi(a) for a in x.a],addcost(e,0.))
    def integral(x,L):
        # Normalized coordinate runs from -1 to +1; odd powers integrate to zero.
        a=(x.a[0]+x.a[2]/3)*L
        return Ball(a.c,addcost(a.r,x.e*L.mag()))

def poly(a,x):
    p=Taylor.const(a[-1])
    for z in reversed(a[:-1]):p=p*x+z
    return p
