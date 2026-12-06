"""Read the two measured 90-degree intermediate fields after the saved 80th iterates."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H010_90_full_and_fourth_measured_intermediate_material_fields_4f20805d as original
import amplitude_H010_fixed90_two_intermediate_fields_from_their_own_eightieth_iterates_4f20805d as resumed

archive, check = original.archive, original.check


def main(a):
    a.base = archive.original.BASE
    registered = archive.original.registered
    p = registered([str(a.request), a.request_sha])
    old_read = registered(p['original_request'])
    old_job = registered(old_read['physical_job'])
    request = registered(p['resumed_request'])
    job = registered(p['resumed_job'])
    physical = registered(request['physical_plan'])
    check(request['physical_plan'] == old_read['physical_plan']
          and request['physical_worker'] == old_read['worker']
          and request['archive'] == old_read['archive']
          and old_job['script'] == Path(old_read['worker'][0]).name
          and request['physical_plan'][1] in old_job['args']
          and request['archive']['archive_name'].endswith('-1-' + old_job['name'])
          and archive.curve.radial.sha(Path(original.__file__)) == p['original_reader'][1]
          and archive.curve.radial.sha(Path(resumed.__file__)) == p['resumed_worker'][1]
          and job['script'] == Path(resumed.__file__).name and p['resumed_request'][1] in job['args']
          and p['archive']['archive_name'].endswith('-1-' + job['name']),
          'Different original or resumed 90-degree material calculation')
    collect = original.search.translate(original.previous.collect, [
        ("case['archive']['archive_name'].endswith('-1-' + job['name'])",
         "case['original_archive']['archive_name'].endswith('-1-' + job['name'])"),
        ("fine['degree'] == 60", "fine['degree'] == 90"),
        ("fine['actual_field'] == physical['fields'][key]['fine']", "fine['actual_field'] == case['fine_field']"),
        ('{0:82,4:24}[i]', '{0:87,4:82}[i]'),
        ('degree=60, h_mm=.1', 'degree=90, h_mm=.1'),
        ('== (60,.1)', '== (90,.1)'),
        ('dict(degree=60,target_mm=', 'dict(degree=90,target_mm='),
        ('H010_fixed60_two_intermediate_material_responses.json', 'H010_fixed90_two_intermediate_material_responses.json'),
        ("v['degree']==60", "v['degree']==90"),
    ])
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        temp = Path(tmp)
        parents = resumed.accepted_inputs(a, request, temp, physical)
        path = temp / 'actual_resumed_intermediate.zip'
        archive.original.archived.archive_download(p['archive'], path)
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(set(names)) == len(names), 'Duplicate archived member')
            document = original.previous.document
            status = dict(archive=p['archive'], resumed_request=p['resumed_request'],
                          stops={n:document(z,n)[0] for n in ('failure_small.json','incomplete.json') if n in names},
                          controls={}, new_integrations=0)
            member = 'two_original_90_intermediate_states.json'
            if member in names:
                expected = []
                for i in (0,4):
                    parent = parents[i]
                    expected.append(dict(index=i, contract=archive.signature([parent['identity'], i]),
                                         current=parent['current'], progress=parent['progress_member'],
                                         sources=parent['source_cursors'], last_accepted=parent['last_accepted']))
                marker, status['restoration'] = document(z, member)
                check(marker == dict(archive=request['archive'], controls=expected, previous_HVP_cap=3, maximum_HVPs=24),
                      'Different two saved fields or Krylov limits')
                for i in (0,4):
                    key = str(i)
                    parent = parents[i]
                    case = dict(index=i, archive=p['archive'], original_archive=request['archive'],
                                physical_plan=request['physical_plan'], worker=request['physical_worker'],
                                physical_job=old_job, original_x=parent['original_x'],
                                fine_field=parent['fine_field'], accepted_fine=physical['fine'][key],
                                natural_H0=parent['identity']['natural_H0'],
                                original_full_gradients={tag:parent['original_sources'][tag]['measured_original_source']['gradient_3045_sha256']
                                                         for tag in ('G3','G5')})
                    result = collect(a, case, z)
                    check(result.get('identity') == parent['identity'], 'Different continued intermediate coordinates')
                    if 'current' in result:
                        now = result['current']
                        check(now['iteration'] >= 80 and (now['iteration'] > 80 or now == parent['current']),
                              'Different continuation at the original 80th field')
                    result['original_eightieth_field'] = parent['current']
                    result['resumed_request'] = p['resumed_request']
                    name = f'H010_fixed90_i{i:02d}_resumed_3009_and_measured_3045.json'
                    archive.curve.save_summary(a.out / name, result)
                    status['controls'][key] = dict(member=name, stage=result['stage'], stationary=result['stationary'])
            archive.curve.save_summary(a.out / 'H010_fixed90_two_resumed_material_controls.json', status)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--request-sha', required=True)
    main(parser.parse_args())
