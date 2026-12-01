"""Reuse the authenticated octic inverse norms for a high-precision normalized ground, parameter derivatives and polar responses."""
from fractions import Fraction as Q

import mpmath as mp

from r935_dyadic_chebyshev_series_and_regular_polar_division import Space,Series
from r935_verified_meridian_residuals_with_a_saved_analytic_inverse_norm import Solver,green
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import Plan,trial
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import global_green


def interval_mul(x,y):
    v=[a*b for a in x for b in y];return min(v),max(v)
def signed(x):return 1 if x[0]>0 else -1 if x[1]<0 else 0
def ser(x):return list(map(str,x))
def mids(x):return sum(x,Q(0))/2
def outer(x,den):
    return Q((x[0]*den)//1,den),Q(-((-x[1]*den)//1),den)


class Reused(Solver):
    def __init__(self,g,k,V,proof,settings,cache):
        if proof['harmonic']!=k or not proof['proved'] or Q(proof['radius'])!=g.r:
            raise ValueError('not the saved inverse for this harmonic and complex ellipse')
        self.g=g;self.k=k;self.norm=Q(proof['augmented_inverse_bound'])
        self.repeat=settings['iterations'];self.T=global_green(k,g.r)
        self.V=V;self.V0=V.nominal();self.err=[]
        key=k,g.r,settings['section']
        if key not in cache:cache[key]=self.preconditioner(settings['section'])
        self.R=cache[key]


class Data(Plan):
    def __init__(self,world,b,d,root_only=False):
        self.box=b,d;self.cfg=world.opts;self.inv={}
        if not all(v[0]<=s[0]<=s[1]<=v[1] for v,s in zip(world.range,(b,d))):
            raise ValueError('new strip not enclosed by the authenticated rectangle')
        self.world=world;self.sp=world.sp[:1] if root_only else world.sp;self.rs=world.rs[:len(self.sp)]
        g=self.sp[0];z=g.z();x=z*z;S=1-x
        b=g.scalar(*b);d=g.scalar(*d);a=world.a
        c=1-b+a-d;e=-a+3*d;f=-2*d
        U=b+x*(c+x*(e+x*f));Up=2*z*(c+x*(2*e+3*x*f));Upp=2*c+12*e*x+30*f*x*x
        u=U.nominal();ri=world.recip_sqrt
        for _ in range(7):ri=((ri*(3-u*ri*ri)).scale(Q(1,2))).nominal()
        ui=U.inverse((ri*ri).nominal())
        p=Up*ui;h=Upp*ui
        self.regular=-z*p+S*(h.scale(Q(1,2))-(p*p).scale(Q(1,4)))
        self.L=-1+S*self.regular
        if not root_only:
            self.R=U.sqrt((u*ri).nominal(),ri);self.Ri=self.R.inverse(ri);self.Rp=(Up*self.Ri).scale(Q(1,2))
            self.T=-z*self.R+S*self.Rp
        es=[(S,-2*z,g.scalar(-2)),
            (x*S*(2*x-1),2*z*(-1+6*x-6*x*x),-2+36*x-60*x*x)]
        self.grad=[]
        for val,v1,v2 in es:
            pp=(v1-p*val)*ui;hh=(v2-h*val)*ui
            self.grad.append(8*(-z*pp+S*(hh-p*pp).scale(Q(1,2))))

    def solver(self,k,i):
        tag=k,i
        if tag not in self.inv:
            V=(k*k-1)*self.regular.shrink(self.sp[i])
            self.inv[tag]=Reused(self.sp[i],k,V,self.world.norms[tag],self.cfg,self.world.cache)
        return self.inv[tag]
    def solve(self,k,i,rhs,center=0):return self.solver(k,i).apply(rhs,center)


class BoxFamily:
    def __init__(self,a,b,d,config,records):
        self.a=a;self.range=b,d;self.opts=config;self.norms=records;self.cache={}
        self.sp=[Space(r,config['degree'],config['bits']) for r in config['radii']]
        self.rs=[Ring(g) for g in self.sp]
        if (len(self.rs)!=7 or any(g.r<=h.r for g,h in zip(self.sp,self.sp[1:])) or
                set(records)!={(3,0),(2,4),(4,4),(6,4),(8,4)}):
            raise ValueError('the seven source levels and all five original norms are needed')
        def scalar(q):return mp.mpf(q.numerator)/q.denominator
        def invr(z):
            x=z*z;S=1-x;b0=scalar(mids(b));d0=scalar(mids(d))
            return 1/mp.sqrt(b0+(1-b0)*x+scalar(a)*x*S+d0*x*S*(2*x-1))
        g=self.sp[0];seed=trial(g,invr,63,50)
        self.recip_sqrt=Series(g,[x if j%2==0 else 0 for j,x in enumerate(seed.c)])
        self.paid=[]
    def ground(self,b,d,der=(),real=False):
        data=Data(self,b,d,True);g=data.sp[0];inv=data.solver(3,0);w=inv.solve(g.scalar(1))
        a,h=w.at0();gamma=1-h,1-a
        out=dict(b=ser(b),d=ser(d),gamma=ser(gamma),residual=inv.err[-1]);slopes={}
        for j in der:
            f=inv.solve(green(g,3,data.grad[j]*w,inv.T))
            a,h=f.at0();slopes[j]=(-h,-a)
            out['gamma_'+('b' if j==0 else 'd')]=ser(slopes[j])
            out['budget_'+str(j)]=inv.err[-1]
        if real:
            low=real_lower(w,self.opts['positivity_tiles'])
            out['inf_normalized_ground_lower']=str(low)
        self.paid.append(out)
        return gamma,slopes,out


def real_lower(w,count):
    # Integer numerator in the exact T_j(k/count) recurrence. The centers cover [0,1].
    den=2*count;step=Q(1,den);N=len(w.c)-1;D=w.g.D
    gradient=sum(j*j*abs(a) for j,a in enumerate(w.c))
    minimum=None
    for i in range(count):
        num=2*i+1;v0=1;v1=num;acc=w.c[0]*(den**N)
        if N:acc+=w.c[1]*v1*den**(N-1)
        power=den**max(0,N-2)
        for j in range(2,N+1):
            v0,v1=v1,2*num*v1-den*den*v0
            acc+=w.c[j]*v1*power
            if j<N:power//=den
        val=Q(acc,D*den**N)
        minimum=val if minimum is None else min(val,minimum)
    return minimum-Q(w.e,D)-step*Q(gradient,D)
