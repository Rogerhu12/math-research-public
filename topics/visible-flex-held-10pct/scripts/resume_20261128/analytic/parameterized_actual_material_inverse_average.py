#!/usr/bin/env python3
"""Parameterize the proved complete inverse-average contract by a new capture.

This is an independent API. It changes none of the executed M40 sources or
their numerical reports. A new actual parameter vector gets its own strict
endpoints, local ranges and reference points. Only the previously proved
binary-rule certificate transfers, after all twelve node/weight bytes match.
No original numeric core is constructed or evaluated by this module.

Scope: original threefold r4 material source, blend=1, GL12, transition24,
integration64, any complete number of physical support coefficients with
sum |(1-(3j)^2)a_j| < 1. Failure of this sufficient certificate domain is not
a failure or new acceptance gate for the original BVP.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCES = {
    'points': ('actual_material_weighted_rational_points.py',
               'f7b584834f521196937117cd8bc1eb4c911cd07d21b45c3bc3ea125cea6beac8'),
    'ranges': ('actual_material_inverse_average_panels.py',
               '534b75dc948834e3abc20ea8fa8a2af74e7aef4673785128c98ec6107fadad54'),
    'posterior': ('actual_material_inverse_average_48_table_posterior.py',
                  '1c58093bf85957aabd95ace988dcad6776e7fad4e1b8d5dccd6bcc729bb316bb'),
    'capture': ('actual_binary_gauss12_rule.py',
                'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'),
}
PAID_REFERENCE_SHA = '7f7216d7c76e681b7d452f463424e0f4a988db9942e62c87c1d71eda1e3bfda3'
TABLE_CAPTURE_SOURCE_SHA = 'fa8b5b199549596bf1278c886e455bdbc6e8e8e3134fa9242a0f7e4a7fc9a949'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def checked_ref(value):
    path = Path(value['path']).resolve(strict=True)
    if sha(path) != value['sha256'] or ('bytes' in value and path.stat().st_size != value['bytes']):
        raise ValueError('A literal actual input or proven source changed: '+str(path))
    return path


def load(name):
    filename, digest = SOURCES[name]
    path = HERE/filename
    if sha(path) != digest:
        raise ValueError('An executed mathematical helper changed: '+filename)
    spec = importlib.util.spec_from_file_location('_parameterized_inverse_average_'+name, path)
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


def encoded(interval):
    return list(map(str, interval))


def decoded(interval):
    result = tuple(map(Q, interval))
    if len(result) != 2 or result[0] > result[1]:
        raise ValueError('A complete nonempty interval is required')
    return result


class ActualInverseAverageProblem:
    """A freshly bound full actual physical coefficient vector and true model.

    Methods produce mathematical data only for ``definition_sha256``. The
    caller must persist full rows and source/input hashes with its actual run.
    This API never promotes an initial/unaccepted capture to an accepted field.
    """

    def __init__(self, actual_capture, paid_binary_reference):
        self.P, self.R, self.C, self.H = (load(key) for key in ('points', 'ranges', 'posterior', 'capture'))
        H = self.H
        self.capture_path = Path(actual_capture).resolve(strict=True)
        self.reference_path = Path(paid_binary_reference).resolve(strict=True)
        self.capture, self.nodes, self.weights, self.coefficients = H.read_capture(self.capture_path)
        if sha(self.reference_path) != PAID_REFERENCE_SHA:
            raise ValueError('Use the already proved literal binary rule; do not assume a new rule is equal')
        reference = json.loads(self.reference_path.read_text())
        # The reference supplies rule numbers only. All material coefficients,
        # physical settings and execution context come from the NEW capture.
        old_x = H.decode_array(reference['gx'], 12)
        old_w = H.decode_array(reference['gw'], 12)
        if (self.nodes != [(v+1)/2 for v in old_x] or self.weights != [v/2 for v in old_w]
                or self.capture['gx']['literal_C_bytes_sha256'] != reference['gx']['literal_C_bytes_sha256']
                or self.capture['gw']['literal_C_bytes_sha256'] != reference['gw']['literal_C_bytes_sha256']):
            raise ValueError('All twelve actual node and weight words must match the paid reference')
        rule = reference['rule_certificate']
        self.moments = tuple(H.fraction(v) for v in rule['exact_signed_moment_defects'])
        self.kernel = H.fraction(rule['actual_binary_absolute_kernel_upper'])
        if len(self.moments) != 6 or self.kernel <= 0:
            raise ValueError('Keep the complete six moment defects and absolute kernel')
        self.settings = {key: H.decode_scalar(value) for key, value in self.capture['literal_setting_binary64'].items()}
        self.S, self.b, self.k = (self.settings[key] for key in ('halfwidth', 'transition', 'k'))
        self.M = len(self.coefficients)
        self.columns = self.M+1
        if (self.M < 1 or self.capture['transition_cells'] != 24 or self.capture['integration_cells'] != 64
                or self.settings['curvature_blend'] != 1 or self.k <= 0
                or not 0 < self.settings['homotopy'] <= 1
                or self.k != self.settings['target_curvature']):
            raise ValueError('This contract requires the original complete blend-one r4/GL12/24/64 definition')
        self.K = self.P.load('_parameterized_true_rational_primitives', self.P.RATIONAL_SOURCE, self.P.RATIONAL_SHA)
        self.oracle = self.P.CompleteSupportPointOracle(self.coefficients, self.K)
        if not 0 < self.S < self.S+self.b < self.oracle.halfperiod[0]:
            raise ValueError('The actual literal transition must fit in the true material half-sector')
        self.polynomials = self.R.signed_curvature_polynomials(6)
        self.step_derivative = [j*self.P.STEP[j] for j in range(1, len(self.P.STEP))]
        self.step_integral = [Q(0), *[c/Q(j+1) for j, c in enumerate(self.P.STEP)]]
        self.definition = dict(
            actual_original_material_source_sha256=self.capture['material_source']['sha256'],
            actual_original_support_source_sha256=self.capture['original_support_source']['sha256'],
            all_physical_coefficients_C_bytes_sha256=self.capture['complete_physical_coefficients']['literal_C_bytes_sha256'],
            physical_parameter_count=self.M,
            literal_physical_settings=self.capture['literal_setting_binary64'],
            full_gx_C_bytes_sha256=self.capture['gx']['literal_C_bytes_sha256'],
            full_gw_C_bytes_sha256=self.capture['gw']['literal_C_bytes_sha256'],
            true_material_halfperiod='pi/3', window_order=4, window_polynomial_degree=9,
            original_transition_cells=24, original_position_integration_cells=64)
        self.definition_sha256 = hashlib.sha256(json.dumps(self.definition, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        self.provenance = dict(source=ref(__file__), actual_capture=ref(self.capture_path),
            actual_context_refs=self.capture['context_refs'], paid_binary_reference=ref(self.reference_path),
            helper_sources={key: ref(HERE/row[0]) for key, row in SOURCES.items()},
            definition=self.definition, definition_sha256=self.definition_sha256,
            rule_bytes_match_paid_reference=True, old_material_numeric_bounds_transferred=False,
            actual_field_acceptance_inferred=False)

    def mark(self, kind, payload):
        return dict(kind=kind, definition_sha256=self.definition_sha256,
                    actual_capture=self.provenance['actual_capture'], payload=payload)

    def require(self, row, kind):
        if row['kind'] != kind or row['definition_sha256'] != self.definition_sha256:
            raise ValueError('A supplied interval row belongs to a different full parameter definition')
        return row['payload']

    def endpoint(self, index):
        """Compute this NEW input's full endpoint; no previous p is reused."""
        if not isinstance(index, int) or not 0 <= index <= 24:
            raise ValueError('Use one of the complete original twenty-five reference endpoints')
        row, _ = self.R.endpoint_row(self.oracle, self.S+self.b*Q(index, 24), index, self.polynomials)
        return self.mark('new_true_reference_endpoint', row)

    def local_panel(self, index, left_endpoint, right_endpoint):
        left = self.require(left_endpoint, 'new_true_reference_endpoint')
        right = self.require(right_endpoint, 'new_true_reference_endpoint')
        if (not isinstance(index, int) or not 0 <= index < 24
                or left['endpoint_index'] != index or right['endpoint_index'] != index+1
                or Q(left['material_offset_exact']) != self.S+self.b*Q(index, 24)
                or Q(right['material_offset_exact']) != self.S+self.b*Q(index+1, 24)):
            raise ValueError('The complete local panel must use its actual two adjacent endpoints')
        row = self.R.panel_row(self.oracle, decoded(left['normal_offset_interval_exact']),
            decoded(right['normal_offset_interval_exact']), index, self.S, self.b, self.P.STEP,
            self.polynomials, self.moments, self.kernel)
        if len(row['all_inverse_average_integrand_derivative_intervals_0_through_6']) != self.columns:
            raise AssertionError('Every actual physical column must be generated')
        return self.mark('new_complete_local_derivative_range', row)

    def reference_point(self, panel, rule_index, *, panels=48):
        if (not isinstance(panels, int) or panels < 24 or panels % 24
                or not 0 <= panel < panels or not 0 <= rule_index < 12):
            raise ValueError('Use the complete twelve nodes of an integer refinement of all original panels')
        unit = (Q(panel)+self.nodes[rule_index])/panels
        offset = self.S+self.b*unit
        phases, certificate, wp = self.C.new_point(self.oracle, offset, unit, self.step_derivative, self.P)
        values = [self.K.scale(value, wp/self.b) for value in phases]
        if len(values) != self.columns:
            raise AssertionError('A complete new physical point column was omitted')
        return self.mark('new_true_inverse_average_reference_point', dict(panel_index=panel,
            total_panels=panels, rule_index=rule_index, exact_target_offset=str(offset),
            actual_binary_normalized_node_exact=str(self.nodes[rule_index]),
            actual_binary_normalized_weight_exact=str(self.weights[rule_index]),
            complete_phase_intervals=list(map(encoded, phases)),
            complete_inverse_average_integrand_intervals=list(map(encoded, values)),
            inverse_residual_certificate=certificate))

    def rule_panel(self, panel, local_panel, twelve_points, *, panels=48):
        local = self.require(local_panel, 'new_complete_local_derivative_range')
        if (not isinstance(panels, int) or panels < 24 or panels % 24
                or not isinstance(panel, int) or not 0 <= panel < panels
                or local['panel_index'] != panel//(panels//24)):
            raise ValueError('The actual refined panel must lie inside its paid full local range')
        ell = local['panel_index']
        if (list(map(Q, local['exact_reference_interval'])) != [self.S+self.b*Q(ell, 24), self.S+self.b*Q(ell+1, 24)]
                or local['single_transition_polynomial_branch'] is not True
                or local['one_sided_endpoint_derivatives'] is not True
                or local['global_D6_finite_measure_for_C3_extension_claimed'] is not False):
            raise ValueError('Only the same complete closed transition branch is certified')
        if len(twelve_points) != 12:
            raise ValueError('All twelve actual rule points are required')
        h, K = self.b/panels, self.K
        values = [K.point(0) for _ in range(self.columns)]
        for i, marked in enumerate(twelve_points):
            point = self.require(marked, 'new_true_inverse_average_reference_point')
            expected = self.S+self.b*(Q(panel)+self.nodes[i])/panels
            if (point['panel_index'] != panel or point['rule_index'] != i or point['total_panels'] != panels
                    or Q(point['exact_target_offset']) != expected
                    or len(point['complete_inverse_average_integrand_intervals']) != self.columns):
                raise ValueError('The exact full node grid or column inventory differs')
            for j, value in enumerate(point['complete_inverse_average_integrand_intervals']):
                values[j] = K.add(values[j], K.scale(decoded(value), h*self.weights[i]))
        derivs = local['all_inverse_average_integrand_derivative_intervals_0_through_6']
        if len(derivs) != self.columns:
            raise ValueError('The continuous ranges must retain every actual physical column')
        lows, highs = [], []
        for row in derivs:
            if len(row) != 7:
                raise ValueError('Keep all derivatives through six')
            norms = [max(map(abs, decoded(v))) for v in row]
            lows.append(sum((abs(self.moments[r])*h**(r+1)*norms[r]/factorial(r) for r in range(6)), Q(0)))
            highs.append(self.kernel*h**7*norms[6])
        return self.mark('complete_new_reference_panel', dict(panel_index=panel, total_panels=panels,
            quadrature_intervals=list(map(encoded, values)), low_moment_remainders_exact=list(map(str, lows)),
            sixth_Peano_remainders_exact=list(map(str, highs)),
            all_columns_preserved=True, crosses_true_window_junction=False))

    def omega_reference(self, endpoint, preceding_panels, *, panels=48):
        edge = self.require(endpoint, 'new_true_reference_endpoint')
        index = edge['endpoint_index']
        if (not isinstance(panels, int) or panels < 24 or panels % 24
                or not isinstance(index, int) or not 0 <= index <= 24
                or Q(edge['material_offset_exact']) != self.S+self.b*Q(index, 24)
                or len(preceding_panels) != index*(panels//24)):
            raise ValueError('Use a complete gap-free prefix of the actual reference partition')
        K = self.K
        values = [K.point(0) for _ in range(self.columns)]
        errors = [Q(0)]*self.columns
        for i, marked in enumerate(preceding_panels):
            row = self.require(marked, 'complete_new_reference_panel')
            if row['panel_index'] != i or row['total_panels'] != panels:
                raise ValueError('Reference prefix coverage is not exactly once and in order')
            if any(len(row[key]) != self.columns for key in ('quadrature_intervals', 'low_moment_remainders_exact', 'sixth_Peano_remainders_exact')):
                raise ValueError('A geometry or physical column is absent from the prefix')
            for j in range(self.columns):
                values[j] = K.add(values[j], decoded(row['quadrature_intervals'][j]))
                errors[j] += Q(row['low_moment_remainders_exact'][j])+Q(row['sixth_Peano_remainders_exact'][j])
        unit = Q(index, 24)
        chi = 1-self.P.exact_poly(self.P.STEP, unit)
        base = self.k*(self.S+self.b*(unit-self.P.exact_poly(self.step_integral, unit)))
        phases = edge['all_geometry_then_physical_v_derivatives_0_through_6']
        if len(phases) != self.columns:
            raise ValueError('The complete actual endpoint columns are required')
        answer = [K.sub(K.sub(K.point(base if j == 0 else 0), K.scale(decoded(phases[j][0]), chi)),
                        self.C.expand(K, values[j], errors[j])) for j in range(self.columns)]
        return self.mark('complete_true_reference_omega', dict(endpoint_index=index,
            exact_offset=str(self.S+self.b*unit), intervals=list(map(encoded, answer))))

    def offset_lipschitz_bounds(self):
        o = self.oracle
        B1 = sum((m*abs(v) for m, v in zip(o.m, o.b)), Q(0))
        # General fixed positive k: unlike the actual M40 specialization,
        # this expression does not assume k <= 1/rho_upper.
        values = [max(abs(self.k-1/o.rho_lower), abs(self.k-1/o.rho_upper))]
        values += [abs(d)/o.rho_lower**2+B1*abs(d)/(m*o.rho_lower**3) for m, d in zip(o.m, o.d)]
        return values

    def compare_original_tables(self, actual_tables, complete_omega):
        """Compare a newly captured table of this exact definition; no solve."""
        import numpy as np
        table = json.loads(Path(actual_tables).read_text())
        if (table['schema'] != 'actual_original_material_complete_integral_tables_capture_v1'
                or table['source']['sha256'] != TABLE_CAPTURE_SOURCE_SHA
                or table['physical_parameter_count'] != self.M or table['transition_cells'] != 24
                or table['integration_cells'] != 64
                or table['additional_core_factory_inverse_integral_Jacobian_or_BVP_calls'] != 0
                or table['original_constructor_tables_recomputed'] is not False):
            raise ValueError('Use a complete natural table capture, not a synthetic table')
        for key in ('source', 'binary_capture_helper', 'material_source', 'original_support_source'):
            checked_ref(table[key])
        for value in table['context_refs'].values():
            checked_ref(value)
        other, nodes, weights, coeffs = self.H.read_capture(checked_ref(table['context_refs']['actual_binary_rule']))
        if (nodes != self.nodes or weights != self.weights or coeffs != self.coefficients
                or other['complete_physical_coefficients']['literal_C_bytes_sha256']
                   != self.capture['complete_physical_coefficients']['literal_C_bytes_sha256']):
            raise ValueError('A table from another actual physical parameter vector cannot inherit these bounds')
        for key, value in self.capture['literal_setting_binary64'].items():
            if table['literal_setting_binary64'][key] != value or other['literal_setting_binary64'][key] != value:
                raise ValueError('A complete physical definition changed: '+key)
        arrays = {}
        with np.load(checked_ref(table['complete_arrays']), allow_pickle=False) as archive:
            if set(archive.files) != set(table['complete_array_metadata']):
                raise ValueError('All captured constructor arrays are required')
            for name, meta in table['complete_array_metadata'].items():
                value = archive[name]
                if (value.dtype.hasobject or value.dtype.str != meta['dtype'] or list(value.shape) != meta['shape']
                        or value.nbytes != meta['bytes'] or not np.isfinite(value).all()
                        or hashlib.sha256(value.tobytes(order='C')).hexdigest() != meta['literal_C_bytes_sha256']):
                    raise ValueError('An actual complete array changed: '+name)
                arrays[name] = value
        if (arrays['_omega_grid'].shape != (25, self.columns) or arrays['_beta_all'].shape != (self.columns,)
                or arrays['_transition_grid'].shape != (25,) or arrays['_kp'].shape != (self.M,)
                or arrays['_omega_end'].shape != (self.columns,) or np.any(arrays['_kp'] != 0)
                or not np.all(np.diff(arrays['_transition_grid']) > 0)
                or arrays['_omega_end'].tobytes() != arrays['_omega_grid'][-1].tobytes()
                or [Q.from_float(float(x)) for x in arrays['coefficients']] != self.coefficients
                or [Q.from_float(float(x)) for x in arrays['_gx']] != [2*x-1 for x in self.nodes]
                or [Q.from_float(float(x)) for x in arrays['_gw']] != [2*x for x in self.weights]):
            raise ValueError('The original complete physical columns, rule or table grid differ')
        for name, captured in (('coefficients', 'complete_physical_coefficients'), ('_gx', 'gx'), ('_gw', 'gw')):
            if table['complete_array_metadata'][name]['literal_C_bytes_sha256'] != self.capture[captured]['literal_C_bytes_sha256']:
                raise ValueError('The table and current full physical/rule words must be byte-identical: '+name)
        if len(complete_omega) != 25:
            raise ValueError('The complete twenty-five new true reference values must be supplied')
        K = self.K
        collar = self.offset_lipschitz_bounds()
        rows = []
        final = None
        for i, marked in enumerate(complete_omega):
            row = self.require(marked, 'complete_true_reference_omega')
            exact = self.S+self.b*Q(i, 24)
            actual = Q.from_float(float(arrays['_transition_grid'][i]))
            if (row['endpoint_index'] != i or Q(row['exact_offset']) != exact or len(row['intervals']) != self.columns
                    or not 0 < actual < self.oracle.halfperiod[0]):
                raise ValueError('The complete literal offset coverage differs')
            truth = [decoded(v) for v in row['intervals']]
            enclosed = [self.C.expand(K, value, abs(actual-exact)*bound) for value, bound in zip(truth, collar)]
            differences = [K.sub(K.point(Q.from_float(float(value))), target)
                           for value, target in zip(arrays['_omega_grid'][i], enclosed)]
            rows.append(dict(endpoint_index=i, literal_original_offset_exact=str(actual),
                complete_original_minus_true_intervals=list(map(encoded, differences))))
            if i == 24:
                final = truth
        D = K.sub(self.oracle.halfperiod, K.point(self.S+self.b/2))
        if D[0] <= 0:
            raise ValueError('The true normalization denominator must remain positive')
        beta = [K.neg(K.divide(value, D)) for value in final]
        beta_diff = [K.sub(K.point(Q.from_float(float(value))), target)
                     for value, target in zip(arrays['_beta_all'], beta)]
        return self.mark('new_actual_table_posterior', dict(actual_tables=ref(actual_tables),
            actual_arrays=table['complete_arrays'], actual_context_refs=table['context_refs'],
            complete_omega_posterior=rows, complete_beta_posterior=list(map(encoded, beta_diff)),
            true_beta_intervals=list(map(encoded, beta)),
            true_denominator_interval=encoded(D), all_physical_columns=self.M,
            actual_field_acceptance_inferred=False, position_center_or_arbitrary_queries_paid=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe', action='store_true', required=True)
    parser.parse_args()
    print(json.dumps(dict(source=ref(__file__), helper_sources={k: ref(HERE/v[0]) for k, v in SOURCES.items()},
        API='ActualInverseAverageProblem(new_actual_capture, paid_binary_reference)',
        required_method_order=['endpoint(0..24)', 'local_panel(0..23, adjacent endpoints)',
            'reference_point(each refined panel, all12)', 'rule_panel(each, complete twelve)',
            'omega_reference(each endpoint, complete preceding panels)',
            'compare_original_tables(new_actual_table_capture, all25 new omega)'],
        complete_physical_dimension='from_new_capture_not_fixed_at_40',
        actual_input_or_interval_evaluation_executed=False, original_numeric_core_calls=0), indent=2))


if __name__ == '__main__':
    main()
