"""The scaled turning-angle plateau and one fixed rotating patch on the selected meridian."""
from functools import lru_cache
from fractions import Fraction
from types import SimpleNamespace
import numpy as np
from scipy.special import expit, roots_legendre

import r938_project_registered_bridge_tangents_and_covariant_accelerations_into_one_physical_Cartesian_field as forms
import r938_develop_one_fixed_dirichlet_family_and_reclamp_the_five_returned_spheres as family

half=np.pi/2
star=.36+.64*np.pi/.21
orders=forms.orders

class Plateau:
    """The centered support oval, evaluated in unscaled original angular-material labels."""
    def __init__(self,order=48):
        self.R=2.56/np.pi
        self.breaks=np.array([0,half-.12,half-.09,half])
        z,w=roots_legendre(order);self.z=(z+1)/2;self.w=w/2
        vals=np.array([self.partial(a,b) for a,b in zip(self.breaks[:-1],self.breaks[1:],strict=True)])
        self.prefix=np.vstack((np.zeros(3),np.cumsum(vals,axis=0)))
        if abs(self.prefix[-1,0]-half)>1e-12:raise ArithmeticError('Independent quadrant length')
        self.A,self.B=self.prefix[-1,1:]
        # The last cut really is a quarter circumference, as required by endpoint_tables.
        ut=self.integrals(np.linspace(self.breaks[1],self.breaks[2],19))[:,0]
        self.cuts=self.R*np.unique(np.r_[0,ut,half-np.linspace(.81,.86,9),half]);self.cuts[-1]=self.R*half

    @staticmethod
    def rho(th):
        t=np.clip((half-th-.09)/.03,0.,1.)
        # At the endpoints the limiting values are exact.
        z=np.clip(t,1e-14,1-1e-14)
        bump=np.where(t<=0,1.,np.where(t>=1,0.,expit(1/z-1/(1-z))))
        return .36+(star-.36)*bump

    def partial(self,a,b):
        a,b=np.broadcast_arrays(a,b);q=a[...,None]+(b-a)[...,None]*self.z
        w=self.w*(b-a)[...,None]*self.rho(q)
        return np.stack((w.sum(-1),(w*np.sin(q)).sum(-1),(w*np.cos(q)).sum(-1)),axis=-1)

    def integrals(self,theta):
        idx=np.clip(np.searchsorted(self.breaks,theta,side='right')-1,0,2)
        return self.prefix[idx]+self.partial(self.breaks[idx],theta)

    @lru_cache(maxsize=32)
    def sampled(self,labels):
        u=np.asarray(labels);f=np.arctan2(abs(np.sin(u)),abs(np.cos(u)))
        lo=np.zeros_like(f);hi=np.full_like(f,half)
        for _ in range(54):
            mid=(lo+hi)/2;left=self.integrals(mid)[:,0]<f
            lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
        th=(lo+hi)/2
        # Use the exact closed form throughout the interval of the true circular arc.
        on=f>=half-.09*star;th=np.where(on,half+(f-half)/star,th)
        P=self.integrals(th);x=self.A-P[:,1];y=P[:,2]
        x=np.where(on,star*np.cos(th),x);y=np.where(on,self.B+star*(np.sin(th)-1),y)
        cx=np.where(np.cos(u)>=0,1.,-1.);cy=np.where(np.sin(u)>=0,1.,-1.)
        alpha=np.arctan2(cy*np.sin(th),cx*np.cos(th))
        xy=self.R*np.column_stack((cx*x,cy*y))
        return alpha,xy,1/(self.R*self.rho(th))

    def material(self,u):return self.sampled(tuple(np.asarray(u,dtype=float)))


def bump(t):
    z=np.clip(t,0.,1.)
    return (1-z**3*(10+z*(-15+6*z)),
            -30*(z*(1-z))**2,-60*z*(1-z)*(1-2*z))


def jet_product(a,W):
    # W may be a six-jet of scalar basis rows or physical three-vectors.
    p,t,u,tt,tu,uu=a
    X,T,U,A,M,C=W
    return np.stack((p*X,p*T+t*X,p*U+u*X,p*A+2*t*T+tt*X,
                     p*M+t*U+u*T+tu*X,p*C+2*u*U+uu*X))


def exact_germ(original,beta_count):
    # First nonzero possible power is x^3. The three clamped differences of the
    # quintic spline give 10*c1/(k1*k2*k3); the additive bump contributes 64*zeta.
    k=[Fraction(i,beta_count+1) for i in (1,2,3)]
    c=Fraction.from_float(float(original['controls'][1]))
    z=Fraction.from_float(float(original['zeta']))
    return 10*c/(k[0]*k[1]*k[2])+64*z


def initial_polynomial(base):
    # Exact Cox–de Boor polynomials on the first positive interval of this clamped knot vector.
    u=[Fraction.from_float(float(q)) for q in base.bs.t]
    co=[Fraction.from_float(float(q)) for q in base.bs.c]
    table=[[Fraction(int(j==5))] for j in range(len(u)-1)]
    for d in range(1,6):
        nxt=[]
        for j in range(len(table)-1):
            row=[Fraction(0)]*(d+1)
            l=u[j+d]-u[j]; r=u[j+d+1]-u[j+1]
            for k in range(d):
                if l:row[k]-=u[j]*table[j][k]/l;row[k+1]+=table[j][k]/l
                if r:row[k]+=u[j+d+1]*table[j+1][k]/r;row[k+1]-=table[j+1][k]/r
            nxt.append(row)
        table=nxt
    cf=[sum(c*row[k] for c,row in zip(co,table,strict=True)) for k in range(6)]+[Fraction(0)]
    for j,m in enumerate((64,-192,192,-64)):
        cf[3+j]+=m*Fraction.from_float(float(base.extra))
    if any(cf[:3]):raise ArithmeticError('Waist data are not clamped')
    return cf

class ProtectedMeridian:
    """Retain the exact old meridional arclength and the whole receiver after 2a.

    On a positively curved initial germ only, replace p in physical s by a smooth
    interpolation from the proved scaled quartic. The result defines one new g.
    """
    def __init__(self,base,a):
        self.base,self.a=base,a
        self.L,self.R,self.P,self.S=base.L,base.R,base.P,base.S
        self.edges=base.edges

    def __call__(self,x):
        v,vx,p,d,s=self.base(x);sx=p*d
        if self.a==0:return v,vx,p,d,s
        w,w1,w2=bump((s-self.a)/self.a);w1=w1/self.a;w2=w2/self.a**2
        eps=1/(64*self.R**3)
        quart=self.R+eps*s**4
        ds=quart-p;d1=4*eps*s**3+v;d2=12*eps*s**2+vx/sx
        pp=p+w*ds;ps=-v+w1*ds+w*d1;pss=-vx/sx+w2*ds+2*w1*d1+w*d2
        if np.any(pp<=0):raise ValueError('Initial replacement exhausted the latitude radius')
        return -ps,-pss*sx,pp,sx/pp,s


class RigidArc:
    """Fix a positive-area orbit patch for the entire quarter shift."""
    def __init__(self,clock,wa):
        self.clock,self.wa=clock,wa
        base=clock.base
        # Near x=0 all other cutoff terms vanish. Bound the exact finite initial b polynomial.
        exact=initial_polynomial(base);cf=np.array([float(z) for z in exact])
        lo=np.exp(base.logd.min()-abs(base.z));hi=np.exp(base.logd.max()+abs(base.z))
        w=min(.0625,float(base.knots[1]))
        for _ in range(48):
            vbound=np.sum(abs(cf)*w**np.arange(7))
            dbbound=np.sum(np.arange(1,7)*abs(cf[1:])*w**np.arange(6))
            pmin=clock.R*np.exp(-w*vbound*hi)
            radial_bound=star*dbbound/(pmin*lo)
            dw=Fraction.from_float(w)
            derivative_upper=3*exact[3]+sum(j*abs(exact[j])*dw**(j-3) for j in range(4,7))
            if (clock.a or derivative_upper<0) and star*vbound<.35 and radial_bound<2.65:break
            w/=2
        else:raise ValueError('Cannot resolve a positive rotating collar')
        if clock.a:
            from scipy.optimize import brentq
            w=brentq(lambda xx:float(clock(np.array([xx]))[-1][0])-.75*clock.a,0,1)
            length=float(clock(np.array([w]))[-1][0])
            vbound=length**3/(16*clock.R**3)
            radial_bound=star*3*length**2/(16*clock.R**3)
        self.stop=w;self.L=float(clock(np.array([w]))[-1][0])
        self.info=dict(original_b_coefficients=[str(z) for z in exact],original_bprime_over_x_squared_upper=str(derivative_upper) if not clock.a else None,stop_x=w,stop_s=self.L,core_s=self.L/2,core_angular_halfwidth=.81,
            angular_fade=.05,star=star,angle_extent=.09*star,meridian_slope_bound=star*vbound,
            radial_acceleration_bound=radial_bound,waist_R=wa.R,waist_half_chords=[wa.R*wa.A,wa.R*wa.B],
            marked_quarter_shift_margin=1.62-np.pi/2,reference='exact integral clock and derivatives; printed bounds are binary64 evaluations')
        # Cumulative radial height on the active part only. Derivatives below use the exact integrand.
        self.edges=np.unique(np.r_[0.,clock.edges[(clock.edges>0)&(clock.edges<w)],w])
        self.zprefix=np.r_[0.,np.cumsum(self.increment(self.edges[:-1],self.edges[1:]))]

    def increment(self,a,b):
        c=self.clock;base=c.base;x=base.nodes(np.asarray(a),np.asarray(b))
        if c.a:
            # Here s is inside the quartic. Its slope is an explicit polynomial in s.
            _,_,_,_,sa=base(np.asarray(a));_,_,_,_,sb=base(np.asarray(b))
            sd=base.nodes(sa,sb);v=-sd**3/(16*c.R**3)
            return np.sum(base.weights(sa,sb)*np.sqrt(1-(star*v)**2),axis=-1)
        v,d,f=base.integrands(x)
        return np.sum(base.weights(a,b)*base.p_at(x)*d*np.exp(base.z*f)*np.sqrt(1-(star*v)**2),axis=-1)

    def data(self,x,s,u):
        c=self.clock
        y=np.minimum(x,self.stop);ix=np.clip(np.searchsorted(self.edges,y,side='right')-1,0,len(self.edges)-2)
        z=self.zprefix[ix]+self.increment(self.edges[ix],y)
        v,vx,p,d,_=c(y);ps=-v;pss=-vx/(p*d)
        zp=np.sqrt(1-(star*ps)**2);zpp=-star**2*ps*pss/zp
        distance=(u+np.pi/2)%(2*np.pi)-np.pi/2
        center=half+np.pi*np.floor((distance-half+half)/np.pi)
        offset=distance-center
        th=center+offset/star
        n=np.column_stack((np.cos(th),np.sin(th),np.zeros_like(u)))
        t=np.column_stack((-np.sin(th),np.cos(th),np.zeros_like(u)))
        ez=np.array([0.,0.,1.])
        ctr=np.zeros_like(n);ctr[:,1]=np.sin(center)*self.wa.R*(self.wa.B-star)
        def mul(f,g):return f[:,None,None]*g[None]
        W=np.stack((ctr[None]+mul(star*p,n)+mul(z,ez[None]),mul(star*ps,n)+mul(zp,ez[None]),
                mul(p,t),mul(star*pss,n)+mul(zpp,ez[None]),mul(ps,t),-mul(p/star,n)))
        h,hd,hdd=bump((s-self.L/2)/(self.L/2))
        j,jd,jdd=bump((abs(offset)-.81)/.05)
        hd=hd/(self.L/2);hdd=hdd/(self.L/2)**2
        jd=jd*np.sign(offset)/.05;jdd=jdd/.05**2
        pr=lambda a,b:a[:,None]*b[None,:]
        mask=np.stack((pr(h,j),pr(hd,j),pr(h,jd),pr(hdd,j),pr(hd,jd),pr(h,jdd)))[...,None]
        return W,mask

class ProtectedTensor:
    def __init__(self,tensor,mask):
        self.raw=tensor;self.n=tensor.n;self.R=tensor.R;self.U=tensor.U
        self.free=-mask.copy();self.free[0]+=1

    def state(self,c):return jet_product(self.free,self.raw.state(c))

    def matrices(self,a,ids):
        i,j=ids
        return jet_product(self.free[:,i,j],self.raw.matrices(a,ids))

def attach(base,patch,mask):return base+jet_product(mask,patch-base)
