"""Receive the completed M7 well records without rerunning any shell algebra.

Reads only committed UTF-8 receipts.  The two complete run manifests establish
that all 1580 numeric archives and all six complete spectral caches are identical
to the previously finished calculation.  No NumPy or mechanics solver is used.
"""
import argparse
import hashlib
import json
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked(root, entry):
    path = root / entry['path']
    data = path.read_bytes()
    require(len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256'],
            'Different signed receipt: ' + entry['path'])
    return json.loads(data)


def receive(root, p):
    old = checked(root, p['original_manifest'])
    new = checked(root, p['recovered_manifest'])
    require(str(old['run_id']) == '47180386168' and str(new['run_id']) == '47205864405' and
            old['source_sha'] == p['original_source_commit'] and
            new['source_sha'] == p['recovery_source_commit'] and
            new['script_sha256'] == p['recovery_entry_sha256'] and
            new['solver_step'] == 'success', 'Different physical or recovery producer')
    args = new['job']['args']
    require(args[args.index('--plan-sha') + 1] == p['recovery_plan_sha256'],
            'Recovery job used another signed request')
    before, after = old['outputs'], new['outputs']
    numeric = sorted(n for n in before if n.endswith(('.npz', '.npy')))
    require(len(numeric) == 1580 and all(after.get(n) == before[n] for n in numeric),
            'A previously completed numeric array was lost or changed')
    require(not any(n.endswith(('.npz', '.npy')) for n in set(after) - set(before)),
            'Unexpected new numeric calculation in a JSON-only recovery')
    spectral = sorted(n for n in before if n.endswith('/complete_spectrum.json'))
    require(len(spectral) == 6 and all(after.get(n) == before[n] for n in spectral),
            'A complete original spectral cache changed')
    changed = sorted(n for n in set(before) & set(after) if before[n] != after[n])
    removed = sorted(set(before) - set(after))
    require(changed == p['changed_text_members'] and removed == p['removed_text_members'] and
            not set(after) - set(before), 'Different bounded JSON recovery footprint')
    documents = {name: checked(root, entry) for name, entry in p['documents'].items()}
    for name, entry in p['documents'].items():
        require(after[entry['member']]['sha256'] == entry['sha256'] and
                after[entry['member']]['bytes'] == entry['bytes'],
                'A received document is not the producer output: ' + name)
    recovery, summary = documents['recovery'], documents['summary']
    require(recovery['physical_source_contract'] == summary['contract'] == p['physical_contract'] and
            recovery['original_physical_code_unchanged'] and
            recovery['coordinate_map_and_JSON_scalar_types_recovered_only'] and
            recovery['numpy_scalars_converted_for_JSON_only'] and
            recovery['all_original_reconstruction_and_spectral_gates_retained'] and
            recovery['restoration']['canonical_records_and_numerical_array_members_excluded'] == 0 and
            recovery['restoration']['manifest_sha256'] == p['original_manifest']['sha256'] and
            recovery['restoration']['hardlinked_immutable_arrays'] == len(numeric),
            'Recovery changed the physical contract or dropped canonical data')
    require(summary['complete'] and summary['new_equilibria'] == 0 and
            summary['new_natural_matrix_integrations'] == 0 and
            summary['finite_precision_and_current_displacement_space_only'],
            'Recovery summary does not preserve the completed M7 calculation')
    unchanged = {}
    for case in ('zero90', 'full90'):
        for rule in ('G3', 'G5'):
            row = summary['points'][case]['rules'][rule]
            member = 'tangents/' + case + '/' + rule + '/tangent.json'
            require(before[member] == after[member] and row['sha256'] == after[member]['sha256'],
                    'A previously accepted tangent result changed')
            unchanged[case + '/' + rule] = dict(member=member, **after[member])
    point = summary['points']['well30']
    require(point['field']['x_sha256'] == p['actual_x_sha256'] and
            point['control'] == dict(degree=30, target_mm=None), 'Another well or control was substituted')
    received = {}
    for rule, blocks in (('G3', 328), ('G5', 556)):
        tangent = documents[rule + '_tangent']
        times = documents[rule + '_times']
        spectrum = documents[rule + '_spectrum']
        gen = tangent['generalized']
        stat = tangent['source_stationarity']
        require(tangent['complete'] and tangent['x_sha256'] == p['actual_x_sha256'] and
                tangent['classification'] == 'positive_on_full_tangent' and
                not tangent['natural_metric_used_as_stability'] and
                not tangent['adjacent_eigenvalue_2pct_gate_added'] and
                tangent['actual_complete_H_blocks_preserved'] and
                gen['all_modes_assembled'] and gen['n'] == 4688 and
                gen['sign_gate'] == 1.e-7 and gen['negative'] == gen['near_zero'] == 0 and
                gen['lambda_min'] > gen['sign_gate'] and
                stat['stationarity_gate'] == 2.e-5 and stat['stationarity_pass'] and
                stat['constraint_pose_pass'], 'The actual well did not satisfy its original numerical gates')
        require(spectrum['all_modes'] and spectrum['binding']['dimension'] == gen['n'] and
                spectrum['binding']['x_sha256'] == p['actual_x_sha256'] and
                spectrum['eigenvalues_sha256'] == gen['eigenvalues_sha256'],
                'Different completed spectrum or physical field')
        phases = times['completed']
        require(times['active'] is None and len(phases) == 1 and
                phases[0]['restored_blocks'] == phases[0]['total_blocks'] == blocks and
                phases[0]['new_completed_blocks'] == 0 and
                phases[0]['new_block_geometry_seconds'] == phases[0]['new_block_operator_seconds'] == 0,
                'The JSON recovery performed new source matrix work')
        phase = tangent['phase_only_interior']
        require(phase['C_positive'] and phase['amplitude_is_free'] and
                phase['whole_fixed_S_tangent'] == gen['n'], 'The amplitude was accidentally fixed')
        received[rule] = dict(tangent_receipt=p['documents'][rule + '_tangent'],
            source_rule=tangent['source_rule'], physical_coordinates=tangent['physical_coordinates'],
            allowed_coordinates=gen['n'], generalized_spectrum=gen,
            source_stationarity=stat, phase_only_interior=phase,
            actual_complete_spectral_cache=spectrum, recovered_source_blocks=blocks,
            newly_assembled_source_blocks=0, source_matrix_and_spectral_arrays_unchanged=True)
    high = received['G5']['source_stationarity']
    numeric_identity = hashlib.sha256(json.dumps(
        {name: before[name] for name in numeric}, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return dict(schema='q151-M7-completed-well-JSON-reception-v1',
        producer=dict(original=p['original_manifest'], recovered=p['recovered_manifest'],
            original_source_commit=p['original_source_commit'], recovery_source_commit=p['recovery_source_commit'],
            recovery_entry_sha256=p['recovery_entry_sha256'], recovery_plan_sha256=p['recovery_plan_sha256'],
            physical_contract=p['physical_contract']),
        identical_numeric_archives=dict(count=len(numeric), set_sha256=numeric_identity,
            all_six_complete_spectral_caches_unchanged=True, canonical_numeric_members_dropped=0),
        original_four_tangent_records_unchanged=unchanged,
        recovered_well=dict(size='H150', h_mm=.6, degree=30, field=point['field'],
            C_mm=high['C_mm'], C_over_C0=high['C_over_C0'], torque_Nm=high['torque_Nm'],
            controls='S=0; C free and positive; six rigid registration rows', rules=received,
            classification='positive local minimum in the actual M7 fixed-orientation discrete space'),
        changed_text_members=changed, removed_noncanonical_text_members=removed,
        new_equilibria=0, new_natural_matrix_integrations=0, new_deformed_source_matrix_blocks=0,
        deformed_spectral_cache_recomputed=False, eigenvalue_endpoint_2pct_gate_added=False,
        limitations=['This receives the actual M7 states only; no result is transferred to the later M11 or M13 equilibria.',
            'The fixed-orientation well has a nonzero phase reaction. It is not a freely released equilibrium.',
            'The zero-amplitude 45-degree one-sided classification remains subject to its recorded force error bound.',
            'All classifications are finite-precision results in the stated displacement space, not continuum proofs.'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    plan = args.plan if args.plan.is_absolute() else args.base / args.plan
    result = receive(args.base, json.loads(plan.read_bytes()))
    result['reproducer'] = dict(script=Path(__file__).name, script_sha256=sha(Path(__file__)),
                                parameter_sha256=sha(plan))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    print(json.dumps(dict(output=str(args.out), sha256=sha(args.out),
        unchanged_numeric_archives=result['identical_numeric_archives']['count'],
        well_C_mm=result['recovered_well']['C_mm'], well_torque_Nm=result['recovered_well']['torque_Nm'])))


if __name__ == '__main__':
    main()
