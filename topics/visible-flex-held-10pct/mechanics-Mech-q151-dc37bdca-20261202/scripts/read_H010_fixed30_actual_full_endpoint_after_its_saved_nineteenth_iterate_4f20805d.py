"""Read the actual 30-degree full-amplitude continuation without new integrations."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import amplitude_H010_fixed30_full_endpoint_from_actual_iteration_19_4f20805d as producer
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive
import read_H010_material_windows_and_a60_affine_saddle_archive_stop_4f20805d as output

require, curve = archive.require, archive.curve
radial = curve.radial


def run(a):
    a.base = archive.original.BASE
    p = archive.original.registered([str(a.request), a.request_sha])
    for path, digest in p['operators'].items():
        require(radial.sha(a.base / path) == digest, 'Different registered archive reader')
    source = archive.original.registered(p['producer_request'])
    job = archive.original.registered(p['producer_job'])
    plan = archive.original.registered(source['source_plan'])
    ids = list(curve.inputs.TARGETS)
    require(job['name'] == p['case'] and job['script'] == Path(producer.__file__).name and
            p['producer_request'][1] in job['args'] and
            radial.sha(Path(producer.__file__)) == p['producer_entry'][1] and
            source['source_plan'] == p['original_window'] and
            source['curve_contract'] == p['curve_contract'] and
            (plan['body'], plan['degree'], plan['h_mm']) == ('H010', 30, .1) and
            set(ids) == set(range(25)) - {12} and
            p['archive']['archive_name'] == 'q151-extension-' + str(p['archive']['run_id']) + '-1-' + p['case'],
            'Different original full-amplitude continuation')
    window = dict(body='H010', degree=30, h_mm=.1, original_curve_plan=p['original_window'],
                  selected_controls=ids)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp = Path(folder)
        path = tmp / 'original_full_endpoint.zip'
        archive.original.archived.archive_download(p['archive'], path)
        with ZipFile(path) as z:
            names = set(z.namelist())
            require(len(names) == len(z.namelist()), 'Duplicate original numerical member')
            identity = json.loads(z.read('curve_identity.json'))
            require(identity['contract'] == source['curve_contract'] and
                    identity['inputs']['original_fields']['0'] == source['original_2985_x'],
                    'Different original full-amplitude field')
            # The original full-curve producer labels its selection as new_controls.
            read = producer.translation.translated(archive.received, [
                ("summary['selection']['selected_original_controls']==list(ids)",
                 "summary['new_controls']==list(ids) and summary['original_control_count']==25")
            ])
            result = read(a, p, plan, window, z, tmp)
            require(result['contract'] == source['curve_contract'] and
                    result['controls']['0']['contract'] == source['endpoint_contract'],
                    'Different recovered material control')
            for control in (11, 13):
                row = result['controls'][str(control)]
                require(row['qualified'] and row['current']['x'] ==
                        source['accepted_neighbor_x'][str(control)],
                        'Previously accepted neighboring field changed')
            summary_name = 'H010_30_actual_fixed_curve_material_comparison.json'
            if summary_name in names:
                summary = json.loads(z.read(summary_name))
                require(summary['continued_full_amplitude_control'] == 0 and
                        summary['preserved_accepted_control_indices'] == [11, 12, 13] and
                        summary['correction_order'] == [11, 13, 0],
                        'Different scheduled continuation or retained midpoint')
            copied = {}
            for member, local in [
                ('fields/i00/material_midpoint_responses.json', 'full_endpoint_original_response.json'),
                ('fields/i00/correction/progress.json', 'full_endpoint_original_progress.json'),
                ('fields/i00/current_source_residuals.json', 'full_endpoint_actual_force_history.json')
            ]:
                if member not in names:
                    continue
                raw, ref = archive.raw(z, member)
                doc = json.loads(raw)
                require(doc['contract'] == source['endpoint_contract'],
                        'Different full-endpoint response or force history')
                if len(raw) < 100000:
                    archive.store(a.out / local, raw)
                    copied[member] = dict(original=ref, local=local)
                else:
                    copied[member] = dict(original=ref, local=None, arrays_not_committed=True)
            result['actual_continuation'] = dict(
                producer_entry=p['producer_entry'], producer_request=p['producer_request'],
                producer_job=p['producer_job'], archive=p['archive'],
                original_source_archive=source['source_archive'],
                original_accepted_iteration=source['accepted_iterate'],
                retained_neighbors=source['accepted_neighbor_x'], original_documents=copied,
                source_integrations_performed_by_reader=0, equilibria_performed_by_reader=0)
            output.short_files(a, result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir', 'out', 'request'):
        parser.add_argument('--' + flag, type=Path, required=True)
    parser.add_argument('--request-sha', required=True)
    run(parser.parse_args())
