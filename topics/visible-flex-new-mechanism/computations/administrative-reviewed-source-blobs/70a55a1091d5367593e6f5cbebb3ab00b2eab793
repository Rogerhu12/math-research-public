"""Refine the existing physical ground and reuse all eleven authenticated analytic operator bounds."""
from fractions import Fraction as Q
import mpmath as mp
from r935_verified_meridian_residuals_with_a_saved_analytic_inverse_norm import Solver,green
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space,Series
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import Plan,trial
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring


def contract(left,right,cfg,reference,report):
    g=Space(reference['ellipse'],cfg['root_degree'],cfg['bits'])
    rows=[];n=cfg['root_section']
    def operator(l,r):
        return Solver(g,3,l,r,reference,n,cfg['root_iterations'])
    for i in range(cfg['root_rounds']):
        m=(left+right)/2
        active=operator(left,right);w=active.apply(g.scalar(0),1)
        d=active.solve(green(g,3,active.Vb*w,active.T))
        low,high=d.at0();slope=(-high,-low)
        test=operator(m,m);p,q=test.apply(g.scalar(0),1).at0()
        f=(1-q,1-p);new=(left,right)
        if slope[0]*slope[1]>0:
            v=[x/y for x in f for y in slope]
            new=(max(left,m-max(v)),min(right,m-min(v)))
        if new[0]>new[1]:raise ArithmeticError('empty intersection with a certified ground root')
        # Avoid uncontrolled growth of rational denominators on successive Newton intersections.
        scale=g.D
        nl=max(left,Q((new[0]*scale)//1,scale))
        nr=min(right,Q(-((-new[1]*scale)//1),scale))
        row=dict(i=i,old=[str(left),str(right)],slope=[str(x) for x in slope],
                 value=[str(x) for x in f],new=[str(nl),str(nr)],
                 center_error=test.err[-1],slope_error=active.err[-1])
        rows.append(row);report(row)
        old_width=right-left;left,right=nl,nr
        if nr-nl>=old_width*Q(3,4):break
        if right-left<cfg['target_width']:break
    return left,right,rows


def roots(g,bmid,U,deg):
    def rr(z):
        b=mp.mpf(bmid.numerator)/bmid.denominator
        return mp.sqrt(b+(1-b)*z*z)
    t=trial(g,lambda z:1/rr(z),min(deg,61),48)
    t=Series(g,[c if i%2==0 else 0 for i,c in enumerate(t.c)])
    u=U.nominal()
    for _ in range(10):
        t=((t*(3-u*t*t)).scale(Q(1,2))).nominal()
    a=(t*u).nominal()
    r=U.sqrt(a,t);return r,r.inverse(t)


class VerifiedPlan(Plan):
    def __init__(self,lo,hi,cfg,reports):
        self.cfg=cfg;self.records=reports;self.inv={};self.lo=lo;self.hi=hi;self.mid=(lo+hi)/2
        self.sp=[Space(r,cfg['cap_degree'],cfg['bits']) for r in cfg['radii']]
        self.rs=[Ring(g) for g in self.sp];g=self.sp[0];z=g.z();self.b=g.scalar(lo,hi)
        U=self.b+(1-self.b)*z*z
        self.R,self.Ri=roots(g,self.mid,U,cfg['cap_degree'])
        self.Rp=(1-self.b)*z*self.Ri
        self.T=-z*self.R+self.rs[0].S*self.Rp
        self.L=-1+self.rs[0].S*(-2*z*self.Rp*self.Ri+
                   self.rs[0].S*self.b*(1-self.b)*self.Ri*self.Ri*self.Ri*self.Ri)
        self._Ki={}
    def Ki(self,i):
        if i in self._Ki:return self._Ki[i]
        g=self.sp[i];R,Ri,Rp,T,L=self.G(i);K=self.rs[i].S+T*T
        def value(z):
            b=mp.mpf(self.mid.numerator)/self.mid.denominator;v=mp.sqrt(b+(1-b)*z*z)
            t=-z*v+(1-z*z)*(1-b)*z/v
            return 1/(1-z*z+t*t)
        x=trial(g,value,61,50)
        x=Series(g,[c if j%2==0 else 0 for j,c in enumerate(x.c)]);kc=K.nominal()
        for _ in range(9):x=(x*(2-kc*x)).nominal()
        self._Ki[i]=K.inverse(x);return self._Ki[i]
    def solve(self,k,i,rhs,center=0):
        key=(k,i)
        if key not in self.inv:
            self.inv[key]=Solver(self.sp[i],k,self.lo,self.hi,self.records[key],
                                 self.cfg['response_section'],self.cfg['response_iterations'])
        return self.inv[key].apply(rhs,center)
