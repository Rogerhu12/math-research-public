#!/usr/bin/env python3
"""A complete rational C6 enclosure for every partial interpolatory integral.

Use the twelve already captured literal nodes.  This is a new exact reference
operator, not the original floating quadrature implementation.  Its weights
are the exact antiderivatives of the twelve Lagrange polynomials.  It does not
reevaluate any material point, field, old kernel, or original constructor.

The complete [0,1]^2 Peano kernel is enclosed by tensor Bernstein hulls.
Every v-slab stays between consecutive literal nodes.  On a t/v rectangle
crossing the diagonal, both polynomial branches are enclosed on the full
rectangle; no diagonal strip, endpoint, or sign choice is discarded.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import gzip
import hashlib
import importlib.util
import json
from math import comb, factorial
import os
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
CAPTURE_HELPER = HERE / 'actual_binary_gauss12_rule.py'
CAPTURE_HELPER_SHA = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
EXECUTION_ROOT = Path('/workspace/library-files/held10-execution-7c4e33ee17de-20261129')
EXECUTION_OWNER_SHA = 'af689fae7fcdf6a6f7cf21f17610c767689c968445389cf6ba45dafd5e911fbe'


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def ref(path):
    p = Path(path).resolve(strict=True)
    return dict(path=str(p), sha256=sha(p), bytes=p.stat().st_size)


def poly_mul(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def poly_eval(coefficients, value):
    result = Q(0)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def lagrange_antiderivatives(nodes):
    """Exact power coefficients of W_i(t)=integral_0^t ell_i(s) ds."""
    nodes = tuple(map(Q, nodes))
    if len(nodes) != 12 or not 0 < nodes[0] < nodes[-1] < 1:
        raise ValueError('The complete twelve interior literal nodes are required')
    if any(a >= b for a, b in zip(nodes, nodes[1:])):
        raise ValueError('All twelve nodes must be distinct and increasing')
    weights = []
    for i, node in enumerate(nodes):
        polynomial, denominator = [Q(1)], Q(1)
        for j, other in enumerate(nodes):
            if i != j:
                polynomial = poly_mul(polynomial, [-other, Q(1)])
                denominator *= node - other
        weights.append([Q(0)] + [a / ((k + 1) * denominator)
                                for k, a in enumerate(polynomial)])
    # These are new polynomial identities for a new operator, not a rerun of
    # the previously paid finite-weight moment-defect or ideal-kernel suite.
    for order in range(12):
        for power in range(13):
            actual = sum((node ** order * row[power]
                          for node, row in zip(nodes, weights)), Q(0))
            expected = Q(1, order + 1) if power == order + 1 else Q(0)
            if actual != expected:
                raise ArithmeticError('An exact partial polynomial moment was lost')
    return weights


def integral_weights(antiderivatives, endpoint):
    if isinstance(endpoint, (bool, float)):
        raise TypeError('A partial reference endpoint must be exact rational')
    endpoint = Q(endpoint)
    if not 0 <= endpoint <= 1:
        raise ValueError('The partial integral stays in the same closed panel')
    return [poly_eval(row, endpoint) for row in antiderivatives]


def bernstein_on_interval(power, left, right, degree):
    """Exact affine substitution and power-to-Bernstein conversion."""
    if not left < right or len(power) > degree + 1:
        raise ValueError('Require a nonempty interval and adequate full degree')
    width = right - left
    affine = [sum((power[j] * comb(j, k) * left ** (j - k) * width ** k
                   for j in range(k, len(power))), Q(0))
              for k in range(degree + 1)]
    return [sum((affine[k] * Q(comb(i, k), comb(degree, k))
                 for k in range(i + 1)), Q(0))
            for i in range(degree + 1)]


def power_basis_on_interval(left, right, degree, max_power):
    result = []
    for power in range(max_power + 1):
        result.append(bernstein_on_interval([Q(0)] * power + [Q(1)],
                                            left, right, degree))
    return result


def positive_fifth_coefficients(node, left, right):
    """Degree-six Bernstein coefficients of (node-v)_+^5 / 5!."""
    if node <= left:
        return [Q(0)] * 7
    if node < right:
        raise ValueError('A v-slab crosses a literal-node branch boundary')
    fifth = [(node - left) ** (5 - k) * (node - right) ** k / factorial(5)
             for k in range(6)]
    elevated = []
    for k in range(7):
        value = Q(0)
        if k:
            value += Q(k, 6) * fifth[k - 1]
        if k < 6:
            value += Q(6 - k, 6) * fifth[k]
        elevated.append(value)
    return elevated


def rectangle_hull(t_interval, v_interval, weight_coefficients,
                   positive_fifths, t_powers, v_powers):
    """Enclose every relevant branch, with full bidegree (12,6)."""
    a, b = t_interval
    c, d = v_interval
    branches = ('minus',) if b <= c else (('plus',) if a >= d else ('minus', 'plus'))
    lower = upper = None
    extrema = {}
    for branch in branches:
        branch_lower = branch_upper = None
        for k in range(13):
            for ell in range(7):
                value = -sum((weights[k] * fifth[ell]
                              for weights, fifth in zip(weight_coefficients, positive_fifths)), Q(0))
                if branch == 'plus':
                    value += sum((Q((-1) ** r * comb(6, r), factorial(6))
                                  * t_powers[6 - r][k] * v_powers[r][ell]
                                  for r in range(7)), Q(0))
                branch_lower = value if branch_lower is None else min(branch_lower, value)
                branch_upper = value if branch_upper is None else max(branch_upper, value)
        extrema[branch] = [str(branch_lower), str(branch_upper)]
        lower = branch_lower if lower is None else min(lower, branch_lower)
        upper = branch_upper if upper is None else max(upper, branch_upper)
    return (lower, upper), extrema


def upper_decimal(value, digits=18):
    scale = 10 ** digits
    numerator = -((-value.numerator * scale) // value.denominator)
    q = Q(numerator, scale)
    return dict(upper_exact=str(q), display=float(q))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--capture', type=Path, required=True)
    parser.add_argument('--binding-report', type=Path, required=True)
    parser.add_argument('--time-cells', type=int, default=16)
    parser.add_argument('--node-subdivisions', type=int, default=4)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    if args.time_cells < 1 or args.node_subdivisions < 1:
        raise ValueError('Both complete partition counts must be positive')
    if sha(CAPTURE_HELPER) != CAPTURE_HELPER_SHA:
        raise ValueError('The frozen literal capture reader changed')
    spec = importlib.util.spec_from_file_location('_partial_integral_literal_capture', CAPTURE_HELPER)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    capture, nodes, unused_actual_weights, unused_parameters = helper.read_capture(args.capture)
    binding = json.loads(args.binding_report.read_text())
    if (binding['actual_capture']['sha256'] != sha(args.capture)
            or binding['actual_twelve_nodes_and_weights_match'] is not True):
        raise ValueError('Require the paid complete actual-rule byte binding')
    owner = EXECUTION_ROOT / 'execution-root-owner.json'
    out = args.outdir.resolve()
    if EXECUTION_ROOT not in out.parents or sha(owner) != EXECUTION_OWNER_SHA:
        raise ValueError('Use a new owned ordinary-disk scientific-output directory')
    out.mkdir(parents=True, exist_ok=False)
    weights = lagrange_antiderivatives(nodes)
    rule_definition = dict(nodes_exact=list(map(str, nodes)),
        antiderivative_power_coefficients_exact=[list(map(str, row)) for row in weights],
        exact_monomial_moment_identities_verified=list(range(12)),
        original_finite_quadrature_weights_replaced_in_original_core=False)
    helper.write_atomic(out / 'exact-reference-operator.json', rule_definition)
    time_ranges = [(Q(i, args.time_cells), Q(i + 1, args.time_cells))
                   for i in range(args.time_cells)]
    t_coefficients = [[bernstein_on_interval(row, a, b, 12) for row in weights]
                      for a, b in time_ranges]
    t_powers = [power_basis_on_interval(a, b, 12, 6) for a, b in time_ranges]
    v_ranges = []
    boundaries = [Q(0), *nodes, Q(1)]
    for interval, (left, right) in enumerate(zip(boundaries, boundaries[1:])):
        for part in range(args.node_subdivisions):
            v_ranges.append((interval, part,
                left + (right - left) * Q(part, args.node_subdivisions),
                left + (right - left) * Q(part + 1, args.node_subdivisions)))
    raw_path = out / 'complete-kernel-rectangle-hulls.jsonl.gz'
    raw = raw_path.open('xb')
    stream = gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0)
    digest, byte_count, rectangle_count = hashlib.sha256(), 0, 0
    integrated_bound = Q(0)
    global_bound = Q(0)
    slab_records = []
    try:
        for slab, (original_interval, subdivision, c, d) in enumerate(v_ranges):
            fifths = [positive_fifth_coefficients(node, c, d) for node in nodes]
            v_power = power_basis_on_interval(c, d, 6, 6)
            slab_bound = Q(0)
            for i, (a, b) in enumerate(time_ranges):
                enclosure, branches = rectangle_hull((a, b), (c, d),
                    t_coefficients[i], fifths, t_powers[i], v_power)
                bound = max(map(abs, enclosure))
                slab_bound = max(slab_bound, bound)
                row = dict(t_cell=i, v_slab=slab, literal_node_interval=original_interval,
                    node_interval_subdivision=subdivision, t_interval_exact=[str(a), str(b)],
                    v_interval_exact=[str(c), str(d)], full_bidegree=[12, 6],
                    complete_relevant_branch_hulls_exact=branches,
                    complete_rectangle_absolute_bound_exact=str(bound))
                data = (json.dumps(row, separators=(',', ':')) + '\n').encode()
                stream.write(data); digest.update(data); byte_count += len(data)
                rectangle_count += 1
            integrated_bound += (d - c) * slab_bound
            global_bound = max(global_bound, slab_bound)
            slab_records.append(dict(v_interval_exact=[str(c), str(d)],
                uniform_in_t_absolute_kernel_upper_exact=str(slab_bound),
                integrated_majorant_exact=str((d - c) * slab_bound)))
            stream.flush(); raw.flush(); os.fsync(raw.fileno())
            if slab % 4 == 3:
                print(json.dumps(dict(event='complete_partial_kernel_slabs_returned',
                    slabs=slab + 1, rectangles=rectangle_count,
                    seconds=time.monotonic() - started)), flush=True)
    finally:
        stream.close(); raw.flush(); os.fsync(raw.fileno()); raw.close()
    if rectangle_count != len(v_ranges) * len(time_ranges):
        raise AssertionError('The full closed square was not covered')
    restored, restored_size = hashlib.sha256(), 0
    with gzip.open(raw_path, 'rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            restored.update(block); restored_size += len(block)
    if restored.hexdigest() != digest.hexdigest() or restored_size != byte_count:
        raise ArithmeticError('The complete compressed enclosure rows changed')
    record = dict(schema='all-partial-integral-literal12-exact-C6-Peano-certificate-v1',
        computed_utc=datetime.now(timezone.utc).isoformat(), source=ref(__file__),
        actual_capture=ref(args.capture), paid_literal_rule_binding=ref(args.binding_report),
        execution_root_owner=ref(owner), exact_reference_operator=ref(out / 'exact-reference-operator.json'),
        time_cells=args.time_cells, literal_node_interval_subdivisions=args.node_subdivisions,
        complete_v_slabs=len(v_ranges), complete_t_v_rectangles=rectangle_count,
        full_square_domain_exact=[['0', '1'], ['0', '1']],
        kernel_formula='(t-v)_+^6/6! - sum_i W_i(t)*(u_i-v)_+^5/5!',
        reference_definition='W_i(t)=integral_0^t product_{j!=i}(s-u_j)/(u_i-u_j) ds',
        all_t_uniform_integral_absolute_kernel_upper_exact=str(integrated_bound),
        full_square_absolute_kernel_upper_exact=str(global_bound),
        all_t_uniform_integral_absolute_kernel_upper=upper_decimal(integrated_bound),
        full_square_absolute_kernel_upper=upper_decimal(global_bound),
        complete_v_slab_integral_majorants=slab_records,
        complete_rectangle_hulls={**ref(raw_path), 'uncompressed_sha256': digest.hexdigest(),
            'uncompressed_bytes': byte_count, 'rows': rectangle_count,
            'full_decompression_hash_verified': True},
        all_t_and_v_including_node_boundaries_and_diagonal_covered=True,
        interpolation_reference_exact_moments_through_degree=11,
        original_binary_rule_moment_defects_recomputed=False,
        original_closed_endpoint_ideal_kernel_recomputed=False,
        material_rule_points_or_core_or_field_or_Jacobian_calls=0,
        no_true_reference_point_enclosures_supplied_by_this_kernel=True,
        no_floating_libm_or_quadrature_error_assumption=True,
        same_closed_polynomial_branch_C6_integrand_required=True,
        global_C3_extension_D6_measure_not_claimed=True,
        surrounding_BVP_or_README_acceptance_claimed=False,
        seconds=time.monotonic() - started,
        maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    helper.write_atomic(out / 'report.json', record)
    print(json.dumps(dict(status='complete_all_partial_integral_C6_kernel_returned',
        report=ref(out / 'report.json'),
        uniform_L1_kernel_upper=record['all_t_uniform_integral_absolute_kernel_upper'],
        full_square_kernel_upper=record['full_square_absolute_kernel_upper'],
        seconds=record['seconds'], maximum_rss_KiB=record['maximum_rss_KiB'])), flush=True)


if __name__ == '__main__':
    main()
