"""R867 inner-rim compatibility using an existing R860 target and its exact cut data."""
from fractions import Fraction as Q

import r860_enclosed_material_metric_and_hard_traces as metric


def rational(value):
    if isinstance(value, Q):
        return value
    if isinstance(value, int):
        return Q(value)
    return metric.qfloat(value)


class RadiusDesign:
    """All free radius coefficients after the characteristic equation removes y_0.

    Each radical pair (a,b) means a + b/sqrt(1+v**2) in the reals.
    This avoids replacing the prescribed constant by a rounded intercept.
    """

    def __init__(self, target, collar):
        self.target = target
        v, v1 = collar.v, collar.v1
        if not isinstance(v, Q) or not isinstance(v1, Q):
            raise ValueError('R867 requires the original exact lifted cut numbers')
        self.h2 = 1 + v*v
        t = metric.qfloat(metric.T)
        length = target.length
        d0 = t*(1+t*t)
        slope = (1+3*t*t)/(1+t*t)
        second = 4*t/(1+t*t)**3
        d1 = metric.RIM - metric.SIM*metric.CUT
        second1 = v*v1 / (metric.SIM*self.h2**2)
        self.required = (4-3*slope)*second/d0
        # The omitted term of the base third derivative is radical/sqrt(self.h2).
        self.constant = (60*(d1-d0)/length**3 - 36*slope/length**2
                         + (3*second1-9*second)/length)
        self.radical = -24/length**2
        self.coefficient = 384*metric.qfloat(.30)*d0/(metric.qfloat(metric.RATE)*(1+t*t))**3
        self.intercept = ((self.required-self.constant)/self.coefficient,
                          -self.radical/self.coefficient)
        self.h = metric.sqrtI(self.h2)
        c0,c1,c2,c3 = target.cD[:4]
        delta3 = metric.sub(metric.add(c3,metric.mul(3,c1)),metric.add(metric.mul(3,c2),c0))
        self.stored_third = metric.mul(60/length**3,delta3)
        base = self.enclosure((self.constant,self.radical))
        if max(base[0],self.stored_third[0]) > min(base[1],self.stored_third[1]):
            raise ValueError('cut data and stored R860 central radius are inconsistent')

    def enclosure(self,pair):
        a,b = pair
        if b == 0:
            return metric.I(a)
        return metric.add(a,metric.div(b,self.h))

    @staticmethod
    def alternating(coefficients, first):
        return sum(((-1)**j * rational(value)
                    for j,value in enumerate(coefficients,first)),Q(0))

    def boundary_residual(self,all_radius_coefficients):
        """The actual designed third derivative minus the required real value."""
        signed_sum = self.alternating(all_radius_coefficients,0)
        pair = (self.constant-self.required+self.coefficient*signed_sum,self.radical)
        return pair,self.enclosure(pair)

    def zeroth_coefficient(self,free_radius_coefficients):
        """Every other radius coefficient and all speed coefficients stay free."""
        a,b = self.intercept
        return a-self.alternating(free_radius_coefficients,1),b

    def log_value(self,t,free_radius_coefficients):
        """Exact exponent on the full band under the existing material parameter t."""
        a,b = self.zeroth_coefficient(free_radius_coefficients)
        z = metric.log_basis(t,0)
        extra = sum((rational(value)*metric.log_basis(t,j)
                     for j,value in enumerate(free_radius_coefficients,1)),Q(0))
        return a*z + extra,b*z

    @staticmethod
    def log_direction(t,j):
        if not isinstance(j,int) or j < 1:
            raise ValueError('a free radius direction has positive integer index')
        return metric.log_basis(t,j) - (-1)**j * metric.log_basis(t,0)

    def radius(self,t,base_radius_enclosure,free_radius_coefficients):
        """Enclose the actual projected radius at an existing R860 material row."""
        lo,hi = self.enclosure(self.log_value(t,free_radius_coefficients))
        if lo == hi == 0:
            return metric.I(base_radius_enclosure)
        factor = metric.exppoint(lo)[0],metric.exppoint(hi)[1]
        return metric.mul(base_radius_enclosure,factor)

    def receipt(self):
        return dict(
            cut_norm_squared=metric.pack(self.h2),
            target_length=metric.pack(self.target.length),
            required_third=metric.pack(self.required),
            base_third=metric.pack_interval(self.enclosure((self.constant,self.radical))),
            stored_control_third=metric.pack_interval(self.stored_third),
            radius_coefficient=metric.pack(self.coefficient),
            intercept_a=metric.pack(self.intercept[0]),
            intercept_b_over_positive_cut_norm=metric.pack(self.intercept[1]),
            intercept=metric.pack_interval(self.enclosure(self.intercept)),
            free_radius_indices_start_at=1,
        )
