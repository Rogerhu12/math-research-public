"""Certificate for the R145 whole Cartesian sphere against one canonical physical metric."""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_closed_reach import Coeff,EPS,TINY,angular,bind_rim,controls,down,trig,up
from reach10_m3_canonical_radius import CanonicalRadius


def dot(A,B):
    c=np.sum(A.c*B.c,axis=-1)
    e=np.sum(A.e*(abs(B.c)+B.e)+abs(A.c)*B.e+32*EPS*abs(A.c)*abs(B.c),axis=-1)
    return Coeff(c,up((e+TINY)*(1+32*EPS)))


def polynomial_product(A,B):
    n,m=len(A.c)-1,len(B.c)-1;row=[None]*(n+m+1)
    for i in range(n+1):
        for j in range(m+1):
            w=math.comb(n,i)*math.comb(m,j)/math.comb(n+m,i+j)
            p=dot(A[i],B[j]).scale(w)
            row[i+j]=p if row[i+j] is None else row[i+j]+p
    return Coeff(np.stack([p.c for p in row]),np.stack([p.e for p in row]))


def elevate(A,n):
    while len(A.c)<n+1:
        d=len(A.c);w=np.arange(1,d)/d
        u=A[:-1].scale(w[:,None])+A[1:].scale((1-w)[:,None])
        A=Coeff(np.concatenate([A.c[:1],u.c,A.c[-1:]]),np.concatenate([A.e[:1],u.e,A.e[-1:]]))
    return A


def halves(A):
    left=[];right=[]
    while True:
        left.append(A[0]);right.append(A[-1])
        if len(A.c)==1:break
        A=(A[:-1]+A[1:]).scale(.5)
    def join(row):return Coeff(np.stack([p.c for p in row]),np.stack([p.e for p in row]))
    return join(left),join(right[::-1])


def fourier_extension(A,theta,degree=320):
    # Bernstein's inequality for trigonometric polynomials, applied twice, and
    # the zero first derivative at a maximum of the signed polynomial.
    r=Q(22*degree,7*theta)**2/2
    if not 0<=r<1:raise ValueError('Angular grid insufficient for this true Fourier degree')
    factor=float(up(float(1/(1-r))))
    return float(up(factor*np.max(up(abs(A.c)+A.e))))


class Grid:
    def __init__(self,N,degree=160):
        self.N=N;cos,sin=trig(N);ix=np.arange(degree+1)[:,None]*np.arange(N)%N
        self.cos=2*cos[ix];self.sin=2*sin[ix];self.cos[0]=1
    def evaluate(self,A):
        h,m,k=A.c.shape
        a=A.c.transpose(0,2,1).reshape(h*k,m);e=A.e.transpose(0,2,1).reshape(h*k,m)
        c=a.real@self.cos-a.imag@self.sin
        rem=(2*e.sum(axis=1)+32*(m+8)*EPS*abs(a).sum(axis=1)+TINY)*(1+2e-11)
        return Coeff(c.reshape(h,k,self.N).transpose(0,2,1),
                     up(rem).reshape(h,1,k))


def rational_coeffs(values):
    mid=[];rad=[]
    for x in values:
        f=float(x);mid.append(f);rad.append(up(float(abs(x-Q.from_float(f)))))
    return Coeff(np.array(mid)[:,None],np.array(rad)[:,None])


def cap_E(a,b):
    R,W=Q.from_float(.3),Q.from_float(.04)
    u=Q.from_float(a)/R;v=(Q.from_float(b)-Q.from_float(a))/R
    p=[0,15*W,0,-24*W,0,10*W]
    local=[v**j*sum(p[k]*math.comb(k,j)*u**(k-j) for k in range(j,6)) for j in range(6)]
    w=[sum(local[j]*Q(math.comb(k,j),math.comb(5,j)) for j in range(k+1)) for k in range(6)]
    E=[1+sum(w[i]*w[k-i]*Q(math.comb(5,i)*math.comb(5,k-i),math.comb(10,k)) for i in range(max(0,k-5),min(k,5)+1)) for k in range(11)]
    return rational_coeffs(E)


def radius_power(a,b,p,d):
    a,b=Q.from_float(a),Q.from_float(b)
    if p==1:return [((d-i)*a+i*b)/d for i in range(d+1)]
    return [((d-i)*(d-i-1)*a*a+2*i*(d-i)*a*b+i*(i-1)*b*b)/(d*(d-1)) for i in range(d+1)]


def cap_rational(A,a,b,p):
    d=len(A.c)-1;first=p if a==0 else 0
    scales=[float(1/v) for v in radius_power(a,b,p,d)[first:]]
    return A[first:].scale(np.array(scales)[:,None])


def radius_fit(canon,a,b):
    lo,hi=canon.radius(a);z,t=canon.radius(b)
    m=(lo+hi)/2;n=(z+t)/2
    end_error=up(max(hi-lo,t-z)+2e-15)
    # All shoulder accelerations are strictly below 4. The canonical smooth
    # resetting of terminal arclength has |tau''|<6*shift/T0^2, hence <5 in total.
    eps=up(end_error+5*(b-a)**2/8+3e-15)
    low=down(min(m,n)-eps)
    extra=up(eps*(2*max(m,n)+eps)+3e-15)
    return low,elevate(rational_coeffs(radius_power(m,n,2,2)),10),extra


def audit(data,grid,canon=None,rim=None):
    knots=data[0];N=grid.N;degree=2*(data[1].shape[1]-1);peak=np.zeros(3);where=[None]*3
    for i,(a,b) in enumerate(zip(knots[:-1],knots[1:])):
        C,U,*_=controls(data,i,False,rim)
        F=grid.evaluate(U);T=grid.evaluate(angular(C,1))
        UU=polynomial_product(F,F);UT=polynomial_product(F,T);TT=polynomial_product(T,T)
        if canon is None:
            er=fourier_extension(elevate(UU,10)-cap_E(float(a),float(b)),N,degree)
            et=fourier_extension(cap_rational(TT-rational_coeffs(radius_power(a,b,2,10)),a,b,2),N,degree)
            off=fourier_extension(cap_rational(UT,a,b,1),N,degree)
            vals=(er,off,et) # E>=1
        else:
            sig=canon.sigma_error
            er=up((fourier_extension(UU-Coeff(1),N,degree)+3*sig)/(1-sig)**2)
            vals=np.array([er,0.,0.]);mid=(a+b)/2
            for l,h,ut,tt in zip((a,mid),(mid,b),halves(UT),halves(TT)):
                lower,fit,gap=radius_fit(canon,l,h)
                off=up(fourier_extension(ut,N,degree)/((1-sig)*lower))
                et=up((fourier_extension(tt-fit,N,degree)+gap)/(lower*lower))
                vals=np.maximum(vals,[er,off,et])
        for k,v in enumerate(vals):
            if v>peak[k]:peak[k]=v;where[k]=i
        if i%384==0:print(json.dumps(dict(event='metric_cells',polar=canon is None,cell=i,peak=peak.tolist())),flush=True)
    # Row-sum upper bound of the symmetric normalized error tensor.
    return dict(components=peak.tolist(),operator=float(up(max(peak[0],peak[2])+peak[1])),
        worst_cells=where,radial_cells=len(knots)-1,angular_nodes=N,angular_all=True,radial_all=True)


def main(a):
    pre=dn.unique(a.prefix,'prefix-cartesian-quintic.npz');cap=dn.unique(a.cap,'polar-quintic.npz')
    if (dn.hashfile(pre)!='c0f43e30869f7e050c321752a117a92073a5553f721a8eeb409bf9d5f55b3f18' or
            dn.hashfile(cap)!='f7821d3f9bdac0f47d597d3772c372aaf6a170c497b5a11f674d233e1682d485'):
        raise ValueError('Different R145 surface')
    with np.load(pre) as z:p=[z[k].copy() for k in ('s','position','first','second')];z0=float(z['cap_vertical_translation'])
    with np.load(cap) as z:c=[z[k].copy() for k in ('r','position','first','second')]
    c[1][:,0,2]+=z0
    canonical=CanonicalRadius(p[0][-1]);grid=Grid(a.angles);a.out.mkdir();rows={}
    for name,data,metric,rim in (('cap',c,None,None),('prefix',p,canonical,bind_rim(p,c))):
        row=audit(data,grid,metric,rim);rows[name]=row;dn.dump(a.out/(name+'.json'),row)
    result=dict(regions=rows,global_operator=max(v['operator'] for v in rows.values()),delta=.06906940543198851,
        G=.0023908762500000004,complete_single_state=True,original_profile_sha256=dn.hashfile(Path(__file__).parent/'reach10-m3-profile.json'),
        finite_prefix_sha256=dn.hashfile(pre),finite_cap_sha256=dn.hashfile(cap),
        canonical_length_shift_upper=canonical.shift,canonical_sigma_error=canonical.sigma_error,
        cap_reference='x=r/R, w=W x(15-24x^2+10x^4)',interpolation_acceleration_upper=5.)
    dn.dump(a.out/'return.json',result);print(json.dumps(result),flush=True)


if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__)
    for n in ('prefix','cap','out'):q.add_argument('--'+n,type=Path,required=True)
    q.add_argument('--angles',type=int,default=1024);main(q.parse_args())
