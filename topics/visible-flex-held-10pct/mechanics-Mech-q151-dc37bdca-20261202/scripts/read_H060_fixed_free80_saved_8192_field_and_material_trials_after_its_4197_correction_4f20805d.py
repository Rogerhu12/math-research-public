"""Read the two 80-degree archives and distinguish accepted fields, material trials and the actual stop."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import contact_H060_fixed_free80_actual_8192_correction_and_remaining_material_tiles_4f20805d as old
from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download

OUTPUT = 'actual_H060_fixed_free80_4197_field_and_8192_trial_cursors.json'
PREFIX = old.PREFIX
check = old.check


def signed(pair):
    path = old.BASE / pair[0]
    check(old.digest(path) == pair[1], 'Different registered file '+str(path))
    return json.loads(path.read_bytes())


def document(z, path):
    b = z.read(path)
    return json.loads(b), dict(member=path, bytes=len(b), sha256=sha256(b).hexdigest())


def stationary(f):
    return bool(f['proper_pose'] and f['constraint_residual'] < 1e-7 and f['projected_inf'] <= 2e-5)


def inspect(z, request, physical_job, proof):
    recovered, files = old.inspect(z, request, physical_job, proof)
    current = recovered['measured']
    result = dict(accepted_field=current, accepted_step=None, accepted_field_stationary=None,
                  proposals=[], material_trials=[], independent_cursors=recovered['independent_sources'],
                  verified_member_hashes=files, final_response=None)
    if current is None:
        return result
    x, d, step = current['x'], current['d'], current['step']
    f = current['field']
    check((f['x_sha256'], f['d_sha256'], f['operator_identity'], f['source_rule']) ==
          (x, d, proof['physical_field']['operator'], 'g5t8192') and d == proof['physical_field']['d'],
          'Different actual 8192 field, travel or fixture')
    result.update(accepted_step=step, accepted_field_stationary=stationary(f))
    by_index = {}
    for rec in recovered['proposals']:
        i = rec['iteration']
        k = rec['source']
        check(i not in by_index and k['parent_d'] == d, 'Different proposal or fixed travel')
        if i == step:
            check(k['parent_x'] == x and k['projected'] == current['projected_total'],
                  'Different proposed direction at the accepted field')
        by_index[i] = k
        result['proposals'].append(dict(iteration=i, parent_x=k['parent_x'], parent_d=k['parent_d'],
            projected=k['projected'], energy_Nmm=k['energy_Nmm'], direction=rec['step'], record=rec['record']))
    for trial in recovered['trial_records']:
        i, j = trial['iteration'], trial['search_index']
        k = by_index[i]
        check(0 <= j < 13 and trial['d'] == d, 'Different 8192 trial travel or search index')
        decision = trial['decision']
        summary = None
        if decision is not None:
            test = decision['field']
            check(decision['alpha'] == 2.**(-j) and type(decision['accepted']) is bool,
                  'Different recorded line-search decision')
            if test is not None:
                check((test['x_sha256'], test['d_sha256'], test['source_rule'], test['operator_identity']) ==
                      (trial['x'], d, 'g5t8192', f['operator_identity']), 'Different completed trial field')
            if decision['accepted']:
                check(test is not None and decision['slope_Nmm'] < 0 and test['proper_pose'] and
                      test['constraint_residual'] < 1e-7, 'Different accepted material trial')
                if i+1 == step:
                    check(trial['x'] == x and test == f, 'Different trial and accepted field')
            summary = dict(accepted=decision['accepted'], alpha=decision['alpha'], slope_Nmm=decision['slope_Nmm'],
                           projected_inf=test['projected_inf'] if test is not None else None,
                           total_potential_J=test['total_potential_J'] if test is not None else None)
        result['material_trials'].append(dict(iteration=i, search_index=j, parent_x=k['parent_x'],
            x=trial['x'], d=trial['d'], done=trial['done'], total=trial['total'], remaining=trial['remaining'],
            payload=trial['payload'], member=trial['source_member'], decision=summary))
    response = recovered['completion']
    if response is not None:
        check(response['stationary'] == stationary(f), 'Different final 8192 stationarity flag')
        for tag in ('g3t4096','g5t4096'):
            if tag not in response:
                continue
            rec = response[tag]
            ob = rec['observed']
            check(response['stationary'] and (ob['x_sha256'], ob['d_sha256'], ob['operator_identity'],
                  ob['source_rule']) == (x,d,f['operator_identity'],tag) and rec['stationary'] == stationary(ob)
                  and any(c['rule'] == tag and c['done'] == c['total'] for c in result['independent_cursors']),
                  'Different independent source or incomplete final cursor')
        if 'face' in response:
            check(all(tag in response for tag in ('g3t4096','g5t4096')) and
                  response['face']['grid'] == proof['terminal_face_grids']['grid'] and
                  'extrema' in response['face'] and 'envelope' in response['face'], 'Different final face observation')
        result['final_response'] = dict(stationary=response['stationary'], x=x, d=d,
            independent={k:response[k] for k in ('g3t4096','g5t4096') if k in response}, face=response.get('face'))
    return result


def run(a):
    p = signed([str(a.plan), a.plan_sha256])
    check(old.digest(Path(old.__file__)) == p['worker'][1], 'Different 307 archive inspector')
    q = signed(p['physical_plan'])
    job = signed(p['job'])
    original_job = signed(q['original_job'])
    original_request = signed(q['original_request'])
    check(job['script'] == Path(p['worker'][0]).name and job['args'][:4] ==
          ['--request','{task}/'+p['physical_plan'][0],'--request-sha',p['physical_plan'][1]] and
          p['archive']['archive_name'] == 'q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'] and
          original_job['name'] == q['original_job_name'] and original_job['script'] == Path(q['worker'][0]).name and
          old.digest(old.BASE/q['worker'][0]) == q['worker'][1], 'Different physical jobs or archived source')
    source = original_request['completed_8192']
    proof = signed([source['path'],source['sha256']])
    cursor = proof['current_8192_cursor']
    entry = proof['complete_8192_rule']
    check((old.BASE/source['path']).stat().st_size == source['bytes'] and
          cursor['next_tile'] == cursor['tiles'] == cursor['identity']['tiles'] == 4436 and
          entry['shell_gradient']['raw_sha256'] == cursor['payload'][1] and
          entry['actual']['x_sha256'] == cursor['identity']['x'] == proof['physical_field']['x'] and
          entry['stationary'] == stationary(entry['actual']) and proof['physical_field']['frame']['allowed'][-1] == 4197,
          'Different original 4197 field or 8192 complete measurement')
    result = dict(physical_archive=p['archive'], execution=[p['worker'],p['physical_plan'],p['job']],
        original_correction_archive=q['actual_archive'], original_source=source,
        frame=proof['physical_field']['frame'], initial_complete_8192=dict(x=entry['actual']['x_sha256'],
        d=entry['actual']['d_sha256'], gradient=entry['shell_gradient'], tiles=cursor['next_tile'],
        projected_inf=entry['actual']['projected_inf'], stationary=entry['stationary']),
        producer_stops={}, current=None, new_equilibria=0, new_material_integrations=0, new_path_controls=0)
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    path = a.out/OUTPUT
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        active = Path(tmp)/'physical_307.zip'
        archive_download(p['archive'], active)
        with ZipFile(active) as z:
            for name in ('stop_4197_8192_actual_correction.json','failure_small.json'):
                if name in z.namelist():
                    stop, ref = document(z,name)
                    result['producer_stops'][name] = dict(record=stop,source=ref)
            old.write(path,result)
            original = Path(tmp)/'physical_296.zip'
            archive_download(q['actual_archive'], original)
            with ZipFile(original) as before:
                incoming = inspect(before,q,original_job,proof)
                result['incoming_296'] = dict(accepted_field=incoming['accepted_field'],
                    material_trials=incoming['material_trials'], independent_cursors=incoming['independent_cursors'])
                old.write(path,result)
                name = 'original_8192_stop_and_retained_pointer.json'
                if name in z.namelist():
                    copy, ref = document(z,name)
                    check(copy['actual_archive'] == q['actual_archive'], 'Different incoming archive in the 307 check')
                    for member, saved in copy['members'].items():
                        value, origin = document(before,member)
                        check(saved == dict(bytes=origin['bytes'],sha256=origin['sha256'],original=value),
                              'Different original stop or accepted pointer')
                    result['inspected_before_resume'] = ref
            active_data = inspect(z,dict(q,actual_archive=p['archive']),original_job,proof)
            result['current'] = active_data
            if active_data['accepted_field'] is not None and incoming['accepted_field'] is not None:
                check(active_data['accepted_step'] >= incoming['accepted_step'],'Accepted iterate has moved backwards')
                if active_data['accepted_step'] == incoming['accepted_step']:
                    check(active_data['accepted_field']['member'] == incoming['accepted_field']['member'],
                          'Different field without a physical acceptance')
                old_trials = {(r['iteration'],r['search_index']):r for r in incoming['material_trials']}
                for trial in active_data['material_trials']:
                    old_trial = old_trials.get((trial['iteration'],trial['search_index']))
                    if old_trial is not None:
                        check((old_trial['x'],old_trial['d'],old_trial['total']) == (trial['x'],trial['d'],trial['total'])
                              and old_trial['done'] <= trial['done'], 'Different retained material trial')
                        trial['incoming_done'] = old_trial['done']
            result['verified_archive_read'] = True
            old.write(path,result)


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        old.write(args.out/'failure_reading_H060_fixed_free80_actual_8192_correction.json',
                  dict(type=type(exc).__name__,error=str(exc)))
        raise
