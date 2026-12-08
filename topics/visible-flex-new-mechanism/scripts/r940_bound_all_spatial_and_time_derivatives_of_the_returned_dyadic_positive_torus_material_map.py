"""Exact uniform bounds for the two-component cubic registration used by
the full torus solve. Coefficient differences are Python integers. The
quintic clock is monotone with derivative at most 15/8 on its unit interval.
"""
import math
from fractions import Fraction
import numpy as np

def quantitative_map(c,Q,total_time=Fraction(7,10)):
    from r940_register_the_full_dynamic_radius_torus_by_two_proved_positive_periodic_charts_and_price_its_unchanged_images_in_one_material_atlas import integral_det,Q as fixed_unit
    if int(Q)!=fixed_unit:raise ValueError('unexpected dyadic spatial denominator')
    a=np.asarray(c,dtype=object)
    if a.ndim!=4 or a.shape[3]!=2 or len(a)<2:raise ValueError('torus chart coefficient dimensions')
    total_time=min(total_time,Fraction.from_float(.7))
    nt,n,m,_=a.shape
    def difference(v,axis,scale):return (np.roll(v,-1,axis=axis)-v)*scale
    def upper(v):return tuple(int(z) for z in np.max(abs(v),axis=(0,1,2)))
    dx=difference(a,1,n);du=difference(a,2,m)
    first_a=dx.copy();first_b=du.copy();first_a[...,0]+=int(Q);first_b[...,1]+=int(Q)
    component=upper(first_a)+upper(first_b)
    num=sum(z*z for z in component);top=math.isqrt(num)
    if top*top<num:top+=1
    determinant=integral_det(np.asarray(c,dtype=np.int64))
    if determinant<=0:raise ArithmeticError('global orientation absent')
    hess=[upper(difference(dx,1,n)),upper(difference(dx,2,m)),upper(difference(du,2,m))]
    ht=(nt-1)*Fraction(15,8)/total_time
    time=[str(ht_fraction*Fraction(x,int(Q))) for ht_fraction,x in [(ht,z) for z in upper(a[1:]-a[:-1])]]
    mixed=[[str(ht*Fraction(x,int(Q))) for x in upper(v[1:]-v[:-1])] for v in (dx,du)]
    return dict(determinant_lower=str(Fraction(int(determinant),int(Q)**2)),
       jacobian_operator_upper=str(Fraction(top,int(Q))),
       jacobian_minimum_singular_lower=str(Fraction(int(determinant),top*int(Q))),
       spatial_hessian_component_upper=[[str(Fraction(x,int(Q))) for x in z] for z in hess],
       phase_velocity_component_upper=time,spatial_phase_derivative_upper=mixed)
