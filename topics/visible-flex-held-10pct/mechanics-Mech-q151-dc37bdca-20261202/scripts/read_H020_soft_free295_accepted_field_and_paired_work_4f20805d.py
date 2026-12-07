"""Read the H.2 295-degree paired-work archive without running the shell solver."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile

import numpy as np
import read_five_held_fields_and_their_saved_material_source_cursors_4f20805d as prior


CASE = 'H020_free295'
WORK = 'peak_field/measured_short_steps/'
PAIRED = 'peak_field/paired_295_search/'
BASE = prior.BASE


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(body):
    return sha256(body).hexdigest()


def array_file(book, name):
    body, ref = book.read(name)
    with np.load(BytesIO(body), allow_pickle=False) as archive:
        meta = json.loads(archive['metadata'].item())
        arrays = {k: archive[k] for k in archive.files if k != 'metadata'}
    hashes = {k: prior.raw(v) for k, v in arrays.items()}
    require(meta['payload'] == hashes, 'Different array payload in ' + name)
    return meta, arrays, hashes, ref


def parameters(plan):
    worker, task, jobref = plan['worker'], plan['parameters'], plan['physical_job']
    require(plan['case'] == CASE and digest((BASE / worker[0]).read_bytes()) == worker[1],
            'Different paired-work program')
    taskdoc = prior.signed(task)
    job = prior.signed(jobref)
    start = prior.signed(plan['starting_measurement'])
    old = prior.signed(taskdoc['original_request'])
    catalog = prior.signed(old['reader_plan'])
    case = next(c for c in catalog['cases'] if c['key'] == CASE)
    baseline = prior.signed(old['measurement'])
    oldarc = start['archive']
    require(job['name'] == plan['physical_job_name'] and job['script'] == Path(worker[0]).name
            and job['args'][:4] == ['--plan', '{task}/' + task[0], '--plan-sha256', task[1]]
            and taskdoc['measured'] == plan['starting_measurement'] and taskdoc['paired_archive'] is None
            and taskdoc['expected_execution'] == [oldarc['run_id'], oldarc['job_id'], oldarc['source_commit']]
            and start['case'] == CASE and start['archive_read_complete']
            and start['continuation_of_received_field']['received_history_prefix_matches']
            and len(start['accepted_updates']) == 4, 'Different first paired-work job or starting field')
    require(baseline['archive'] == case['archive'] and baseline['input_parameters'] == case['parameters']
            and baseline['worker'] == case['worker'] and baseline['case'] == old['case'] == CASE
            and digest((BASE / case['worker'][0]).read_bytes()) == case['worker'][1]
            and digest(Path(prior.__file__).read_bytes()) == old['reader'][1], 'Different original material reader')
    paired = dict(entry=worker[1], measurement=taskdoc['measured'],
                  physical_input=taskdoc['original_request'], case=CASE)
    underlying = dict(case=CASE, entry=taskdoc['original_worker'][1], measurement=old['measurement'],
                      original_archive=case['archive']['archive_sha256'], original_parameters=case['parameters'])
    return case['parameters'], start, paired, underlying


def official_archive(plan, directory):
    arc = plan['archive']
    require(isinstance(arc, dict) and all(isinstance(arc[k], int) and arc[k] > 0
            for k in ('run_id', 'job_id', 'archive_id', 'archive_bytes'))
            and re.fullmatch('[0-9a-f]{40}', arc['source_commit'])
            and re.fullmatch('[0-9a-f]{64}', arc['archive_sha256'])
            and re.fullmatch('q151-extension-' + str(arc['run_id']) + '-[1-9][0-9]*-'
                             + re.escape(plan['physical_job_name']), arc['archive_name'])
            and plan['solver_step'] in ('success', 'failure', 'cancelled', 'timed_out', 'skipped'),
            'Unbound physical job or archive')
    if plan['original_manifest'] is not None:
        prior.signed(plan['original_manifest'])
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / 'actual_h020_paired_work.zip'
    prior.archive_download(arc, path)
    require(path.stat().st_size == arc['archive_bytes'] and digest(path.read_bytes()) == arc['archive_sha256'],
            'Different official archive')
    return path


def matching_prefix(book, start):
    for saved in start['accepted_updates']:
        for member in (saved['record'], saved['vector']):
            _, ref = book.read(member['member'])
            require(list(ref[1:]) == [member['bytes'], member['sha256']], 'Changed four-step material prefix')
    old = next(r for r in start['search']['current_or_pending_material']
               if r['member'] == WORK + 'trials_004_01.npz')
    meta, arrays, hashes, ref = array_file(book, old['member'])
    ident = meta['identity']
    group = ident['group']
    require(group['parent'] == start['current_x_d'] == old['parent']
            and group['direction'] == old['direction'] and group['projected'] == old['projected']
            and group['gradient'] == old['material_gradient'] and group['points'] == old['points']
            and group['alphas'] == old['alphas'] and len(arrays['valid']) == 2
            and 192 == old['done'] <= meta['done'] <= ident['schedule_length'] == old['total'] == 2218,
            'Different inherited short trials or source cursor')
    if meta['done'] == old['done']:
        require(hashes == old['raw_arrays'], 'Different unchanged short-trial accumulators')
    return dict(member=ref, parent=group['parent'], direction=group['direction'],
                alphas=group['alphas'], points=group['points'], restored=old['done'], done=meta['done'],
                total=ident['schedule_length'], remaining=ident['schedule_length'] - meta['done'])


def paired_search(book, marker, accepted, short_sha, operator):
    rows = []
    parents = {i: row['endpoint'] for i, row in enumerate(accepted, 1)}
    iterations = sorted({int(m[1]) for name in book.names
                         if (m := re.fullmatch(re.escape(PAIRED) + r'(\d+)/.+', name))})
    for i in iterations:
        root = PAIRED + str(i) + '/'
        direction = root + 'direction.npz'
        if direction not in book.names:
            require(not any(re.fullmatch(re.escape(root) + r'\d+/.*', n) for n in book.names),
                    'Missing parent direction for paired trial')
            continue
        meta, values, hashes, dref = array_file(book, direction)
        parent = meta['owner']
        require(parent['iteration'] == i and parent['parent'] == parents.get(i)
                and parent['origin'] == short_sha and parent['frame']['operator'] == operator
                and values['delta'].shape == (1931,) and np.isfinite(values['delta']).all(),
                'Different paired parent or direction')
        row = dict(iteration=i, parent=parent['parent'], direction=dref, delta=hashes['delta'], trials=[])
        if root + 'choice.json' in book.names:
            choice, cref = book.doc(root + 'choice.json')
            row['choice'] = dict(source=cref, stored=choice)
        for name in sorted(n for n in book.names if re.fullmatch(re.escape(root) + r'\d+/points\.npz', n)):
            folder = name.rsplit('/', 1)[0] + '/'
            index = int(folder.rstrip('/').rsplit('/', 1)[1])
            pm, points, point_hashes, pref = array_file(book, name)
            anchor = pm['owner']
            group = anchor['trial']
            require(anchor['source'] == marker['measurement'] and anchor['entry'] == marker['entry']
                    and anchor['parent'] == parent and group['parent'] == parent['parent']
                    and group['direction'] == hashes['delta'] and group['projected'] == parent['projected']
                    and group['gradient'] == parent['material'] and group['frame'] == parent['frame']
                    and group['request'] == parent['origin'] and len(group['alphas']) == 2
                    and group['points'] == [[point_hashes['x' + str(n)], point_hashes['d' + str(n)]] for n in range(2)]
                    and all(points['x' + str(n)].shape == (1935,) and points['d' + str(n)].shape == (2,)
                            for n in range(2)), 'Different original paired trial coordinates')
            trial = dict(points_member=pref, points=group['points'], alphas=group['alphas'])
            row['trials'].append(trial)
            step_file = WORK + 'trials_%03d_%02d.npz' % (i, 64 + index)
            if folder + 'work.npz' in book.names:
                wm, work, wh, wref = array_file(book, folder + 'work.npz')
                ident = wm['identity']
                done, total = wm['done'], ident['schedule_length']
                require(ident['paired'] == anchor and ident['group'] == group and total == 2218
                        and isinstance(done, int) and 0 <= done <= total and work['work'].shape == (2, 2, 2),
                        'Different native paired-work cursor')
                trial['source'] = dict(member=wref, done=done, total=total, remaining=total-done,
                                       compensated_work_sha256=wh['work'])
                if step_file in book.names:
                    sm, _, sh, sref = array_file(book, step_file)
                    require(done == total == sm['done'] and sm['identity'] == {k:v for k,v in ident.items() if k != 'paired'}
                            and sh == {k:v for k,v in wh.items() if k != 'work'}, 'Different completed material work')
                    trial['completed_material_group'] = sref
            else:
                require(step_file not in book.names, 'Completed group missing its native work')
            for n, point in enumerate(group['points']):
                name = folder + 'decision_' + str(n) + '.json'
                if name not in book.names:
                    continue
                rec, ref = book.doc(name)
                require('completed_material_group' in trial and [rec['x'], rec['d']] == point
                        and [rec['parent_x'], rec['parent_d']] == parent['parent'] and rec['alpha'] == group['alphas'][n]
                        and rec['mode'] == 'paired source work'
                        and (not rec['accepted'] or rec['difference_Nmm'] <= rec['armijo_work_Nmm'] < 0),
                        'Different paired material decision')
                trial.setdefault('decisions', []).append(dict(member=ref, observation=rec))
        rows.append(row)
    return rows


def accepted_records(book, start):
    names = sorted(n for n in book.names if re.fullmatch(re.escape(WORK) + r'accepted_\d+\.json', n))
    rows = []
    for i, name in enumerate(names):
        require(name == WORK + 'accepted_%03d.json' % i, 'Gap in accepted material history')
        row, ref = book.doc(name)
        ob = row['observation']
        step = WORK + row['step_file']
        meta, arrays, _, vref = array_file(book, step)
        require(meta['identity'] == row['step_key'] and arrays['s'].shape == arrays['y'].shape == (1931,)
                and row['source'] == 'g5t4096' and row['operator'] == start['material_frame']['original_operator']
                and row['endpoint'] == [ob['x'], ob['d']] and ob['accepted'] is True
                and (not rows or row['parent'] == rows[-1]['endpoint']), 'Broken accepted paired material step')
        if i >= len(start['accepted_updates']):
            mode = ob['mode']
            if mode == 'registered continuation':
                decision = PAIRED + str(i) + '/inherited_' + float(ob['alpha']).hex() + '.json'
            else:
                require(mode == 'paired source work', 'Unknown accepted 400 decision')
                index = int(Path(row['group_file']).stem.rsplit('_', 1)[1]) - 64
                decision = PAIRED + '%d/%02d/decision_%d.json' % (i, index, row['index'])
            saved, _ = book.doc(decision)
            require(saved == ob and ob['difference_Nmm'] <= ob['armijo_work_Nmm'] < 0
                    and [ob['parent_x'], ob['parent_d']] == row['parent'], 'Different signed 400 decision')
        rows.append(dict(parent=row['parent'], endpoint=row['endpoint'], record=ref, vector=vref,
                         alpha=ob['alpha'], projected_inf=ob['projected_inf'], mode=ob.get('mode')))
    return rows


def read_archive(book, plan, regs, start, paired, underlying, out):
    out['producer_stop'] = prior.stops(book)
    out['paired_stops'] = {}
    for name in ('paired_295_stop.json', 'retained_short_step_state.json'):
        if name in book.names:
            doc, ref = book.doc(name)
            out['paired_stops'][name] = dict(source=ref, stored=doc)
    if 'paired_295_inputs.json' not in book.names:
        out['stage'] = 'archive has no paired-work restart marker'
        return
    saved, ref = book.doc('paired_295_inputs.json')
    require(saved == paired, 'Different paired-work archive owner')
    restart, inner_ref = book.doc('extension_material_restart.json')
    require(restart['marker'] == underlying, 'Different original extension marker')
    out.update(paired_marker=ref, original_restart_marker=inner_ref)
    if 'peak_field/progress.json' not in book.names:
        out['stage'] = 'paired-work marker without a saved field'
        return
    out['inherited_trial'] = matching_prefix(book, start)
    inherited = out['inherited_trial']
    inherited['decisions'] = []
    for name in sorted(n for n in book.names if re.fullmatch(re.escape(PAIRED) + r'4/inherited_[^/]+\.json', n)):
        rec, dref = book.doc(name)
        alpha = rec['alpha']
        require(alpha in inherited['alphas'] and [rec['x'], rec['d']] == inherited['points'][inherited['alphas'].index(alpha)]
                and [rec['parent_x'], rec['parent_d']] == inherited['parent'] and rec['mode'] == 'registered continuation'
                and (not rec['accepted'] or rec['difference_Nmm'] <= rec['armijo_work_Nmm']),
                'Different inherited short-trial decision')
        inherited['decisions'].append(dict(member=dref, observation=rec))
    accepted = accepted_records(book, start)
    out['accepted_updates'] = accepted
    out['prefix'] = dict(received=4, received_bytes_match=True, current=len(accepted),
                         additional_accepted=len(accepted)-4)
    pointer, pref = book.doc('peak_field/progress.json')
    obs = pointer['observed']
    current = [obs['x_sha256'], obs['d_sha256']]
    require(len(accepted) >= 4 and current in (accepted[-1]['parent'], accepted[-1]['endpoint']),
            'Saved field is outside its accepted history')
    out['current_x_d'] = current
    out['paired_search'] = paired_search(book, paired, accepted, regs['resume'][1],
                                         start['material_frame']['original_operator'])
    neutral = dict(case=CASE, archive=plan['archive'], worker=plan['worker'],
                   input_parameters=plan['parameters'], new_integrations=0, new_equilibria=0)
    prior.short_case(book, regs, neutral)
    field = neutral.get('current_field')
    require(field and field['pointer'] == pref and [field['actual']['x_sha256'], field['actual']['d_sha256']] == current
            and len(neutral.get('accepted_updates', [])) == len(accepted),
            'Neutral material read disagrees with the saved accepted field')
    for key in ('current_field', 'material_frame', 'producer_report', 'reported_stage', 'terminal',
                'independent_sources', 'face_grids', 'face_comparison', 'signed_face_changes', 'space_comparison'):
        if key in neutral:
            out[key] = neutral[key]
    out['scalar_source_cursors'] = [
        dict(member=[r['member'], r['bytes'], r['sha256']], source_rule=r['source_rule'], shell_x=r['fields'][0],
             same_shell_x=r['fields'] == [current[0]], done=r['done'], total=r['total'], remaining=r['remaining'])
        for r in neutral['material_progress'] if r['member'].startswith('peak_field/scalar_sources/')]
    if current == accepted[-1]['endpoint']:
        out['stage'] = 'saved accepted field read from original bytes'
    else:
        require(len(accepted) > 4, 'Starting pointer behind its registered receipt')
        out.update(stage='last accepted step awaits pointer installation', pending_pointer_endpoint=accepted[-1]['endpoint'])
    # A descriptive member name is evidence for locating a scan, never a substitute for its measurements.
    kinds = re.compile(r'independent|terminal|compar|face|surface|grid', re.I)
    suspects = [n for n in sorted(book.names) if n.endswith(('.json', '.npz', '.csv'))
                and kinds.search(PurePosixPath(n).name) and not n.startswith((WORK, PAIRED))]
    out['postprocessing'] = dict(
        independent_source_records_present=bool(out.get('independent_sources')),
        independent_source_cursor_present=any(r['same_shell_x'] and r['source_rule'] != 'g5t4096'
                                              for r in out['scalar_source_cursors']),
        face_grid_records_present=bool(out.get('face_grids')),
        signed_face_change_records_present=bool(out.get('signed_face_changes')),
        related_members=suspects)
    out['archive_read_complete'] = True


def write_receipt(directory, out):
    directory.mkdir(parents=True, exist_ok=True)
    encode = prior.encoded
    for key in ('paired_search', 'accepted_updates', 'scalar_source_cursors', 'postprocessing', 'independent_sources', 'face_grids'):
        if len(encode(out)) < 100000:
            break
        value = out.get(key)
        if not value:
            continue
        rows = list(value.items()) if isinstance(value, dict) else value
        first = 0
        refs = []
        while first < len(rows):
            end = min(first + 12, len(rows))
            while True:
                part = encode(dict(case=CASE, category=key, first=first, rows=rows[first:end]))
                if len(part) < 100000:
                    break
                require(end-first > 1, 'Single science receipt row exceeds publication limit')
                end = (first + end)//2
            name = 'H020_paired_' + key + '_%04d.json' % first
            (directory / name).write_bytes(part)
            refs.append([name, len(part), digest(part)])
            first = end
        out[key] = dict(entries=len(rows), tables=refs, record_type='mapping' if isinstance(value, dict) else 'rows')
    content = encode(out)
    require(len(content) < 100000, 'Compact material receipt exceeds publication limit')
    (directory / 'actual_H020_soft_free295_accepted_field_and_paired_work.json').write_bytes(content)


def run(args):
    plan = prior.signed([str(args.plan), args.plan_sha256])
    regs, start, paired, underlying = parameters(plan)
    path = official_archive(plan, args.grid_dir)
    out = dict(case=CASE, archive=plan['archive'], worker=plan['worker'], input_parameters=plan['parameters'],
               physical_job=plan['physical_job'], starting_measurement=plan['starting_measurement'],
               solver_step=plan['solver_step'], original_manifest=plan['original_manifest'],
               archive_bytes_verified=True, archive_read_complete=False, new_integrations=0, new_equilibria=0)
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)) and all(not PurePosixPath(n).is_absolute()
                and '..' not in PurePosixPath(n).parts for n in names), 'Invalid physical archive member')
        read_archive(prior.Members(archive), plan, regs, start, paired, underlying, out)
    write_receipt(args.out, out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
