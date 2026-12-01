"""Extend the verified octic geometry to the six new odd-channel inverses and the reduced fifth stress."""
from fractions import Fraction as Q
import mpmath as mp
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space,Series
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import trial
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    BoxFamily,Data,Reused,interval_mul,mids,ser,
)
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import certify_operator
from r935_equatorial_rank_one_borders_of_the_complete_near_resonant_thirteenth_meridian import Border,augmented_columns
from r935_the_fifth_stress_integral_of_the_complete_thirteenth_mode_response import response_field,derivative_work
from r935_cartesian_ambient_polar_stress_and_the_whole_sphere_fifth_work import reduced_work


def world(doc,cfg):
    old=doc['parameter_rectangle'];B,D=tuple(map(Q,old['b'])),tuple(map(Q,old['d']))
    rows={(v['harmonic'],v['stage']):v for v in doc['restored_inverse_records']}
    opt=cfg['analysis'];f=BoxFamily(Q(doc['profile_a']),B,D,opt,rows)
    extra=[Space(r,opt['degree'],opt['bits']) for r in opt['fifth_radii']]
    if len(extra)!=5 or any(a.r<=b.r for a,b in zip(f.sp[-1:]+extra,extra)):
        raise ValueError('the five new ellipse levels must strictly decrease')
    f.sp+=extra;f.rs+=[Ring(g) for g in extra]
    return f


def certify(f,cfg,emit):
    # Each of the five earlier even-stage norms has its same original radius and stage.
    B,D=f.range;plan=Data(f,B,D);i=8;g=plan.sp[i];opt=cfg['analysis']
    allrows={};seen=[]
    for k in (3,5,7,9,11,13):
        V=(k*k-1)*plan.regular.shrink(g)
        for e in ((0,2) if k==13 else (None,)):
            for n in opt['sizes']:
                try:
                    args=(V,n,opt['cut'],opt['max_columns'],Q(opt['margin']))
                    if e is None:r=certify_operator(k,*args)[0]
                    else:r=augmented_columns(*args,e)
                except (ValueError,OverflowError,ArithmeticError) as ex:
                    r=dict(harmonic=k,proved=False,size=n,border_T=e,error=repr(ex))
                r['stage']=i;seen.append(r);emit(r)
                if r['proved']:
                    allrows[k,i]=r;break
            if (k,i) in allrows:break
    return allrows,seen


class Fifth(Data):
    def __init__(self,f,B,D,odd):
        super().__init__(f,B,D)
        self.odd=odd;self._Ki={}
    def Ki(self,i):
        if i in self._Ki:return self._Ki[i]
        g=self.sp[i];R,Ri,Rp,T,L=self.G(i);K=self.rs[i].S+T*T
        B,D=self.box;b,d=mids(B),mids(D);a=self.world.a
        def mpq(x):return mp.mpf(x.numerator)/x.denominator
        def at(z):
            v=z*z;s=1-v;bb,aa,dd=map(mpq,(b,a,d))
            u=bb+(1-bb)*v+aa*v*s+dd*v*s*(2*v-1);r=mp.sqrt(u)
            rp=z*((1-bb+aa-dd)+2*(-aa+3*dd)*v-6*dd*v*v)/r
            return 1/(s+(-z*r+s*rp)**2)
        p=trial(g,at,71,58)
        p=Series(g,[a if not j%2 else 0 for j,a in enumerate(p.c)]);nom=K.nominal()
        for _ in range(8):p=(p*(2-nom*p)).nominal()
        self._Ki[i]=K.inverse(p);return self._Ki[i]
    def solver(self,k,i):
        if i!=8:return super().solver(k,i)
        tag=k,i
        if tag not in self.inv:
            proof=self.odd[tag];V=(k*k-1)*self.regular.shrink(self.sp[i])
            self.inv[tag]=(Border(self.sp[i],V,proof,self.cfg,self.world.cache) if k==13 else
                           Reused(self.sp[i],k,V,proof,self.cfg,self.world.cache))
        return self.inv[tag]


def evaluate(plan,V,P,progress):
    W,i=plan.responses([V],1,P,2)
    progress("second order",plan)
    U,i=plan.responses([V,W],i,P,3)
    progress("regular third order and thirteenth homogeneous response",plan)
    inv=plan.inv[13,8];u=response_field(plan,inv.u,i)
    reg=reduced_work(plan,V,W,U,i,P)
    progress("regular fifth integral",plan,ser(reg))
    lin=derivative_work(plan,V,W,u,i,P)
    a=interval_mul(inv.gamma,reg);b=interval_mul(inv.coefficient,lin)
    bound=a[0]+b[0],a[1]+b[1]
    return bound,dict(border_ser=ser(inv.gamma),response_at_equator=ser(inv.coefficient),
              regular_part=ser(reg),homogeneous_coefficient=ser(lin),
              meridian_rhs_residuals={str(k):v.err[-1] for k,v in plan.inv.items()})
