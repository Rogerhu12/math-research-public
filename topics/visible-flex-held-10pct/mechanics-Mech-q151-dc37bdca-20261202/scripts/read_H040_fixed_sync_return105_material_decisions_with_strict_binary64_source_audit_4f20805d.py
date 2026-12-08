"""Audit saved return-105 Armijo targets against exact signed binary64 vectors.

An unchanged exact comparison remains the first branch. Only a failed target
identity may use the documented IEEE operation enclosure and a decision that is
constant throughout that enclosure. This establishes numerical compatibility;
it does not recover an unrecorded runtime slope or replay its bits.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
import read_H040_fixed_sync_return105_current_650_field_and_progress_from_the_measured_2009_tile_trial_4f20805d as original

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-return105-signed-binary64-target-compatibility-v1'
OUTPUT = 'actual_H040_fixed_sync_return105_current_field_and_measured_search.json'
AUDIT = 'H040_return105_signed_binary64_target_compatibility_audit.json'
UPSTREAM = ['scripts/read_H040_fixed_sync_return105_current_650_field_and_progress_from_the_measured_2009_tile_trial_4f20805d.py',
            '2bf41eedcd978ad32f587f18b69274b9545e5862d7934ffcb8ad9339c41d35d2']
PHYSICAL = ['scripts/read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d.py',
            '07ba59eb4a1a8f57ff356a490d7e879108a5fa67ca4476ac60e9166933e7b0a6']
WORKER = ['scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py',
          '43df6036e512a8caae16ee80115024f6333529a6c0e916ad04428e6fa74e8132']
REPLAY = ['scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py',
          '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed']
physical = original.physical_reader
check = physical.check
RHO = Fraction(1, 1 << 52)
MIN_NORMAL = Fraction(1, 1 << 1022)
MAX_FINITE = Fraction.from_float(sys.float_info.max)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def fixed(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path) == ref[1], 'Different signed source')
    return path


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def write(path, value):
    data = encoded(value)
    check(len(data) < 100000, 'Large compatibility-audit document')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return dict(file=path.name, bytes=len(data), sha256=sha256(data).hexdigest())


def exact(value):
    value = float(value)
    check(math.isfinite(value), 'Nonfinite scalar in saved decision')
    return Fraction.from_float(value)


def rational(value):
    return dict(numerator=str(value.numerator), denominator=str(value.denominator))


def dyadic_exponent(value):
    d = value.denominator
    check(d & (d - 1) == 0, 'A signed binary64 input is not dyadic')
    return d.bit_length() - 1


def gamma(count):
    q = count * RHO
    check(q < 1, 'Invalid finite-operation error bound')
    return q / (1 - q)


def normal_or_zero(value):
    return value == 0 or MIN_NORMAL <= abs(value) <= MAX_FINITE


def outward(value, lower):
    f = float(value)
    q = Fraction.from_float(f)
    if (lower and q > value) or (not lower and q < value):
        f = math.nextafter(f, -math.inf if lower else math.inf)
    return f


class Compatibility:
    def __init__(self, probe):
        self.probe = probe
        self.exact_matches = 0
        self.rows = []
        self.sources = {}
        self.completed_compatibility_checks = 0

    def vectors(self, z, it, m, arrays):
        key = (it, m['x'], m['d'], m['gradient'], m['delta'])
        if key in self.sources:
            return self.sources[key]
        for name in ('gradient', 'delta'):
            v = arrays[name]
            check(v.shape == (650,) and v.dtype.kind == 'f' and v.dtype.itemsize == 8 and
                  np.isfinite(v).all() and physical.raw(v) == m[name],
                  'Different signed binary64 direction or gradient')
        direction = 'return105_direction_history/' + str(it) + '/direction.npz'
        direction_data = z.read(direction)
        parent_name = 'material_fields/' + m['x'] + '_' + m['d'] + '/g5t1024_measured.json'
        parent_data = z.read(parent_name)
        parent = json.loads(parent_data)['orders']['8']
        deps = parent['arrays']['projected_total']
        check((parent['actual']['x_sha256'], parent['actual']['d_sha256'],
               parent['actual']['operator_identity']) == (m['x'], m['d'], m['operator']) and
              deps['raw_sha256'] == m['gradient'], 'Different same-parent measured gradient')
        check('..' not in Path(deps['path']).parts and not Path(deps['path']).is_absolute(),
              'Unexpected saved gradient path')
        force_name = parent_name.removesuffix('_measured.json') + '/order_8/' + deps['path']
        force_data = z.read(force_name)
        check(sha256(force_data).hexdigest() == deps['npz_sha256'], 'Different measured gradient bytes')
        with np.load(BytesIO(force_data), allow_pickle=False) as f:
            force = f['values'].copy()
        check(force.shape == tuple(deps['shape']) == (650,) and force.dtype.kind == 'f' and
              force.dtype.itemsize == 8 and np.isfinite(force).all() and
              physical.raw(force) == physical.raw(arrays['gradient']) == m['gradient'],
              'Measured gradient and direction gradient differ')
        delta = [exact(v) for v in arrays['delta']]
        gradient = [exact(v) for v in force]
        check(all(normal_or_zero(v) for v in delta + gradient),
              'Subnormal or invalid input is outside this arithmetic model')
        products = [x * y for x, y in zip(delta, gradient, strict=True)]
        total = sum(products, Fraction())
        absolute = sum((abs(v) for v in products), Fraction())
        exponent = max(map(dyadic_exponent, products), default=0)
        refs = dict(direction=dict(member=direction, bytes=len(direction_data),
                                   sha256=sha256(direction_data).hexdigest()),
                    parent_record=dict(member=parent_name, bytes=len(parent_data),
                                       sha256=sha256(parent_data).hexdigest()),
                    measured_gradient=dict(member=force_name, bytes=len(force_data),
                        sha256=sha256(force_data).hexdigest(), raw_sha256=m['gradient']),
                    vector_payload=dict(delta=m['delta'], gradient=m['gradient']))
        if it == 21:
            observed = self.probe['exact_scalar_inputs']
            check(refs['direction'] == self.probe['original_arrays']['direction'] and
                  [m['delta'], m['gradient']] == observed['vector_pair']['raw_sha256'] and
                  rational(total) == observed['dot'] and rational(absolute) == observed['sum_absolute_products'],
                  'Different vectors or exact sums from the received archive probe')
        entry = dict(n=len(products), total=total, absolute=absolute, exponent=exponent, sources=refs)
        self.sources[key] = entry
        return entry

    def compatible(self, z, it, alpha, m, arrays, decision):
        target = decision['armijo_work_Nmm']
        old_target = 1.e-4 * alpha * m['slope_Nmm']
        if target == old_target:
            self.exact_matches += 1
            return True
        row = dict(i=it, alpha=alpha, parent_x=m['x'], trial_x=decision['x'], d=m['d'],
            saved_direction_slope_Nmm=m['slope_Nmm'], saved_direction_target_Nmm=old_target,
            recorded_target_Nmm=target, difference_Nmm=decision['difference_Nmm'],
            original_exact_target_comparison=False, compatibility_verified=False,
            runtime_slope_identified=False)
        self.rows.append(row)
        data = self.vectors(z, it, m, arrays)
        n, total, absolute = data['n'], data['total'], data['absolute']
        coefficient = exact(1.e-4)
        length = exact(alpha)
        check(0 < length <= 1 and normal_or_zero(length) and normal_or_zero(coefficient),
              'Invalid or subnormal Armijo scalar input')
        scale = coefficient * length
        dot_roundings = 2 * n
        target_roundings = dot_roundings + 2
        dot_gamma, target_gamma = gamma(dot_roundings), gamma(target_roundings)
        full_exponent = data['exponent'] + dyadic_exponent(coefficient) + dyadic_exponent(length)
        check(full_exponent <= 1022, 'An intermediate subnormal cannot be excluded')
        dot_limit = absolute * (1 + dot_gamma)
        coefficient_limit = abs(scale) * (1 + RHO)
        target_limit = abs(scale) * absolute * (1 + target_gamma)
        check(dot_limit < MAX_FINITE and coefficient_limit < MAX_FINITE and target_limit < MAX_FINITE,
              'An intermediate overflow cannot be excluded')
        dot_radius = dot_gamma * absolute
        saved_slope = exact(m['slope_Nmm'])
        check(normal_or_zero(saved_slope) and dyadic_exponent(saved_slope) <= data['exponent'],
              'Saved slope is outside the normal dyadic output lattice')
        check(total - dot_radius <= saved_slope <= total + dot_radius,
              'Saved direction slope is outside the signed-vector dot enclosure')
        center = scale * total
        radius = target_gamma * abs(scale) * absolute
        lower, upper = center - radius, center + radius
        measured_target = exact(target)
        check(normal_or_zero(measured_target) and dyadic_exponent(measured_target) <= full_exponent,
              'Recorded target is outside the normal dyadic output lattice')
        difference = exact(decision['difference_Nmm'])
        enclosed = lower <= measured_target <= upper
        invariant_true = difference <= lower
        invariant_false = difference > upper
        row.update(sources=data['sources'], terms=n, exact_dot=rational(total),
            exact_sum_absolute_products=rational(absolute), coefficient=rational(coefficient),
            alpha_exact=rational(length), operation_budget=dict(dot=dot_roundings, target=target_roundings),
            relative_rounding_bound=rational(RHO), gamma=rational(target_gamma),
            intermediate_grid_exponent=full_exponent,
            saved_slope_grid_exponent=dyadic_exponent(saved_slope),
            recorded_target_grid_exponent=dyadic_exponent(measured_target), nonzero_inputs_normal=True,
            underflow_excluded=True, overflow_excluded=True,
            target_center=rational(center), target_radius=rational(radius),
            target_interval=dict(lower=rational(lower), upper=rational(upper),
                outward_binary64_lower=outward(lower, True), outward_binary64_upper=outward(upper, False)),
            recorded_target_enclosed=enclosed, difference_exact=rational(difference),
            difference_true_throughout_interval=invariant_true,
            difference_false_throughout_interval=invariant_false,
            recorded_target_comparison=(difference <= measured_target))
        check(measured_target < 0 and enclosed, 'Recorded target is outside the strict IEEE operation enclosure')
        check(invariant_true or invariant_false, 'The recorded energy difference changes truth within the target enclosure')
        check((difference <= measured_target) == invariant_true,
              'Recorded target and whole-enclosure Armijo comparisons differ')
        row['compatibility_verified'] = True
        self.completed_compatibility_checks += 1
        return True

    def report(self):
        return dict(exact_original_target_comparisons=self.exact_matches,
            strict_compatibility_checks=self.rows,
            completed_compatibility_checks=self.completed_compatibility_checks,
            source_integrations_performed=0, equilibrium_solves_performed=0,
            interpretation='Compatibility of recorded targets with exact signed vectors under the stated IEEE operation model; no unrecorded runtime slope is identified or reproduced.',
            arithmetic_model=dict(format='ordinary binary64 product/reduction tree or FMA; alternatively higher-precision evaluation with at most one final binary64 conversion',
                relative_rounding_bound='2^-52: conservative for all IEEE nearest or directed modes on normal values',
                dot_operations='n products + n-1 additions + at most one final binary64 conversion',
                target_operations='dot operations + the two original coefficient multiplications',
                range_conditions='All nonzero operands normal; exact dyadic grid excludes intermediate subnormals; unscaled dot, coefficient and final bounds exclude overflow',
                acceptance='The saved floating energy difference has one unchanged comparison truth at every target in the enclosure'))


def run(a):
    p = physical.signed([str(a.plan), a.plan_sha256])
    entry = [str(HERE.relative_to(BASE)), digest(HERE)]
    expected = dict(schema=SCHEMA, entry=entry, upstream_reader=UPSTREAM, physical_reader=PHYSICAL,
                    material_worker=WORKER, native_solver=REPLAY)
    check(p['floating_point_source_audit'] == expected and p['physical_reader'] == PHYSICAL and
          p['producer'] == WORKER, 'Different signed compatibility-audit request')
    check(fixed(UPSTREAM) == Path(original.__file__).resolve() and
          fixed(PHYSICAL) == Path(physical.__file__).resolve(), 'Different imported original readers')
    fixed(WORKER)
    fixed(REPLAY)
    check((sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.min_exp, sys.float_info.max_exp) ==
          (2, 53, -1021, 1024), 'Different Python binary64 format')
    ref = p['evidence_probe']
    probe_path = fixed([ref['path'], ref['sha256']])
    check(probe_path.stat().st_size == ref['bytes'], 'Different received probe size')
    probe = json.loads(probe_path.read_bytes())
    check(probe['probe_complete'] is True and probe['archive'] == p['archive'] and
          probe['central_directory']['log_present'] is False and probe['central_directory']['jsonl_names'] == [] and
          probe['source_integrations_performed'] == probe['equilibrium_solves_performed'] == 0,
          'Different actually received archive evidence')
    audit = Compatibility(probe)
    before = inspect.getsource(physical.verify_search)
    needle = "target==1.e-4*alpha*m['slope_Nmm']"
    replacement = "target_audit.compatible(z,it,alpha,m,v,dec)"
    check(before.count(needle) == 1, 'Different original target comparison')
    after = before.replace(needle, replacement)
    check(after.replace(replacement, needle) == before, 'Unexpected original reader changes')
    scope = dict(physical.verify_search.__globals__, target_audit=audit)
    exec(compile(after, str(HERE) + '::strict_target_compatibility', 'exec'), scope)
    a.out.mkdir(parents=True, exist_ok=True)
    returned, error = False, None
    try:
        with patch.object(physical, 'verify_search', scope['verify_search']):
            original.run(a)
        returned = True
    except Exception as exc:
        error = dict(type=type(exc).__name__, message=str(exc))
        raise
    finally:
        report = dict(schema=SCHEMA, entry=entry,
            request=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
            physical_archive=p['archive'], evidence_probe=ref, original_readers=[UPSTREAM, PHYSICAL],
            material_worker=WORKER, native_solver=REPLAY, adapted_reader_returned=returned, error=error,
            source_patch=dict(before=needle, after=replacement),
            old_files_modified=False, physical_armijo_modified=False,
            stationarity_tolerance_modified=False, convergence_threshold_modified=False,
            **audit.report())
        receipt = write(a.out / AUDIT, report)
        output = a.out / OUTPUT
        if output.is_file():
            summary = json.loads(output.read_bytes())
            check(summary.get('physical_archive') == p['archive'], 'Different output archive before source annotation')
            summary['floating_point_source_audit'] = dict(schema=SCHEMA, entry=entry,
                request=report['request'], evidence_probe=ref, original_readers=[UPSTREAM, PHYSICAL],
                audit=receipt, adapted_reader_returned=returned, error=error,
                exact_target_mismatches=len(audit.rows),
                compatible_target_checks=audit.completed_compatibility_checks,
                unrecorded_runtime_slope_reproduced=False, physical_decisions_modified=False)
            summary['document_generators'] = list(summary.get('document_generators', [])) + [entry]
            write(output, summary)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
