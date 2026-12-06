"""Read the two H010 material controls at a fixed angle after their saved 80th iterates."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as source
import read_H010_fixed45_full_and_fourth_controls_in_the_measured_intermediate_material_space_4f20805d as at45
import read_H010_fixed60_full_and_fourth_controls_in_the_measured_intermediate_material_space_4f20805d as at60

archive, check = at45.archive, at45.check
READERS = {45: at45, 60: at60}


def run(a, p):
    angle = p['degree']
    reader = READERS[angle]
    a.base = archive.original.BASE
    registered = archive.original.registered
    resume_plan = registered(p['resumed_plan'])
    resume_job = registered(p['resumed_job'])
    original_plan = registered(resume_plan['physical_plan'])
    original_job = registered(p['original_job'])
    original_archive = resume_plan['archive']
    check(archive.curve.radial.sha(Path(reader.__file__)) == p['reader'][1]
          and archive.curve.radial.sha(a.base / p['resumed_worker'][0]) == p['resumed_worker'][1]
          and resume_job['script'] == Path(p['resumed_worker'][0]).name
          and p['resumed_plan'][1] in resume_job['args']
          and p['archive']['archive_name'].endswith('-1-' + resume_job['name']),
          'Different resumed material calculation')
    sequence = original_plan['controls']
    check(sequence == ([4, 0] if angle == 45 else [0, 4]), 'Different original control order')
    parents = {}
    expected_marker = []
    for i in sequence:
        key = str(i)
        record = archive.curve.inputs.document(a, resume_plan['control_results'][key])
        field = record['current']
        ident = record['identity']
        check(record['index'] == i and record['degree'] == angle and record['h_mm'] == .1
              and record['physical_plan'] == resume_plan['physical_plan'] and record['archive'] == original_archive
              and record['stationary'] is False and record['source'] == 'G3'
              and field == resume_plan['previous_fields'][key] and field['iteration'] == 80
              and record['source_cursors']['G3']['done'] == 328 and not record['source_cursors']['G5']['available']
              and record['fine_field'] == original_plan['fields'][key]['fine'],
              'Different saved intermediate field or accepted fine response')
        parents[i] = record
        expected_marker.append(dict(index=i, contract=archive.signature([ident, i]), current=field,
                                    progress=record['progress_member'], sources=record['source_cursors'],
                                    last_accepted=record['last_accepted']))
    collect = source.translate(reader.collect, [
        ("case['archive']['archive_name'].endswith('-1-' + job['name'])",
         "case['original_archive']['archive_name'].endswith('-1-' + job['name'])")
    ])
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    measured = []
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path = Path(temp) / 'continued.zip'
        archive.original.archived.archive_download(p['archive'], path)
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(set(names)) == len(names), 'Duplicate original archive member')
            stops = {name: reader.document(z, name)[0] for name in ('failure_small.json', 'incomplete.json') if name in names}
            k = f'two_original_{angle}_intermediate_states.json'
            status = dict(archive=p['archive'], resumed_plan=p['resumed_plan'], source_archive=original_archive,
                          controls=sequence, recorded_stops=stops, measured=measured, new_equilibria=0, new_integrations=0)
            if k in names:
                marker, status['restoration_member'] = reader.document(z, k)
                check(marker == dict(archive=original_archive, controls=expected_marker,
                                     previous_HVP_cap=3, maximum_HVPs=24), 'Different restored fields or HVP limits')
                for i in sequence:
                    key = str(i)
                    parent = parents[i]
                    old = original_plan['fields'][key]
                    case = dict(index=i, archive=p['archive'], original_archive=original_archive,
                                worker=resume_plan['physical_worker'], physical_job=original_job,
                                physical_plan=resume_plan['physical_plan'], accepted_fine=parent['accepted_fine'],
                                original_x=old['original_x'], original_full_gradients=old['embedded_gradients'],
                                natural_H0=parent['identity']['natural_H0'])
                    result = collect(a, case, z)
                    check(result.get('identity', parent['identity']) == parent['identity'],
                          'Different original intermediate coordinates')
                    if 'current' in result:
                        check(result['current']['iteration'] >= 80 and
                              (result['current']['iteration'] != 80 or result['current'] == parent['current']),
                              'Different continuation of the saved iterate')
                    result['resumed_plan'] = p['resumed_plan']
                    result['original_eightieth_field'] = parent['current']
                    result['restoration_member'] = status['restoration_member']
                    name = f'H010_fixed{angle}_i{i:02d}_resumed_3009_and_measured_3045.json'
                    archive.curve.save_summary(a.out / name, result)
                    measured.append(dict(index=i, member=name, stationary=result['stationary'], stage=result['stage']))
            else:
                status['stage'] = 'No signed restoration marker in the original archive'
    archive.curve.save_summary(a.out / f'H010_fixed{angle}_two_resumed_material_controls.json', status)
