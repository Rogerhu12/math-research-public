#!/usr/bin/env python3
"""Exact elementary forward-error pieces for the unchanged material core.

The executed calculation consumes the two existing complete R102 coefficient
reports and proves a stopping-residual inverse-angle bound C0+Cs*epsilon_sin.
No libm error is assumed, no core/rule/field/Jacobian is called, and no R102 or
ideal quadrature computation is repeated. Pure APIs additionally describe the
original affine graph, complete dot/cumsum envelopes, and true-threefold centre
residual. Their application still needs their declared actual inputs.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime,timezone
from fractions import Fraction as Q
import hashlib
import json
from math import isqrt
from pathlib import Path
import resource
import time


UNIT=Q(1,2**53)
HALF_SUBNORMAL=Q(1,2**1075)
MATERIAL_SHA='1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20'
SUPPORT_SHA='a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead'
R102_REPORTS={
 '7db6e114eadcb833bbb892d1c4b00756033dbd189118ba8ca1d40ead7ddd99fb':
  'historical_accepted_lambda0128_M24',
 'fe12e619648ca5abdbdb1450bada7fe690707dd4e0ece981666f6f00ccd624cb':
  'returned_lambda0256_M32_metric_failed_not_accepted'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path=Path(path).resolve()
    return dict(path=str(path),sha256=sha(path),bytes=path.stat().st_size)


def power2(exponent):
    return Q(2**exponent) if exponent>=0 else Q(1,2**(-exponent))


def round_binary64(value):
    """Exact rational model of finite RN-even binary64, including subnormals."""
    value=Q(value)
    if value==0:
        return Q(0)
    sign=-1 if value<0 else 1
    value=abs(value)
    exponent=value.numerator.bit_length()-value.denominator.bit_length()
    if value<power2(exponent):
        exponent-=1
    quantum=power2(max(exponent-52,-1074))
    ratio=value/quantum
    quotient,remainder=divmod(ratio.numerator,ratio.denominator)
    if 2*remainder>ratio.denominator or (2*remainder==ratio.denominator and quotient%2):
        quotient+=1
    answer=quotient*quantum
    if answer>=power2(1024):
        raise OverflowError('The declared no-overflow binary64 model does not apply')
    return sign*answer


def gamma(operations):
    if type(operations) is not int or operations<0 or operations*UNIT>=1:
        raise ValueError('Use a finite declared elementary-operation path')
    return operations*UNIT/(1-operations*UNIT)


def subnormal_allowance(operations):
    return operations*HALF_SUBNORMAL/(1-operations*UNIT)


@dataclass(frozen=True)
class Bound:
    """True absolute magnitude and computed-minus-true absolute error."""
    magnitude: Q
    error: Q=Q(0)

    def __post_init__(self):
        object.__setattr__(self,'magnitude',Q(self.magnitude))
        object.__setattr__(self,'error',Q(self.error))
        if min(self.magnitude,self.error)<0:
            raise ValueError('Magnitude/error bounds must be nonnegative')


def add(a,b):
    magnitude=a.magnitude+b.magnitude
    transported=a.error+b.error
    return Bound(magnitude,transported+UNIT*(magnitude+transported)+HALF_SUBNORMAL)


def multiply(a,b):
    magnitude=a.magnitude*b.magnitude
    transported=a.magnitude*b.error+b.magnitude*a.error+a.error*b.error
    return Bound(magnitude,transported+UNIT*(magnitude+transported)+HALF_SUBNORMAL)


def divide(a,b,true_denominator_lower):
    lower=Q(true_denominator_lower)
    if lower<=b.error or lower<=0:
        raise ValueError('The computed divisor must stay separated from zero')
    magnitude=a.magnitude/lower
    transported=(a.error+magnitude*b.error)/(lower-b.error)
    rounded=UNIT*(a.magnitude+a.error)/(lower-b.error)+HALF_SUBNORMAL
    return Bound(magnitude,transported+rounded)


def complete_dot(weights,points):
    """Every product/term retained; any direct binary tree of <=2N operations."""
    weights=list(map(Q,weights));points=list(points)
    if not weights or len(weights)!=len(points):
        raise ValueError('Use every complete weight/point entry')
    magnitude=sum((abs(w)*p.magnitude for w,p in zip(weights,points)),Q(0))
    transported=sum((abs(w)*p.error for w,p in zip(weights,points)),Q(0))
    count=2*len(weights)
    return Bound(magnitude,transported+gamma(count)*(magnitude+transported)
                 +subnormal_allowance(count))


def complete_cumsum_prefixes(increments):
    """All prefixes, with a bound independent of summation-tree association."""
    magnitude=error=Q(0);result=[]
    for count,increment in enumerate(increments,1):
        magnitude+=increment.magnitude;error+=increment.error
        rounds=count-1
        result.append(Bound(magnitude,error+gamma(rounds)*(magnitude+error)
                            +subnormal_allowance(rounds)))
    return result


def source_affine_node(a,b,gx,*,halfperiod=None):
    """Exact RN model of the literal source expression; no rule is generated."""
    a,b,gx=map(Q,(a,b,gx))
    for value in (a,b,gx):
        if round_binary64(value)!=value:
            raise ValueError('Affine inputs must be actual finite binary64 literals')
    summed=round_binary64(a+b)
    midpoint=round_binary64(summed/2)
    width=round_binary64(b-a)
    product=round_binary64(width*gx)
    shift=round_binary64(product/2)
    node=round_binary64(midpoint+shift)
    exact=(a+b)/2+(b-a)*gx/2
    if halfperiod is not None:
        halfperiod=Q(halfperiod)
        if round_binary64(halfperiod)!=halfperiod:
            raise ValueError('Use the literal actual halfperiod')
        node=round_binary64(halfperiod+node)
        exact+=halfperiod
    return dict(rounded_node_exact=str(node),literal_exact_affine_node=str(exact),
                signed_affine_rounding_error_exact=str(node-exact),
                absolute_affine_rounding_error_exact=str(abs(node-exact)))


def source_gauss_real_component(a,b,original_weights,point_bounds):
    """Original real einsum -> multiply(b-a) -> divide2 envelope, no evaluation."""
    a,b=Q(a),Q(b)
    if a>b or round_binary64(a)!=a or round_binary64(b)!=b:
        raise ValueError('Require ordered literal original panel endpoints')
    weights=list(map(Q,original_weights))
    if len(weights)!=12 or any(round_binary64(w)!=w for w in weights):
        raise ValueError('Use all twelve actual original unnormalized weights')
    raw=complete_dot(weights,point_bounds)
    exact_width=b-a;actual_width=round_binary64(exact_width)
    scaled=multiply(raw,Bound(abs(exact_width),abs(actual_width-exact_width)))
    return divide(scaled,Bound(2),2)


def unit_complex_error(phase_error,certified_exp_i_error):
    """The second argument is mandatory; no libm constant is supplied here."""
    phase_error,primitive=Q(phase_error),Q(certified_exp_i_error)
    if min(phase_error,primitive)<0:
        raise ValueError('Both independent error certificates are required')
    return min(Q(2),phase_error)+primitive


def centre_from_actual_residual(real_centre,endpoint_real,endpoint_imag,endpoint_error,*,root_bits=96):
    """Certify an existing output against D*=-3/2+i sqrt(3)/2, without libm."""
    c,pr,pi,error=map(Q,(real_centre,endpoint_real,endpoint_imag,endpoint_error))
    if error<0 or type(root_bits) is not int or root_bits<1:
        raise ValueError('Use a nonnegative full complex endpoint error')
    scale=2**root_bits;lower_integer=isqrt(3*scale*scale)
    low,high=Q(lower_integer,scale),Q(lower_integer+1,scale)
    real=abs(-3*c/2-pr)
    imaginary=max(abs(c*low/2-pi),abs(c*high/2-pi))
    residual=real+imaginary  # The complex Euclidean norm is <= this L1 bound.
    return dict(sqrt3_lower_exact=str(low),sqrt3_upper_exact=str(high),
        complete_centre_residual_upper_exact=str(residual),
        centre_error_upper_exact=str((residual+error)/low),
        original_expm1_or_complex_division_reexecuted=False,
        libm_accuracy_hypothesis_required_for_this_residual_step=False)


def arc_inverse_symbolic_bound(coefficients,rho_lower,target_magnitude,*,base_mode=3):
    """A posteriori |phi_hat-phi(u)| <= C0 + Cs*epsilon_sin.

    The primitive hypothesis is |computed sin(z)-sin(z)|<=epsilon_sin at every
    actual finite argument. Elementary arithmetic obeys RN-even binary64 with
    gradual underflow and no overflow; the direct dot has <=2M rounding steps.
    The final successful ORIGINAL residual test, not an iteration count or its
    computed rho, is used. The true positive rho lower bound is independent.
    """
    coefficients=list(map(Q,coefficients));rho_lower=Q(rho_lower);U=Q(target_magnitude)
    if not coefficients or rho_lower<=0 or U<0 or base_mode!=3:
        raise ValueError('Use the full true threefold support and positive paid rho lower bound')
    columns=[];C=S=Sm=B=Q(0)
    for j,a in enumerate(coefficients,1):
        m=base_mode*j
        if m*m>=2**53 or round_binary64(a)!=a:
            raise ValueError('Use every finite literal coefficient and exact source integer frequency')
        exact=Q(1-m*m)*a/m
        computed=round_binary64(round_binary64(Q(1-m*m)*a)/m)
        C+=abs(exact);S+=abs(computed);Sm+=m*abs(computed);B+=abs(computed-exact)
        columns.append(dict(index=j,normal_angle_frequency=m,
            physical_support_coefficient_exact=str(a),true_arc_coefficient_exact=str(exact),
            source_RN_arc_coefficient_exact=str(computed),
            absolute_coefficient_rounding_error_exact=str(abs(computed-exact))))
    count=2*len(coefficients);g=gamma(count);h=subnormal_allowance(count)
    a=UNIT*Sm+UNIT*(2+UNIT)
    if not a<1:
        raise ValueError('The phase-magnitude elimination denominator must be positive')
    dmag=(1+g)*S+h
    b0=B+S*HALF_SUBNORMAL+g*S+h+UNIT*(2+UNIT)*dmag+UNIT*U+(2+UNIT)*HALF_SUBNORMAL
    bs=(1+UNIT)**2*(1+g)*S
    tau=Q.from_float(3e-13)  # Exact bit value of the literal original threshold.
    R=(1+UNIT)*tau*max(Q(1),U)+HALF_SUBNORMAL
    residual0=(R+b0+a*(U+C))/(1-a)
    residuals=bs/(1-a)
    return dict(complete_support_columns=len(coefficients),normal_angle_frequencies_not_computational_bins=True,
        target_magnitude_upper_exact=str(U),true_global_rho_lower_exact=str(rho_lower),
        original_successful_residual_threshold_literal_exact=str(tau),
        complete_source_arc_coefficient_rounding=columns,
        absolute_true_arc_coefficient_sum_exact=str(C),
        absolute_source_RN_arc_coefficient_sum_exact=str(S),
        frequency_weighted_source_RN_coefficient_sum_exact=str(Sm),
        complete_arc_coefficient_rounding_L1_exact=str(B),
        derivative_error_self_coefficient_exact=str(a),
        residual_stopping_and_roundoff_intercept_exact=str(residual0),
        residual_sine_primitive_error_multiplier_exact=str(residuals),
        inverse_angle_stopping_and_roundoff_intercept_exact=str(residual0/rho_lower),
        inverse_angle_sine_primitive_error_multiplier_exact=str(residuals/rho_lower),
        phi_magnitude_elimination_uses_no_bracket_or_iteration_convergence_assumption=True,
        cosine_accuracy_not_required_for_this_successful_residual_implication=True,
        sine_primitive_error_not_assigned=True,
        actual_current_process_or_historical_ufunc_accuracy_not_verified=True)


def outward(value,digits=12):
    value=Q(value)
    if value<0:
        raise ValueError('A nonnegative upper endpoint is required')
    if not value:return dict(upper_exact='0',display=0.)
    exponent=len(str(value.numerator))-len(str(value.denominator))
    quantum=Q(10**exponent) if exponent>=0 else Q(1,10**(-exponent))
    if value<quantum:exponent-=1
    exponent-=digits-1
    quantum=Q(10**exponent) if exponent>=0 else Q(1,10**(-exponent))
    ratio=value/quantum
    endpoint=(-((-ratio.numerator)//ratio.denominator))*quantum
    return dict(upper_exact=str(endpoint),display=float(endpoint))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--r102-report',type=Path,action='append',required=True)
    parser.add_argument('--material-source',type=Path,required=True)
    parser.add_argument('--support-source',type=Path,required=True)
    parser.add_argument('--target-magnitude',type=Q,default=Q(3))
    parser.add_argument('--outdir',type=Path,required=True)
    args=parser.parse_args();start=time.monotonic()
    if sha(args.material_source)!=MATERIAL_SHA or sha(args.support_source)!=SUPPORT_SHA:
        raise ValueError('Use the exact original material and inverse-support sources')
    if len(args.r102_report)!=2 or {sha(p) for p in args.r102_report}!=set(R102_REPORTS):
        raise ValueError('Consume the two actually paid complete R102 inputs once each')
    results=[]
    for path in args.r102_report:
        data=json.loads(path.read_text());r4=next(row for row in data['window_cases'] if row['r']==4)
        coefficients=list(map(Q,data['complete_support_coefficients_exact']))
        if len(coefficients)!=data['source_modes']:
            raise ValueError('Every actual physical coefficient is required')
        value=arc_inverse_symbolic_bound(coefficients,Q(r4['rho_lower_exact']),args.target_magnitude)
        value.update(source_report=ref(path),source_role=R102_REPORTS[sha(path)],
            source_run=data['source_run'],source_run_sha256=data['source_run_sha256'],
            source_raw_sha256=data['raw_sha256'],source_physical_sha256=data['physical_sha256'],
            source_lambda_exact=data['source_lambda_exact'])
        value['outward_scalar_summary']={name:outward(Q(value[name])) for name in
            ('inverse_angle_stopping_and_roundoff_intercept_exact',
             'inverse_angle_sine_primitive_error_multiplier_exact')}
        results.append(value)
    output=args.outdir.resolve();output.mkdir(parents=True,exist_ok=False)
    report=dict(schema='actual_coefficients_conditional_elementary_inverse_forward_budget_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(),source=ref(__file__),
        original_material_source=ref(args.material_source),original_support_source=ref(args.support_source),
        arithmetic='Exact Fraction; exact finite RN-even binary64 coefficient model; outward rational scalar endpoints',
        assumed_unit_roundoff_exact=str(UNIT),assumed_additive_half_subnormal_exact=str(HALF_SUBNORMAL),
        actual_primitive_libm_error_certified=False,actual_runtime_rounding_contract_verified=False,
        original_core_or_rule_or_field_or_J_or_BVP_called=False,
        R102_or_ideal_or_previous_integral_budget_recomputed=False,
        actual_affine_points_or_centre_or_cumsum_inputs_observed=False,
        complete_conditional_inverse_results=results,
        seconds=time.monotonic()-start,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    path=output/'report.json'
    with path.open('x') as stream:json.dump(report,stream,indent=2,allow_nan=False);stream.write('\n')
    print(json.dumps(dict(status='complete_actual_coefficients_conditional_inverse_budget_computed',
        report=ref(path),seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB'],
        actual_core_rule_field_or_J_called=False,libm_accuracy_not_assumed=True)),flush=True)


if __name__=='__main__':main()
