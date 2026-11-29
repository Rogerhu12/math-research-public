"""Read the same R877 metric to higher precision at every actual R895 material label."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from r861_fixed_arclength_reference_and_error import upward
from r864_fixed_conformal_clock_and_radius import downward
from r871_enneper_interval_equations import I,val,union
from r874_certified_first_parabolic_circle import raw
from r879_registered_full_arclength_material import CONE,LEFT,TC
from r879_positive_common_weight_Bernstein_clock import Material,MeridianClock
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r884_two_full_shoulders_one_registered_position import shoulder_clock,midpoint
from r895_refined_primitives_of_the_fixed_R877_material import (
    FirstArc,MeridionalPrimitives,Turn,bounds)


class RefinedLaw(Material):
    def __init__(self,original,record):
        self.terminal=original.terminal
        self.original=original
        self.length,self.flat,self.cone_R,self.Rs,self.Us,self.As,self.d0,self.zcut=(
            raw(record[k]) for k in ('length','flat','cone_R','Rs','Us','As','outgoing_radius','outgoing_height'))
        self.left_U=[self.Us,self.As*LEFT,3*(CONE-self.Us)-2*LEFT*self.As,2*(self.Us-CONE)+LEFT*self.As]
        self.speed=MeridianClock(self.length);self.knots=self.speed.knots
        self.first=FirstArc()
        self.turn=Turn.__new__(Turn)
        self.turn.error=Q(record['angle_integrand_error'])
        scale=int(record['coefficient_denominator'])
        self.turn.primitive=[[Q(int(a),scale) for a in p] for p in record['right_integral_coefficients']]

    @lru_cache(maxsize=1024)
    def radius(self,sbox):
        return MeridionalPrimitives.radius(self,sbox)

    def outer(self,lo,hi):
        # R858's actual binary-source outer marking keeps its infinitely deep
        # positive slope W(d). The global bound shrinks cubically toward its edge.
        old=self.original.outer(lo,hi)
        cut=Q(1,512);rb=Q.from_float(1.02);sim=rb/Q.from_float(.22)
        dl=cut*(1-hi)/(1-TC);dr=cut*(1-lo)/(1-TC);speed=sim*cut/(1-TC)
        m=(val(speed)*union(1,val(1+64*dr**6).sqrt())).meet(old[0])
        d=union(rb-sim*dr,rb-sim*dl).meet(old[1])
        return m,d

    def point(self,book,t,original):
        key=[self.terminal['new_material'],float(t),np.asarray(original).tolist()]
        def read():
            q=Q.from_float(float(t))
            values=self.bound(q,q)
            both=[v.meet(union(Q.from_float(float(z[0])),Q.from_float(float(z[1]))))
                  for v,z in zip(values,original,strict=True)]
            result=[[downward(p),upward(r)] for p,r in map(bounds,both)]
            if any(l<=0 or l>r for l,r in result):raise ArithmeticError('unresolved true target at '+str(q))
            return dict(exact_dyadic=[v.pack() for v in both],outward=result,
                        original=key[-1],full_relative_widths=[r/l-1 for l,r in result])
        return book.unit('R895_certified_fixed_R877_metric_at_actual_material_label',key,read)['outward']


def prepare(book,prior,first,right,orig_port):
    kind='R895_certified_primitives_of_original_R877_law_and_all_paid_intersections'
    key=[prior.terminal['new_material'],prior.terminal['original_outer_cut_unit'],len(first),len(right)]
    record=book.unit(kind,key,lambda:MeridionalPrimitives(prior.terminal,first,right).receipt())
    law=RefinedLaw(prior,record)
    c=shoulder_clock(law,Q(1,20))
    # The source coefficients depend only on the log-amplitude and Fourier order.
    # R884's fitted periodic coefficients keep their key. The registered position
    # uses the newly enclosed radius and height as explicit independent operands.
    c['d0']=midpoint(law.d0)
    port=SlopeShoulders(book,c,midpoint(law.zcut),orig_port.half_order)
    return law,port
