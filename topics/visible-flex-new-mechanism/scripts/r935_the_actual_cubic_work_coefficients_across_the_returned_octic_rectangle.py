"""Enclose both coefficients of the actual normalized cubic work across the new octic parameter box."""
from fractions import Fraction as Q

import mpmath as mp
from copy import copy

from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import Plan, trial
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring, dfield, tensor
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import OcticInverse


def even_trial(g,fn,degree,dps):
    initial=trial(g,fn,degree,dps)
    return g.polynomial([Q(x,g.D) if j%2==0 else 0 for j,x in enumerate(initial.c)]).nominal()


class OcticPlan(Plan):
    def __init__(self,a,bounds,d_range,options,record,parent=None):
        self.sp=[Space(r,options['degree'],options['bits']) for r in options['radii']]
        if len(self.sp)<7 or any(s.r<=t.r for s,t in zip(self.sp,self.sp[1:])):
            raise ValueError('seven decreasing complex radii required for the cubic work')
        self.rs=[Ring(s) for s in self.sp]
        self.cfg=options
        self.record=record
        self.inv={}
        self.box=(a,tuple(bounds),tuple(d_range))
        self.parent=parent
        if parent is not None:
            same=a==parent.box[0] and options==parent.cfg
            contained=all(old[0]<=new[0]<=new[1]<=old[1] for new,old in zip(self.box[1:],parent.box[1:]))
            if not same or not contained:raise ValueError('parent inverse applies to its recorded rectangle and radii only')
        g=self.sp[0]
        b,d=g.scalar(*bounds),g.scalar(*d_range)
        z=g.z();x=z*z;S=1-x
        c=1-b+a-d
        e=-a+3*d
        f=-2*d
        U=b+x*(c+x*(e+x*f))
        Up=2*z*(c+x*(2*e+3*x*f))
        Upp=2*c+12*e*x+30*f*x*x
        bm,dm=sum(bounds,Q(0))/2,sum(d_range,Q(0))/2
        def mpq(q):return mp.mpf(q.numerator)/q.denominator
        def R(t):
            a0,b0,d0=mpq(a),mpq(bm),mpq(dm)
            v=t*t
            return mp.sqrt(b0+(1-b0)*v+a0*v*(1-v)+d0*v*(1-v)*(2*v-1))
        make=lambda fn:even_trial(g,fn,options['trial_degree'],options['dps'])
        rr=make(R)
        ri=make(lambda x:1/R(x))
        self.R=U.sqrt(rr,ri)
        self.Ri=self.R.inverse(ri)
        ui=U.inverse(make(lambda x:1/R(x)**2))
        self.Rp=Up*self.Ri*Q(1,2)
        self.T=-z*self.R+S*self.Rp
        self.regular=-z*Up*ui+S*(Upp*ui*Q(1,2)-(Up*ui)*(Up*ui)*Q(1,4))
        self.L=-1+S*self.regular

    def solve(self,k,i,rhs,center=0):
        tag=(k,i)
        if tag not in self.inv:
            potential=self.regular.shrink(self.sp[i])*(k*k-1)
            inherited=self.parent.inv.get(tag) if self.parent is not None else None
            if inherited is not None and inherited.ready:
                # The same parametric operator restricted to a smaller box has the previously proved inverse bound.
                # Renew the physical right-hand side and the potential used in every residual on this smaller box.
                solver=copy(inherited)
                solver.V,solver.space=potential,self.sp[i]
                self.inv[tag]=solver
                self.record(dict(harmonic=k,stage=i,proved=True,reused_full_rectangle_norm=str(solver.norm)))
            else:
                self.inv[tag]=OcticInverse(k,potential,self.cfg['inverse'],
                                           lambda x:self.record(dict(stage=i,**x)))
        return self.inv[tag].apply(rhs,center)


def work(plan,V,A,W,end,P):
    j=end+1
    R=plan.rs[j]
    g=R.g
    E,D,G=tensor([dfield(V,R),dfield(W,R)],P)
    # tensor is minus the prescribed metric products. The three work loads use their positives.
    e=-E.component(3,0,-4)
    f=-D.component(3,1,-2)
    u=-G.component(3,0,0)
    _,Ri,_,T,L=plan.G(j)
    a=A.shrink(g)
    B=R.S*A.derivative(g)-4*R.z*a
    integrand=R.S*(-Q(9,2)*a*Ri*(e+L*u) + 3*(B*Ri-a*T*Ri*Ri)*f)
    lo,hi=integrand.absmean()
    return 2*lo,2*hi


def cubic(plan,sigma):
    V,A=plan.ground()
    coefficients=[]
    for name,P in [('mean',(sigma,sigma,Q(1))),('traceless',(Q(1),Q(-1),Q(0)))]:
        W,end=plan.responses([V],1,P,2)
        lo,hi=work(plan,V,A,W,end,P)
        plan.record(dict(cubic_coefficient=name,bounds=list(map(str,(lo,hi)))))
        coefficients.append((lo,hi))
    (lo,hi),(al,ah)=coefficients
    if al<=0<=ah:
        return dict(positive_simple_cubic_root=False,reason='quadratic coefficient includes zero')
    q2=[-x/y for x in (lo,hi) for y in (al,ah)]
    low,high=min(q2),max(q2)
    out=dict(q_squared=list(map(str,(low,high))),positive_simple_cubic_root=0<low<=high<sigma**2)
    if out['positive_simple_cubic_root']:
        from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN
        q=Box.bounds(low,high).sqrt()
        out['positive_q']=[str(Q(q.a,DEN)),str(Q(q.b,DEN))]
    return out
