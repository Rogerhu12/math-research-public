#!/usr/bin/env python3
"""Exact phase-frequency and Cartesian chart checks, without any actual field.

SymPy differentiates a finite formal Fourier expression independently; six
formal scalar two-jets check all polar-to-Cartesian Hessian connection terms.
These are algebra checks of a new implementation, not a substitute for the
genuine source and complete coverage gates of the actual time collector.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
sys.path[:0] = [str(HERE),str(SCRIPTS/'resume_20261126')]
import rational_tail_time_bounds as bounds
import seam_compare_tail_c2_v2 as algebra


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def rational(value):
    value = sp.cancel(value)
    return Q(int(value.p),int(value.q))


def run():
    checks = []
    def check(name, value):
        if not value:
            raise ArithmeticError(name)
        checks.append(name)
    left,right,k,omega = Q(1,8),Q(1,4),Q(1,2),Q(4,5)
    keys = (('planar',-2),('planar',1),('planar',4),('height',0),('height',3))
    polynomials = {
        ('planar',-2):[Q(1,1000),Q(-2,1000),Q(1,1000)],
        ('planar',1):[Q(3,10000),Q(1,10000)],
        ('planar',4):[Q(-1,10000),Q(2,10000),Q(3,10000)],
        ('height',0):[Q(7,20),Q(11,13),Q(-2,9)],
        ('height',3):[Q(1,10000),Q(-1,20000),Q(1,30000)]}
    result = bounds.complete_fourier_span(polynomials,keys,left,right,
        curvature=k,phase_end=omega,held_center_norm=Q(0),algebra=algebra,
        arclength_radius_second_upper=Q(8))
    R,theta,alpha = sp.symbols('R theta alpha',real=True)
    u = (R-sp.Rational(left.numerator,left.denominator))/sp.Rational((right-left).numerator,(right-left).denominator)
    planar = R*sp.exp(sp.I*(theta+(sp.Rational(k.numerator,k.denominator)-1)*alpha))
    height = sp.Integer(0)
    for (kind,m),poly in polynomials.items():
        coefficient = sum(sp.Rational(v.numerator,v.denominator)*u**j for j,v in enumerate(poly))
        if kind == 'planar':
            planar += coefficient*sp.exp(sp.I*(m*theta+(sp.Rational(k.numerator,k.denominator)-m)*alpha))
        else:
            height += coefficient*sp.cos(m*(theta-alpha))
    for time_order,entries,name in ((2,result['time_second_six_jets'],'second'),
                                    (1,result['time_first_spatial_jets'],'first')):
        for (r,j),upper in entries.items():
            z = sp.diff(planar,R,r,theta,j,alpha,time_order)
            h = sp.diff(height,R,r,theta,j,alpha,time_order)
            for index,t in enumerate((Q(0),Q(1,3),Q(1))):
                radius = left+t*(right-left)
                substitution = {R:sp.Rational(radius.numerator,radius.denominator),theta:0,alpha:0}
                zz,hh = sp.expand_complex(z.subs(substitution)),h.subs(substitution)
                norm2 = rational(sp.re(zz)**2+sp.im(zz)**2+hh**2)*omega**(2*time_order)
                check('formal_full_spectrum_%s_%d_%d_point_%d'%(name,r,j,index),norm2 <= upper*upper)
    changed = dict(polynomials)
    changed['height',0] = [Q(10**40),Q(-10**50),Q(10**60)]
    second = bounds.complete_fourier_span(changed,keys,left,right,
        curvature=k,phase_end=omega,held_center_norm=Q(0),algebra=algebra,
        arclength_radius_second_upper=Q(8))
    check('complete_checked_nonrotating_mean_annihilates_exactly',
          result['time_second_six_jets'] == second['time_second_six_jets']
          and result['time_first_spatial_jets'] == second['time_first_spatial_jets'])
    missing = dict(polynomials);del missing['height',0]
    try:
        bounds.complete_fourier_span(missing,keys,left,right,curvature=k,phase_end=omega,
            held_center_norm=Q(0),algebra=algebra,arclength_radius_second_upper=Q(8))
    except ValueError:
        check('missing_zero_mode_is_rejected_before_annihilation',True)
    else:
        raise ArithmeticError('An incomplete spectrum was accepted')
    # At theta=0 these six basis polynomials span arbitrary scalar two-jets.
    # The general point follows by rotation. Each connection term is checked.
    x,y = sp.symbols('x y',real=True)
    xp = sp.symbols('xp',positive=True)
    radial,angle = sp.sqrt(x*x+y*y),sp.atan(y/x)
    for index,f in enumerate((sp.Integer(1),R,theta,R*R,R*theta,theta*theta)):
        cartesian = f.subs({R:radial,theta:angle})
        expected = [sp.diff(f,R,2),sp.diff(f,R,theta)/R-sp.diff(f,theta)/R**2,
                    sp.diff(f,theta,2)/R**2+sp.diff(f,R)/R]
        actual = [sp.diff(cartesian,x,2),sp.diff(cartesian,x,y),sp.diff(cartesian,y,2)]
        for coordinate,(a,b) in enumerate(zip(actual,expected)):
            aa = sp.simplify(a.subs({x:xp,y:0}))
            bb = sp.simplify(b.subs({R:xp,theta:0}))
            check('full_Cartesian_connection_basis_%d_entry_%d'%(index,coordinate),
                  sp.simplify(aa-bb) == 0)
    # The original Span API really exposes provenance, not an invented
    # metadata property. Constructing this formal object reads no tail data.
    span = algebra.Span(left,right,polynomials,{'kind':'formal_algebra_only'})
    check('original_complete_span_API',span.provenance['kind'] == 'formal_algebra_only')
    disk = bounds.fixed_cartesian_disk(Q(1,20),curvature=Q(1),phase_end=omega,
        held_center_norm=Q(3))
    check('k_equal_one_disk_derivative_is_pure_translation',
          disk['normalized_jacobian_time_first'] == 0
          and disk['normalized_jacobian_time_second'] == 0
          and disk['Hessian_time_second_identically_zero'] is True)
    for key in ('physical_R_coordinate_C2_time_second','common_arclength_coordinate_C2_time_second',
                'Cartesian_annulus_coordinate_C2_time_second'):
        check('all_explicit_atlas_norms_in_global_bound_'+key,
              result[key] <= result['coordinate_C2_time_second'])
    return dict(status='exact_full_spectrum_tail_time_and_chart_algebra_checks_passed',
        check_count=len(checks),checks=checks,source=ref(__file__),
        time_algebra=ref(bounds.__file__),original_polynomial_algebra=ref(algebra.__file__),
        algebra_inputs_are_actual_accepted_fields=False,
        actual_native_or_mean_or_old_tail_executed=False,
        complete_field_time_constants_certified=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    result = run()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.out.exists():
        raise FileExistsError('Keep the actual earlier algebra receipt')
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(status=result['status'],checks=result['check_count'],result=ref(args.out))),flush=True)


if __name__ == '__main__':
    main()
