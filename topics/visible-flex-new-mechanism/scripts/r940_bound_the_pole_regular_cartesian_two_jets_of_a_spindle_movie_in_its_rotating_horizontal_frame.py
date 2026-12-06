"""Outward spatial and temporal bounds on complete, regular spherical moving frames."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
import numpy as np
from flint import arb
import r939_enclose_the_global_displacement_and_certify_an_antipodal_unmarked_chord_of_each_three_mirror_finite_closed_spindle as cert

A=cert.A
down=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)


class I:
    __array_priority__=1000
    def __init__(self,l,h=None):
        self.l=np.asarray(l,dtype=np.float64)
        self.h=self.l if h is None else np.asarray(h,dtype=np.float64)

    def __neg__(self):return I(-self.h,-self.l)
    def __add__(self,b):
        b=as_i(b)
        return I(down(self.l+b.l),up(self.h+b.h))
    __radd__=__add__
    def __sub__(self,b):return self+-as_i(b)
    def __rsub__(self,b):return as_i(b)+-self
    def __mul__(self,b):
        b=as_i(b);aa=self.l*b.l;ab=self.l*b.h;ba=self.h*b.l;bb=self.h*b.h
        return I(down(np.minimum(np.minimum(aa,ab),np.minimum(ba,bb))),
                 up(np.maximum(np.maximum(aa,ab),np.maximum(ba,bb))))
    __rmul__=__mul__
    def __getitem__(self,ix):return I(self.l[ix],self.h[ix])
    def sq(self):
        lo=np.maximum(0.,np.maximum(self.l,-self.h))
        hi=np.maximum(abs(self.l),abs(self.h))
        return I(np.maximum(0.,down(lo*lo)),up(hi*hi))
    def sqrt(self):
        return I(down(np.sqrt(np.maximum(self.l,0.))),up(np.sqrt(np.maximum(self.h,0.))))
    def hull(self,axis):
        return I(np.min(self.l,axis=axis),np.max(self.h,axis=axis))


def as_i(x):return x if isinstance(x,I) else I(x)


def arb_interval(v):
    return I(cert.lo(v),cert.hi(v))


def from_arb(a):
    flat=np.asarray(a,dtype=object)
    low=np.fromiter((cert.lo(v) for v in flat.flat),float,count=flat.size).reshape(flat.shape)
    high=np.fromiter((cert.hi(v) for v in flat.flat),float,count=flat.size).reshape(flat.shape)
    return I(low,high)


def stack(v,axis=0):
    return I(np.stack([x.l for x in v],axis),np.stack([x.h for x in v],axis))


def halves(v):
    # Split the leading Bernstein index at exactly one half.
    left=[v[0]];right=[v[-1]]
    while v.l.shape[0]>1:
        v=.5*(v[1:]+v[:-1])
        left.append(v[0]);right.append(v[-1])
    return stack(left),stack(right[::-1])


def polynomial_bernstein(x,degree):
    return [sum((x[j]*Q(comb(i,j),comb(degree,j)) for j in range(min(i+1,len(x)))),Q(0)) for i in range(degree+1)]


def time_matrices(nodes):
    # Exact rational map from three stored nodal values to seven Bernstein controls.
    q=list(map(lambda a:Q(float(a)),nodes))
    mats=[]
    for power in (1,2):
        mat=[]
        for i,a in enumerate(q):
            p=[Q(0)]*power+[a**(-power)]
            for j,b in enumerate(q):
                if i==j:continue
                p=[((p[z-2] if 2<=z<len(p)+2 else 0)-b*b*(p[z] if z<len(p) else 0))/(a*a-b*b) for z in range(len(p)+2)]
            mat.append(polynomial_bernstein(p,6))
        mats.append(from_arb([[A(x) for x in v] for v in mat]))
    return mats


def make_time_net(v,mats,powers):
    # v[spatial control, physical node, scalar field].
    a=[]
    for k in range(7):
        r=I(np.zeros((v.l.shape[0],len(powers))))
        for j in range(3):
            weights=I([mats[p].l[j,k] for p in powers],[mats[p].h[j,k] for p in powers])
            r=r+v[:,j,:]*weights
        a.append(r)
    return stack(a,1)


def span_controls(K,C,j,mats,powers):
    a,b=K[j:j+2];row=np.stack([cert.blossom(K,C,j,[a]*(5-i)+[b]*i) for i in range(6)])
    diff=(row[1:]-row[:-1])*A(5/(b-a))
    dd=(diff[1:]-diff[:-1])*A(4/(b-a))
    return tuple(make_time_net(from_arb(v),mats,powers) for v in (row,diff,dd))


@lru_cache(None)
def angles(N):
    trig=[]
    for n in range(0,13,2):
        a=[(arb.pi()*n*j/(2*N)).union(arb.pi()*n*(j+1)/(2*N)) for j in range(N)]
        trig.append((from_arb([x.cos() for x in a]),from_arb([x.sin() for x in a])))
    return trig


def split_time(v,level):
    rows=[v]
    for _ in range(level):rows=[s for p in rows for s in halves(p)]
    return stack([r.hull(0) for r in rows])


def restrict_bezier(c,l,h):
    # Univariate blossom at the interval endpoints. Both endpoints may be
    # enclosed Arb numbers; each individual blossom is multi-affine.
    n=len(c)-1
    controls=[]
    for k in range(n+1):
        row=list(c)
        for x in [l]*(n-k)+[h]*k:
            row=[a+x*(b-a) for a,b in zip(row,row[1:])]
        controls.append(row[0])
    return cert.hull(controls)


def deriv(c,width):
    return [(len(c)-1)*(b-a)/width for a,b in zip(c,c[1:])]


class Profile:
    def __init__(self,cfg):
        p=lambda name:A(Q(float(cfg[name])))
        self.x=x=p('seam');self.tau=tau=p('tau');self.lam=lam=p('aspect')
        # Include the printed decimal parameters as well as their nearest binary expressions.
        def both(x):
            return A(Q(str(x))).union(A(Q(float(x))))
        self.x=x=both(cfg['seam']);self.tau=tau=both(cfg['tau']);self.lam=lam=both(cfg['aspect'])
        self.c=c=(1+(lam*tau)**2)*x
        self.S=S=tau*(1+(1+(lam*tau)**2)*x*x).sqrt()
        self.H=H=lam*S;self.top=T=c+H
        self.left=l=x-both(.018);self.rim=r=x+both(.018);self.right=c+both(.68)*H
        self.bulge=both(cfg['bulge']);self.skew=both(cfg['skew'])
        L=r-l
        a,ap,app=self.hyp(l);b,bp,bpp=self.ell(r)
        self.join=[a,a+L*ap/5,a+2*L*ap/5+L**2*app/20,
                   b-2*L*bp/5+L**2*bpp/20,b-L*bp/5,b]
        # The univariate bump is 64/12 t^3(1-t)^3(1+skew(2t-1)).
        c0=[0,0,0,1,-3,3,-1]
        self.bump=[]
        coeff=[(1-self.skew)*(c0[j] if j<len(c0) else 0)+2*self.skew*(c0[j-1] if 1<=j<=len(c0) else 0) for j in range(8)]
        self.bump=[sum((coeff[j]*A(Q(comb(i,j),comb(7,j))) for j in range(i+1)),arb(0))*64/12 for i in range(8)]

    def hyp(self,z):
        r=(1+z*z).sqrt()
        return self.tau*r,self.tau*z/r,self.tau/r**3

    def ell(self,z):
        r=((self.top-z)*(self.H+z-self.c)).sqrt()/self.lam
        return r,(self.c-z)/(self.lam**2*r),-self.S**2/(self.lam**2*r**3)

    def polynomial_jet(self,c,z0,z1,scale):
        rows=[]
        for degree in range(3):
            rows.append(restrict_bezier(c,z0,z1))
            if degree<2:c=deriv(c,scale)
        return rows

    def radial(self,a,b):
        # The true profile joins need not coincide with a rounded spline knot.
        # Evaluate each intersected physical piece, then take the union.
        ta=A(a).sqrt();tb=A(b).sqrt();z0=self.top*ta;z1=self.top*tb
        cuts=[arb(0),self.left,self.rim,self.right,self.top];rows=[]
        for i,(l,h) in enumerate(zip(cuts,cuts[1:])):
            if z1<l or h<z0:continue
            zl=max(z0.lower(),l.lower());zh=min(z1.upper(),h.upper())
            z=zl.union(zh);t=z/self.top
            if i==3:
                v=self.top*(self.H+self.top*t-self.c)/(self.lam**2*(1+t))
                vt=2*self.top*self.c/(self.lam**2*(1+t)**2)
                vtt=-2*vt/(1+t)
                A0=v.sqrt();A1=vt/(2*A0);A2=vtt/(2*A0)-vt**2/(4*A0**3)
            else:
                if i==0:R,D,DD=self.hyp(z)
                else:
                    scale=h-l
                    h0=(zl-l)/scale;h1=(zh-l)/scale
                    if i==1:R,D,DD=self.polynomial_jet(self.join,h0,h1,scale)
                    else:
                        E=self.ell(z);J=self.polynomial_jet(self.bump,h0,h1,scale)
                        R,D,DD=[u+self.bulge*scale**2*v for u,v in zip(E,J)]
                w=(1-t*t).sqrt();D=D*self.top;DD=DD*self.top**2
                A0=R/w;A1=D/w+t*R/w**3
                A2=DD/w+2*t*D/w**3+R/w**3+3*t*t*R/w**5
            rows.append([A0,A1,A2])
        if not rows:raise ValueError('uncovered reference profile interval')
        return tuple(arb_interval(cert.hull(col)) for col in zip(*rows))


def coefficients(m,c,t,W):
    a,d,dd=c
    # Position, unit meridian, unit azimuth, and the three round-covariant
    # Hessians. The polar factor w^(m-2) is used only when m >= 2.
    u=W[m]*a
    ux=W[m+1]*d
    uy=I(0)
    uxx=W[m+2]*dd-(2*m+1)*t*W[m]*d-m*u
    uxy=I(0)
    uyy=-t*W[m]*d-m*u
    if m:
        p=W[m-1]*a
        ux=ux-m*t*p;uy=m*p;uxy=m*W[m]*d
    if m>=2:
        h=m*(m-1)*W[m-2]*a
        uxx=uxx+t.sq()*h;uxy=uxy-t*h;uyy=uyy-h
    return (u,ux,uy,uxx,uxy,uyy)
