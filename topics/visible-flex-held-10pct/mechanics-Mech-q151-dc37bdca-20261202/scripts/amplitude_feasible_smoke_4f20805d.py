"""Geometry-free checks for the feasible-path energy and acceptance calculations."""
import json
import numpy as np
from amplitude_feasible_path_4f20805d import reduced, self_test, verdict


def manufactured_level(perturbation):
    t = np.linspace(0., 1., 9)
    membrane = .2 - .04 * (t - .5)**2 + perturbation * t
    membrane_rate = -.08 * (t - .5) + perturbation
    total = 1. - .2 * t
    samples = np.stack((membrane, total - membrane, membrane_rate,
                        -.2 - membrane_rate), axis=1)[None]
    curvature_bound = np.array([1e-12])
    return dict(t=t.tolist(),
                column_order=['membrane_J', 'bending_J', 'd_membrane_dt_J', 'd_bending_dt_J'],
                segment_samples=samples.tolist(), absolute_d2E_dt2_bound_J=curvature_bound.tolist(),
                min_area_ratio_per_segment=[1.], min_sampled_outward_radial_projection_mm_per_segment=[1.],
                temporal=[reduced(samples, curvature_bound, n) for n in (4, 8)])


def check():
    geometry = self_test()
    levels = [manufactured_level(0.), manufactured_level(1e-5)]
    result = verdict(levels, 1.)
    pass_keys = ('energy_and_continuous_t_envelope_spatial_2pct',
                 'energy_and_continuous_t_envelope_temporal_2pct',
                 'adjacent_all_quantities_pointwise_t_2pct', 'derivative_curves_peak_normalized_2pct',
                 'reference_test_and_derivative_curve_peak_checks_pass', 'zero_rise_supported_on_both_finite_levels')
    if not all(result[key] for key in pass_keys):
        raise AssertionError('A strictly descending total energy failed the envelope or curve check')
    at_zero = result['spatial']['d_membrane_dt_J']
    if (result['adjacent_all_quantities_pointwise_spatial_2pct'] or
            at_zero['failed_count'] != 1 or abs(at_zero['max_relative'] - 1.) > 1e-13):
        raise AssertionError('A perturbed zero derivative must fail the pointwise relative test')
    if result['maximum_normalized_integrated_derivative_defect'] > 1e-14:
        raise AssertionError('The constant total derivative failed the energy integral')
    if any(level['temporal'][-1]['intervals_certified_nonincreasing_on_quadrature'] != 8 for level in levels):
        raise AssertionError('The ceiling missed a strictly decreasing interval')
    lower_reference = verdict(levels, .9)
    if lower_reference['feasible_path_reference_test_passed'] or lower_reference['zero_rise_supported_on_both_finite_levels']:
        raise AssertionError('A reference below the starting energy must reject the path')
    return dict(manufactured_chart=geometry, t_intervals=[4, 8], total_energy_start_J=1., total_energy_end_J=.8,
                failed_pointwise_spatial_derivative_samples=at_zero['failed_count'],
                spatial_derivative_point_max_relative=at_zero['max_relative'],
                spatial_derivative_error_over_curve_peak=result['spatial_derivative_curve_peak_metrics']['d_membrane_dt_J']['max_relative_to_curve_peak'],
                maximum_normalized_integrated_derivative_defect=result['maximum_normalized_integrated_derivative_defect'],
                primary_energy_test_passed=bool(result['feasible_path_reference_test_passed']), lower_reference_rejected=True)


if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
