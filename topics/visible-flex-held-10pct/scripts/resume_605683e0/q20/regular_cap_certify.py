"""Enclose the full physical polynomial cap residual and its horizontal development metric at all radii and angles."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

from mpmath import iv
import numpy as np

from regular_cap_darboux import METRIC, R, W

BITS=512
UNIT=1<<BITS
iv.dps=90
def ceildiv(x,n):return -((-x)//n)
def scaled_sqrt(v,n):
    a,d=float(v).as_integer_ratio();z=math.isqrt(n<<(2*BITS));zz=z+(z*z!=n<<(2*BITS))
    lo,hi=sorted((a*z,a*zz));return lo//d,ceildiv(hi,d)
def plus_term(row,i,k,lo,hi):
    a,b=sorted((k*lo,k*hi));row[i][0]+=a;row[i][1]+=b
def jacobi_power(m,j):
    p=m//2;out=[0]*(p+j+2)
    for k in range(j+1):
        A=math.comb(j,k)*math.comb(j+m,j-k)
        for u in range(j-k+1):
            v=A*math.comb(j-k,u)*(-1)**(j-k-u)
            out[p+k+u]+=v;out[p+k+u+1]-=v
    return out
def cheb(power):
    # Exact conversion of s^p=cos^(2p)(phi/2). All output bounds are directed integers.
    D=len(power)-1;low=[0]*(D+1);high=[0]*(D+1)
    for p,(lo,hi) in enumerate(power):
        if not (lo or hi):continue
        for k in range(p+1):
            a=math.comb(2*p,p-k)<<(2*(D-p)+(k!=0))
            low[k]+=lo*a;high[k]+=hi*a
    den=1<<(2*D)
    return [(x//den,ceildiv(y,den)) for x,y in zip(low,high)]
def plane(b,H):
    M,n=b.shape;degree=M-1+n
    centers=np.zeros((3,M,degree+1));errors=np.zeros_like(centers)
    for j in range(M):
        m=2*j;power=[[0,0] for _ in range(degree+1)]
        l,h=scaled_sqrt(H[j],1);plus_term(power,j,1,l,h)
        for k in range(n):
            if not b[j,k]:continue
            l,h=scaled_sqrt(b[j,k],m+2*k+1)
            for u,c in enumerate(jacobi_power(m,k)):
                if c:plus_term(power,u,c,l,h)
        arrays=[[(k*l,k*h) for k,(l,h) in enumerate(power) if k>=1],
                [(k*(k-1)*l,k*(k-1)*h) for k,(l,h) in enumerate(power) if k>=2],
                power[1:] if j else [[0,0]]]
        if j:assert power[0]==[0,0]
        for k,arr in enumerate(arrays):
            for t,(lo,hi) in enumerate(cheb(arr)):
                mid=float(Fraction(lo+hi,2*UNIT));l=np.nextafter(float(Fraction(lo,UNIT)),-np.inf);h=np.nextafter(float(Fraction(hi,UNIT)),np.inf)
                centers[k,j,t]=mid;errors[k,j,t]=np.nextafter(max(mid-l,h-mid),np.inf)
    return centers,errors

def trig(N):
    # N values are exact rational multiples of pi. Every rounded table entry is explicitly checked.
    cos=np.zeros(N);sin=np.zeros(N)
    for j in range(N):
        for dst,fn in [(cos,iv.cos),(sin,iv.sin)]:
            v=fn(iv.pi*(2*j)/N);mid=float(v.mid);gap=max(abs(float(v.a)-mid),abs(float(v.b)-mid))
            # Add directed binary64 endpoint conversion. Trig functions have absolute bound one.
            if gap>2e-16:raise ValueError('Trigonometric table radius')
            dst[j]=mid
    return cos,sin
def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class Box:
    __array_priority__=1000
    def __init__(self,x,y=None):self.l=np.asarray(x,dtype=float);self.h=self.l if y is None else np.asarray(y,dtype=float)
    def __add__(self,v):
        v=box(v);return Box(down(self.l+v.l),up(self.h+v.h))
    __radd__=__add__
    def __neg__(self):return Box(-self.h,-self.l)
    def __sub__(self,v):return self+(-box(v))
    def __rsub__(self,v):return box(v)+(-self)
    def __mul__(self,v):
        v=box(v);a=self.l*v.l;b=self.l*v.h;c=self.h*v.l;d=self.h*v.h
        return Box(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        if v.l.min()<=0:raise ValueError('Nonpositive divisor')
        return self*Box(down(1/v.h),up(1/v.l))
    def sq(self):
        return Box(down(np.maximum(np.maximum(self.l,-self.h),0.)**2),up(np.maximum(abs(self.l),abs(self.h))**2))
def box(x):return x if isinstance(x,Box) else Box(x)

def certificate(field,out,*,radius=R,slope=W,metric_sha=METRIC,expected_field=None):
    R,W=radius,slope
    cfg=hashlib.sha256(field.read_bytes()).hexdigest()
    if expected_field is not None and cfg!=expected_field:raise ValueError('Different supplied physical disk field')
    with np.load(field) as z:
        b=z['b'];H=z['H'];assert z['metric'].item()==metric_sha
        if expected_field is None:assert z['scale'].item()==1. and 'cut' in z
        cut=z['cut'].item() if 'cut' in z else None
    M=len(H)-1;n=b.shape[1];assert b.shape==(M+1,n) and np.isfinite(b).all() and np.isfinite(H).all()
    coef,err=plane(b,H);raddeg=coef.shape[-1]-1;ms=2*np.arange(M+1);N=2048
    c0,s0=trig(N);i=np.arange(N//2+1);j=np.arange(N//4+1);rad=c0[np.outer(i,np.arange(raddeg+1))%N]
    cc=c0[np.outer(ms,j)%N];ss=s0[np.outer(ms,j)%N];margins=[]
    def get(k,mult,sine=False):
        mult=np.broadcast_to(mult,(M+1,))
        # Trig seed radii are at most 4e-16. At most two dense products and one exact integer mode multiplier occur.
        # This budget exceeds the sequential IEEE binary64 gamma_n bound for either dot, including both input conversions.
        mass=np.sum(np.abs(mult[:,None]*coef[k]));ed=np.sum(np.abs(mult[:,None])*err[k])
        slack=up((ed+16*(raddeg+M+20)*np.finfo(float).eps*mass+1e-290)*(1+1e-10))
        v=(rad@coef[k].T)@(mult[:,None]*(ss if sine else cc));margins.append(float(slack))
        return Box(down(v-slack),up(v+slack))
    # s=(1+cos phi)/2 and r=R sqrt(s). Every formula below has a regular physical-axis limit.
    S=(Box(down(c0[i,None]-4e-16),up(c0[i,None]+4e-16))+1)/2
    B=box(W)*(15-10*S+3*S.sq())/8
    wp=box(15)*W*(1-S).sq()/(8*box(R));E=1+S*B.sq()
    gp=get(0,1);G=B+2*gp/R;T=-get(2,ms,True)/R
    uRR=2*(gp+2*S*get(1,1))/(box(R)*R)
    tt=-get(2,ms**2)/(box(R)*R)
    bmix=(get(2,ms,True)-2*get(0,ms,True))/(box(R)*R)
    aN=E*(wp+uRR)-S*B*wp*G
    cN=E*tt+G/R
    ED=E-S*G.sq()-S*E*T.sq()
    F=aN*cN-E.sq()*bmix.sq()-B*wp*ED/R
    def uniform(v,dphi,dtheta):
        # The univariate Bernstein derivative inequality and the nearest grid point give a squared-mesh slack in each coordinate.
        # Sequential minima on each slice also give the claimed two-variable minimum correction.
        e=Fraction(1,2)*((Fraction(22*dphi,7*N))**2+(Fraction(22*dtheta,7*N))**2)
        assert 0<=e<Fraction(1,2)
        ev=up(float(e));lo=float(v.l.min());hi=float(v.h.max());absbound=float(up(max(abs(lo),abs(hi))/down(1-ev)))
        return dict(sample=[lo,hi],absolute=absbound,lower=float(down(lo-up(ev*absbound))),upper=float(up(hi+up(ev*absbound))),
                    degrees=[dphi,dtheta])
    # The polynomial degree in s is bounded by M+n. E=1+sB² has degree five.
    pairdeg=2*raddeg+12;mode=2*M
    fbound=uniform(F,pairdeg,2*mode)
    ddelta=uniform(ED-1,pairdeg,2*mode);Ep=float(up(1+up(W*W)))
    D=float(down(down(1+ddelta['lower'])/Ep));assert D>0
    # Positivity of A=R*cN/B. The shifted polynomial lower bound tightens the most sensitive angular sign.
    apos=uniform(R*cN-.5*B,raddeg+6,mode)
    Bup=float(up(15*W/8));A=float(down(.5+down(apos['lower']/Bup))) if apos['lower']>=0 else float(down(.5+down(apos['lower']/down(W))))
    an=uniform(aN,raddeg+6,mode);cn=uniform(cN,raddeg+6,mode);bn=uniform(bmix,raddeg+6,mode)
    Kformal=float(up(up(max(an['absolute'],cn['absolute'])+bn['absolute'])/down(math.sqrt(D))))
    Kh=float(up(fbound['absolute']/down(D*D)));error=float(up(up(Ep*up(R*R))*Kh/6))
    metric=float(up(3*error+up(error*error)))
    result=dict(field_sha256=cfg,source_cut_sha256=cut,metric_sha256=metric_sha,mode_count=M,radial_count=n,
        grid_size=N,precision_binary_bits=BITS,field_rounding_slacks=margins,continuous_darboux_abs=fbound['absolute'],
        F_numerator=fbound,ED_minus1=ddelta,minimum_D=D,minimum_A=A,A_shift=apos,formal_principal_curvature_ceiling=Kformal,
        horizontal_gauss_curvature_abs=Kh,normalized_angular_development_error=error,
        continuous_developed_metric_operator_error=metric,
        scope='Finite smooth polar height polynomial and its continuous Cartesian radial development. Actual second fundamental form, live shoulder join and all-family nonlocal reach are independent.')
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('field','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--config',type=Path);p.add_argument('--expected-field-sha')
    args=p.parse_args()
    if args.config is None:
        result=certificate(args.field,args.out,expected_field=args.expected_field_sha)
    else:
        from regular_cap_factory import RegularDiskMetric
        if not args.expected_field_sha:raise ValueError('Bind the complete physical field to this metric')
        m=RegularDiskMetric.read(args.config,hashlib.sha256(args.config.read_bytes()).hexdigest())
        result=certificate(args.field,args.out,radius=m.radius,slope=m.slope,metric_sha=m.sha256,expected_field=args.expected_field_sha)
    print(json.dumps(result))
if __name__=='__main__':main()
