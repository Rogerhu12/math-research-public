"""Read the five H.1 half fields from their original G5 continuation archive."""
import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_original_low30_and_fixed_half_source_results_4f20805d as half

source, require = half.source, half.source.require


def prior_manifest(reg):
    origin = reg['original_manifest']
    file = source.BASE / origin['path']
    if file.is_file():
        body = file.read_bytes()
    else:
        from archive_restore_diagnostics_4f20805d import git_transfer
        if subprocess.run(['git','cat-file','-e',origin['ref']+'^{commit}'], cwd=source.BASE,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
            git_transfer(source.BASE,'fetch','--filter=blob:none','--depth=1','--no-tags','origin',origin['ref'])
        body = subprocess.check_output(['git', 'show', origin['ref'] + ':./' + origin['path']], cwd=source.BASE)
    require(len(body) == origin['bytes'] and source.digest(body) == origin['sha256'], 'Changed original G3 manifest')
    previous = json.loads(body)
    run, attempt, case, _, _ = reg['starting_producer'].split('/')
    require((str(previous['run_id']), str(previous['attempt']), previous['case']) == (run, attempt, case) and
            previous['solver_step'] == 'success' and previous['script_sha256'] == reg['producer_entry'][1] and
            reg['execution_plan'][1] in previous['job']['args'], 'Different source of the five initial field forces')
    return previous


def collect(archive, reg, prior, physical):
    members = archive.namelist()
    require(len(members) == len(set(members)), 'Duplicate archive member')

    def document(name):
        return json.loads(archive.read(name))

    execution = document('mapped_execution.json')
    frame = document('joint_identity.json')
    result = document('joint_results.json')
    degrees = (0, 30, 45, 60, 90)
    keys = ['H150_h010-a' + str(degree) + '-i12' for degree in degrees]
    require(execution['physical_family'] == 'H150_source_replay' and
            execution['actual_parent'] == reg['starting_producer'] and
            execution['manifest_sha256'] == reg['original_manifest']['sha256'] and
            execution['execution_plan_sha256'] == reg['execution_plan'][1] and
            execution['physical_plan_sha256'] == reg['physical_plan'][1] and
            frame['field_source'] == physical['producer'] and frame['roster'] == keys and
            frame['h_mm'] == .1 and frame['physical_dimension'] == 3009 and frame['fixed_amplitude_directions'] == 3001 and
            frame['contract'] == result['contract'] == reg['joint_contract'], 'Different material field or control space')

    output = dict(archive=reg['archive'], source_commit=reg['archive']['source_commit'],
                  physical_plan=reg['physical_plan'], original_G3_source=reg['starting_producer'],
                  fixed_amplitude_directions=3001, physical_dimension=3009, joint_contract=frame['contract'],
                  joint_matrix_sha256=frame['joint_matrix_sha256'], fields={}, pending={}, old_G5_cursors={},
                  pending_reasons=result['pending'], deformed_stability_spectrum=result['deformed_stability_assessed'],
                  additional_source_integrations=0)
    for degree, key in zip(degrees, keys, strict=True):
        label = str(degree)
        start = reg['starting_members'][label]
        prefix = 'fields/a' + label + '/'
        progress = document(prefix + 'progress.json')
        g3_name, g5_name = start['G3_checkpoint'], start['G5_checkpoint']
        old_entries = prior['outputs']
        require(old_entries[prefix+'progress.json']['sha256'] == start['progress_sha256'] and
                old_entries[g3_name]['sha256'] == start['G3_checkpoint_sha256'] and
                old_entries[g3_name]['npy_raw_payload_sha256']['gradient.npy'] == start['G3_gradient_sha256'] and
                old_entries[g5_name]['sha256'] == start['G5_partial_sha256'] and
                old_entries[g5_name]['npy_raw_payload_sha256']['done.npy'] ==
                    source.digest(start['G5_completed'].to_bytes(8,'little')),
                'Changed incoming gradient or partial G5')
        require(progress['original'] == start['initial'] and progress['actual_previous_parent'] == start['initial']['field']
                and progress['field'] == start['field'] and progress['sample_witness'] == start['witness']
                and progress['contract'] == start['contract'] and progress['G3_valid'] and
                source.digest(archive.read(start['witness']['file'])) == start['witness']['sha256'],
                'Different original fixed-control field or geometric witness')
        output['old_G5_cursors'][label] = start['G5_completed']
        if key not in result['assessed']:
            pending = half.pending(archive,prefix,progress,frame)
            active = [v for v in pending['source_prefixes'] if v['member'] == g5_name]
            require(len(active) == 1 and start['G5_completed'] <= active[0]['done'] <= 556 and
                    source.digest(archive.read(g3_name)) == start['G3_checkpoint_sha256'],
                    'Changed force state or regressed independent source checkpoint')
            output['pending'][label] = pending
            continue
        body = archive.read(prefix+'result.json')
        doc = json.loads(body)
        row = result['assessed'][key]
        require(doc['parent'] == start['initial'] and doc['field'] == start['field'] and
                doc['contract'] == start['contract'] and doc['source_G3_status'] == row['G3_status'] and
                doc['source']['G3']['archive']['file'] == g3_name and doc['source']['G5']['archive']['file'] == g5_name
                and doc['source']['G3']['archive']['joined_gradient_sha256'] == start['G3_gradient_sha256'],
                'Different measured G3 or G5 force field')
        verified = half.finished(archive, degree, frame, doc, row, source.digest(body))
        verified['G5_recovered_blocks'] = doc['source']['G5']['archive'].get('previous_blocks')
        verified['G5_started_at_registered_cursor'] = verified['G5_recovered_blocks'] == start['G5_completed']
        verified['response_by_rule'] = {tag:{k:v for k,v in value.items() if k in verified['source_comparison']}
                                        for tag,value in doc['source'].items()}
        output['fields'][label] = verified
    all_stationary = len(output['fields']) == 5 and all(v['source_stationarity'] for v in output['fields'].values())
    require(set(result['assessed']) <= set(keys) and all_stationary == result['all_five_stationary'],
            'Different original source stationarity or roster')
    output['all_five_stationary'] = all_stationary
    return output


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration', required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    a=parser.parse_args()
    reg=half.read_registered([a.registration,a.sha256])
    for path,sha in [reg['producer_entry'],*reg['readers']]:
        source.original(source.BASE/path,sha)
    jobs=half.read_registered(reg['producer_job'])
    job=jobs['jobs'][0] if 'jobs' in jobs else jobs
    plan=half.read_registered(reg['execution_plan'])
    physical=half.read_registered(reg['physical_plan'])
    require(job['name']==reg['archive']['case'] and job['script']==Path(reg['producer_entry'][0]).name and
            job['args'][job['args'].index('--resume')+1]==reg['starting_producer'] and
            job['args'][job['args'].index('--plan-sha')+1]==reg['execution_plan'][1] and
            plan['physical_plan']==reg['physical_plan'][0] and plan['physical_plan_sha256']==reg['physical_plan'][1],
            'Different source worker, wall or actual starting fields')
    original=prior_manifest(reg)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file=Path(tmp)/'original_half_fields.zip'
        source.archive_download(reg['archive'],file)
        with ZipFile(file) as archive:
            output=collect(archive,reg,original,physical)
    source.save(a.out/'H010_five_actual_half_fields_and_source_comparisons.json',output)
    print(json.dumps(dict(fields=list(output['fields']), pending=list(output['pending']),
                          all_five_stationary=output['all_five_stationary'])),flush=True)


if __name__=='__main__':
    main()
