#!/usr/bin/env python3
"""One exact new complex-activity witness check, without a surface or model."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import third_activity_two_time_bound as bound


def check():
    labels = []
    def require(value,label):
        if not value:
            raise ArithmeticError(label)
        labels.append(label)

    # Formal exact trigonometric data, not an evaluated geometric input.
    # The nonzero imaginary coefficient attains the algebraic minimax ratio.
    c,s = Q(3,5),Q(4,5)
    a,b,cap = Q(1),-Q(21,22),Q(7,3)
    d1 = cap*(a*(c-1)-b*s)/2
    d2 = cap*(a*(2*c*c-2)-b*(2*s*c))/2
    require(c*c+s*s==1 and c>0 and s>0,'formal_exact_trigonometric_circle')
    require(b!=0,'imaginary_activity_is_not_set_to_zero')
    require(2*s*c*d1-s*d2==cap*a*s*(1-c),'weighted_identity_eliminates_imaginary_term')
    require(d1==-d2 and d1==Q(14,33),'both_baseline_gaps_attain_minimax_with_opposite_signs')
    require(max(abs(d1),abs(d2))==cap*abs(a)*(1-c)/(1+2*c),
            'exact_ratio_is_sharp_with_only_real_activity_information')
    factor,upper = bound.two_time_factor(Q(4,5))
    require(upper==Q(229,625) and factor==Q(132,361),'actual_declared_rational_phase_formula')
    require(factor>Q(7,20),'midpoint_final_ratio_exceeds_previous_interior_pair_majorant')
    for bad in (Q(0),Q(-1),Q(1001,1000)):
        try:
            bound.two_time_factor(bad)
        except ValueError:
            pass
        else:
            raise ArithmeticError('unsupported phase range was accepted')
    labels.append('unsupported_phase_ranges_remain_explicit')
    bound.source_contract()
    return dict(status='new_exact_complex_activity_two_time_identity_checked',
        checker=bound.ref(__file__),helper=bound.ref(bound.__file__),
        check_count=len(labels),checks=labels,
        formal_complex_coefficients_are_not_an_actual_surface=True,
        actual_complete_source_geometry_moment_or_delta_E_supplied=False,
        original_R93_finite_order_suite_repeated=False,
        core_native_BVP_matrix_or_continuous_integral_called=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    value=check()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open('x') as stream:
        json.dump(value,stream,indent=2,allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(status=value['status'],check_count=value['check_count'],
        report=bound.ref(args.out))),flush=True)


if __name__=='__main__':
    main()

