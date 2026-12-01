"""Evaluate the reduced fifth work on the full unit material sphere without polar divisions."""
from fractions import Fraction as Q
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import (
    Signal,add,cross,dot,mul,shrink,traced)


def ambient(v,destination,axis):
    """Ambient derivative of sum a(z) Re/Im(x+iy)^n; its pullback is intrinsic."""
    if v.o!=0:raise ValueError('ambient derivative needs regular Cartesian coefficients')
    out={}
    for (n,t),a in v.c.items():
        if axis==2:
            out[n,t]=a.derivative(destination.g)
        elif n:
            if axis==0:k,sg=t,n
            else:k,sg=1-t,n if t else -n
            if n>1 or k==0:out[n-1,k]=a.shrink(destination.g)*sg
    return Signal(destination,0,out)


def reduced_work(plan,V,W,U,i,P):
    r=plan.rs[i+1];to=plan.rs[i+2]
    R,Ri,Rp,T,L=plan.G(i+1);ki=plan.Ki(i+1)
    x=r.term(0,1,0,1);y=r.term(0,1,1,1);z=r.radial(r.z)
    n=(x,y,z);m=(x,y,r.radial(-T));zero=r.zero()
    def tangent(v):
        return add(v,mul(m,-dot(v,m)*ki))
    def dual(row):
        a,b,c=row
        return tangent((a*Ri,b*Ri,c-(x*a+y*b)*(Rp*Ri)))
    ell=[dual(tuple(r.radial(1) if a==j else zero for a in range(3))) for j in range(3)]
    def rot(D):
        y0=add(*(cross(l,v) for l,v in zip(ell,D)))
        return add(y0,mul(m,-dot(y0,m)*ki*Q(1,2)))
    d=[[tuple(ambient(c,r,a) for c in f) for a in range(3)] for f in (V,W,U)]
    moving=[[traced(row,P) for row in D] for D in d[:2]]
    Y=[rot(d[0])]
    for k in (1,2):
        rows=[add(mul(d[k][a],k+1),*(mul(cross(Y[j],moving[k-j-1][a]),-1) for j in range(k))) for a in range(3)]
        Y.append(rot(rows))
    def metric(a,b):
        return [[dot(traced(d[a][l],P),d[b][j]) for j in range(3)] for l in range(3)]
    a,b=metric(0,1),metric(1,0)
    mixed=[[x+y for x,y in zip(rx,ry)] for rx,ry in zip(a,b)]
    def stress(k,M):
        C=[[dual(row) for row in M]]
        for j in range(1,k+1):
            C.append([dual([-sum(dot(C[m][a],moving[j-m-1][b]) for m in range(j)) for b in range(3)]) for a in range(3)])
        terms=[];nc=shrink(n,to)
        for j in range(k+1):
            G=C[k-j]
            curl=[]
            for comp in range(3):
                vec=[ambient(G[(a+2)%3][comp],to,(a+1)%3)
                     -ambient(G[(a+1)%3][comp],to,(a+2)%3) for a in range(3)]
                curl.append(dot(nc,vec))
            terms.append(dot(shrink(Y[j],to),curl).angle_mean())
        lo,hi=sum(terms).absmean()
        # With dz dp orientation, n_z x n_p = -n, reversing the old -9/4.
        return Q(9,4)*lo,Q(9,4)*hi
    a=stress(1,metric(1,1));b=stress(2,mixed)
    return a[0]+b[0],a[1]+b[1]
