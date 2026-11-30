"""Enclose the complete Cartesian sphere in radial Bernstein and angular Fourier boxes."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
import numpy as np

import reach10_m3_native_dn as dn
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'q20'))
from regular_cap_certify import Box,box,down,up,trig

EPS=np.finfo(float).eps
TINY=1e-280


class Coeff:
    """Each real or complex center has an absolute complex-modulus error bound."""
    def __init__(self,c,e=0):
        self.c=np.asarray(c);self.e=np.broadcast_to(e,self.c.shape)
    def __getitem__(self,key):return Coeff(self.c[key],self.e[key])
    def __add__(self,other):
        z=self.c+other.c
        return Coeff(z,up((self.e+other.e+8*EPS*(abs(self.c)+abs(other.c))+TINY)*(1+16*EPS)))
    def __sub__(self,other):return self+Coeff(-other.c,other.e)
    def scale(self,a):
        # Scalar factors are integers or ratios/products with <=12 elementary
        # operations on exact binary inputs and nonnegative Bernstein weights.
        # An absolute relative radius 64 eps covers those computations as well.
        z=self.c*a
        return Coeff(z,up((self.e*abs(a)+80*EPS*abs(self.c)*abs(a)+TINY)*(1+16*EPS)))


def stack(rows):
    return Coeff(np.stack([v.c for v in rows]),np.stack([v.e for v in rows]))


def angular(A,order):
    m=np.arange(A.c.shape[1])
    return A.scale((1j*m[None,:,None])**order)


def mul_r(A,a,b):
    d=len(A.c)-1;out=[]
    for k in range(d+2):
        terms=[]
        if k<=d:terms.append(A[k].scale(a*(d+1-k)/(d+1)))
        if k>0:terms.append(A[k-1].scale(b*k/(d+1)))
        out.append(terms[0] if len(terms)==1 else terms[0]+terms[1])
    return stack(out)


def over_radius(A,a,b,p):
    # P/r^p has the convex hull of ratios of equally elevated Bernstein controls
    # because all nonzero denominator controls are positive.
    d=len(A.c)-1
    k=np.arange(d+1,dtype=float);first=p if a==0 else 0
    if p==1:D=((d-k)*a+k*b)/d
    else:D=((d-k)*(d-k-1)*a*a+2*k*(d-k)*a*b+k*(k-1)*b*b)/(d*(d-1))
    if np.any(D[first:]<=0):raise ValueError('Nonpositive polar Bernstein denominator')
    return A[first:].scale((1/D[first:])[:,None,None])


def controls(data,i,polar,endpoint):
    knots,pos,d1,d2=data;a,b=knots[i:i+2];h=b-a
    P,Q,V,W,S,T=(Coeff(q) for q in (pos[i],pos[i+1],d1[i],d1[i+1],d2[i],d2[i+1]))
    if isinstance(endpoint,dict):
        if i==0 and 'left' in endpoint:
            error=endpoint['left'];P=Coeff(P.c,error[0]);V=Coeff(V.c,error[1]);S=Coeff(S.c,error[2])
        endpoint=endpoint.get('right')
    if endpoint is not None and i==len(knots)-2:
        Q=Coeff(Q.c,endpoint[0]);W=Coeff(W.c,endpoint[1]);T=Coeff(T.c,endpoint[2])
    C=stack((P,P+V.scale(h/5),P+V.scale(2*h/5)+S.scale(h*h/20),
             Q-W.scale(2*h/5)+T.scale(h*h/20),Q-W.scale(h/5),Q))
    U=stack((V,V+S.scale(h/4),(Q-P).scale(5/h)-(W+V).scale(2)+(T-S).scale(h/4),
             W-T.scale(h/4),W))
    UU=stack((S,(U[2]-U[1]).scale(4/h),(U[3]-U[2]).scale(4/h),T))
    Ct=angular(C,1);Ctt=angular(C,2);Ut=angular(U,1)
    if polar:
        Vt=over_radius(Ct,a,b,1)
        UV=over_radius(mul_r(Ut,a,b)-Ct,a,b,2)
        VV=over_radius(Ctt+mul_r(U,a,b),a,b,2)
    else:Vt,UV,VV=Ct,Ut,Ctt
    return (C,U,Vt,UU,UV,VV)


class Circle:
    def __init__(self,N,M):
        c,s=trig(N);self.m=np.arange(-M,M+1)
        self.span=up(22/(7*N))
        grid=np.arange(N)
        self.co=[]
        for powers in (self.m-1,self.m):
            index=powers[:,None]*grid%N
            self.co.append(c[index]+1j*s[index])
    def bound(self,Q):
        # Use the horizontal radial/tangential frame e^{-i theta}(Xx+iXy).
        # Multiplying by this rotation does not change any scalar geometric test.
        # The ordered complex dot has <= 8(2M+1) real operations; table entries
        # are checked within 4e-16 in q20/regular_cap_certify.trig.
        full=np.concatenate((Q.c[:,:0:-1].conj(),Q.c),axis=1)
        err=np.concatenate((Q.e[:,:0:-1],Q.e),axis=1)
        xy=full[:,:,0]+1j*full[:,:,1];z=full[:,:,2]
        ae=err[:,:,0]+err[:,:,1]+8*EPS*(abs(full[:,:,0])+abs(full[:,:,1]))
        result=[]
        for j,(arr,rad,powers) in enumerate(((xy,ae,self.m-1),(z,err[:,:,2],self.m))):
            val=arr@self.co[j];dv=(arr*(1j*powers))@self.co[j]
            mass=abs(arr);L=mass.sum(axis=1)[:,None];L1=(mass*abs(powers)).sum(axis=1)[:,None]
            L2=(mass*powers**2).sum(axis=1)[:,None]
            rounding=16*(len(self.m)+12)*EPS
            budget=(rad.sum(axis=1)[:,None]+rounding*L+
                    self.span*(abs(dv)+rounding*L1)+.5*self.span**2*L2+TINY)*(1+2e-11)
            for value in ([val.real,val.imag] if j==0 else [val.real]):
                result.append(Box(down(np.min(value-budget,axis=0)),up(np.max(value+budget,axis=0))))
        return result


def dot(v,w):return sum((a*b for a,b in zip(v,w)),box(0.))
def length2(v):return sum((a.sq() for a in v),box(0.))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def geometries(a,polar,angles,endpoint=None):
    circ=Circle(angles,a[1].shape[1]-1);minima=np.full(5,np.inf);maxR2=0.;worst=[None]*5
    for i in range(len(a[0])-1):
        X,U,V,UU,UV,VV=map(circ.bound,controls(a,i,polar,endpoint))
        n=cross(U,V) if polar else cross(V,U)
        norm2=length2(n);norm=Box(down(np.sqrt(norm2.l)),up(np.sqrt(norm2.h)))
        if np.min(norm.l)<=0:raise ValueError('Singular normal enclosure')
        e,f,g=length2(U),dot(U,V),length2(V)
        L,M,B=(dot(n,w)/norm for w in (UU,UV,VV))
        support=dot(n,X)/norm
        gates=[support.l]
        # Positive definiteness of (7/2)g ± II bounds both signed principal curvatures.
        for sign in (-1,1):
            aa=3.5*e+sign*L;bb=3.5*g+sign*B;ab=3.5*f+sign*M
            gates.extend([aa.l,(aa*bb-ab.sq()).l])
        for j,v in enumerate(gates):
            if v.min()<minima[j]:minima[j]=float(v.min());worst[j]=[i,int(np.argmin(v))]
        maxR2=max(maxR2,float(length2(X).h.max()))
        if i%384==0:print(json.dumps(dict(event='radial_progress',polar=polar,cell=i,minima=minima.tolist(),radius2=maxR2)),flush=True)
    return dict(support_lower=minima[0],minus_first=minima[1],minus_det=minima[2],
            plus_first=minima[3],plus_det=minima[4],worst=worst,radius2_upper=maxR2,
            angular_intervals=angles,radial_cells=len(a[0])-1)


def bind_rim(prefix,cap):
    """Enclose the exact common arclength jets in the final prefix Bernstein cell."""
    r,w=Q.from_float(.3),Q.from_float(.04);E=1+w*w
    rs2=1/E;rss=7*w*w/(r*E*E)
    rn=-1/np.sqrt(float(E))
    lo=hi=rn
    while Q.from_float(float(lo))**2<rs2:lo=down(lo)
    while Q.from_float(float(hi))**2>rs2:hi=up(hi)
    rslo,rshi=Q.from_float(float(down(lo))),Q.from_float(float(up(hi)))
    if not (rslo<rshi<0 and rslo**2>=rs2>=rshi**2):raise ValueError('Radical isolation failed')
    errors=[np.zeros_like(row[-1].real) for row in prefix[1:]]
    for ix in np.ndindex(errors[0].shape):
        for component in ('real','imag'):
            old=[Q.from_float(float(getattr(row[-1][ix],component))) for row in prefix[1:]]
            X,V,A=[Q.from_float(float(getattr(row[-1][ix],component))) for row in cap[1:]]
            limits=[(X,X),(V*rslo,V*rshi),(A*rs2+V*rss,A*rs2+V*rss)]
            for e,v,(l,h) in zip(errors,old,limits):
                e[ix]=up(e[ix]+up(float(max(abs(v-l),abs(v-h)))))
    if max(e.max() for e in errors)>5e-13:raise ValueError('Different physical rim')
    if (np.any(prefix[1][0,:,2]) or np.any(prefix[2][0,:,:2]) or np.any(prefix[3][0,:,2])):
        raise ValueError('The exact equatorial reflection parity is absent')
    return errors


def main(a):
    pre=dn.unique(a.prefix,'prefix-cartesian-quintic.npz');cap=dn.unique(a.cap,'polar-quintic.npz')
    if (dn.hashfile(pre)!='c0f43e30869f7e050c321752a117a92073a5553f721a8eeb409bf9d5f55b3f18'
            or dn.hashfile(cap)!='f7821d3f9bdac0f47d597d3772c372aaf6a170c497b5a11f674d233e1682d485'):
        raise ValueError('Different physical Cartesian sphere')
    with np.load(pre) as z:
        p=[z[k].copy() for k in ('s','position','first','second')];z0=float(z['cap_vertical_translation'])
    with np.load(cap) as z:c=[z[k].copy() for k in ('r','position','first','second')]
    c[1][:,0,2]+=z0
    if (np.any(c[1][0,1:]) or np.any(c[2][0,0,:]) or np.any(c[2][0,2:]) or
            np.any(c[2][0,:,2]) or np.any(c[3][0,1:]) or np.any(c[3][0,0,:2]) or
            c[2][0,1,1]!=-1j*c[2][0,1,0]):
        raise ValueError('The exact Cartesian pole two-jet does not cancel the formal singular terms')
    endpoint=bind_rim(p,c)
    a.out.mkdir()
    rows={}
    for name,data,polar in [('prefix',p,False),('cap',c,True)]:
        rows[name]=geometries(data,polar,a.angles,None if polar else endpoint)
        dn.dump(a.out/(name+'.json'),rows[name]);print(json.dumps({name:rows[name]}),flush=True)
    passed=all(z['support_lower']>2/7+1e-12 and z['radius2_upper']<(10/7)**2-1e-12 and
                  min(z[k] for k in ('minus_first','minus_det','plus_first','plus_det'))>0 for z in rows.values())
    out=dict(physical_prefix_sha=dn.hashfile(pre),physical_cap_sha=dn.hashfile(cap),passed=passed,
             exact_rim_coefficient_roundoff_enclosure=[float(e.max()) for e in endpoint],
             R23_reach_lower='2/7' if passed else None,diameter_upper='20/7' if passed else None,
             G=.0023908762500000004,delta=.06906940543198851,
             completed_family=False,all_point_pairs_covered_by_positive_normal_layers=passed,regions=rows)
    dn.dump(a.out/'return.json',out);print(json.dumps(out),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('prefix','cap','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--angles',type=int,default=128);main(p.parse_args())
