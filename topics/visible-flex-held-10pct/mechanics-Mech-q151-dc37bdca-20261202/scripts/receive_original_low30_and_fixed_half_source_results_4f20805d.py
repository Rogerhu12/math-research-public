"""Read independent archived fixed-phase low-amplitude and fixed-amplitude half fields."""
import argparse
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source


def read_registered(pair):
    return json.loads(source.original(source.BASE / pair[0], pair[1]))


def payload(data, name):
    return source.digest(np.ascontiguousarray(data[name]).tobytes())


def field_state(archive, item, contract, dimension):
    raw = archive.read(item['member'])
    source.require(source.digest(raw) == item['npz_sha256'], 'Different original field member')
    with np.load(io.BytesIO(raw), allow_pickle=False) as state:
        source.require(state['x'].shape == (dimension,) and payload(state, 'x') == item['x_sha256']
                       and str(state['contract']) == contract,
                       'Different current field or material coordinates')


def compare(table):
    for item in table.values():
        left, right = item['first'], item['second']
        delta = abs(left - right)
        rel = delta / abs(right) if right else None
        source.require(item['abs_difference'] == delta and item['relative_to_second'] == rel
                       and item['passes_2pct'] == (rel <= .02 if rel is not None else None),
                       'Changed source or material-response comparison')
    return table


def finished(archive, degree, identity, document, row, sha):
    state = document['field']
    source.require(row['x'] == state['x_sha256'] and sha == row['document_sha256']
                   and document['degree'] == degree == document['controls']['degree'], 'Different assessed angle')
    field_state(archive, state, document['contract'], identity['physical_dimension'])
    proof = {}
    for order, count in ((3, 328), (5, 556)):
        label = 'G' + str(order)
        measured = document['source'][label]
        record = measured['archive']
        source.require(record['field_sha256'] == row['x'], 'Rule evaluated at a different physical field')
        if record.get('inherited_original_field'):
            source.require(document['same_original_x'] and
                           identity['contract'] == record['work_parent_contract'], 'Wrong original full force')
        else:
            raw = archive.read(record['file'])
            source.require(source.digest(raw) == record['sha256'], 'Different accumulated source data')
            with np.load(io.BytesIO(raw), allow_pickle=False) as value:
                source.require(int(value['done']) == count == record['blocks'] and
                               str(value['signature']) == record['source_sha256'] and
                               payload(value, 'gradient') == record['joined_gradient_sha256'] and
                               payload(value, 'canonical') == record['canonical_gradient_sha256'],
                               'Wrong source rule, working basis or field force')
        norms = {k: measured[k] for k in ('projected_inf', 'legacy_L2_retained_projected_inf',
                                          'canonical_fixed_projected_inf')}
        good = (max(norms.values()) <= measured['stationarity_gate'] and measured['constraint_pose_pass']
                and measured['registration_min_eigen_mm2'] > 0 and measured['min_area_ratio'] > 0)
        source.require(good == measured['all_three_stationarity_pass'], 'Changed source stationarity')
        proof[label] = dict(projections=norms, allowed=good, archive=record, C_mm=measured['C_mm'],
                            S_mm=measured['S_mm'], pose_error=measured['pose_error'])
    both = all(item['allowed'] for item in proof.values())
    source.require(both == row['stationary_at_both_rules'] == document['source_stationarity_pass']
                   and row['old_to_new_G5'] == document['old_to_new_at_G5'] and
                   row['G3_to_G5'] == document['source_rules_observables'], 'Changed response scope')
    return dict(field=state, target=document['controls'], parent=document['parent'], source=proof,
                source_comparison=compare(row['G3_to_G5']), material_comparison=compare(row['old_to_new_G5']),
                source_stationarity=both, original_document_sha256=sha)


def pending(archive, prefix, item, identity):
    state = item['field']
    field_state(archive, state, item['contract'], identity['physical_dimension'])
    witness = item['sample_witness']
    source.require(witness['x_sha256'] == state['x_sha256'] and
                   source.digest(archive.read(witness['file'])) == witness['sha256'], 'Different saved field witness')
    report = dict(field=state, witness=witness, contract=item['contract'], original=item['original'],
                  status=item['status'], G3=item.get('G3'), G3_valid=item.get('G3_valid'),
                  source_prefixes=[], numerical_state=None)
    for member in archive.namelist():
        if member.startswith(prefix + 'source/') and member.endswith('/physical.npz'):
            data = archive.read(member)
            with np.load(io.BytesIO(data), allow_pickle=False) as source_data:
                signature = str(source_data['signature'])
                source.require(Path(member).parent.name == signature, 'Different partial source layout')
                report['source_prefixes'].append(dict(member=member, sha256=source.digest(data),
                        source_signature=signature, done=int(source_data['done']),
                        gradient_sha256=payload(source_data, 'gradient'), canonical_sha256=payload(source_data,'canonical')))
    cache_name = prefix + 'corrector_resume_cache.json'
    if cache_name in archive.namelist():
        entry = json.loads(archive.read(cache_name))
        rec = entry['array']
        data = archive.read(prefix + rec['name'])
        source.require(source.digest(data) == rec['sha256'], 'Different numerical cache')
        with np.load(io.BytesIO(data), allow_pickle=False) as values:
            source.require(payload(values, 'gradient') == rec['gradient_sha256'], 'Changed cached force')
            if entry['has_BFGS_inverse']:
                source.require(payload(values, 'inverse') == rec['inverse_sha256'], 'Changed cached inverse')
        report['numerical_state'] = dict(member=cache_name, execution=entry['execution'], array=rec,
                iteration=entry['iteration'], same_current_field=entry['owner']['physical_state_sha256']==state['x_sha256'])
    return report


def read_half(a, reg):
    old = read_registered(reg['starting_registration'])
    job = read_registered(reg['original_job'])
    source.original(source.BASE / reg['producer_entry'][0], reg['producer_entry'][1])
    plan = read_registered(reg['original_plan'])
    source.require(reg['case'] == job['name'] and job['script'] == Path(reg['producer_entry'][0]).name
                   and old['producer'] in job['args'] and reg['original_plan'][1] in job['args']
                   and old['physical_plan_sha256'] == plan['physical_plan_sha256'], 'Different originating half fields')
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
        path = Path(folder) / 'half-fields.zip'
        source.archive_download(reg, path)
        with ZipFile(path) as archive:
            names = archive.namelist()
            source.require(len(names) == len(set(names)), 'Duplicate source member')
            docs = {k: json.loads(archive.read(k)) for k in
                    ('mapped_execution.json', 'joint_identity.json', 'joint_results.json')}
            execution, identity, result = docs.values()
            source.require(execution['actual_parent'] == old['producer'] and
                           execution['execution_plan_sha256'] == reg['original_plan'][1] and
                           execution['physical_plan_sha256'] == old['physical_plan_sha256'] and
                           identity['h_mm'] == .2 and identity['physical_dimension'] == 3009 and
                           identity['fixed_amplitude_directions'] == 3001 and
                           identity['contract'] == result['contract'] == old['contract'], 'Different wall or source frame')
            received = dict(run_id=reg['run_id'], job_id=reg['job_id'], archive_id=reg['archive_id'],
                    archive_sha256=reg['archive_sha256'], previous_actual_receipt=reg['starting_registration'],
                    source_commit=reg['source_commit'], physical_plan_sha256=execution['physical_plan_sha256'],
                    contract=identity['contract'], inherited={}, new_fields={}, pending_fields={},
                    pending_reasons=result['pending'], full_deformed_spectrum=result['deformed_stability_assessed'],
                    all_five_stationary=result['all_five_stationary'], additional_source_integrations=0)
            for deg in (0, 30, 45, 60, 90):
                prefix = 'fields/a'+str(deg)+'/'
                key = 'H150_h020-a'+str(deg)+'-i12'
                member = prefix+'result.json'
                if deg in old['previously_assessed_degrees']:
                    data = archive.read(member)
                    source.require(source.digest(data) == old['files'][member]['sha256'] ==
                                   result['assessed'][key]['document_sha256'], 'Changed earlier assessed state')
                    received['inherited'][key] = result['assessed'][key]['document_sha256']
                elif key in result['assessed']:
                    data = archive.read(member)
                    received['new_fields'][key] = finished(archive, deg, identity, json.loads(data),
                                                            result['assessed'][key], source.digest(data))
                else:
                    received['pending_fields'][key] = pending(archive, prefix, json.loads(archive.read(
                                                                        prefix+'progress.json')), identity)
            source.save(a.out/'H020_original_half_field_responses_and_current_sources.json', received)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--registration', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    a = parser.parse_args()
    reg = read_registered([a.registration, a.sha256])
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    low = read_registered(reg['low_job'])
    source.original(source.BASE/reg['low_script'][0],reg['low_script'][1])
    source.require(Path(reg['low_script'][0]).name == low['script'], 'Different low-amplitude receiver')
    args = [str(a.grid_dir) if v == '{grid}' else str(a.out) if v == '{out}' else v for v in low['args']]
    completed = subprocess.run([sys.executable, str(source.BASE/reg['low_script'][0]), *args], cwd=source.BASE)
    read_half(a, reg['half_field_run'])
    completed.check_returncode()


if __name__ == '__main__':
    main()
