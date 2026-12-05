"""Directed binary64 geometry of tensor Hermite cells on the corrected lower hard shoulder.

The elementary interval arithmetic and tensor subdivision follow the previously registered wide-shoulder sources
55a82d531c4f61b9b65d9fa4b9c7991134c115d9 and a6df9359da55fb791299687477566290773efbc7.
The Cartesian geometry is evaluated in the original exact dyadic table parameter on each axis.
"""
import numpy as np
DOWN=lambda x:np.nextafter(x,-np.inf)
UP=lambda x:np.nextafter(x,np.inf)

class I:
    """Binary64 intervals. Each elementary endpoint operation is rounded outward."""
    __array_priority__=1000
    def __init__(self,a,b=None):
        self.l=np.asarray(a,dtype=float);self.h=self.l if b is None else np.asarray(b,dtype=float)
    def __add__(a,b):
        b=iv(b);return I(DOWN(a.l+b.l),UP(a.h+b.h))
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-iv(b)
    def __rsub__(a,b):return iv(b)+-a
    def __mul__(a,b):
        b=iv(b);p,q,r,s=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return I(DOWN(np.minimum(np.minimum(p,q),np.minimum(r,s))),UP(np.maximum(np.maximum(p,q),np.maximum(r,s))))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=iv(b)
        if np.any((b.l<=0)&(b.h>=0)):raise ArithmeticError('Unresolved denominator')
        return a*I(DOWN(1/b.h),UP(1/b.l))
    def __getitem__(a,k):return I(a.l[k],a.h[k])
    def absup(a):return np.maximum(abs(a.l),abs(a.h))
    def mid(a):return a.l/2+a.h/2
    def sqrt(a):
        if np.any(a.h<0):raise ArithmeticError('Negative squared interval')
        return I(np.maximum(0,DOWN(np.sqrt(np.maximum(0,a.l)))),UP(np.sqrt(np.maximum(0,a.h))))
    def sq(a):
        v=np.minimum(abs(a.l),abs(a.h));v=np.where((a.l<=0)&(a.h>=0),0.,v)
        return I(np.maximum(0,DOWN(v*v)),UP(a.absup()*a.absup()))
def iv(x):return x if isinstance(x,I) else I(x)
def vector(a,b,c):
    z=[iv(x) for x in (a,b,c)];return I(np.stack(np.broadcast_arrays(*[v.l for v in z]),axis=-1),
                                         np.stack(np.broadcast_arrays(*[v.h for v in z]),axis=-1))
def dot(a,b):
    return a[...,0]*b[...,0]+a[...,1]*b[...,1]+a[...,2]*b[...,2]
def cross(a,b):
    return vector(a[...,1]*b[...,2]-a[...,2]*b[...,1],a[...,2]*b[...,0]-a[...,0]*b[...,2],
                  a[...,0]*b[...,1]-a[...,1]*b[...,0])
def length(a):return (a[...,0].sq()+a[...,1].sq()+a[...,2].sq()).sqrt()

def stack(v,axis=0):
    return I(np.stack([p.l for p in v],axis=axis),np.stack([p.h for p in v],axis=axis))


def controls(A,B,span):
    """Quintic Bernstein coefficients from the two values and their normalized two-jets."""
    x,t,k=A;y,v,a=B
    return stack([x,x+span*t/5,x+span*t*2/5+span.sq()*k/20,
                  y-span*v*2/5+span.sq()*a/20,y-span*v/5,y])


def halfway(field):
    row=field;left=[row[0]];right=[row[-1]]
    for _ in range(len(field.l)-1):
        row=(row[:-1]+row[1:])*.5;left.append(row[0]);right.append(row[-1])
    return stack(left),stack(right[::-1])


def split_angular(a):
    b=I(a.l.swapaxes(0,1),a.h.swapaxes(0,1))
    return [I(x.l.swapaxes(0,1),x.h.swapaxes(0,1)) for x in halfway(b)]


def controls2(w,i,j):
    du=(I(w.angle[j+1])-I(w.angle[j]))[...,None];ds=I(w.grid[i+1])-I(w.grid[i])
    ref=I(w.table[i,j,0,0])
    radial=[]
    for end in (0,1):
        orders=[]
        for k in range(3):
            h=[[],[]]
            for d in (0,1):
                nodes=w.table[i+end,(j+d)%w.count,k]
                for a in range(3):
                    q=I(nodes[:,a])
                    h[d].append(q-ref if k==0 and a==0 else q)
            orders.append(controls(h[0],h[1],du))
        radial.append(orders)
    return controls(*radial,ds),ref,ds,du


def hull(a):
    return I(a.l.min(axis=(0,1)),a.h.max(axis=(0,1)))


def surface(c,ref,ds,du):
    def rows(a,s):
        return (len(a.l)-1)*(a[1:]-a[:-1])/s
    def cols(a,s):
        return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])/s
    t=rows(c,ds);u=cols(c,du)
    return hull(c)+ref,hull(t),hull(u),hull(rows(t,ds)),hull(cols(t,du)),hull(cols(u,du))



