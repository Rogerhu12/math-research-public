"""Relative curvature and two radial derivatives of genuine R734 stable traces in the R764 physical collar.

Original homogeneous rays, full-cell matrices and original outward prefixes are read.
Only the partial last interval to an actual new radius is a new scientific propagator.
Input physical radii are exact rationals in the mathematical R764 material.
"""
import os
import hashlib
import json
from pathlib import Path
from fractions import Fraction as F
from r734_true_dyadic_tail import I,ONE,ZERO,monotone_trans,interval_step,matrix_product

B = F(11,50)
L0 = F(1,512)
RIM = {-1:F(3,40),1:B}
RHO = {-1:F(15,44),1:F(1)}


def q(x):
    x = F(x)
    return I(x.numerator)/x.denominator


def matvec(M,v):
    return M[0]*v[0]+M[1]*v[1], M[2]*v[0]+M[3]*v[1]


class Two:
    """Values, first derivatives and ordinary second derivatives with interval coefficients."""
    def __init__(self,v,d=ZERO,dd=ZERO):
        self.v,self.d,self.dd=I(v),I(d),I(dd)

    @staticmethod
    def cast(x):
        return x if isinstance(x,Two) else Two(x)

    def __add__(self,x):
        x=self.cast(x)
        return Two(self.v+x.v,self.d+x.d,self.dd+x.dd)

    __radd__=__add__

    def __neg__(self):
        return Two(-self.v,-self.d,-self.dd)

    def __sub__(self,x):
        return self+(-self.cast(x))

    def __rsub__(self,x):
        return self.cast(x)-self

    def __mul__(self,x):
        x=self.cast(x)
        return Two(self.v*x.v,self.d*x.v+self.v*x.d,self.dd*x.v+2*self.d*x.d+self.v*x.dd)

    __rmul__=__mul__

    def __truediv__(self,x):
        x=self.cast(x)
        return self*Two(1/x.v,-x.d/x.v**2,2*x.d**2/x.v**3-x.dd/x.v**2)

    def __rtruediv__(self,x):
        return self.cast(x)/self

    def pack(self):
        return [a.bounds() for a in (self.v,self.d,self.dd)]


def exp(x):
    v=monotone_trans(x.v,'exp')
    return Two(v,v*x.d,v*(x.dd+x.d*x.d))


def log(x):
    return Two(monotone_trans(x.v,'ln'),x.d/x.v,x.dd/x.v-(x.d/x.v)**2)


def step(t, point):
    if point<=0:return Two(ZERO)
    if point>=1:return Two(ONE)
    return t*t*t*(10+t*(-15+6*t))


def actual_slope(s,x,L):
    rho=q(RHO[s]);X=Two(q(x),-s/rho);t=X/q(L);t0=x/L;delta=L/B
    def one(a,h):
        return step((t-q(a))/q(h),(t0-a)/h)
    H=(1-one(F(1,2)+delta/2,delta/2))/2+one(F(3,4)-delta,2*delta)-one(1-delta,delta/2)/2
    return exp(5*log(X)+H*log(256/(X*X)))/32


def bounds(L):
    d=L/B
    t=[F(1,2),F(1,2)+d/2,F(1,2)+d,F(3,4)-d,F(3,4)+d,1-d,1-d/2,F(1)]
    kind=('seam','change','low','change','high','change','seam')
    return [(l,r,k) for l,r,k in zip(t,t[1:],kind)]


class NativeRows:
    @classmethod
    def from_original_journal(cls,path,once):
        raw=Path(path).read_bytes()
        if (len(raw)!=7643515 or hashlib.sha256(raw).hexdigest()!=
                '4db22d7323c1ba41df6ad28bfb5c8fd5bc1f81f738050b97b6d472c5afccd2cc'):
            raise ValueError('R769 requires the literal 8558-unit original positive-ray journal.')
        fingerprint='49974e9a223b472eae325e552d99c16880a2fb2d4dd98147e04af31141d24eb6'
        saved={}
        for line in raw.splitlines():
            v=json.loads(line)
            if v['scientific_fingerprint']!=fingerprint or v['key'] in saved:
                raise ValueError('Different or duplicated original positive-ray key.')
            saved[v['key']]=v['value']
        if len(saved)!=8558:raise ValueError('Incomplete original positive-ray journal.')
        return cls(saved,once,fingerprint)

    def __init__(self, paid_r734_rows, once, scientific_identity):
        if (os.environ.get('GITHUB_ACTIONS')!='true' or not os.environ.get('GITHUB_RUN_ID','').isdigit()
                or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'):
            raise RuntimeError('R769 native scientific queries require the public research Actions runner.')
        if scientific_identity!='49974e9a223b472eae325e552d99c16880a2fb2d4dd98147e04af31141d24eb6':
            raise ValueError('Expected the original naturally completed R734 homogeneous-line journal.')
        self.original=paid_r734_rows
        self.once=once
        self.amplitudes={}

    def line(self,s,j,n):
        k=f'side{s}_m{j}_n{n}_accepted_line'
        if k not in self.original:
            raise ValueError('This radius needs a new true enclosed line beyond the original journal.')
        row=self.original[k]['data']
        return tuple(I(*z) for z in row['line']),row['depth']

    def matrix(self,key):
        return tuple(I(*v) for v in self.original[key]['data'])

    def amplitude(self,s,j,n):
        if (s,j,n) in self.amplitudes:return self.amplitudes[s,j,n]
        def calc():
            if n==0:
                line,_=self.line(s,j,0)
                return ((q(B)/q(B-s*L0))**(j*j)/line[0]).bounds()
            line,lev=self.line(s,j,n-1);after,_=self.line(s,j,n)
            M=self.matrix(f'side{s}_m{j}_n{n-1}_depth{lev}_complete')
            i=0 if line[0].lo==line[0].hi==1 else 1
            den=matvec((M[3],-M[1],-M[2],M[0]),after)[i]
            return (16*self.amplitude(s,j,n-1)/den).bounds()
        amp=I(*self.once(f'r769_f_at_original_cut_one_{s}_{j}_{n}',calc))
        self.amplitudes[s,j,n]=amp
        return amp

    def sub(self,s,j,n,p,lo,hi,kind,depth=0):
        def calc():
            direct=interval_step(j,q(L0/(2**n)),q(lo),q(hi),kind,s)
            if direct is None:
                if depth>=48:raise ArithmeticError('A new point substep requires additional directed precision.')
                mid=(lo+hi)/2
                # Descending t first crosses the upper half.
                direct=matrix_product(self.sub(s,j,n,p,lo,mid,kind,depth+1),
                                      self.sub(s,j,n,p,mid,hi,kind,depth+1))
            return [x.bounds() for x in direct]
        val=self.once(f'r769_actual_sub_{s}_{j}_{n}_{p}_{lo}_{hi}',calc)
        return tuple(I(*x) for x in val)

    def query(self,s,j,radius):
        if s not in (-1,1) or j not in (2,3):raise ValueError('The four true authenticated R734 ports are required.')
        if isinstance(radius,float):raise ValueError('Specify the declared exact physical radius of the requested representative.')
        r=F(radius);x=s*(RIM[s]-r)/RHO[s]
        if x<0:raise ValueError('Point outside the actual material.')
        if x==0 or x>=L0:
            return dict(u_radial=Two(0).pack(),v_radial=Two(0).pack(),
                        multiplier='c_j and its derivative respectively',normalization='original_cut_f=1',
                        reason='true C2 cap limit' if x==0 else 'actual C2 support cutoff')
        n=0;L=L0
        while x<L/2:n+=1;L/=2
        def calc():
            line,lev=self.line(s,j,n);t=x/L;pieces=bounds(L);count=2**lev
            part=next(i for i,(left,right,_) in enumerate(pieces) if left<=t<=right)
            left,right,kind=pieces[part];width=(right-left)/count
            slot=min(count-1,int((t-left)/width));lo=left+slot*width;hi=lo+width
            Iden=(ONE,ZERO,ZERO,ONE)
            def prefix(p,i):
                if p==len(pieces):return Iden
                return self.matrix(f'side{s}_m{j}_n{n}_depth{lev}_p{p}_i{i}_outward_prefix')
            if t==lo:M=prefix(part,slot)
            else:
                M=prefix(part,slot+1) if slot+1<count else prefix(part+1,0)
                if t<hi:M=matrix_product(self.sub(s,j,n,part,t,hi,kind),M)
            amplitude=self.amplitude(s,j,n)
            bigF,Z=matvec(M,tuple(amplitude*v for v in line))
            rb=q(r/RHO[s]);rr=Two(q(r),ONE);rho=q(RHO[s])
            w=actual_slope(s,x,L)
            k=j*j;f=(rb/q(B))**k*bigF
            jflux=s*(q(B)/rb)**k*q(L)**4*Z/(32*rho)
            offset=jflux/w.v
            fp=k*f/rr.v+offset
            fpp=-w.d/w.v*offset
            ofp=fpp-k*(fp/rr.v-f/rr.v**2)
            fppp=-(w.dd/w.v-(w.d/w.v)**2)*offset-w.d/w.v*ofp
            F0=Two(f,fp,fpp);F1=Two(fp,fpp,fppp)
            m2=1+w*w;m=exp(log(m2)/2)
            # Use the common directed flux for the cancellation-prone VALUE of f'-j² f/r.
            of2=F1-k*F0/rr
            of2=Two(offset,of2.d,of2.dd)
            U=m2*of2/w
            V=m*(of2+(k-1)*F0/rr)/w
            X=Two(q(x),-s/rho)
            edge=1-step((X/q(L0)-q(F(7,8)))*8,(x/L0-F(7,8))*8)
            return dict(u_radial=(edge*U).pack(),v_radial=(edge*V).pack(),cell=n,part=part,
                        normalization='original_cut_f=1',multiplier='c_j and its derivative respectively',
                        physical_radius=str(r),old_depth=lev,body_source='true R764 uncut positive mother slope')
        return self.once(f'r769_actual_relative_CURV_{s}_{j}_{r}',calc)
