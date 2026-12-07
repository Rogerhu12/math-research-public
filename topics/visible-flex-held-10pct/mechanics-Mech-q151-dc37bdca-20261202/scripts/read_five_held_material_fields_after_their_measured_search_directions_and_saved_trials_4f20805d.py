"""Receive held-shell continuation archives and identify each search against its actual accepted field."""
import argparse
import json
import re
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as prior

check, raw = prior.check, prior.raw
SHORT, RETURN = 'H020_free295', 'H080_sync310'
SEARCH = 'material_search_after_measured_trials'
POSITIVE = 'held_material_search'


def subset(mapping, names):
    return {name: mapping[name] for name in names if name in mapping}


def registered_restart(b, case, request, parent, receipt):
    positive = 'received' in request
    name = 'continued_held_material_source.json' if positive else 'extension_material_restart.json'
    if name not in b.names:
        return None, None
    doc, ref = b.doc(name)
    marker = doc['marker']
    if positive:
        partial, = [r for r in parent['material_progress']
                    if any(r.get(k, {}).get('remaining', 0) for k in ('uniform', 'rectangles'))]
        expected = dict(script=case['worker'][1], received=receipt, archive=parent['archive'],
                        worker=parent['worker'], physical_request=parent['input_parameters']['request'],
                        operator=parent['material_frame']['operator'], original_endpoint=parent['material_frame']['endpoint'],
                        accepted=request['accepted'], unfinished=partial)
        check(doc['accepted'] == parent['accepted_field'] and doc['official_archive'] == parent['archive']
              and doc['partial'] == partial and doc['restored_count'] > 0, 'Different retained positive-material field')
    else:
        expected = dict(case=case['key'], entry=case['worker'][1], measurement=receipt,
                        original_archive=parent['archive']['archive_sha256'], original_parameters=parent['input_parameters'])
    check(marker == expected, 'Different continuation or previous archive')
    return marker, ref


def actual_log(b, name, current, q, soft):
    if name not in b.names:
        return None
    data, ref = b.read(name)
    rows = [json.loads(s) for s in data.splitlines() if s.strip()]
    for r in rows:
        check(type(r['accepted']) is bool and 0 < r['alpha'] <= 1 and r['slope'] < 0
              and (soft or r['d'] == q['d']) and np.isfinite([r['energy_J'], r['residual']]).all(),
              'Different measured line search')
        if r['accepted'] and r['i'] < len(current['history']):
            h = current['history'][r['i']]
            check(all(h[k] == r[k] for k in ('i', 'alpha', 'x', 'd', 'residual')), 'Different accepted displacement')
    return dict(source=ref, rows=rows)


def search_arrays(b, name):
    data, ref = b.read(name)
    with np.load(BytesIO(data), allow_pickle=False) as z:
        meta = json.loads(z['metadata'].item())
        arrays = {k: z[k].copy() for k in z.files if k != 'metadata'}
    check(meta['payload'] == {k: raw(v) for k, v in arrays.items()} and all(np.isfinite(v).all() for v in arrays.values()),
          'Different search arrays in ' + name)
    return meta.get('owner', meta), meta['payload'], arrays, ref


def search_records(b, key, marker, parent, out):
    positive = key not in (SHORT, RETURN)
    folder = POSITIVE if positive else SEARCH
    n, w = parent['material_frame']['shell_and_allowed']
    nstep = w + parent['material_frame']['spring_coordinates']
    operator = parent['material_frame'].get('operator') or parent['material_frame']['original_operator']
    directions, points, evaluations = {}, {}, []
    names = sorted(p for p in b.names if p.startswith(folder + '/'))
    for name in names:
        if not name.endswith('.npz'):
            continue
        owner, hashes, arrays, ref = search_arrays(b, name)
        i = int(Path(name).parts[1])
        check(owner['operator'] == operator, 'Different search operator in ' + name)
        if 'delta' in hashes:
            grad = 'gradient' if 'gradient' in arrays else 'projected'
            idx = owner['i'] if positive else owner['iteration']
            check(idx == i and hashes['x'] == owner['x'] and hashes['d'] == owner['d']
                  and hashes[grad] == owner['projected'] and arrays['x'].shape == (n,)
                  and arrays['d'].shape == (2,) and arrays['delta'].shape == arrays[grad].shape == (nstep,),
                  'Different search origin, force or coordinate dimensions')
            if positive:
                check(owner['origin'] == marker and hashes['delta'] == owner['delta'], 'Different positive-source direction')
            elif key == RETURN:
                check(owner['original'] == parent['archive']['archive_sha256'], 'Different return-310 search parent')
            else:
                check(owner['marker'] == parent['input_parameters']['resume'][1], 'Different 295-degree source request')
            A_W = parent.get('frame_A_W')
            if A_W:
                check([owner['A'], owner['W']] == A_W, 'Different saved search frame')
            derivative = float(arrays[grad] @ arrays['delta'])
            directions[(i, hashes['delta'], owner['mode'])] = dict(
                source=ref, x=hashes['x'], d=hashes['d'], delta=hashes['delta'], projected=hashes[grad],
                mode=owner['mode'], iteration=i, projected_work_Nmm=derivative,
                **subset(owner, ('radius', 'shift', 'material_gradient','old_indices','original_delta')))
        else:
            xx, dd = ('x', 'd') if positive else ('trial_x', 'trial_d')
            check(set(arrays) == {xx, dd} and arrays[xx].shape == (n,) and arrays[dd].shape == (2,)
                  and 0 < owner['alpha'] <= 1, 'Different trial arrays')
            step = owner.get('delta', owner.get('direction'))
            if positive:
                check(owner['marker'] == marker and owner['i'] == i, 'Different positive trial registration')
                origin = [owner['parent'], owner['travel']]
            elif key == RETURN:
                check(owner['original'] == parent['archive']['archive_sha256'] and owner['iteration'] == i,
                      'Different return trial registration')
                origin = [owner['x'], owner['d']]
            else:
                check(owner['marker'] == parent['input_parameters']['resume'][1] and owner['number'] == i,
                      'Different short-step trial registration')
                origin = owner['parent']
            if not parent['material_frame']['spring_coordinates']:
                check(hashes[dd] == origin[1], 'Different fixed travel')
            points[name] = dict(source=ref,iteration=i,delta=step,alpha=owner['alpha'],parent=origin,
                                x=hashes[xx],d=hashes[dd])
    lookup = {}
    for point in points.values():
        check(any(i == point['iteration'] and h == point['delta'] and
                  [direction['x'], direction['d']] == point['parent'] for (i, h, mode), direction in directions.items()),
              'Missing direction for saved trial')
        lookup[(point['iteration'],point['delta'],point['alpha'],point['x'],point['d'])] = point
    for name in names:
        if not re.search(r'/(decision_|measurement_).*\.json$', name):
            continue
        row, ref = b.doc(name)
        i = int(Path(name).parts[1])
        if 'delta' in row:
            step = row['delta']
        else:
            candidate = [v['delta'] for v in directions.values() if v['iteration'] == i and v['mode'] == row['mode']]
            step, = candidate
        point = lookup[(i,step,row['alpha'],row['x'],row['d'])]
        check(row.get('parent_x', row.get('parent')) == point['parent'][0], 'Different measured trial parent')
        if 'parent_d' in row:
            check(row['parent_d'] == point['parent'][1], 'Different measured finger travel')
        if 'accepted' in row:
            check(type(row['accepted']) is bool, 'Different trial decision')
            armijo = row.get('armijo_work_Nmm', row.get('armijo_Nmm'))
            if row['accepted']:
                check(row['difference_Nmm'] <= armijo, 'Different energy comparison')
        evaluations.append(dict(source=ref,iteration=i,delta=step,**subset(row,(
            'mode','alpha','x','d','accepted','balance','projected_inf','residual','projected','projected_sha256',
            'difference_Nmm','delta_Nmm','energy_Nmm','energy_J','slope_Nmm','directional_derivative_Nmm',
            'trial_derivative_Nmm','armijo_work_Nmm','armijo_Nmm'))))
    out['saved_directions'] = list(directions.values())
    out['saved_trial_coordinates'] = list(points.values())
    out['measured_trial_decisions'] = evaluations
    for name in ('original_groups_at_295.json','pending_295_trial_choice.json'):
        if folder+'/'+name in b.names:
            doc, ref = b.doc(folder+'/'+name)
            out[name] = dict(source=ref, stored=doc)


def case_result(b, row, case, request, parent, receipt, out):
    key = row['key']
    marker, ref = registered_restart(b, row, request, parent, receipt)
    out['restart_receipt'] = ref
    if marker is None:
        out['stage'] = 'no continuation restart marker in this archive'
        out['current_field'] = None
        out['available_state_members'] = [b.read(name)[1] for name in (
            'peak_field/progress.json','peak_field/terminal.json','accepted_material_field.npz',prior.POS,prior.SYNC
        ) if name in b.names]
        return
    regs = case['parameters']
    if key == SHORT:
        prior.short_case(b, regs, out)
        received = out.get('accepted_updates', [])
        old = parent['accepted_updates']
        out['previously_accepted_updates'] = len(old)
        if received:
            check(received[:len(old)] == old, 'Different already accepted 295-degree updates')
        field = out.get('current_field')
        out['stage'] = ('current measured 4096-angle field' if field else 'registered restart without saved current pointer')
    else:
        label = 'plan' if key == RETURN else 'request'
        req = dict(prior.signed(regs[label]))
        if key == RETURN:
            req['original_4096_document'] = case['original_4096_document']
        trust = FunctionType(prior.trust_case.__code__, dict(prior.trust_case.__globals__,trial_log=actual_log))
        trust(b, key, req, regs[label][1], out)
        old = parent['accepted_field']['history']
        field = out['accepted_field']
        check(field['history'][:len(old)] == old, 'Different inherited accepted displacement history')
        out['previously_accepted_updates'] = len(old)
        out['stage'] = 'saved accepted field' if field['state'] else 'initial field of the physical request'
        if 'last_reported_response' in out:
            obs = out['last_reported_response']
            out['last_report_matches_accepted_field'] = [obs['x_sha256'],obs['d_sha256']] == [field['x'],field['d']]
    search_records(b, key, marker, parent, out)
    prior.small_tables(out)


def slim(out):
    for name in ('saved_trial_coordinates','measured_trial_decisions'):
        rows = out.get(name, [])
        if not rows:
            continue
        keys = list(dict.fromkeys(k for r in rows for k in r))
        out[name] = dict(columns=keys,rows=[[r.get(k) for k in keys] for r in rows])
    if len(prior.encoded(out)) <= 54000:
        return
    # Completed trials remain identified by their individual member and content hash.
    for row in out.get('material_progress', []):
        if row.get('remaining') == 0 and row.get('parent'):
            row.pop('raw_arrays', None)
    for log in out.get('trial_logs', []):
        if log.get('short_trials'):
            log['full_rows_in_signed_member'] = log['total']
            log['short_trials'] = log['short_trials'][-1:]


def run(a):
    plan = prior.signed([str(a.plan), a.plan_sha256])
    check(prior.digest((prior.BASE/plan['reader'][0]).read_bytes()) == plan['reader'][1],
          'Different original material archive reader')
    originals = {c['key']:c for c in prior.signed(plan['reader_plan'])['cases']}
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    errors = []
    for row in plan['cases']:
        key, arc = row['key'], row['archive']
        if arc is None:
            continue
        out = dict(case=key,archive=arc,worker=row['worker'],input_parameters=row['request'],new_integrations=0,new_equilibria=0)
        try:
            request, job = prior.signed(row['request']), prior.signed(row['job'])
            check((arc['run_id'],arc['job_id'],arc['source_commit'],arc['archive_name']) ==
                  (plan['run_id'],row['job_id'],plan['source_commit'],'q151-extension-%d-1-%s'%(plan['run_id'],job['name']))
                  and ('scripts/'+job['script']) == row['worker'][0]
                  and job['args'][:4] == ['--plan','{task}/'+row['request'][0],'--plan-sha256',row['request'][1]]
                  and prior.digest((prior.BASE/row['worker'][0]).read_bytes()) == row['worker'][1] and request['case'] == key,
                  'Different original continuation run, job, request or executable')
            case = originals[key]
            receipt = request.get('received') or request['measurement']
            parent = prior.signed(receipt)
            check(parent['case'] == key and parent['archive_read_complete'] and parent['archive'] == case['archive']
                  and parent['input_parameters'] == case['parameters'] and parent['worker'] == case['worker'],
                  'Different prior material response or signed archive')
            out['starting_measurement'] = receipt
            with TemporaryDirectory(dir=a.grid_dir) as td:
                path = Path(td)/'continuation.zip'
                prior.archive_download(arc,path)
                with ZipFile(path) as z:
                    b = prior.Members(z)
                    out['producer_stop'] = prior.stops(b)
                    case_result(b,row,case,request,parent,receipt,out)
            out['archive_read_complete'] = True
        except Exception as exc:
            import traceback
            out['archive_read_complete'] = False
            out['read_error'] = dict(type=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-1800:])
            errors.append(key)
        slim(out)
        data = prior.encoded(out)
        if len(data) >= 100000:
            # Keep independent categories as ordinary measured tables, each below the publication ceiling.
            for name in ('material_progress','saved_trial_coordinates','measured_trial_decisions','saved_directions'):
                value = out.get(name)
                if not value:
                    continue
                rows = value['rows'] if isinstance(value,dict) else value
                common = dict(columns=value['columns']) if isinstance(value,dict) else {}
                refs = []
                for i in range(0,len(rows),12):
                    part = prior.encoded(dict(case=key,category=name,first=i,**common,rows=rows[i:i+12]))
                    check(len(part)<100000, 'Oversize measured table')
                    fn = '%s_%s_%04d.json'%(key,name,i)
                    (a.out/fn).write_bytes(part)
                    refs.append([fn,len(part),prior.digest(part)])
                out[name] = dict(entries=len(rows),tables=refs)
            data = prior.encoded(out)
        check(len(data)<100000,'Oversize compact material receipt')
        (a.out/('actual_'+key+'_after_the_measured_searches.json')).write_bytes(data)
    if errors:
        raise ValueError('Incomplete archive verification: '+', '.join(errors))


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True)
    run(p.parse_args())
