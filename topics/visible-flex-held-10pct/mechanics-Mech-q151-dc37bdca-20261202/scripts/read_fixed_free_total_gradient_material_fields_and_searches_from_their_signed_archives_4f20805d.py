"""Read fixed-free total-gradient continuation archives against their two saved origins."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_five_held_material_fields_after_their_measured_search_directions_and_saved_trials_4f20805d as fields
import receive_four_held_field_measurements_and_active_material_searches_from_the_completed_reader_4f20805d as compact

check = compact.check
BASE = compact.BASE
ORIGIN = 'fixed_free_measured_secant_search_origin.json'
CASES = ('H040_free75', 'H080_free50')


def signed_module(module, spec):
    check(Path(module.__file__).resolve() == (BASE / spec[0]).resolve(), 'Different registered parser')
    compact.signed(spec, False)


def check_job(spec, job, worker):
    check(worker[0] == 'scripts/' + job['script'] and
          job['args'][:4] == ['--plan', '{task}/' + spec[0], '--plan-sha256', spec[1]],
          'Different physical script or request in the registered job')


def check_archive(arc, execution, job):
    check([arc[k] for k in ('run_id', 'job_id', 'source_commit')] == execution and
          all(type(arc[k]) is int and arc[k] > 0 for k in ('run_id', 'job_id', 'archive_id', 'archive_bytes')) and
          re.fullmatch('[0-9a-f]{40}', arc['source_commit']) and
          re.fullmatch('[0-9a-f]{64}', arc['archive_sha256']) and
          arc['archive_name'] == 'q151-extension-%d-1-%s' % (arc['run_id'], job['name']),
          'Different physical run, job, source or archive')


def field(doc, key):
    state = doc['accepted_field']
    pair = [state['x'], state['d']]
    check(doc['case'] == key and doc['archive_read_complete'] and state['state'] and
          doc['current_x_d'] == pair and state['state']['payload'][:2] == pair and
          (not state['history'] or [state['history'][-1][k] for k in ('x', 'd')] == pair),
          'Different measured accepted-field pointer')
    return state


def previous_search(b, previous):
    search = previous['search']
    if not search['latest_parent_is_current']:
        return []
    direction = search['latest_direction']
    check([direction['x'], direction['d']] == previous['current_x_d'], 'Different previous search parent')
    refs = [direction['source']] + [row['source'] for row in compact.records(search['trials'])]
    for ref in refs:
        check(b.read(ref[0])[1] == ref, 'Changed inherited direction or trial ' + ref[0])
    return refs


def inherited_cursors(b, previous, progress):
    search = previous['search']
    if not search['latest_parent_is_current']:
        return []
    active = {(p['x'], p['d']) for p in compact.records(search['trials'])}
    rows = {(p['x'], p['d'], p['rule']): p for p in progress}
    retained = []
    for saved in search['current_or_pending_material']:
        if saved.get('role') != 'trial' or (saved['x'], saved['d']) not in active:
            continue
        key = (saved['x'], saved['d'], saved['rule'])
        for part in ('uniform', 'rectangles'):
            old = saved.get(part, {})
            if not old.get('remaining', 0):
                continue
            now = rows.get(key, {})
            cursor = now.get(part)
            if cursor:
                check(cursor['total'] == old['total'] and old['done'] <= cursor['done'] <= cursor['total'],
                      'Inherited material cursor moved backwards')
                done, ref = cursor['done'], cursor['source']
                if done == old['done']:
                    check(ref == old['source'], 'Changed untouched material cursor')
            else:
                # The verified reader trims completed rows before returning its tables.
                name = 'material_fields/' + key[0] + '_' + key[1] + '/' + key[2] + '_measured.json'
                measured, ref = b.doc(name)
                orders = measured['orders']
                operator = previous['material_frame']['operator']
                check(set(orders) == {'4', '8'} and all(
                    [row['actual'][k] for k in ('x_sha256', 'd_sha256', 'operator_identity', 'source_rule')] ==
                    [key[0], key[1], operator, key[2] + '_rect' + order] for order, row in orders.items()),
                    'Different completed measurement of the inherited trial')
                done = old['total']
            retained.append(dict(x=key[0], d=key[1], rule=key[2], part=part, previous=old['done'],
                                 current=done, total=old['total'], previous_source=old['source'], source=ref))
    return retained


def secant_directions(b, doc, producer_sha):
    result = []
    for row in doc['saved_directions']:
        if row['mode'] != 'measured total projected secants':
            continue
        name = row['source'][0]
        owner, _, _, ref = fields.search_arrays(b, name)
        model = owner['choice']
        check(ref == row['source'] and owner['selector'] == producer_sha and
              owner['slope_Nmm'] < 0 and len(model['samples']) == len(model['coefficients']) and
              all(len(sample['g']) == 2 for sample in model['samples']),
              'Different measured total-gradient direction')
        result.append(dict(iteration=row['iteration'], delta=row['delta'], source=ref,
                           S=model['S'], Y=model['Y'], samples=model['samples'],
                           coefficients=model['coefficients'], predicted_inf=model['predicted_inf']))
    return result


def read_case(settings, row, folder):
    key, arc = row['case'], row['archive']
    producer = settings['producer']
    request = compact.signed(row['producer_request'])
    job = compact.signed(row['producer_job'])
    check_job(row['producer_request'], job, producer)
    check_archive(arc, row['expected_execution'], job)
    inner = compact.signed(request['original_request'])
    inner_job = compact.signed(request['original_job'])
    compact.signed(request['original_worker'], False)
    check_job(request['original_request'], inner_job, request['original_worker'])
    check_archive(request['archive'], request['expected_execution'], inner_job)
    check(key in CASES and key == request['case'] == inner['case'], 'Different fixed-free case')
    signed_module(fields.prior, inner['receipt_reader'])
    starting = compact.signed(inner['received'])
    base = compact.signed(request['earlier'])
    measured = compact.signed(request['measured'])
    previous = compact.signed(row['previous_measurement'])
    baseline = field(measured, key)
    old = field(previous, key)
    before = field(base, key)
    continued = request.get('continued_archive')
    origin = dict(entry=producer[1], original_worker=request['original_worker'], measured=request['measured'],
                  physical_archive=request['archive'], case=key)
    check(starting['case'] == key and starting['archive_read_complete'] and
          before['history'] == baseline['history'][:len(before['history'])] and
          baseline['history'] == old['history'][:len(baseline['history'])] and
          inner['restart_archive'] == base['archive'] and measured['archive'] == request['archive'] and
          previous['archive'] == (continued or request['archive']) and
          (previous.get('secant_origin') == origin if continued else row['previous_measurement'] == request['measured']),
          'Different accepted lineage or restore archive')

    with TemporaryDirectory(dir=folder) as temp:
        path = Path(temp) / 'physical.zip'
        fields.prior.archive_download(arc, path)
        with path.open('rb') as file:
            digest = sha256()
            for block in iter(lambda: file.read(1 << 20), b''):
                digest.update(block)
        check(path.stat().st_size == arc['archive_bytes'] and digest.hexdigest() == arc['archive_sha256'],
              'Different downloaded physical archive')
        with ZipFile(path) as z:
            names = z.namelist()
            check(len(names) == len(set(names)), 'Duplicate archive member')
            check(all(not n.startswith(fields.POSITIVE + '/recorded_direction_') for n in names),
                  'Retired-direction archive requires a separate checked parser')
            b = fields.prior.Members(z)
            saved, outer_ref = b.doc(ORIGIN)
            check(saved == origin, 'Different saved total-gradient continuation origin')
            inner_row = dict(key=key, worker=request['original_worker'])
            marker, inner_ref = fields.registered_restart(b, inner_row, inner, starting, inner['received'])
            check(marker is not None, 'Missing original positive-material restart')
            old_members = previous_search(b, previous)
            doc = dict(case=key, archive=arc, worker=producer, input_parameters=row['producer_request'],
                       starting_measurement=inner['received'],
                       producer_stop=fields.prior.stops(b), new_integrations=0, new_equilibria=0)
            fields.case_result(b, inner_row, dict(parameters=starting['input_parameters']),
                               inner, starting, inner['received'], doc)
            check(doc['restart_receipt'] == inner_ref, 'Different inner restart during parsing')
            for category in ('saved_directions', 'saved_trial_coordinates', 'measured_trial_decisions', 'material_progress'):
                doc[category] = compact.records(doc[category])
            cursors = inherited_cursors(b, previous, doc['material_progress'])
            models = secant_directions(b, doc, producer[1])
            doc['archive_read_complete'] = True
            out = compact.compact(doc, [inner_ref, outer_ref])
    current = field(out, key)
    prefix = old['history']
    check(current['history'][:len(prefix)] == prefix and
          (len(current['history']) > len(prefix) or out['current_x_d'] == previous['current_x_d']),
          'Changed previous accepted history')
    search = out['search']
    active = {(r['x'], r['d']) for r in compact.records(search['trials'])} if search['latest_parent_is_current'] else set()
    out.update(producer=producer, producer_request=row['producer_request'], producer_job=row['producer_job'],
               expected_execution=row['expected_execution'], secant_origin=origin, secant_origin_member=outer_ref,
               previous_measurement=row['previous_measurement'], previous_search_members=old_members,
               inherited_active_material_cursors=cursors, total_gradient_directions=models, new_integrations=0, new_equilibria=0,
               continuation_of_received_field=dict(prior_updates=len(prefix), current_updates=len(current['history']),
                   received_history_prefix_matches=True, additional_accepted_updates=len(current['history'])-len(prefix)),
               active_trial_material_rows=[i for i, part in enumerate(search['current_or_pending_material'])
                                          if part.get('role') == 'trial' and (part['x'], part['d']) in active])
    return out


def publish(out, folder):
    key = out['case']
    data = compact.encoded(out)
    if len(data) >= 100000:
        # Keep the accepted history and active cursors directly usable as a subsequent baseline.
        for group, rows in (('total_gradient_directions', out['total_gradient_directions']),
                            ('measurements', compact.records(out['search']['measurements']))):
            refs = []
            for i in range(0, len(rows), 12):
                name = '%s_%s_%04d.json' % (key, group, i)
                chunk = compact.encoded(dict(case=key, category=group, first=i, rows=rows[i:i+12]))
                check(len(chunk) < 100000, 'Measured table exceeds single-file limit')
                (folder / name).write_bytes(chunk)
                refs.append(compact.identity(name, chunk))
            if refs:
                parent = out['search'] if group == 'measurements' else out
                parent[group] = dict(entries=len(rows), tables=refs)
        data = compact.encoded(out)
    check(len(data) < 100000, 'Current field receipt exceeds single-file limit')
    (folder / ('current_' + key + '_total_gradient_field_and_search.json')).write_bytes(data)


def run(a):
    settings = compact.signed([str(a.plan), a.plan_sha256])
    signed_module(fields, settings['field_reader'])
    signed_module(compact, settings['compact_reader'])
    compact.signed(settings['producer'], False)
    rows = settings['cases']
    keys = [r['case'] for r in rows]
    check(len(keys) == len(set(keys)) and set(keys) <= set(CASES), 'Unknown or duplicate case')
    bound = [r for r in rows if r['archive'] is not None]
    check(bound and all(r['archive'] is not None or r['expected_execution'] == [None, None, None] for r in rows),
          'Missing or partially bound physical execution')
    a.out.mkdir(exist_ok=True, parents=True)
    a.grid_dir.mkdir(exist_ok=True, parents=True)
    errors = []
    for row in bound:
        key = row['case']
        try:
            out = read_case(settings, row, a.grid_dir)
            publish(out, a.out)
        except Exception as exc:
            errors.append(key)
            failure = dict(case=key, archive=row['archive'], archive_read_complete=False,
                           error=type(exc).__name__, reason=str(exc)[:1200])
            (a.out / ('failed_' + key + '_total_gradient_archive_read.json')).write_bytes(compact.encoded(failure))
    check(not errors, 'Incomplete physical archive verification: ' + ', '.join(errors))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
