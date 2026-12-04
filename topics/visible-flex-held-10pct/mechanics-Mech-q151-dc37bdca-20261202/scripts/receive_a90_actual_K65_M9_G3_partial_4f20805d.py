"""Register the stopped M9 fold calculation without changing its physical state."""
import argparse
from hashlib import sha256
import json
from pathlib import Path


def read(file, digest):
    data = file.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError('Source signature changed at ' + str(file))
    return json.loads(data)


def receive(base, plan):
    run, attempt, case, artifact, zip_digest = plan['producer'].split('/')
    root = base / 'results' / 'runs' / run / ('extension-' + attempt + '-' + case)
    manifest = read(root / 'run.json', plan['manifest_sha256'])
    if not (str(manifest['run_id']) == run and manifest['case'] == case and
            manifest['source_sha'] == plan['source_revision'] and
            manifest['script_sha256'] == plan['job_script_sha256'] and
            manifest['solver_step'] == 'success'):
        raise ValueError('Incorrect producer')
    members = manifest['outputs']

    def document(name):
        return read(root / 'output' / name, members[name]['sha256'])

    stop = document('incomplete.json')
    p = document('G3/progress.json')
    transfer = document('actual_M7_to_M9_transfer.json')
    block = document('G3/source_block_receipts.json')
    identity = document('continuation_identity.json')
    if not (stop['status'] == 'time_budget' and p['status'] == 'pre_relaxing_source_section'
            and p['M'] == 9 and p['K'] == 65 and p['order'] == 3 and p['angle_deg'] == 90
            and identity['request_sha256'] == plan['request_sha256']
            and identity['contract'] == p['angular_extension_contract'] == transfer['contract']
            and not any(k.startswith('G5/') for k in members)):
        raise ValueError('Different continuation stage or source')
    obs = p['latest_observation']
    file = members['G3/' + p['checkpoint_file']]
    if not (file['sha256'] == p['checkpoint_sha256'] and
            file['npy_raw_payload_sha256']['x.npy'] == p['x_sha256'] == obs['x_sha256']):
        raise ValueError('Field and observations differ')
    for b in block['indexes'].values():
        if members['G3/' + b['path']]['sha256'] != b['sha256']:
            raise ValueError('A saved block prefix differs')
    last = p['trace'][-1]
    if last['x_sha256'] == p['x_sha256']:
        raise ValueError('Expected distinct last assessed field and present relaxation field')
    names = ['G3/progress.json', 'G3/source_block_receipts.json', 'incomplete.json',
             'actual_M7_to_M9_transfer.json', 'continuation_identity.json']
    return dict(physical_producer=plan['producer'], source_revision=plan['source_revision'],
                archive_id=int(artifact), archive_zip_sha256=zip_digest,
                manifest_sha256=plan['manifest_sha256'], solver_sha256=manifest['script_sha256'],
                source_json_sha256={n: members[n]['sha256'] for n in names},
                K=p['K'], M=p['M'], degree=p['angle_deg'], ring_sample_count=64,
                original_material_ring=p['original_ring_q'], original_reference_h_mm=p['reference_seed_h_mm'],
                saved_natural_matrix_sha256=transfer['natural_metric_sha256'], status=p['status'],
                current_h_mm=p['h_mm'], current_C_mm=p['C_mm'], current_C_C0=p['C_over_C0'],
                current_field_member='G3/' + p['checkpoint_file'], current_npz_sha256=p['checkpoint_sha256'],
                current_x_sha256=p['x_sha256'], current_G3_projected_gradient_inf=obs['projected_inf'],
                current_source_tolerances=p['solver_tolerances'],
                last_assessed_other_field={k: last[k] for k in ('outer','inner','h_mm','C_mm','x_sha256',
                    'physical_coefficients','all_fixed_coefficients','projected_inf','force_N','k_N_per_mm',
                    'fixed_section_lambda_min','fixed_section_lambda_max','negative','near_zero')},
                saved_block_indexes=block['indexes'], independent_G5_started=False,
                critical_thickness_mm=None, critical_thickness_converged=False,
                escape_branch_at_0p010_established=False,
                resume_uses_saved_field_and_matching_blocks=True, independent_binary_reopen_by_receiver=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('base', 'plan', 'out'):
        ap.add_argument('--' + name, required=True, type=Path)
    args = ap.parse_args()
    receipt = receive(args.base, json.loads(args.plan.read_bytes()))
    args.out.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
