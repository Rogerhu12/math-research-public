"""R891 separating support and regular degree-eight terminal center trim.

All derivative slots are analytic partials at the indicated (u,theta).
The last endpoint uses the regular cubic clock, including its zero height slope.
"""
from r859_material_two_jets_with_variations import Jet, lift, variable
from r888_displaced_oval_and_true_offset_cap import SIX
import numpy as np
from numpy.polynomial import Polynomial, Chebyshev
from r888_displaced_oval_and_true_offset_cap import (
    A,B,SHIFT,ASYM,OFFSET,RISE,RIM,ONSET,END,D0,G_END)
from fractions import Fraction as Fraction

HALF=.62
TOP=HALF+RISE+OFFSET
TAU=.084
ROOT_SEPARATING_RADIUS=.689


def terminal_coefficients():
    a=Fraction(1,3);out=[]
    for j in range(1,9):
        out.append(a);a*= (Fraction(j)-Fraction(1,3))/(j+1)
    return tuple(float(x/sum(out)) for x in out)


TERMINAL_CENTER=terminal_coefficients()


def data(x):
    return np.asarray(x.value if isinstance(x,Jet) else x)


def select(mask,yes,no):
    if isinstance(yes,Jet) or isinstance(no,Jet):
        return lift(yes).where(mask,no)
    return np.where(mask,yes,no)


def trig(x):
    return x.sincos() if isinstance(x,Jet) else (np.sin(x),np.cos(x))


def root(x,p):
    return (x.log()*p).exp() if isinstance(x,Jet) else x**p


SUPPORT={"support":0.,"turn":7/8,"rim":31/32}
WINDOW=3**12/2**8


def label_set(radial,angular,design):
    return ([(kind,i,j,k) for kind in SUPPORT for i in range((radial if kind=="support" else max(0,radial-1))+1)
             for j in range(angular+1) for k in range(1 if j==0 else 2)]
            +[("log_radius",i,0,0) for i in range(design+1)]+[("length",0,0,0)])


def control_polys(count):
    v=Polynomial([0.,1.]);window=64.*(v*(1-v))**3
    # Fourier, radial and length scales have physical units recorded in the source.
    return [window*Chebyshev.basis(i).convert(kind=Polynomial)(2*v-1)
            for i in range(count+1)]


def base_clock(u):
    z=1-u;Q=1+2*u+3*u*u
    t=select(data(u).real<.5,RISE*(u+u**3*(4+u*(-7+3*u))),RISE*(1-z**3*Q))
    a=RISE*z*z*(1+2*u+15*u*u)
    ap=RISE*(-2*z*(1+2*u+15*u*u)+z*z*(2+30*u))
    k=(RISE/END)**(1./3);Q1=2+6*u
    y=k*z*root(Q,1./3)
    yp=k*(-root(Q,1./3)+z*Q1/(3*root(Q,2./3)))
    ypp=k*(-2*Q1/(3*root(Q,2./3))+z*(2/root(Q,2./3)-2*Q1**2/(9*root(Q,5./3))))
    return t,a,ap,y,yp,ypp


def seed(t,a,ap,y,yp,ypp,theta):
    sn,cs=trig(theta);sin3,cos3=trig(3*theta);h=root(A*A*cs*cs+B*B*sn*sn,.5)
    oval=h+SHIFT*cs+ASYM*(cos3-cs)
    ov1=(B*B-A*A)*sn*cs/h-SHIFT*sn+ASYM*(sn-3*sin3)
    radius=A*A*B*B/h**3-8*ASYM*cos3
    onset=data(t).real<ONSET
    x=select(onset,t/ONSET,0.)
    f=select(onset,ONSET**2*x**5*(1-x+2*x*x/7),t*t-ONSET*t+2*ONSET**2/7)/G_END
    ft=select(onset,ONSET*x**4*(5-6*x+2*x*x),2*t-ONSET)/G_END
    ftt=select(onset,2*x**3*(10-15*x+6*x*x),2.)/G_END
    trim=bu=buu=shift=gu=guu=0.
    inside=data(y).real<1.
    if np.any(inside):
        # y=1 has zero trim through the required join orders. The integral
        # knots, independently rounded source height, and other array entries
        # have no role in the branch of a particular physical point.
        Y=select(inside,y,1.);Yp=select(inside,yp,0.);Ypp=select(inside,ypp,0.)
        v=1-Y**3;vy=-3*Y*Y;vyy=-6*Y
        trim=v**3*(1-Y)
        d=3*v*v*vy*(1-Y)-v**3
        dd=(6*v*vy*vy+3*v*v*vyy)*(1-Y)-6*v*v*vy
        bu=d*Yp;buu=dd*Yp**2+d*Ypp
        vu=vy*Yp;vuu=vyy*Yp**2+vy*Ypp
        for j,c in enumerate(TERMINAL_CENTER,1):
            n=j+3
            shift=shift+c*v**n
            gu=gu+c*n*v**(n-1)*vu
            guu=guu+c*(n*(n-1)*v**(n-2)*vu**2+n*v**(n-1)*vuu)
    f1=ft*a;f2=ftt*a*a+ft*ap
    mid=.65+.21*cs;dm=mid-oval
    H=(1-f)*oval+f*mid-.35*trim-.21*shift*cs
    Hs=(1-f)*ov1-.21*(f-shift)*sn
    R=(1-f)*radius+.65*f-.35*trim
    return [H,Hs,R,f1*dm-.35*bu-.21*gu*cs,
            -f1*ov1-.21*(f1-gu)*sn,f2*dm-.35*buu-.21*guu*cs]


class Shape:
    def __init__(self,labs,q):
        self.terms=[(family,i,j,k,val) for (family,i,j,k),val in zip(labs,q,strict=True)
                    if family in SUPPORT and val!=0]
        self.degree=max([i for fam,i,j,k,val in self.terms],default=0)

    def value(self,u,theta):
        t,a,ap,y,yp,ypp=base_clock(u)
        H,Hs,R,w,ws,wp=seed(t,a,ap,y,yp,ypp,theta)
        for fam,i,j,k,val in self.terms:
            start=SUPPORT[fam];width=1.-start
            active=data(u).real>start
            if not np.any(active):continue
            x=select(active,(u-start)/width,0.);y=1.-x
            base=WINDOW*x**4*y**8
            bp=WINDOW*(4*x**3*y**8-8*x**4*y**7)
            bpp=WINDOW*(12*x*x*y**8-64*x**3*y**7+56*x**4*y**6)
            z=2*x-1;v,vp,vpp=1.,0.,0.
            if i:
                old,op,opp=v,vp,vpp
                v,vp,vpp=z,2.,0.
                for step in range(2,i+1):
                    v,vp,vpp,old,op,opp=2*z*v-old,4*v+2*z*vp-op,8*vp+2*z*vpp-opp,v,vp,vpp
            f=base*v;fp=(bp*v+base*vp)/width;fpp=(bpp*v+2*bp*vp+base*vpp)/width**2
            sn,cs=trig(j*theta)
            c=sn if k else cs
            d=j*(cs if k else -sn)
            amp=.10*val
            H=H+amp*f*c;Hs=Hs+amp*f*d;R=R+amp*f*(1-j*j)*c
            w=w+amp*fp*c;ws=ws+amp*fp*d;wp=wp+amp*fpp*c
        l2=a*a+w*w
        if np.min(data(l2).real)<=0 or np.min(data(R).real)<=0:
            raise ValueError("lost support radius or regular cap")
        L=root(l2,.5);sin=w/L;cos=a/L
        bu=(a*wp-w*ap)/l2;bs=a*ws/l2
        b1=L-OFFSET*bu;b2=-OFFSET*bs
        c1=ws;c2=R+OFFSET*cos
        mu=b1*c2-b2*c1
        if np.min(data(mu).real)<=0:raise ValueError("folded physical parallel")
        v,n=trig(theta)
        support=H+OFFSET*cos
        Y=[support*n-Hs*v,support*v+Hs*n,HALF+t-OFFSET*sin]
        return dict(X=Y,p=sin,p_u=cos*bu,L=L,V=root(b1*b1+c1*c1,.5),
                    mu=mu,b1=b1,b2=b2,c1=c1,c2=c2,H=H,rho=R,Z=Y[2],support=support,
                    base_Htt_numerator=a*wp-w*ap,base_height_speed=a)

    def sampled(self,u,theta,six=False):
        """Group true changes of formula, supporting scattered inverse points."""
        uu,aa=np.broadcast_arrays(np.asarray(u,dtype=float),np.asarray(theta,dtype=float))
        form=uu.shape;uu=uu.ravel();aa=aa.ravel()
        # Groups reduce temporary jet storage. Every physical formula chooses
        # its own branch point by point, including in a mixed group.
        tags=np.searchsorted([.02,.5,7/8,31/32,.985],uu,side="right")
        out={}
        for tag in np.unique(tags):
            mask=tags==tag
            x=variable(uu[mask],(1,0,0)) if six else uu[mask]
            z=variable(aa[mask],(0,1,0)) if six else aa[mask]
            f=self.value(x,z)
            for k,v in f.items():
                if k=="X":
                    if six:
                        arr=np.stack([np.stack(np.broadcast_arrays(*[lift(y).at(i,j)+0*aa[mask] for y in v]),axis=-1)
                                      for i,j in SIX],axis=1)
                    else:arr=np.stack(np.broadcast_arrays(*v),axis=-1)
                else:arr=np.broadcast_to(data(v),aa[mask].shape)
                if k not in out:out[k]=np.empty((len(aa),)+arr.shape[1:],dtype=arr.dtype)
                out[k][mask]=arr
        return {k:v.reshape(form+v.shape[1:]) for k,v in out.items()}


def derivative_family(labs,q):
    """One positive radial target on the whole reached interval, with three exact end jets."""
    idx=next(i for i,v in enumerate(labs) if v[0]=="length")
    ell=.811+.27*np.exp(.70*q[idx])
    p=Polynomial([0.,1.]);s=p**3*(10-15*p+6*p*p)
    h1=p**3*(-4+7*p-3*p*p);h2=.5*p**3*(1-p)**2
    logD=np.log(D0)+(np.log(RIM)-np.log(D0))*s-h1*ell/RIM-h2*(ell/RIM)**2
    polys=control_polys(max([i for k,i,j,a in labs if k=="log_radius"],default=0))
    for (family,i,j,k),val in zip(labs,q,strict=True):
        if family=="log_radius":logD=logD+.12*val*polys[i]
    return Target(ell,logD)


class Target:
    def __init__(self,ell,logD):
        self.length=ell;self.polys=(logD,logD.deriv(),logD.deriv(2))

    def values(self,S):
        x=np.asarray(S)/self.length
        # This extension has unit derivative and zero derivatives 2..6 at both joins.
        d=np.where(x.real>1,x-1,np.where(x.real<0,x,0*x))
        outside=(x.real>1)|(x.real<0)
        z=(d/.16)**6
        y=np.where(outside,x-d+d/(1+z)**(1./6),x)
        y1=(1+z)**(-7./6)/self.length
        y2=-7*d**5/.16**6*(1+z)**(-13./6)/self.length**2
        log,a,b=(p(y) for p in self.polys)
        D=np.exp(log);v=a*y1
        return D,D*v,-(v*v+b*y1*y1+a*y2)
