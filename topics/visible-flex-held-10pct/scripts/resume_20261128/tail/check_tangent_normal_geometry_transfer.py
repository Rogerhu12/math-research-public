#!/usr/bin/env python3
"""One exact normal-cone attainment example and new-formula boundary checks.

The example is point-jet theorem algebra, not an accepted field or a closed
surface. It verifies the normal-equation sign and retains tangential second
jets. It neither reruns the old R99 fixtures nor evaluates any research core,
native stage, prefix, BVP or actual whole-map certificate.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

import tangent_normal_geometry_transfer as sharp


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), Q(0))


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def run():
    checks = []
    def check(name, value):
        if not value:
            raise ArithmeticError(name)
        checks.append(name)

    # The columns of A are orthonormal. C=(I-nn^T)A, so B=C-A has
    # exactly ||B||=3/5 and the actual new normal n has tangent norm 3/5.
    mu = Q(3, 5)
    n = (mu, Q(0), Q(4, 5))
    A = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)))
    B = tuple(tuple(-n[j]*dot(n, col) for j in range(3)) for col in A)
    C = tuple(tuple(a+b for a, b in zip(col, change)) for col, change in zip(A, B))
    check('new_unit_normal_exact', dot(n, n) == 1)
    check('actual_new_normal_equations_both_columns', all(dot(col, n) == 0 for col in C))
    check('old_tangent_projection_equation_sign',
          all(dot(col, n) == -dot(change, n) for col, change in zip(A, B)))
    check('complete_operator_perturbation_norm_attains_mu',
          dot(B[0], B[0]) == mu*mu and dot(B[0], B[1]) == 0 and dot(B[1], B[1]) == 0)
    check('positive_cosine_and_tangent_norm_attain_cone',
          n[2] > 0 and n[2]*n[2] == 1-mu*mu and n[0]*n[0]+n[1]*n[1] == mu*mu)
    position = (Q(-3, 5), Q(0), Q(4, 5))
    check('support_cone_formula_has_correct_sign_and_is_attained',
          dot(position, position) == 1 and dot(position, n) == Q(7, 25))

    # Complete coordinate Hessians contain a nonzero tangential component.
    H11, H12, H22 = (Q(3), Q(0), Q(1)), (Q(0),)*3, (Q(0), Q(0), Q(1))
    B2 = sharp.sqrt_upper(dot(H11, H11)+2*dot(H12, H12)+dot(H22, H22))
    inputs = dict(radius=Q(1), support=Q(4, 5), curvature=Q(1), eta=Q(0),
        normalized_coordinate_second_upper=B2, position_error=Q(0),
        normalized_first_error=mu, normalized_coordinate_second_error=Q(0))
    value = sharp.geometry_at_errors(**inputs)
    check('directed_support_bound_is_below_actual_attained_support',
          0 < value['support_lower'] <= Q(7, 25))
    check('tangential_Hessian_cost_kept_explicit',
          value['full_second_jet_tangent_cost_upper'] == mu*B2)
    # With these diagonal jets, the full two-sided curvature PSD conditions
    # reduce to both diagonal entries, without a numerical eigensolver.
    K = value['absolute_principal_curvature_upper']
    check('new_curvature_controls_both_signed_actual_forms',
          all(K*dot(col, col) >= abs(dot(n, h)) for col, h in ((C[0], H11), (C[1], H22))))
    previous = sharp.original.geometry_at_errors(**inputs)
    check('new_cone_pays_support_where_old_cross_bound_is_unresolved',
          value['support_lower'] > 0 and previous['support_lower'] < 0)
    check('new_tangent_cost_strictly_improves_old_curvature_bound',
          K < previous['absolute_principal_curvature_upper'])

    zero = sharp.geometry_at_errors(**{**inputs, 'normalized_first_error': Q(0)})
    check('zero_error_recovers_exact_original_geometry',
          zero['radius_upper'] == inputs['radius']
          and zero['support_lower'] == inputs['support']
          and zero['absolute_principal_curvature_upper'] == inputs['curvature']
          and zero['normal_difference_upper'] == 0)
    lost = sharp.geometry_at_errors(**{**inputs, 'normalized_first_error': Q(1)})
    check('lost_immersion_margin_remains_explicitly_unresolved',
          lost['status'] == 'conditional_immersion_margin_unresolved'
          and not lost['embedding_and_reach_proved_under_hypotheses'])
    contract = sharp.source_contract()
    check('original_R98_conversion_and_integer_search_are_the_same_code',
          contract['original_at_time_grid_code_object_preserved']
          and contract['original_sufficient_integer_search_code_object_preserved'])
    return dict(status='new_tangent_normal_exact_point_jet_checks_returned',
        source=ref(__file__), transfer=ref(sharp.__file__),
        original_R99_source=ref(sharp.original.__file__), check_count=len(checks), checks=checks,
        exact_formal_normal_tangent=Q(3, 5).__str__(),
        exact_formal_support_attainment=Q(7, 25).__str__(),
        formal_point_jet_is_not_a_complete_surface=True,
        original_R99_fixture_suite_repeated=False,
        actual_field_or_core_or_native_or_J_BVP_audit_called=False,
        actual_spatial_or_time_grid_certified=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    value = run()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x') as stream:
        stream.write(json.dumps(value, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(status=value['status'], check_count=value['check_count'],
        receipt=ref(args.out))), flush=True)


if __name__ == '__main__':
    main()
