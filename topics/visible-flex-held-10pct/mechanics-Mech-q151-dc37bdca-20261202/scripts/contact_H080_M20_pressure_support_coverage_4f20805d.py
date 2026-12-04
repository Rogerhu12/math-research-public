"""Read recorded pressure/strain locations and evaluate an existing compact basis.

No shell geometry, energy integral, equilibrium, natural tensor or spectrum is
evaluated. The source field is the actual signed H150 h=0.8 mm M20 state.
"""
import argparse
import ast
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def signed(base, spec, override=None):
    path = override or base / spec['path']
    require(sha(path) == spec['sha256'], 'Changed recorded input ' + spec['path'])
    return json.loads(path.read_bytes())


def literal_shoulder_length(path):
    """Read the signed original constant without executing its geometry code."""
    for node in ast.parse(path.read_bytes()).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Tuple) and all(isinstance(x, ast.Name) for x in target.elts):
                names = [x.id for x in target.elts]
                if 'L' in names:
                    return float(ast.literal_eval(node.value)[names.index('L')])
    raise ValueError('No signed original literal shoulder length')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--source-summary', type=Path)
    parser.add_argument('--source-received', type=Path)
    a = parser.parse_args()
    require(sha(a.plan) == a.plan_sha256, 'Changed coverage parameters')
    p = json.loads(a.plan.read_bytes())
    received = signed(a.base, p['accepted_receipt'], a.source_received)
    formal = received['H080_compliant_free_out270_M20']
    source = signed(a.base, p['actual_summary'], a.source_summary)
    require(formal['summary']['sha256'] == p['actual_summary']['sha256'] and
            formal['archive'] == p['archive'] and source['stage'] == 'complete' and
            source['fixed_K'] == 24 and source['old_M'] == 16 and source['target_M'] == 20 and
            source['fine_full_allowed'] == 2963 and
            source['terminal_arrays']['x_sha256'] == formal['source']['x_sha256'] and
            source['terminal_arrays']['d_sha256'] == formal['source']['d_sha256'],
            'Different actual M20 shell or moving-finger state')
    previous_design = signed(a.base, p['existing_compact_design'])
    factors = p['radius_factors']
    require(factors == previous_design['radius_factors'] == [5],
            'Coverage must use the existing single-scale 36-column construction')
    operator = a.base / p['compact_operator']['path']
    constants = a.base / p['original_constants']['path']
    require(sha(operator) == p['compact_operator']['sha256'] and
            sha(constants) == p['original_constants']['sha256'], 'Changed original compact basis or constants')
    require(sha(a.base / p['recorded_metric_reader']['path']) == p['recorded_metric_reader']['sha256'],
            'Changed recorded sigma/u metric definition')
    spec = importlib.util.spec_from_file_location('q151_recorded_footprint_coverage', operator)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    L = literal_shoulder_length(constants)
    require(L == p['shoulder_parameter_length'], 'Different shoulder coordinate extent')
    locations = source['current_material_locations']
    require(locations['x_sha256'] == formal['source']['x_sha256'] and locations['h_mm'] == .8,
            'Recorded locations refer to another shell')
    fingers = locations['fingers']
    indent = formal['exterior_indentation']['measurements']
    patches = []
    for finger, recorded in zip(fingers, indent, strict=True):
        center = finger['pressure_peak_material']
        require(recorded['available'] and center == recorded['pressure_peak'] and
                finger['area_mm2'] == recorded['contact_area_mm2'], 'Pressure metric has another center')
        metric = np.asarray(recorded['reference_metric'])
        require(metric.shape == (2, 2) and np.array_equal(metric, metric.T), 'Invalid archived tangent metric')
        side = center['side']
        R = factors[0] * math.sqrt(finger['area_mm2'] / math.pi)
        patch = dict(label=finger['label'], source_peak=center, sigma0=side*center['q'], u0=center['u'],
            radius_mm=R, radius_to_equivalent_active_disk=factors[0],
            g_sigma_sigma=float(metric[0, 0]), g_sigma_u=float(metric[0, 1]),
            g_u_u=float(metric[1, 1]))
        patch['sigma_bound'] = R / math.sqrt(patch['g_sigma_sigma'] - patch['g_sigma_u']**2/patch['g_u_u'])
        require(abs(patch['sigma0']) + patch['sigma_bound'] < L, 'Candidate support reaches a cap joint')
        patch['equivalent_active_disk_radius_mm'] = R / factors[0]
        patch['recorded_max_active_distance_in_reference_tangent_mm'] = recorded['max_active_distance_in_reference_tangent_mm']
        patch['support_sigma_interval'] = [patch['sigma0']-patch['sigma_bound'], patch['sigma0']+patch['sigma_bound']]
        patches.append(patch)
    footprints = module.Footprints(patches)
    require(footprints.size == 36, 'Different added material trial space')
    rows, detailed = [], {}
    for label, loc in (('M16', source['parent_material_locations']), ('M20', locations)):
        detailed[label] = {}
        for name, hit in loc['signed_principal_extrema'].items():
            q, u, side = hit['q'], hit['u_rad'], hit['side']
            jets = footprints.scalar_jets(hit['chart'], np.array([q]), np.array([u]), side)
            require(jets.shape == (6, 1, 12) and np.isfinite(jets).all(), 'Invalid original compact 6-jet values')
            measures = {}
            for i, patch in enumerate(patches):
                s, angle = side*q-patch['sigma0'], u-patch['u0']
                distance2 = (patch['g_sigma_sigma']*s*s + 2*patch['g_sigma_u']*s*math.sin(angle)
                             + 4*patch['g_u_u']*math.sin(angle/2)**2)
                require(distance2 >= 0, 'Negative reference periodic squared distance')
                radius_ratio = math.sqrt(distance2)/patch['radius_mm']
                measures[patch['label']] = dict(reference_periodic_distance_mm=math.sqrt(distance2),
                    distance_over_support_radius=radius_ratio, position_envelope=float(jets[0, 0, 6*i]),
                    constant_window_six_jet=jets[:, 0, 6*i].tolist(), inside_support=bool(radius_ratio < 1))
            nearest = min(measures, key=lambda key: measures[key]['reference_periodic_distance_mm'])
            measured = measures[nearest]
            detailed[label][name] = dict(recorded=hit, candidate_windows=measures)
            rows.append(dict(field=label, extremum=name, signed_strain=hit['strain'], chart=hit['chart'],
                side=side, q=q, u_rad=u, nearest_window=nearest,
                reference_periodic_distance_mm=measured['reference_periodic_distance_mm'],
                distance_over_support_radius=measured['distance_over_support_radius'],
                position_envelope=measured['position_envelope'], inside_support=measured['inside_support'],
                recorded_current_chord_mm=min(hit['current_midsurface_chord_to_pressure_peak_mm'].values())))
    all_controlling = sorted({name for names in locations['controlling'].values() for name in names})
    controlling_rows = [row for row in rows if row['field'] == 'M20' and row['extremum'] in all_controlling]
    far = {}
    for name, controlling in [('exterior_max', 'exterior_min'), ('interior_min', 'interior_max')]:
        old = source['parent_material_locations']['signed_principal_extrema'][name]['strain']
        new = locations['signed_principal_extrema'][name]['strain']
        maximum = abs(locations['signed_principal_extrema'][controlling]['strain'])
        row = next(row for row in rows if row['field'] == 'M20' and row['extremum'] == name)
        far[name] = dict(old_M16=old, current_M20=new, relative_to_abs_M20=abs(new-old)/abs(new),
            within_original_two_percent=abs(new-old) <= .02*abs(new), inside_candidate_support=row['inside_support'],
            current_absolute_controlling_extremum=controlling, absolute_control_value=maximum,
            signed_peak_abs_over_current_absolute_control=abs(new)/maximum,
            absolute_strain_margin_to_current_control=maximum-abs(new))
    out = dict(schema='q151-H080-M20-recorded-pressure-support-coverage-v1',
        source=dict(accepted_receipt=p['accepted_receipt'], actual_summary=p['actual_summary'], archive=p['archive'],
            parameter_sha256=a.plan_sha256, script_sha256=sha(__file__), compact_operator=p['compact_operator'],
            original_constants=p['original_constants'], x_sha256=formal['source']['x_sha256'],
            d_sha256=formal['source']['d_sha256']), proposed_fixed_M=20, proposed_K=24,
        candidate_added_physical_directions=36, patches=patches, signed_extrema=detailed,
        current_controlling_extrema=all_controlling,
        all_current_controlling_extrema_inside_support=all(row['inside_support'] for row in controlling_rows),
        minimum_position_envelope_at_current_controlling_extrema=min(row['position_envelope'] for row in controlling_rows),
        far_signed_extrema=far,
        reading='Reference-periodic metric distances define the compact basis; recorded current chords are separate observations.',
        decision='The measured strain-control locations support testing 36 existing compact material directions at fixed M20 before another global Fourier increase. Evaluate their actual full virtual work first; correct only a nonstationary enlarged state, then measure all global peaks and both source rules.',
        no_new_geometry_evaluations=True, new_source_integrals=0, new_equilibria=0, new_spectra=0,
        displacement_space_convergence_claimed=False, far_peak_convergence_after_relaxation_assumed=False)
    a.out.mkdir(parents=True, exist_ok=True)
    target = a.out / 'contact_H080_M20_pressure_support_coverage_4f20805d.json'
    target.write_text(json.dumps(out, indent=2, sort_keys=True, allow_nan=False)+'\n')
    table = target.with_suffix('.csv')
    with table.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps(dict(result_sha256=sha(target), csv_sha256=sha(table), added_directions=36,
        support_radii_mm=[p['radius_mm'] for p in patches],
        minimum_controlling_envelope=out['minimum_position_envelope_at_current_controlling_extrema'],
        current_controlling_extrema=all_controlling, far_signed_extrema=far), indent=2))


if __name__ == '__main__':
    main()
