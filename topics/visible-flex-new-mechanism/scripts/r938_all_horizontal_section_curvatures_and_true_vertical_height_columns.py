"""All planar section directions and exact binary-sextic tests at named graph jets."""
from fractions import Fraction as F
from math import comb
import numpy as np
from numpy.polynomial import polynomial as poly


def shape(tensor):
    Y=np.asarray(tensor,dtype=float)
    if Y.shape[-2:]!=(6,3) or not np.isfinite(Y).all():raise ValueError('expected six finite Cartesian jets')
    P=Y[...,1:3,:2]
    determinant=np.linalg.det(P)
    if np.any(determinant<=0):raise ValueError('the physical horizontal map loses its positive orientation')
    inverse=np.linalg.inv(P)
    gradient=(inverse@Y[...,1:3,2,None])[...,0]
    second=Y[...,3:,:]
    cov=second[...,2]-np.einsum('...ki,...i->...k',second[...,:2],gradient)
    C=cov[...,[0,1,1,2]].reshape(cov.shape[:-1]+(2,2))
    H=inverse@C@inverse.swapaxes(-1,-2)
    return gradient,H,inverse


def vertical_point(y,F0,b):
    """The true slope, second derivative, and both affine rows for the fixed XY chart."""
    Y=np.asarray(y,float);F0=np.asarray(F0,float);g,H,inverse=shape(Y)
    v=inverse.T@b
    dgrad=inverse@F0[1:3]
    world2=np.array([v[0]*v[0],2*v[0]*v[1],v[1]*v[1]])
    slope=float(g@b);bend=float(b@H@b)
    ds=b@dgrad;db=world2@(F0[3:]-Y[3:,:2]@dgrad)
    return slope,bend,ds,db


def chart_extrema(g,H):
    # q(t)^2(1+t^2)/r(t)^3 is sectional curvature squared.
    # The nonzero extrema are roots of the logarithmic derivative after clearing q,r.
    q=np.array([H[0,0],2*H[0,1],H[1,1]]);r=np.array([1.+g[0]**2,2*g[0]*g[1],1.+g[1]**2]);p=[1.,0.,1.]
    mul=poly.polymul
    eq=poly.polysub(poly.polyadd(2*mul(mul(poly.polyder(q),p),r),
                                mul(mul(q,poly.polyder(p)),r)),3*mul(mul(q,p),poly.polyder(r)))
    # The fifth coefficient cancels identically for all q,r of degree at most two.
    eq=poly.polytrim(eq[:5])
    roots=np.roots(eq[::-1]) if len(eq)>1 else ()
    out=[-1.,0.,1.]
    for x in roots:
        if abs(x.imag)<1.e-7*(1+abs(x.real)) and abs(x.real)<=1.00000002:
            out.append(float(np.clip(x.real,-1.,1.)))
    return out


def extremum(g,H):
    best=None
    for side in (False,True):
        gg=g[::-1] if side else g;hh=H[::-1,::-1] if side else H
        for x in chart_extrema(gg,hh):
            b=np.array([1.,x])/np.hypot(1.,x)
            if side:b=b[::-1]
            slope=g@b;bend=b@H@b;k=bend/(1+slope*slope)**1.5
            if best is None or abs(k)>abs(best[0]):best=(float(k),b)
    return best


def product(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,u in enumerate(p):
        for j,v in enumerate(q):out[i+j]+=u*v
    return out


def add(p,q):
    n=max(len(p),len(q))
    return [(p[i] if i<len(p) else F(0))+(q[i] if i<len(q) else F(0)) for i in range(n)]


def dot(u,v):
    return sum((a*b for a,b in zip(u,v,strict=True)),F(0))


def exact_power(Y,cap,swap):
    P,T,C,B,U,G=[[F.from_float(float(v)) for v in x] for x in Y]
    if swap:T,C,B,G=C,T,G,B
    W=[T[1]*C[2]-T[2]*C[1],T[2]*C[0]-T[0]*C[2],T[0]*C[1]-T[1]*C[0]]
    Q=[dot(T,T),2*dot(T,C),dot(C,C)];H=[dot(T[:2],T[:2]),2*dot(T[:2],C[:2]),dot(C[:2],C[:2])]
    h=[dot(W,B),2*dot(W,U),dot(W,G)]
    return add([cap**2*W[2]**2*v for v in product(product(Q,Q),Q)],
               [-v for v in product(product(h,h),H)])


def exact_directions(Y,cap,depth=8):
    def cover(b,x,y,d):
        if min(b)>=0:return [dict(span=[str(x),str(y)],lower=str(min(b)),status='nonnegative')]
        if max(b)<0 or b[0]<0 or b[-1]<0:
            return [dict(span=[str(x),str(y)],endpoints=list(map(str,[b[0],b[-1]])),upper=str(max(b)),status='negative witness')]
        if not d:return [dict(span=[str(x),str(y)],lower=str(min(b)),upper=str(max(b)),status='unresolved')]
        tri=[b]
        while len(tri[-1])>1:
            u=tri[-1];tri.append([(l+r)/2 for l,r in zip(u,u[1:])])
        m=(x+y)/2
        return cover([z[0] for z in tri],x,m,d-1)+cover([z[-1] for z in tri[::-1]],m,y,d-1)
    cap=F(cap)
    if cap<=0:raise ValueError('a positive curvature bound is required')
    out=[]
    for swap in (False,True):
        p=exact_power(Y,cap,swap)
        # t=-1+2v; convert power coefficients to degree six Bernstein on v in [0,1].
        a=[sum((p[k]*comb(k,j)*F(2)**j*(-1)**(k-j) for k in range(j,7)),F(0)) for j in range(7)]
        b=[sum((a[j]*F(comb(i,j),comb(6,j)) for j in range(i+1)),F(0)) for i in range(7)]
        leaves=cover(b,F(-1),F(1),depth)
        out.append(dict(directions=('t,1' if swap else '1,t'),power=list(map(str,p)),leaves=leaves))
    return dict(cap=str(cap),input='exact rational values of the represented six Cartesian jets at this material point',
                charts=out,all_direction_pass=all(v['status']=='nonnegative' for row in out for v in row['leaves']))
