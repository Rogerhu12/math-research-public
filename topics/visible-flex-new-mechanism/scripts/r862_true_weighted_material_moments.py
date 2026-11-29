"""R862. Full spatial radial basis with the real R860 positive material in both moments.

All defining coefficients are exact real integrals. The callable returns nested
interval observations of this same basis; it never defines a new field by independently
rounding the two endpoint moment constraints. Multiplication of each final row by
the fixed inverse cut slope conditions the units without altering the space.
"""
from fractions import Fraction as Q
from math import comb
import numpy as np

from r860_whole_positive_outer_collar import (CUT, add, prod, scalar, pack, pack_interval,
                                               unpack, phase, raw, shoulders)
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r851_native_paid_book import plain,sha


def point(q):
    return (q,q)


def minus(a,b):
    return add(a,scalar(-1,b))


def divide(a,b):
    if b[0]<=0<=b[1]:
        raise ArithmeticError('true included determinant still crosses zero; refine its source cells')
    return prod(a,(1/b[1],1/b[0]))


def mul_poly(p,q):
    out=[Q(0)]*(len(p)+len(q)-1)
    for j,x in enumerate(p):
        for k,y in enumerate(q):
            out[j+k]+=x*y
    return out


def sum_poly(p,q):
    return [(p[k] if k<len(p) else 0)+(q[k] if k<len(q) else 0)
            for k in range(max(len(p),len(q)))]


def lin_sub(p,a,b):
    q=[Q(0)]
    for x in reversed(p):
        q=mul_poly(q,[a,b]);q[0]+=x
    while len(q)>1 and not q[-1]:
        q.pop()
    return q


def antideriv(p,x):
    q=Q(0)
    for j in range(len(p)-1,-1,-1):
        q=p[j]/Q(j+1)+x*q
    return x*q


def val(p,x):
    a=Q(0)
    for c in reversed(p):
        a=c+x*a
    return a


def combine(poly,mom):
    v=point(Q(0))
    for c,m in zip(poly,mom,strict=True):
        v=add(v,scalar(c,m))
    return v


def cheb(n):
    p,q=[Q(1)],[Q(-1),Q(2)]
    for _ in range(n):
        p,q=q,sum_poly(mul_poly(q,[-2,4]),[-v for v in p])
    return p


class MaterialMoments:
    """J[k] = integral of (d/CUT)^k W(d) dd for all k through n+2."""
    def __init__(self,book,collar,n):
        if n<2 or n>32:
            raise ValueError('finite spatial order outside 2..32')
        self.book,self.c,self.n=book,collar,n
        self.key=['r862_real_W_projected_Cartesian_moments_v1',collar.key,n]
        self.u=Q.from_float(float(T0))
        self.h=1-self.u
        # Polynomials in d on the terminal bumper and the cut slope transition.
        q=[-collar.d0/(CUT-collar.d0),1/(CUT-collar.d0)]
        self.bump=lin_sub([0,0,0,1,-2,1],*q)
        xi=[1-CUT/collar.h,1/collar.h]
        self.end=mul_poly(lin_sub([0,0,0,10,-15,6],*xi),
                          [collar.v-CUT*collar.v1,collar.v1])
        self._cache={};self._tails={}
        self.total=self.tail_t(Q(1),self.n+1)
        self.polys=[cheb(k) for k in range(2,n+1)]
        def build():
            M=self.total
            # Positive determinant also has a lower bound using the analytic
            # inner interval t in [0,T0] with b(t)=t*v.
            det=minus(prod(M[0],M[2]),prod(M[1],M[1]))
            floor=collar.v**2*self.u**6/72
            det=(max(det[0],floor),det[1])
            if det[0]>det[1]:
                raise ArithmeticError('analytic inner covariance conflicts with its actual enclosure')
            rows=[]
            for cp in self.polys:
                z=combine(cp,M[:len(cp)])
                j=combine(cp,M[1:len(cp)+1])
                a=divide(minus(prod(M[2],z),prod(M[1],j)),det)
                b=divide(minus(prod(M[0],j),prod(M[1],z)),det)
                rows.append([pack_interval(a),pack_interval(b)])
            return dict(total=[pack_interval(v) for v in M],moment_gram_determinant=pack_interval(det),
                        projected=rows,inner_analytic_lower=pack(floor))
        receipt=book.unit('r862_two_actual_weighted_moments_and_all_projected_radial_modes',self.key,build)
        self.coeff=[(unpack(a),unpack(b)) for a,b in receipt['projected']]

    def exists(self,kind,key):
        name=kind+'-'+sha(plain([self.book.ident,kind,key]).encode())+'.npz'
        return name in self.book.index or name in self.book.closed_domain or (self.book.bin/name).is_file()

    def original_cell(self,i,hi):
        c=self.c;L=CUT/(1<<i)
        kmax=self.n+2
        intervals={L/2,hi}
        for a,width,_ in shoulders(L):
            for s in (L*a,L*(a+width)):
                if L/2<s<hi:
                    intervals.add(s)
        def make():
            out=[point(Q(0)) for _ in range(kmax+1)]
            mass_kind='r860_complete_true_positive_mother_cell_mass'
            mass_key=c.key+[i,pack(hi),pack(c.d0)]
            inherited=c.book.original.row(mass_kind,mass_key) is not None
            newly_saved=self.exists('r862_additional_original_material_query',[mass_kind,mass_key])
            first=0
            if inherited or newly_saved:
                out[0]=c.cell(i,hi)
                first=1
            nodes=sorted(intervals)
            for a,b in zip(nodes,nodes[1:]):
                h=(b-a)/c.sub
                for k in range(c.sub):
                    x,y=a+k*h,a+(k+1)*h
                    hx,hy=phase(x,L)[0],phase(y,L)[0]
                    lo=h*c.chi(y)*raw(x,min(hx,hy),c.bits)[0]
                    top=h*c.chi(x)*raw(y,max(hx,hy),c.bits)[1]
                    if first:
                        lo*=x/CUT;top*=y/CUT
                    for j in range(first,kmax+1):
                        out[j]=add(out[j],(lo,top))
                        lo*=x/CUT;top*=y/CUT
            return [pack_interval(v) for v in out]
        return [unpack(v) for v in self.book.unit('r862_true_native_weighted_dyadic_cell',
                         self.key+[i,pack(hi)],make)]

    def primitive(self,d):
        if d in self._cache:
            return self._cache[d]
        c=self.c;kmax=self.n+2
        kind='r862_true_positive_collar_polynomial_moments';key=self.key+[pack(d)]
        if self.exists(kind,key):
            v=[unpack(z) for z in self.book.unit(kind,key,None)]
            self._cache[d]=v
            return v
        u=min(d,2*c.d0)
        until=CUT/(1<<(c.first+c.depth))
        rem=min(u,until)
        base=[(Q(0),2*rem**4*(rem/CUT)**k) for k in range(kmax+1)]
        for n in range(c.first,c.first+c.depth):
            L=CUT/(1<<n)
            if u>L/2:
                row=self.original_cell(n,min(u,L))
                base=[add(a,b) for a,b in zip(base,row,strict=True)]
        def make():
            out=[]
            for k,raw_value in enumerate(base):
                val0=raw_value
                for lower,poly,mult in ((c.d0,self.bump,c.coeff),(CUT-c.h,self.end,point(Q(1)))):
                    if d>lower:
                        p=[Q(0)]*k+poly
                        integral=(antideriv(p,d)-antideriv(p,lower))/CUT**k
                        val0=add(val0,scalar(integral,mult))
                out.append(val0)
            if d==CUT:
                if not out[0][0]<=c.M<=out[0][1]:
                    raise ArithmeticError('true common mother mass outside the computed higher-moment table')
                out[0]=point(c.M)
            return [pack_interval(z) for z in out]
        v=[unpack(z) for z in self.book.unit(kind,key,make)]
        self._cache[d]=v
        return v

    def tail_t(self,rem,kmax):
        # Here rem is 1-t. Result[k]=integral from t to 1 of x^k b(x) dx.
        t=1-rem
        if not 0<=t<=1 or not 0<=kmax<=self.n+1:
            raise ValueError('true radial moment query outside its declared domain')
        d=CUT*min(rem,self.h)/self.h
        kind='r862_stable_tail_material_radial_moments';key=self.key+[pack(t),kmax]
        if (t,kmax) in self._tails:
            return self._tails[t,kmax]
        if self.exists(kind,key):
            self._tails[t,kmax]=[unpack(z) for z in self.book.unit(kind,key,None)]
            return self._tails[t,kmax]
        p=self.primitive(d)
        def make():
            out=[]
            for k in range(kmax+1):
                # d/CUT=y, t=1-h*y; the extra factor t is part of b.
                poly=[Q(comb(k+1,j))*(-self.h)**j for j in range(k+2)]
                if len(poly)>len(p):
                    # Only the highest total moment is unused by the basis; reject
                    # an attempt to obtain a fictitious zero highest coefficient.
                    raise ValueError('source moment table lacks required polynomial order')
                z=scalar(self.h/CUT,combine(poly,p[:len(poly)]))
                if t<self.u:
                    z=add(z,point(self.c.v*(self.u**(k+2)-t**(k+2))/(k+2)))
                out.append(z)
            return [pack_interval(q) for q in out]

        self._tails[t,kmax]=[unpack(q) for q in self.book.unit(kind,key,make)]
        return self._tails[t,kmax]

    def point_b(self,t):
        if t<=self.u:
            return point(t*self.c.v)
        d=CUT*(1-t)/self.h
        if d==0:
            return point(Q(0))
        c=self.c
        if d==CUT:
            return point(t*c.v)
        w=point(Q(0))
        if d<2*c.d0:
            # Read the same true exponent, without filling the whole deep
            # tail with an endpoint sample. It is not a height-primitive read.
            from r860_whole_positive_outer_collar import leaf_index
            L=CUT/(1<<leaf_index(d))
            w=scalar(c.chi(d),raw(d,phase(d,L)[0],c.bits))
        if d>c.d0:
            w=add(w,scalar(val(self.bump,d),c.coeff))
        if d>CUT-c.h:
            w=add(w,point(val(self.end,d)))
        return scalar(t,w)

    def rows(self,t):
        t=Q(t)
        if not 0<=t<=1:
            raise ValueError('outside whole marked radial annulus')
        if t in (0,1):
            return [[point(Q(0))]*3 for _ in self.polys]
        tail=self.tail_t(1-t,self.n+1)
        b=self.point_b(t)
        result=[]
        for p,(c0,c1) in zip(self.polys,self.coeff,strict=True):
            def projected(k):
                v=combine(p,tail[k:k+len(p)])
                return minus(minus(v,prod(c0,tail[k])),prod(c1,tail[k+1]))
            u0,u1=projected(0),projected(1)
            z=minus(u1,scalar(t,u0))
            dz=scalar(-1,u0)
            ddz=prod(b,minus(minus(point(val(p,t)),c0),scalar(t,c1)))
            result.append([scalar(1/self.c.v,x) for x in (z,dz,ddz)])
        return result

    def observed(self,t):
        radii=np.asarray(t,dtype=np.float64)
        key=self.key+[[float(x).hex() for x in radii]]
        # Resolve physical data before committing the derived observation, so
        # nested book entries retain their independent scientific identities.
        kind='r862_same_material_all_radial_value_first_second_enclosures'
        if self.exists(kind,key):
            return self.book.unit(kind,key,None)
        for x in radii:
            xx=Q.from_float(float(x))
            if xx not in (0,1):
                self.tail_t(1-xx,self.n+1)
        def make():
            intervals=[self.rows(Q.from_float(float(x))) for x in radii]
            numeric=np.zeros((len(self.polys),3,len(radii)))
            err=np.zeros_like(numeric)
            for k,block in enumerate(intervals):
                for i,row in enumerate(block):
                    for j,(a,b) in enumerate(row):
                        z=float((a+b)/2);q=Q.from_float(z)
                        numeric[i,j,k]=z;err[i,j,k]=np.nextafter(float(max(q-a,b-q)),np.inf)
            return dict(radial=numeric,absolute_error=err,parameters='all_shifted_Chebyshev_free_beyond_two_moments',
                        conditioning='common fixed inverse of the actual mother cut slope')
        return self.book.unit(kind,key,make)
