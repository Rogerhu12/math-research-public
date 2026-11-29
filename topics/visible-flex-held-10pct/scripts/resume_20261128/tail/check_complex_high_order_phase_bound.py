#!/usr/bin/env python3
"""Check the new exact complex phase functional; no actual field is supplied."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path

import complex_high_order_phase_bound as bound


def weighted(weights, values):
    return (sum(w[0]*v for w, v in zip(weights, values)),
            sum(w[1]*v for w, v in zip(weights, values)))


def check():
    checks, cases = [], []
    def require(value, label):
        if not value:
            raise ArithmeticError(label)
        checks.append(label)

    for j, omega in ((1, Q(4,5)), (2, Q(4,5)), (4, Q(4,5)), (2, Q(1,7))):
        system = bound.phase_system(j, omega)
        xs = system['rational_tangent_half_angle_nodes']
        weights = system['complex_recovery_weights']
        require(xs[0] == 0 and xs[-1] == 3*omega/2 and
                all(a < b for a, b in zip(xs, xs[1:])),
                'ordered_exact_nodes_J'+str(j)+'_Omega'+str(omega))
        circle = [((1-x*x)/(1+x*x), 2*x/(1+x*x)) for x in xs[1:]]
        for h in range(1, j+1):
            powers = [bound.cpower(value, h) for value in circle]
            cosine = [value[0]-1 for value in powers]
            sine = [value[1] for value in powers]
            expected_cosine = (Q(int(h == j)), Q(0))
            expected_sine = (Q(0), Q(int(h == j)))
            require(weighted(weights, cosine) == expected_cosine,
                    'complete_cosine_basis_J'+str(j)+'_h'+str(h)+'_Omega'+str(omega))
            require(weighted(weights, sine) == expected_sine,
                    'complete_sine_basis_J'+str(j)+'_h'+str(h)+'_Omega'+str(omega))
        # A full formal trigonometric polynomial, with every sine/cosine nonzero.
        a = [Q((-1)**h*(h+2), h+1) for h in range(1, j+1)]
        b = [Q((-1)**(h+1)*(2*h+1), h+3) for h in range(1, j+1)]
        differences = []
        for value in circle:
            differences.append(sum(a[h-1]*(bound.cpower(value, h)[0]-1)
                                   + b[h-1]*bound.cpower(value, h)[1]
                                   for h in range(1, j+1)))
        require(weighted(weights, differences) == (a[-1], b[-1]),
                'entire_formal_trigonometric_polynomial_J'+str(j)+'_Omega'+str(omega))
        maximum = max(abs(value) for value in differences)
        require(abs(a[-1]) <= system['real_recovery_l1']*maximum and
                abs(b[-1]) <= system['imaginary_recovery_l1']*maximum,
                'both_exact_component_l1_estimates_J'+str(j)+'_Omega'+str(omega))
        cases.append(dict(system=system, formal_cosine_coefficients=a,
                          formal_sine_coefficients=b,
                          exact_baseline_differences=differences,
                          recovered_top=(a[-1], b[-1])))

    for j, omega in ((0,Q(4,5)), (True,Q(4,5)), (Q(1),Q(4,5)), (1,Q(0)), (1,Q(-1)), (1,0.8)):
        try:
            bound.phase_system(j, omega)
        except (TypeError, ValueError):
            pass
        else:
            raise ArithmeticError('Unsupported/nonexact phase arguments accepted')
    checks.append('unsupported_or_nonexact_inputs_rejected')
    bound.source_contract()
    return dict(status='new_exact_all_sine_complex_phase_functional_checked',
        checker=bound.ref(__file__), helper=bound.ref(bound.__file__),
        check_count=len(checks), case_count=len(cases), checks=checks, cases=cases,
        complete_case_arrays_are_scratch_only=True,
        finite_checks_not_a_substitute_for_all_J_proof=True,
        formal_polynomials_are_not_actual_surface_tensors=True,
        actual_geometry_or_activity_or_delta_E_not_supplied=True,
        original_R93_cosine_only_suite_repeated=False,
        BVP_core_native_full_J_or_continuous_integral_called=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    value=check()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open('x') as stream:
        json.dump(bound.encode(value),stream,indent=2,allow_nan=False)
        stream.write('\n')
    print(json.dumps(dict(status=value['status'],case_count=value['case_count'],
                         check_count=value['check_count'],report=bound.ref(args.out))),
          flush=True)


if __name__=='__main__':
    main()

