"""Read the actual fixed-thickness force profile and its last saved coefficient checkpoint."""
import argparse
import hashlib
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_registered(path, registration):
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if 'sha256' in registration:
        require(digest == registration['sha256'], 'Changed source ' + str(path))
    if 'git_blob_sha1' in registration:
        oid = hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()
        require(oid == registration['git_blob_sha1'], 'Different Git object ' + str(path))
    require(len(data) == registration['bytes'], 'Different source size ' + str(path))
    return json.loads(data), digest


def collect(base, p):
    root = base/p['source_directory']
    manifest, manifest_sha = read_registered(root/'run.json', p['run'])
    require(int(manifest['run_id']) == p['run_id'] and int(manifest['attempt']) == p['attempt']
            and manifest['case'] == p['case'] and manifest['source_sha'] == p['source_commit']
            and manifest['script_sha256'] == p['entry_sha256'] and manifest['solver_step'] == 'success',
            'Different physical run')
    docs, hashes = {}, {}
    for name, registration in p['original_output'].items():
        doc, digest = read_registered(root/'output'/name, registration)
        require(manifest['outputs'][name]['sha256'] == digest, 'Different official member ' + name)
        docs[name], hashes[name] = doc, digest
    stage = 'points/minimum_force/G3/'
    pointer = docs[stage+'progress.json']
    phase_time = docs[stage+'source_phase_times.json']
    index = docs[stage+'source_block_receipts.json']['indexes']
    start = docs['initial_same_wall_section.json']
    profile, identity = docs['fixed_wall_force_profile.json'], docs['identity.json']
    h = profile['h_mm']
    require(docs['incomplete.json']['status'] == 'time_budget' and not profile['by_rule']
            and not profile['positive_wall_fold_solved'] and not profile['well_saddle_pair_solved']
            and not any(n.startswith(('points/left/', 'points/right/', 'points/minimum_force/G5/'))
                        for n in manifest['outputs'])
            and pointer['mode'] == 'reaction_minimum' and pointer['order'] == 3 and pointer['angle_deg'] == 30
            and pointer['K'] == 81 and pointer['M'] == 9 and pointer['h_mm'] == h
            and identity['contract'] == profile['contract'] == start['contract']
            and identity['request_sha256'] == p['physical_request_sha256']
            and abs(h - p['wall_mm']) < 1e-16, 'Different fixed wall, source or stopping condition')
    measured = [v for v in phase_time['completed'] if v['phase'] == 'full_section' and
                v['status'] == 'complete' and v['total_blocks'] == 328 and
                v['new_completed_blocks'] + v['restored_blocks'] == 328]
    order = list(dict.fromkeys(v['field_sha256'] for v in measured))
    require(len(order) == len(p['completed_H_fields']) and order == p['completed_H_fields'],
            'Different roster of completed physical tangents')
    original = start['observation']
    original_x = start['x_sha256']
    require(original_x == profile['source_parent']['x_sha256'] == order[0], 'Different starting section')
    records = {original_x: original}
    for rec in pointer['trace'] + [pointer.get('latest_observation') or {}]:
        key = rec.get('x_sha256')
        if key in order and rec.get('source_blocks') == 328:
            if key in records:
                require(abs(rec['C_mm']-records[key]['C_mm']) < 1e-10 and
                        abs(rec['force_N']-records[key]['force_N']) < 1e-10, 'Inconsistent repeated observation')
            if key not in records or rec.get('directional_hessian_derivatives') or key == original_x:
                records[key] = rec
    require(all(x in records for x in order), 'A completed section lacks its measured force and curvature')
    out = []
    tolerances = pointer['solver_tolerances']
    for key in order:
        rec = records[key]
        require(rec['h_mm'] == h and rec['physical_coefficients'] == 4656 and
                rec['all_fixed_coefficients'] == 4648 and rec['source_blocks'] == 328 and
                len(rec['actual_C_S_mm']) == 2, 'Different physical tangent or control')
        qualified = (rec['projected_inf'] <= tolerances['inner'] and
                     abs(rec['finite_section_force_correction_N']) <= tolerances['force'] and
                     abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm']) <= .1*tolerances['curvature'] and
                     rec['fixed_section_minimum_resolved'])
        direction = rec.get('directional_hessian_derivatives', {}).get('richardson')
        out.append(dict(C_mm=rec['C_mm'], actual_C_S_mm=rec['actual_C_S_mm'], x_sha256=key,
            r_N=rec['force_N'], k_N_per_mm=rec['k_N_per_mm'], relaxed_r_N=rec['relaxed_radial_force_N'],
            projected_inf=rec['projected_inf'], projected_l2=rec['projected_l2'],
            lambda_min=rec['fixed_section_lambda_min'], negative=rec['negative'], unresolved=rec['near_zero'],
            qualified_fixed_section=bool(qualified), force_correction_N=rec['finite_section_force_correction_N'],
            signed_r_over_h3=rec['force_N']/h**3, signed_k_over_h3=rec['k_N_per_mm']/h**3,
            r_h_N_per_mm=rec['dr_dh_N_per_mm'], dk_dC_N_per_mm2=direction[0] if direction else None,
            direct_schur_N_per_mm=rec['direct_schur_N_per_mm'], energy_J=rec['energy_J'],
            membrane_J=rec['membrane_J'], bending_J=rec['bending_J'], source_blocks=328))
    last = stage + pointer['checkpoint_file']
    require(manifest['outputs'][last]['sha256'] == pointer['checkpoint_sha256'],
            'Different last numerical checkpoint')
    for record in index.values():
        require(manifest['outputs'][stage+record['path']]['sha256'] == record['sha256'],
                'Different saved source-block manifest')
    newest = phase_time['completed'][-1]
    next_point = dict(status=pointer['status'], h_mm=h, C_mm=pointer['C_mm'], x_sha256=pointer['x_sha256'],
        checkpoint_member=last, checkpoint_sha256=pointer['checkpoint_sha256'],
        latest_completed_source_phase=newest['phase'], latest_source_field_sha256=newest['field_sha256'],
        active_source_phase=phase_time['active'], current_source_indexes=index)
    return dict(schema='q151-actual-a30-positive-wall-G3-trace-v1', producer=p['producer'],
        source_manifest_sha256=manifest_sha, original_files_sha256=hashes, h_mm=h, angle_deg=30,
        space='original 48-ring K81/M9/F15 plus 24 explicit material directions', measured_sections=out,
        current=next_point, retained_source_tolerances=tolerances, G5_sections=0, classified_flanks=0,
        positive_thickness_fold_solved=False, paired_stationary_high_well_and_saddle_solved=False,
        fixed_wall_reaction_minimum_established=False, new_source_integrals=0, new_equilibrium_solves=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--plan-sha', required=True)
    a = parser.parse_args()
    path = a.base/a.plan
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == a.plan_sha, 'Different receipt plan')
    result = collect(a.base, json.loads(raw))
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out/'actual_fixed_wall_source_sections.json').write_text(json.dumps(result,indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
