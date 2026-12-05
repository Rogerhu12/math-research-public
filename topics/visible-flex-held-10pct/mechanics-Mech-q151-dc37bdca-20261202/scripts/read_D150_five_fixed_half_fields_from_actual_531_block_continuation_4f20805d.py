"""Read five independent D150 fixed-amplitude states from the continued physical source archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_original_low30_and_fixed_half_source_results_4f20805d as half

source = half.source
require = source.require


def collect(archive, registration, prior, physical):
    names = archive.namelist()
    require(len(names) == len(set(names)), 'Duplicate numerical archive member')

    def read(member):
        return json.loads(archive.read(member))

    execution = read('mapped_execution.json')
    identity = read('joint_identity.json')
    result = read('joint_results.json')
    degrees = [0, 30, 45, 60, 90]
    roster = ['D150_h060-a' + str(deg) + '-i12' for deg in degrees]
    require(identity['roster'] == roster and identity['total'] == 3009 and
            identity['fixed_amplitude_directions'] == 3001 and identity['field_source'] == physical['producer'] and
            identity['contract'] == result['contract'] == prior['physical_contract'] and
            execution['physical_family'] == 'D150' and execution['actual_parent'] == prior['producer'] and
            execution['manifest_sha256'] == prior['run_json']['sha256'] and
            execution['execution_plan_sha256'] == prior['plan_sha256'] and
            execution['physical_plan_sha256'] == prior['physical_plan_sha256'],
            'Different D150 field set, control frame or actual predecessor')
    frame = dict(identity, physical_dimension=identity['total'])
    report = dict(source=registration['archive'], physical_contract=identity['contract'],
                  physical_plan=registration['physical_plan'], actual_parent=prior['producer'],
                  incoming_45_G5_blocks=prior['source45']['G5_blocks'], outputs={}, pending={},
                  finite_deformed_stability_assessed=result['deformation_stability_assessed'],
                  source_integrations_in_readback=0)
    for idx, (degree, key) in enumerate(zip(degrees, roster)):
        folder = 'fields/a' + str(degree) + '/'
        progress = read(folder + 'progress.json')
        parent = registration['original_D150_parents'][str(degree)]
        start = prior['fields'][idx]
        require(start['degree'] == degree and progress['original'] == parent and
                progress['actual_previous_parent'] == parent['field'] and
                progress['field']['iteration'] >= start['field']['iteration'],
                'Different D150 material parent or a regressed numerical point')
        if key in result['assessed']:
            row = result['assessed'][key]
            raw = archive.read(folder + 'result.json')
            doc = json.loads(raw)
            require(doc['parent'] == parent and doc['field'] == progress['field'] and
                    doc['contract'] == progress['contract'] and
                    row['changed_from_parent'] == (not doc['same_original_x']) and
                    row['status'] == doc['source_G3_status'],
                    'Different D150 assessed state or force')
            # Only the names of the four summary columns differ between the D150 and H150 writers.
            own = dict(x=row['x'], document_sha256=row['document_sha256'],
                       stationary_at_both_rules=row['source_stationarity'], G3_to_G5=row['G3_G5'],
                       old_to_new_G5=row['legacy_to_joint_G5'])
            measured = half.finished(archive, degree, frame, doc, own, source.digest(raw))
            measured['G3_status'] = row['status']
            measured['response_by_rule'] = {tag: {key: v for key, v in entry.items()
                                                  if key in measured['source_comparison']}
                                            for tag, entry in doc['source'].items()}
            report['outputs'][str(degree)] = measured
        else:
            report['pending'][str(degree)] = half.pending(archive, folder, progress, frame)
    measured = report['outputs']
    require(set(result['assessed']) <= set(roster) and
            result['all_five_stationary'] == (len(measured) == 5 and
            all(v['source_stationarity'] for v in measured.values())),
            'Changed angle roster or stationarity summary')
    report['all_five_stationary'] = result['all_five_stationary']
    report['pending_reasons'] = result['numeric_pending']
    return report


def main():
    arguments = argparse.ArgumentParser(description=__doc__)
    arguments.add_argument('--registration', required=True)
    arguments.add_argument('--sha256', required=True)
    arguments.add_argument('--grid-dir', type=Path, required=True)
    arguments.add_argument('--out', type=Path, required=True)
    a = arguments.parse_args()
    reg = half.read_registered([a.registration, a.sha256])
    for path, sha in [reg['source_entry'], *reg['readers']]:
        source.original(source.BASE / path, sha)
    job = half.read_registered(reg['source_job'])
    prior = half.read_registered(reg['actual_starting_fields'])
    schedule = half.read_registered(reg['source_schedule'])
    physical = half.read_registered(reg['physical_plan'])
    require(job['script'] == Path(reg['source_entry'][0]).name and job['name'] == reg['archive']['case'] and
            prior['producer'] in job['args'] and prior['plan_sha256'] in job['args'] and
            prior['plan_sha256'] == reg['source_schedule'][1] and
            schedule['physical_plan_sha256'] == prior['physical_plan_sha256'] == reg['physical_plan'][1] and
            schedule['physical_family'] == 'D150' and prior['source45']['G5_blocks'] == 531,
            'Different physical source, execution schedule or native archive')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as work:
        path = Path(work) / 'original_D150.zip'
        source.archive_download(reg['archive'], path)
        with ZipFile(path) as archive:
            report = collect(archive, reg, prior, physical)
    source.save(a.out / 'D150_measured_five_half_field_sources_and_cursors.json', report)
    print(json.dumps(dict(assessed=list(report['outputs']), pending=list(report['pending']),
                          all_five_stationary=report['all_five_stationary'])), flush=True)


if __name__ == '__main__':
    main()
