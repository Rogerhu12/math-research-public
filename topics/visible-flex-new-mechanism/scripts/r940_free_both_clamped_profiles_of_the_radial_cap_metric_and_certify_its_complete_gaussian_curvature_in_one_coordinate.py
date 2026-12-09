"""A clamped positive meridian speed and circumference in the same fixed arclength coordinate."""
from fractions import Fraction
from math import comb
import numpy as np
from scipy.interpolate import BSpline
import r940_enclose_both_stretches_while_the_physical_cap_and_its_complete_curvature_limited_radial_metric_move_together as one
base=one.base
old=base.target


def mul(a,b):
    n=len(a)-1;m=len(b)-1
    return [sum((a[i]*b[k-i])*Fraction(comb(n,i)*comb(m,k-i),comb(n+m,k))
                for i in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def up(c,n):
    while len(c)<=n:c=old.elevate(c)
    return c


def derivative(p,h):
    n=len(p)-1
    return [n*(b-a)/h for a,b in zip(p,p[1:])]


class FullMetric(base.FixedMetric):
    def __init__(self,p):
        super().__init__(p)
        self.v=np.ones(self.circle.n)
        self.bez=np.asarray(old.extract(self.circle.cells,np.eye(self.circle.n),5),float)
        self.h=self.circle.L/self.circle.cells
        self.kmax=.955
    def factors(self,s,u):
        w,ang,j,_=self.chart.full(s,u);R=self.circle
        z=np.clip(self.speed.length(w)*R.cells/R.L,0,R.cells);b=R.b(z)
        v=b@self.v;c=R.evaluate(w,self.coeff);v[w>=R.stop]=1.
        a=self.speed.speed(w)*v;j[:,:,1]/=(self.total-s)[:,None]
        D=j*np.stack((a,c),axis=1)[:,:,None]
        return np.linalg.inv(np.linalg.cholesky(D.swapaxes(1,2)@D)),b,w,v,c
    def frame(self,s,u):
        return self.factors(s,u)[0]
    def curvature(self,s,u):
        R=self.circle;w=self.chart.eval_r(s,u)[0]
        z=np.clip(self.speed.length(w)*R.cells/R.L,0,R.cells)
        b=R.b(z);b1=R.b(z,nu=1)/self.h;b2=R.b(z,nu=2)/self.h**2
        c=b@self.coeff;v=b@self.v
        k=-((b2@self.coeff)*v-(b1@self.coeff)*(b1@self.v))/(c*v**3)
        return np.where(w<R.stop,k,0.)
    def certificate(self,c,v):
        R=self.circle;cs=[Fraction(float(q)) for q in c];vs=[Fraction(float(q)) for q in v]
        h=self.speed.exact_length()/R.cells
        last=Fraction(self.speed.flat)*(Fraction(float(self.total))-Fraction(float(R.stop)))
        boundary=R.boundary([Fraction(float(q)) for q in R.bc],h,last)
        for j,q in zip([0,1,2,R.n-3,R.n-2,R.n-1],boundary):cs[j]=q
        if any(q!=1 for q in vs[:3]+vs[-3:]):raise ArithmeticError("meridian speed lost a clamped boundary two-jet")
        mx=Fraction(0);minv=min(vs);minc=min(cs)
        if min(minv,minc)<=0:raise ArithmeticError("target metric lost positivity")
        length=last
        for a,b in zip(old.extract(R.cells,cs,5),old.extract(R.cells,vs,5)):
            ap=derivative(a,h);app=derivative(ap,h);bp=derivative(b,h)
            n=[x-y for x,y in zip(mul(app,b),mul(ap,bp))]
            d=mul(a,mul(b,mul(b,b)));n=up(n,len(d)-1)
            mx=max(mx,max(abs(x)/y for x,y in zip(n,d)))
            length+=h*sum(b)/6
        if mx>Fraction(955,1000):raise ArithmeticError(("whole target curvature trial",float(mx)))
        return dict(abs_K_upper=float(np.nextafter(float(mx),np.inf)),speed_multiplier_min=float(minv),
            minimum_radius=float(minc),full_meridional_length=float(length),rational_bernstein_inequalities=42*R.cells)
    def both_rows(self,b):return BothRows(b,self)
    def length_row(self):
        h=self.h;return h*self.bez.mean(axis=1).sum(axis=0)[3:-3]
    def curvature_rows(self):
        # The derivative of K on the actual common target informs the trial direction.
        # The nonlinear certificate, not the sampled derivative, controls all cells for each accepted state.
        z=np.linspace(0,self.circle.cells,12*self.circle.cells+1);b=self.circle.b(z)
        b1=self.circle.b(z,nu=1)/self.h;b2=self.circle.b(z,nu=2)/self.h**2
        c=b@self.coeff;d=b1@self.coeff;dd=b2@self.coeff
        v=b@self.v;vp=b1@self.v
        g=dd*v-d*vp;den=c*v**3;K=-g/den
        dc=-(b2*v[:,None]-b1*vp[:,None])/den[:,None]-K[:,None]*b/c[:,None]
        dv=-(b*dd[:,None]-b1*d[:,None])/den[:,None]-3*K[:,None]*b/v[:,None]
        return K,np.column_stack((dc[:,3:-3],dv[:,3:-3]))


class BothRows:
    def __init__(self,b,H):
        w,ang,j,_=H.chart.full(b.ss,b.uu);R=H.circle
        z=np.clip(H.speed.length(w)*R.cells/R.L,0,R.cells);B=R.b(z)
        c=R.evaluate(w,H.coeff);v=B@H.v
        a=H.speed.speed(w)*v;j[:,:,1]/=(H.total-b.ss)[:,None]
        self.a=np.einsum("nij,nj->ni",b.L,a[:,None]*j[:,0]);self.p=np.einsum("nij,nj->ni",b.L,c[:,None]*j[:,1])
        self.c=B[:,3:-3]/c[:,None];self.v=B[:,3:-3]/v[:,None]
        self.c[w>=R.stop]=0.;self.v[w>=R.stop]=0.
        self.b=self.c;self.proj=self.p
        if max(np.abs(np.sum(self.a*self.p,axis=1)).max(),np.abs(np.sum(self.a*self.a,axis=1)-1).max())>1e-8:
            raise ArithmeticError("orthogonal angular and meridian covectors do not match the current full target")
