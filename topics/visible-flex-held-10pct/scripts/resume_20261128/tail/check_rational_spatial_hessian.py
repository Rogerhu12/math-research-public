#!/usr/bin/env python3
"""Independent exact derivative checks of full spatial Hessian bounds.

Formal rational polynomial jets only; none is a source-approved field.  In
particular this check does not construct or simulate an accepted own return.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'resume_20261126'))
import seam_compare_tail_c2_v2 as algebra
import rational_spatial_hessian_bounds as hessian
from rational_time_jet_bounds import sqrt_upper


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def q(value):
    value = sp.cancel(value)
    return Q(int(value.p),int(value.q))


def run():
    checks = []
    def check(name,value):
        if not value:
            raise ArithmeticError(name)
        checks.append(name)
    left,right=Q(1,8),Q(1,4)
    spectrum=(('planar',-2),('planar',1),('planar',4),('height',0),('height',3))
    polys={('planar',-2):[Q(1,1000),Q(-1,2000),Q(1,7000)],
           ('planar',1):[Q(2,1000),Q(-1,3000)],
           ('planar',4):[Q(-1,2000),Q(1,5000),Q(1,6000)],
           ('height',0):[Q(7,10),Q(1,100),Q(-1,300)],
           ('height',3):[Q(-1,3000),Q(1,4000),Q(1,7000)]}
    result=hessian.complete_tail_hessian(polys,spectrum,left,right,algebra=algebra,
        background_slope_upper=right,background_curvature_upper=Q(1))
    R,theta=sp.symbols('R theta',real=True)
    u=(R-sp.Rational(left.numerator,left.denominator))/sp.Rational((right-left).numerator,(right-left).denominator)
    field=sp.Matrix([R*sp.cos(theta),R*sp.sin(theta),R*R/2])
    for (kind,m),coefficients in polys.items():
        value=sum(sp.Rational(a.numerator,a.denominator)*u**j for j,a in enumerate(coefficients))
        if kind=='planar':
            field+=sp.Matrix([value*sp.cos(m*theta),value*sp.sin(m*theta),0])
        else:
            field+=sp.Matrix([0,0,value*sp.cos(m*theta)])
    polar=[field.diff(R,2),field.diff(R,theta),field.diff(theta,2)]
    x,y=sp.symbols('x y',real=True)
    xp=sp.symbols('xp',positive=True)
    mapped=field.subs({R:sp.sqrt(x*x+y*y),theta:sp.atan(y/x)})
    # Differentiate the actual Cartesian expression, rather than repeat the
    # implementation's connection formulas in the checker.
    cart=[mapped.diff(x,2),mapped.diff(x,y),mapped.diff(y,2)]
    cart=[row.subs({x:xp,y:0}).applyfunc(sp.simplify) for row in cart]
    for j,t in enumerate((Q(0),Q(1,3),Q(1))):
        radius=left+t*(right-left)
        rp=sp.Rational(radius.numerator,radius.denominator)
        polar_values=[row.subs({R:rp,theta:0}) for row in polar]
        cart_values=[row.subs(xp,rp) for row in cart]
        polar_norm=sum(weight*sum(q(z)**2 for z in row) for weight,row in zip((1,2,1),polar_values))
        cart_norm=sum(weight*sum(q(z)**2 for z in row) for weight,row in zip((1,2,1),cart_values))
        check('formal_complete_polar_Hessian_%d'%j,
              polar_norm <= result['physical_R_Hessian_Frobenius_upper']**2)
        check('formal_complete_Cartesian_Hessian_%d'%j,
              cart_norm <= result['Cartesian_Hessian_Frobenius_upper']**2)
    changed={key:list(value) for key,value in polys.items()}
    changed['height',0][2]+=Q(10**6)
    larger=hessian.complete_tail_hessian(changed,spectrum,left,right,algebra=algebra,
        background_slope_upper=right,background_curvature_upper=Q(1))
    check('actual_spatial_zero_mode_derivatives_are_retained',
          larger['Cartesian_Hessian_Frobenius_upper'] > result['Cartesian_Hessian_Frobenius_upper']
          and larger['physical_R_Hessian_Frobenius_upper'] > result['physical_R_Hessian_Frobenius_upper'])
    translated={key:list(value) for key,value in polys.items()}
    translated['height',0][0]+=Q(10**30)
    same=hessian.complete_tail_hessian(translated,spectrum,left,right,algebra=algebra,
        background_slope_upper=right,background_curvature_upper=Q(1))
    check('only_constant_height_translation_has_zero_spatial_Hessian',same==result)
    missing=dict(polys);del missing['height',0]
    try:
        hessian.complete_tail_hessian(missing,spectrum,left,right,algebra=algebra,
            background_slope_upper=right,background_curvature_upper=Q(1))
    except ValueError:
        check('missing_complete_mean_mode_rejected',True)
    else:
        raise ArithmeticError('A missing zero mode was accepted')
    try:
        hessian.complete_tail_hessian(polys,spectrum,Q(0),right,algebra=algebra,
            background_slope_upper=right,background_curvature_upper=Q(1))
    except ValueError:
        check('polar_inverse_frame_is_not_extended_through_the_pole',True)
    else:
        raise ArithmeticError('A singular polar chart was accepted')
    # For a genuine vector Hessian, check g-unit directional jets against
    # the anisotropically normalized complete bound at three radii.
    jets=(sp.Matrix([Q(2),Q(-1,3),Q(7,5)]),sp.Matrix([Q(-2,7),Q(3,2),Q(-5,4)]),
          sp.Matrix([Q(9,4),Q(-2,9),Q(3,7)]))
    physical={key:sqrt_upper(sum(q(z)**2 for z in value))
              for key,value in zip(((2,0),(1,1),(0,2)),jets)}
    for a in (Q(1,5),Q(1),Q(7,5)):
        bound=hessian.prefix_hessian(physical,a)
        for sign in (-1,1):
            v0,v1=Q(3,5),sign*Q(4,5)/a
            check('exact_target_unit_vector_%s_%d'%(a,sign),v0*v0+a*a*v1*v1==1)
            value=jets[0]*v0*v0+2*jets[1]*v0*v1+jets[2]*v1*v1
            check('full_g_normalized_second_jet_%s_%d'%(a,sign),
                  sum(q(z)**2 for z in value)<=bound['normalized_coordinate_second_upper']**2)
        check('two_metric_inverse_factors_not_one_sqrt_%s'%a,
              bound['normalized_coordinate_second_upper'] <=
              bound['inverse_metric_operator_upper']*bound['coordinate_Hessian_Frobenius_upper'])
    # The true rotational paraboloid has Hessian identity in Cartesian
    # coordinates; the supplied background hypotheses hold on this annulus.
    rotational=hessian.complete_tail_hessian({},spectrum,left,right,algebra=algebra,
        background_slope_upper=right,background_curvature_upper=Q(1),background_only=True)
    check('true_background_Cartesian_Hessian_retained',
          rotational['Cartesian_Hessian_Frobenius_upper']**2 >= 2)
    check('annular_target_Cartesian_inverse_bound_is_one',
          rotational['Cartesian_inverse_metric_operator_upper']==1)
    for key in ('physical_R_Hessian_Frobenius_upper','common_arclength_Hessian_Frobenius_upper',
                'Cartesian_Hessian_Frobenius_upper'):
        check('all_actual_chart_types_in_global_H2_'+key,
              result['coordinate_Hessian_Frobenius_upper']>=result[key])
    return dict(status='exact_complete_spatial_Hessian_algebra_checks_passed',
        source=ref(__file__),spatial_algebra_source=ref(hessian.__file__),
        original_polynomial_algebra=ref(algebra.__file__),
        rational_root_source=ref(Path(hessian.__file__).with_name('rational_time_jet_bounds.py')),
        check_count=len(checks),checks=checks,
        formal_inputs_are_actual_accepted_fields=False,
        actual_complete_spatial_Hessian_certified=False,
        any_BVP_native_mean_or_old_certificate_recomputed=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    result=run()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open('x') as stream:
        json.dump(result,stream,indent=2,allow_nan=False);stream.write('\n')
    print(json.dumps(dict(status=result['status'],checks=result['check_count'],receipt=ref(args.out))),flush=True)


if __name__=='__main__':
    main()
