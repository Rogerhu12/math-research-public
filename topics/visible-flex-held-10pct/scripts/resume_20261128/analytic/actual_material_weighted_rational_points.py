#!/usr/bin/env python3
"""Strict true weighted point intervals from the complete actual M40 capture.

Reuse the existing rational outward/Taylor trigonometric primitives. Solve the
normal-angle inverse using a certified residual and a global exact rho lower
bound; all floating/libm/core evaluators are absent. Every actual binary GL12
node is used in each of the 24 exact reference transition panels. Geometry,
all physical phase columns, all physical curvature columns, and all weighted
columns are retained. This is a point certificate, not a complete integration
error or an acceptance statement about the surrounding finite BVP.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import isqrt
import os
from pathlib import Path
import resource
import time


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
RATIONAL_SOURCE = SCRIPTS / 'resume_closed/certify_protected_arc_curvature_dual.py'
RATIONAL_SHA = '00132335adb74e1f889d97fc8bb9060d0808ec51746c5603304992f3be8601d1'
CAPTURE_HELPER_SHA = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
ACTUAL_CAPTURE_SHA = 'fcb02c86cfdf385047b7276ddde2f2543e20e1e267a8e7d364d0fbc1799e5768'
BINDING_REPORT_SHA = '047b79a934de7c638afc470f31f343fc8d2c8729215105a478917a8bae909a15'
STEP = (Q(0), Q(0), Q(0), Q(0), Q(0), Q(126), Q(-420), Q(540), Q(-315), Q(70))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def load(name, path, digest):
    if sha(path) != digest:
        raise ValueError('A frozen primitive or actual capture implementation changed: ' + str(path))
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def encode(interval):
    return [str(interval[0]), str(interval[1])]


def width(interval):
    if interval[0] > interval[1]:
        raise ArithmeticError('An interval became empty')
    return interval[1]-interval[0]


def absmax(interval):
    return max(abs(interval[0]), abs(interval[1]))


def exact_poly(coefficients, value):
    result = Q(0)
    for coefficient in reversed(coefficients):
        result = result*value+coefficient
    return result


def sqrt_upper(value, digits=80):
    value = Q(value)
    if value < 0:
        raise ValueError('A nonnegative complete squared norm is required')
    scale = 10**digits
    n = (value.numerator*scale*scale)//value.denominator
    root = isqrt(n)
    if Q(root*root, scale*scale) < value:
        root += 1
    return Q(root, scale)


def upper_decimal(value, digits=12):
    value = Q(value)
    if value < 0:
        raise ValueError('Use a nonnegative upper bound')
    if value == 0:
        return dict(upper_exact='0', display=0.)
    exponent = len(str(value.numerator))-len(str(value.denominator))
    unit = Q(10**exponent) if exponent >= 0 else Q(1, 10**(-exponent))
    if value < unit:
        exponent -= 1
    exponent -= digits-1
    unit = Q(10**exponent) if exponent >= 0 else Q(1, 10**(-exponent))
    ratio = value/unit
    upper = Q(-((-ratio.numerator)//ratio.denominator))*unit
    return dict(upper_exact=str(upper), display=float(upper))


class CompleteSupportPointOracle:
    def __init__(self, coefficients, rational):
        self.a = tuple(map(Q, coefficients))
        self.m = tuple(3*(j+1) for j in range(len(self.a)))
        self.d = tuple(1-m*m for m in self.m)
        self.b = tuple(d*a for d, a in zip(self.d, self.a))
        self.parity = tuple((-1)**(j+1) for j in range(len(self.a)))
        self.shifted_b = tuple(s*b for s, b in zip(self.parity, self.b))
        self.A = sum(map(abs, self.b), Q(0))
        self.rho_lower, self.rho_upper = 1-self.A, 1+self.A
        self.arc_shift_bound = sum((abs(b)/m for b, m in zip(self.b, self.m)), Q(0))
        if self.rho_lower <= 0:
            raise ValueError('The complete actual coefficients do not satisfy this positive-rho sufficient bound')
        self.K = rational
        self.pi = rational.pi_interval()
        self.halfperiod = rational.scale(self.pi, Q(1, 3))
        self.root_radius_goal = Q(1, 2**150)

    def sincos_harmonics(self, offset_box):
        K = self.K
        if offset_box[0] < 0:
            raise ValueError('This explicitly positive-half-sector query has left its declared branch')
        sb, cb = K.sincos(K.scale(offset_box, 3))
        sb = max(Q(-1), sb[0]), min(Q(1), sb[1])
        cb = max(Q(-1), cb[0]), min(Q(1), cb[1])
        width(sb); width(cb)
        sin_j, cos_j = K.point(0), K.point(1)
        result = []
        for _ in self.m:
            next_sin = K.add(K.mul(sin_j, cb), K.mul(cos_j, sb))
            next_cos = K.sub(K.mul(cos_j, cb), K.mul(sin_j, sb))
            sin_j = max(Q(-1), next_sin[0]), min(Q(1), next_sin[1])
            cos_j = max(Q(-1), next_cos[0]), min(Q(1), next_cos[1])
            width(sin_j); width(cos_j)
            result.append((sin_j, cos_j))
        return result

    def arc_and_rho(self, center):
        K = self.K
        harmonics = self.sincos_harmonics(K.point(center))
        arc, rho = K.point(center), K.point(1)
        for m, b, (sine, cosine) in zip(self.m, self.shifted_b, harmonics):
            arc = K.add(arc, K.scale(sine, b/m))
            rho = K.add(rho, K.scale(cosine, b))
        rho = max(rho[0], self.rho_lower), min(rho[1], self.rho_upper)
        if rho[0] <= 0:
            raise ArithmeticError('A proven positive derivative was lost')
        width(rho)
        return arc, rho

    def inverse_offset(self, target):
        """Every returned interval follows from a rigorous residual / rho_lower.

        The Newton proposals are rational choices of centers, not a convergence
        theorem. The final enclosure does not use a floating seed or bracket
        accuracy. A bounded unsuccessful search raises rather than inventing a
        root. Its maintained bracket is only a search aid.
        """
        target = Q(target)
        low, high = target-self.arc_shift_bound, target+self.arc_shift_bound
        if low <= 0:
            raise ValueError('This complete positive-half query requires a positive initial bracket')
        center = target
        for iteration in range(80):
            arc, rho = self.arc_and_rho(center)
            residual = self.K.sub(arc, self.K.point(target))
            radius = absmax(residual)/self.rho_lower
            box = self.K.outward(center-radius, center+radius)
            if radius <= self.root_radius_goal:
                return box, dict(iterations=iteration+1, center_exact=str(center),
                    complete_residual_enclosure_exact=encode(residual),
                    global_rho_lower_exact=str(self.rho_lower),
                    certified_radius_exact=str(radius),
                    floating_seed_or_libm_or_iteration_convergence_used_as_proof=False)
            if residual[1] < 0:
                low = max(low, center)
            elif residual[0] > 0:
                high = min(high, center)
            if low >= high:
                raise ArithmeticError('The exact monotone search bracket became empty')
            proposal = center-(residual[0]+residual[1])/(rho[0]+rho[1])
            if not low < proposal < high:
                proposal = (low+high)/2
            # This is only a new exact rational center; no enclosure is rounded
            # inward.  Its verified residual at the next iteration pays it.
            scale = 10**70
            center = Q((proposal.numerator*scale)//proposal.denominator, scale)
            if not low < center < high:
                center = (low+high)/2
        raise ArithmeticError('The rational point search did not reach its declared enclosure width')

    def full_weighted_point(self, offset, S, transition, k):
        K = self.K
        offset, S, transition, k = map(Q, (offset, S, transition, k))
        unit = (offset-S)/transition
        if not 0 < unit < 1:
            raise ValueError('Use the actual interior rule points of the complete transition panels')
        chi = 1-exact_poly(STEP, unit)
        if not 0 < chi < 1:
            raise ArithmeticError('The exact r4 window value left its strict interior range')
        normal_offset, inverse = self.inverse_offset(offset)
        harmonics = self.sincos_harmonics(normal_offset)
        rho, rho_phi = K.point(1), K.point(0)
        original_sincos = []
        for m, b, parity, (sine, cosine) in zip(self.m, self.b, self.parity, harmonics):
            sine, cosine = K.scale(sine, parity), K.scale(cosine, parity)
            original_sincos.append((sine, cosine))
            rho = K.add(rho, K.scale(cosine, b))
            rho_phi = K.sub(rho_phi, K.scale(sine, m*b))
        rho = max(rho[0], self.rho_lower), min(rho[1], self.rho_upper)
        if rho[0] <= 0:
            raise ArithmeticError('The true actual support radius must stay positive')
        width(rho)
        kappa = K.divide(K.point(1), rho)
        rho_squared = K.mul(rho, rho)
        phi_columns, kappa_columns = [], []
        weighted = [K.scale(K.sub(K.point(k), kappa), chi)]
        for m, d, (sine, cosine) in zip(self.m, self.d, original_sincos):
            phase = K.scale(K.divide(sine, rho), -Q(d, m))
            total_rho = K.add(K.scale(cosine, d), K.mul(rho_phi, phase))
            curvature = K.neg(K.divide(total_rho, rho_squared))
            phi_columns.append(phase)
            kappa_columns.append(curvature)
            weighted.append(K.scale(curvature, -chi))  # blend=1: every k_p is zero.
        return dict(target_material_offset_exact=str(offset),
            target_material_angle_interval_exact=encode(K.add(self.halfperiod, K.point(offset))),
            normal_angle_offset_interval_exact=encode(normal_offset),
            true_normal_angle_interval_exact=encode(K.add(self.halfperiod, normal_offset)),
            inverse_residual_certificate=inverse,
            original_r4_chi_exact=str(chi), true_rho_interval_exact=encode(rho),
            true_kappa_interval_exact=encode(kappa),
            complete_physical_phi_parameter_intervals_exact=list(map(encode, phi_columns)),
            complete_physical_kappa_parameter_intervals_exact=list(map(encode, kappa_columns)),
            complete_weighted_geometry_then_parameter_intervals_exact=list(map(encode, weighted))), weighted, normal_offset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture', type=Path, required=True)
    parser.add_argument('--binding-report', type=Path, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if sha(args.capture) != ACTUAL_CAPTURE_SHA or sha(args.binding_report) != BINDING_REPORT_SHA:
        raise ValueError('This execution consumes the named actual M40 capture and its actual rule binding')
    helper = load('_actual_rational_points_capture', HERE/'actual_binary_gauss12_rule.py', CAPTURE_HELPER_SHA)
    capture, nodes, weights, coefficients = helper.read_capture(args.capture)
    binding = json.loads(args.binding_report.read_text())
    if (binding['actual_capture']['sha256'] != ACTUAL_CAPTURE_SHA
            or binding.get('actual_twelve_nodes_and_weights_match') is not True
            or binding.get('surrounding_solver_or_field_acceptance_inferred') is not False):
        raise ValueError('The actual rule provenance or unaccepted-state role differs')
    settings = {key: helper.decode_scalar(value) for key, value in capture['literal_setting_binary64'].items()}
    S, transition, k = (settings[key] for key in ('halfwidth', 'transition', 'k'))
    if (len(coefficients) != 40 or capture['transition_cells'] != 24
            or capture['integration_cells'] != 64 or settings['curvature_blend'] != 1
            or not 0 < settings['homotopy'] <= 1 or k != Q(1, 2)):
        raise ValueError('Use this actual full forty-parameter r4/GL12/24/64 source')
    rational = load('_existing_rational_Taylor_primitives', RATIONAL_SOURCE, RATIONAL_SHA)
    oracle = CompleteSupportPointOracle(coefficients, rational)
    if not 0 < S < S+transition < oracle.halfperiod[0]:
        raise ValueError('The exact literal window must fit inside the true material half-sector')
    out = args.outdir.resolve()
    if out == SCRIPTS.parents[2] or SCRIPTS.parents[2] in out.parents:
        raise ValueError('Complete scientific interval arrays stay outside the source repository')
    out.mkdir(parents=True, exist_ok=False)
    rows_path = out/'complete-weighted-point-intervals.jsonl'
    max_widths = [Q(0)]*(len(coefficients)+1)
    max_magnitudes = [Q(0)]*(len(coefficients)+1)
    maximum_inverse_width = Q(0)
    maximum_iterations = count = 0
    with rows_path.open('x') as stream:
        for panel in range(24):
            left, right = S+transition*Q(panel, 24), S+transition*Q(panel+1, 24)
            for node_index, node in enumerate(nodes):
                target = left+(right-left)*node
                row, weighted, inverse = oracle.full_weighted_point(target, S, transition, k)
                row.update(panel_index=panel, rule_index=node_index,
                    exact_reference_panel_left=str(left), exact_reference_panel_right=str(right),
                    actual_binary_normalized_node_exact=str(node),
                    actual_binary_normalized_weight_exact=str(weights[node_index]))
                stream.write(json.dumps(row, allow_nan=False)+'\n')
                count += 1
                maximum_inverse_width = max(maximum_inverse_width, width(inverse))
                maximum_iterations = max(maximum_iterations, row['inverse_residual_certificate']['iterations'])
                for j, interval in enumerate(weighted):
                    max_widths[j] = max(max_widths[j], width(interval))
                    max_magnitudes[j] = max(max_magnitudes[j], absmax(interval))
            stream.flush(); os.fsync(stream.fileno())
            if panel % 4 == 3:
                print(json.dumps(dict(event='complete_true_weighted_reference_panels', panels=panel+1,
                    points=count, seconds=time.monotonic()-started, maximum_inverse_iterations=maximum_iterations)), flush=True)
    if count != 24*12:
        raise AssertionError('The complete reference-grid rule-point coverage is missing')
    report = dict(schema='actual_M40_complete_true_weighted_rational_rule_points_v1',
        computed_utc=datetime.now(timezone.utc).isoformat(), source=ref(__file__),
        actual_capture=ref(args.capture), actual_rule_binding=ref(args.binding_report),
        original_capture_helper=ref(HERE/'actual_binary_gauss12_rule.py'),
        existing_rational_primitive_source=ref(RATIONAL_SOURCE),
        primitive_scope='Only outward/point/add/sub/mul/scale/divide/pi_interval/sincos; no historical dual, R32 core, or stored field constants used',
        actual_complete_physical_coefficient_bytes_sha256=capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
        source_role='actual_original_initial_core_from_unaccepted_M40_recovery_state',
        physical_parameter_count=len(coefficients), geometry_and_parameter_columns=len(coefficients)+1,
        full_reference_panels=24, original_rule_points_per_panel=12, complete_point_count=count,
        point_coordinates='z=S+b*(panel+u_i)/24; u_i is exact normalization of actual binary gx; true material theta=pi/3+z',
        original_binary_linspace_endpoints_or_affine_nodes_asserted_equal=False,
        true_inverse_equation='v+sum((-1)^j*(1-(3j)^2)*a_j*sin(3j*v)/(3j))=z; phi=pi/3+v',
        exact_support_weighted_l1=str(oracle.A), exact_global_rho_lower=str(oracle.rho_lower),
        exact_global_rho_upper=str(oracle.rho_upper), true_pi_interval_exact=encode(oracle.pi),
        complete_all_column_maximum_interval_widths_exact=list(map(str, max_widths)),
        complete_all_column_absolute_point_bounds_exact=list(map(str, max_magnitudes)),
        full_all_column_interval_width_Frobenius_upper_exact=str(sqrt_upper(sum((w*w for w in max_widths), Q(0)))),
        maximum_inverse_interval_width_exact=str(maximum_inverse_width),
        maximum_inverse_iterations=maximum_iterations,
        outward_scalar_summary=dict(
            maximum_inverse_interval_width=upper_decimal(maximum_inverse_width),
            geometry_weighted_point_interval_width=upper_decimal(max_widths[0]),
            maximum_parameter_weighted_point_interval_width=upper_decimal(max(max_widths[1:])),
            full_weighted_column_width_Frobenius=upper_decimal(sqrt_upper(sum((w*w for w in max_widths), Q(0))))),
        complete_point_intervals=ref(rows_path),
        libm_accuracy_assumption_used=False, floating_seed_or_original_inverse_called=False,
        original_core_rule_field_Jacobian_BVP_or_ideal_kernel_calls=0,
        old_R102_or_weighted_or_position_tables_recomputed=False,
        computed_original_finite_point_values_compared=False,
        complete_integral_cumsum_beta_or_centre_error_paid=False,
        surrounding_BVP_or_metric_accepted=False,
        seconds=time.monotonic()-started, maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    path = out/'report.json'
    helper.write_atomic(path, report)
    print(json.dumps(dict(status='all_true_weighted_reference_rule_points_enclosed',
        report=ref(path), point_count=count, full_physical_parameter_count=len(coefficients),
        scalar_summary=report['outward_scalar_summary'], seconds=report['seconds'],
        maximum_rss_KiB=report['maximum_rss_KiB']), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
