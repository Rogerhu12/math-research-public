"""Exact whole-meridian positivity for the true cylindrical fixed reference."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from c9e73f4a_mobile_embedding import Spline,rounded
from c9e73f4a_native_collar_bound import table,spectrum


def radius_interval(piece,N=2048):
    C=rounded(piece[2][:1]);K=C.lo.shape[2]-1
    # Radius = mean angular speed on the whole physical quadrant. Every
    # enclosure has the same angular width, so this average cancels pi.
    bounds=[Q(0),Q(0)]
    for i in range(0,N,128):
        ids=np.arange(i,min(i+128,N))
        x=spectrum(C,1,*table(K,N,ids))
        speed=(x[0].square()+x[1].square()+x[2].square()).sqrt()
        for j,t in enumerate([speed.lo,speed.hi]):bounds[j]+=sum(map(Q,t.ravel()))/N
    return tuple(bounds)


def poly(*a):return np.array(a,dtype=object)
def add(a,b):
    c=np.full(max(len(a),len(b)),Q(0),dtype=object);c[:len(a)]+=a;c[:len(b)]+=b
    return c
def mul(a,b):return np.convolve(a,b)
def diff(a,w):return poly(*(i*v/w for i,v in enumerate(a) if i)) if len(a)>1 else poly(Q(0))


def gate(l,r,a,b):
    if r<=a:return poly(Q(1))
    if l>=b:return poly(Q(0))
    if not a<=l<r<=b:raise ValueError('unpartitioned gate')
    t=poly((l-a)/(b-a),(r-l)/(b-a));tt=mul(t,t);t3=mul(tt,t)
    return add(poly(Q(1)),mul(t3,add(poly(Q(-10)),mul(t,add(poly(Q(15)),-6*t)))))


def spline_piece(s,l,r):
    a,b=s.val(l,0),s.val(r,0);da,db=(r-l)*s.val(l,1),(r-l)*s.val(r,1)
    return poly(a,da,3*(b-a)-2*da-db,2*(a-b)+da+db)


def coefficients(p):
    n=len(p)-1
    return [sum(Q(comb(i,k),comb(n,k))*p[k] for k in range(i+1)) for i in range(n+1)]


def positive(row,depth):
    m=min(row)
    if m>0:return m,1
    if depth==0:raise ArithmeticError('rotational curvature or radial positivity not enclosed')
    left=[];right=[]
    while len(row)>1:
        left.append(row[0]);right.append(row[-1]);row=[(x+y)/2 for x,y in zip(row,row[1:])]
    a,i=positive(left+row,depth-1);b,j=positive(row+right[::-1],depth-1)
    return min(a,b),i+j


def certify(ch,c,rad,limit=Q(14)):
    # The basis uses exact selection columns of the cubic B-spline. Frozen
    # floating inputs are the represented binary rationals. The unknown true
    # arclength radius lies in rad, and every tested expression is affine in it.
    off=ch.nv+ch.nq;kv=list(map(Q,ch.R.t))
    C=np.array(ch.R.c,dtype=int)
    if not np.array_equal(C,ch.R.c):raise ValueError('nonintegral spline embedding')
    R=Spline(kv,C@np.array(list(map(Q,c[off:off+ch.nr])),dtype=object))
    A=Spline(kv,C@np.array(list(map(Q,c[-ch.nr:])),dtype=object))
    vf,full,base,cut=map(Q,(ch.hard,ch.transition,ch.flat,.91));L,rho=map(Q,(ch.L,ch.rho))
    edges=sorted(set(kv+[vf,full,base,cut]));minimum=None;count=0
    for l,r in zip(edges,edges[1:]):
        w=r-l;hard=gate(l,r,vf,full);h=add(poly(Q(1)),-hard)
        smooth=gate(l,r,base,cut);lin=poly(rho+L*(1-l),-L*w)
        Z=spline_piece(R,l,r);a=add(poly(L),mul(h,spline_piece(A,l,r)));ad=diff(a,w)
        a3=mul(a,mul(a,a));rows=[a]
        for r0 in rad:
            lift=add(r0*smooth,mul(add(poly(Q(1)),-smooth),lin))
            radi=add(r0*hard,mul(h,add(lift,Z)))
            dx=diff(radi,w);dd=diff(dx,w)
            curvature=add(mul(a,dd),-mul(ad,dx))
            bound=limit*mul(a3,radi)
            rows.extend([radi,add(bound,curvature),add(bound,-curvature)])
        for row in rows:
            m,n=positive(coefficients(row),10);count+=n
            minimum=m if minimum is None else min(minimum,m)
    return dict(pieces=len(edges)-1,positive_leaves=count,fixed_curvature_upper=float(limit),
                physical_radius_interval=[str(x) for x in rad],minimum_positive_lower=str(minimum))
