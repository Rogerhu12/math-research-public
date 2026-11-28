#!/usr/bin/env python3
"""Independent exact point-jet checks of conditional geometry transfer.

These rational algebra fixtures are not accepted research fields, surfaces,
or whole-map certificates.  The checks retain tangential second-jet parts,
nonconformal first jets and the full perturbed normal in the PSD comparison.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

import sympy as sp

import linear_time_geometry_transfer as transfer
from rational_time_jet_bounds import sqrt_upper


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def q(value):
    value = sp.cancel(value)
    return Q(int(value.p),int(value.q))


def norm2(matrix):
    return sum((q(x)**2 for x in matrix),Q(0))


def psd2(matrix):
    return matrix[0,0] >= 0 and matrix[1,1] >= 0 and matrix.det() >= 0


def run():
    checks = []
    def check(name,value):
        if not value:
            raise ArithmeticError(name)
        checks.append(name)
    for case,(scale0,scale1) in enumerate(((Q(1),Q(1)),(Q(6,5),Q(4,5)),(Q(9,10),Q(11,10)))):
        A = sp.Matrix([[scale0,0],[0,scale1],[0,0]])
        metric = A.T*A
        eta = max(abs(scale0*scale0-1),abs(scale1*scale1-1))
        K = Q(3,2)
        # Full coordinate Hessians include substantial tangential terms;
        # replacing B2 by the normal scalar would discard them.
        H = (sp.Matrix([Q(7,3),Q(-4,5),K*scale0*scale0]),
             sp.Matrix([Q(-11,7),Q(3,4),0]),
             sp.Matrix([Q(5,6),Q(-2,9),-K*scale1*scale1]))
        B2 = sqrt_upper(norm2(H[0])+2*norm2(H[1])+norm2(H[2]))
        for sign in (-1,1):
            E = sp.Matrix([[Q(1,1000),Q(-2,1000)],
                           [Q(3,2000),Q(1,2000)],
                           [sign*Q(7,1000),sign*Q(-9,2000)]])
            EH = (sp.Matrix([Q(1,500),0,sign*Q(1,1000)]),
                  sp.Matrix([0,Q(-1,700),sign*Q(1,2000)]),
                  sp.Matrix([Q(-1,900),Q(1,1100),sign*Q(-1,800)]))
            e1 = sqrt_upper(norm2(E))
            b2 = sqrt_upper(norm2(EH[0])+2*norm2(EH[1])+norm2(EH[2]))
            report = transfer.geometry_at_errors(radius=Q(6,5),support=Q(3,5),curvature=K,
                eta=eta,normalized_coordinate_second_upper=B2,
                position_error=Q(1,10000),normalized_first_error=e1,
                normalized_coordinate_second_error=b2)
            Ap = A+E
            normal = Ap[:,0].cross(Ap[:,1])
            area2 = norm2(normal)
            area_lower = area2/sqrt_upper(area2)
            form = sp.Matrix([[normal.dot(H[0]+EH[0]),normal.dot(H[1]+EH[1])],
                              [normal.dot(H[1]+EH[1]),normal.dot(H[2]+EH[2])]])
            upper = report['absolute_principal_curvature_upper']
            for direction in (-1,1):
                check('formal_complete_jet_%d_%d_PSD_%d'%(case,sign,direction),
                      psd2(upper*area_lower*(Ap.T*Ap)+direction*form))
            check('formal_complete_jet_%d_%d_positive_orientation'%(case,sign),
                  normal.dot(A[:,0].cross(A[:,1])) > 0)
            # Adding the same chart acceleration to the two maps must be
            # invisible after projecting the NEW total second jet on n_h.
            for jet,Gamma in enumerate((sp.Matrix([Q(7,4),Q(-3,2)]),
                                       sp.Matrix([Q(-2,3),Q(5,7)]),
                                       sp.Matrix([Q(1,8),Q(-4,9)]))):
                shifted = H[jet]+A*Gamma+EH[jet]+E*Gamma
                check('full_chart_acceleration_cancellation_%d_%d_%d'%(case,sign,jet),
                      sp.cancel(normal.dot(shifted)-normal.dot(H[jet]+EH[jet])) == 0)
    zero = transfer.geometry_at_errors(radius=Q(6,5),support=Q(3,5),curvature=Q(123,10),
        eta=Q(1,1000000),normalized_coordinate_second_upper=Q(1000),
        position_error=Q(0),normalized_first_error=Q(0),normalized_coordinate_second_error=Q(0))
    check('zero_error_curvature_returns_exact_original_K',zero['absolute_principal_curvature_upper'] == Q(123,10))
    check('zero_error_support_and_radius_return_exact_original',zero['support_lower'] == Q(3,5) and zero['radius_upper'] == Q(6,5))
    check('zero_error_normal_is_exactly_zero',zero['normal_difference_upper'] == 0)
    # The search fixture is explicit theorem algebra only. No actual-field
    # source identity or published numerical bound is claimed for its inputs.
    parameters = dict(radius=Q(6,5),support=Q(3,5),curvature=Q(123,10),eta=Q(1,2000000),
        coordinate_Hessian_upper=Q(50),inverse_metric_operator_upper=Q(4),
        M2=Q(100),Mg2=Q(20),Vg1=Q(2))
    minimum = transfer.minimal_time_grid(**parameters)
    n = minimum['minimal_integer_for_these_sufficient_bounds']
    check('exact_minimal_sufficient_integer_passes',
          minimum['reach_over_diameter_lower'] >= Q(3,100)
          and minimum['metric_operator_error_upper'] <= Q(1,1000000))
    previous = transfer.at_time_grid(n-1,**parameters)
    check('exact_preceding_integer_fails_sufficient_gate',
          not previous['embedding_and_reach_proved_under_hypotheses']
          or previous['reach_over_diameter_lower'] < Q(3,100)
          or previous['metric_operator_error_upper'] > Q(1,1000000))
    finer = transfer.at_time_grid(2*n,**parameters)
    check('refinement_reduces_all_three_error_bounds_by_four',
          all(finer[key]*4 == minimum[key] for key in
              ('position_error','normalized_first_error','normalized_coordinate_second_error')))
    check('refinement_improves_geometry_bounds',
          finer['support_lower'] >= minimum['support_lower']
          and finer['absolute_principal_curvature_upper'] <= minimum['absolute_principal_curvature_upper']
          and finer['reach_over_diameter_lower'] >= minimum['reach_over_diameter_lower'])
    try:
        transfer.minimal_time_grid(**{**parameters,'eta':Q(1,1000000)})
    except ValueError:
        check('no_finite_metric_margin_is_not_claimed_complete',True)
    else:
        raise ArithmeticError('A positive time speed at the exact metric threshold was accepted')
    try:
        transfer.at_time_grid(1,**{**parameters,'coordinate_Hessian_upper':50.0})
    except TypeError:
        check('floating_literal_does_not_silently_become_exact',True)
    else:
        raise ArithmeticError('A floating bound bypassed explicit exact conversion')
    unresolved = transfer.geometry_at_errors(radius=Q(6,5),support=Q(3,5),curvature=Q(12),
        eta=Q(0),normalized_coordinate_second_upper=Q(1),position_error=Q(0),
        normalized_first_error=Q(1),normalized_coordinate_second_error=Q(0))
    check('lost_immersion_margin_is_explicitly_unresolved',
          unresolved['status'] == 'conditional_immersion_margin_unresolved'
          and not unresolved['embedding_and_reach_proved_under_hypotheses'])
    return dict(status='exact_conditional_linear_time_geometry_algebra_checks_passed',
        source=ref(__file__),transfer_source=ref(transfer.__file__),
        rational_root_source=ref(Path(transfer.__file__).with_name('rational_time_jet_bounds.py')),
        check_count=len(checks),checks=checks,
        formal_search_fixture_minimal_sufficient_integer=n,
        formal_inputs_are_actual_accepted_field_bounds=False,
        any_actual_tail_prefix_or_native_recomputed=False,
        actual_complete_time_geometry_certified=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args = parser.parse_args()
    value = run()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with args.out.open('x') as stream:
        json.dump(value,stream,indent=2,allow_nan=False);stream.write('\n')
    print(json.dumps(dict(status=value['status'],check_count=value['check_count'],
        receipt=ref(args.out))),flush=True)


if __name__ == '__main__':
    main()
