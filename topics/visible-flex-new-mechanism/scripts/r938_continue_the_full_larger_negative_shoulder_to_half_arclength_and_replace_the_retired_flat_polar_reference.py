"""Complete negatively curved shoulder, replacement polar radius and an independently enclosed old ruling reversal."""
import numpy as np
from fractions import Fraction
from flint import arb, ctx, fmpq
import r938_continue_the_full_negative_cauchy_collar_of_the_signed_polar_metric_and_attach_one_integrated_spatial_field_to_the_whole_annulus as gc
import r938_follow_the_flat_normal_rulings_from_the_saved_signed_cauchy_rim_and_restore_an_angularly_regular_full_polar_annulus as spec


class Hyperbolic:
    def __init__(self, old, extension, q):
        self.L=old.L
        self.xh=extension/self.L
        self.p0=old.p0
        self.v0=old.v0
        self.q=q
        # Used by the earlier noncharacteristic integrator's breakpoint detection.
        # On this interval mu=-q^2 P has no roots as P>0, p0,v0>0.
        self.rk=np.array([0.,self.xh])
        self.poly=[np.array([-1.])]
    def p(self,x):
        q=self.q
        c=np.cosh(q*self.L*x);s=np.sinh(q*self.L*x)
        p=self.p0*c+self.v0*s/q
        return p,q*self.p0*s+self.v0*c,-q*q*p


class Radius:
    def __init__(self,old,extension,q,return_at):
        self.old=old;self.hyp=Hyperbolic(old,extension,q);self.L=old.L
        self.xh=self.hyp.xh;self.return_at=return_at
        assert 0<self.xh<self.return_at<1
        self.rk=np.unique(np.r_[old.rk,self.xh,return_at])
    def p(self,x):
        a,ad,am=self.hyp.p(x)
        b,bd,bm=self.old.p(x)
        cut,ds,dd=gc.blend_jet(x,self.xh,self.return_at)
        ds=ds/self.L;dd=dd/self.L**2
        return ((1-cut)*a+cut*b,(1-cut)*ad+cut*bd+ds*(b-a),
                (1-cut)*am+cut*bm-2*ds*(bd-ad)-dd*(b-a))


class Whole(spec.Full):
    def __init__(self,collar,model,previous,coef,right,gamma,n):
        self.collar=collar;self.M=model;self.previous=previous;self.coef=coef
        self.left=collar.history[-1];self.right=right
        self.cwidth=min(.003,(right-self.left)/12)
        self.rwidth=min(.008,(right-self.left)/12)
        assert self.cwidth>0 and right<=1 and n%2==0
        self.lo=spec.Ring(self.left_values,self.left,n,1,gamma,model.L,model.p(self.left)[0])
        self.hi=spec.Ring(self.previous_values,self.right,n,-1,gamma,model.L,model.p(self.right)[0])
    def left_values(self,x,u):
        # Outside the terminal circle the three terminal jets have one common Taylor continuation.
        return self.collar.evaluate(x,u)


def certify_old_reversal(datafile,indices):
    ctx.prec=160
    def exact(x):
        n,d=float(x).as_integer_ratio();return arb(fmpq(n,d))
    def interval(center,radius):
        a,b=Fraction(center),Fraction(radius)
        return arb(fmpq(a.numerator,a.denominator),fmpq(b.numerator,b.denominator))
    def bound(z):
        return [float(np.nextafter(float(z.lower()),-np.inf)),float(np.nextafter(float(z.upper()),np.inf))]
    with np.load(datafile) as f:
        H,V=f['terminal_14'][:,:2].T
        u=f['u']
        x0=exact(f['x'][-1])
        L=exact(f['L'].item())
    P0=interval('1.1725','0.0005');v=interval('0.016','0.002')
    s=(fmpq(4,25)-x0)*L
    P=P0+v*s
    ds=[]
    for i in indices:
        alpha=exact(u[i])+interval('0','0.008')
        beta=exact(V[i])/(P0*exact(H[i]))+interval('0','0.10')
        sigma=s*(P+P0)/(P*(1+beta**2*(1-(P0/P)**2)).sqrt()+P0)
        den=P0+v*sigma
        t=v*beta*sigma/den
        assert den>0 and abs(t)<fmpq(1,40)
        # atan(t)/t lies between 1-1/4800 and 1 for |t|<1/40.
        atanc=interval('9599/9600','1/9600')
        U=alpha-beta*sigma/den*atanc
        ds.append(U)
    diff=ds[1]-ds[0]
    return dict(indices=indices,U=[bound(z) for z in ds],change=bound(diff),
        strict=bool(diff<0),alpha_allow=.008,beta_allow=.10,P0=bound(P0),v=bound(v),L=bound(L),origin=bound(x0))
