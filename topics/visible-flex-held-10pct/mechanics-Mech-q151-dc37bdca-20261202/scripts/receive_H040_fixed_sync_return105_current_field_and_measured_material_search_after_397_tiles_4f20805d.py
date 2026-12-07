"""Read the completed return-105 numerical receipt and its signed direction sidecars."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H040_fixed_sync_return105_material_progress_and_saved_650_directions_after_the_measured_restart_4f20805d as old


def fields(row, names):
    return {key: row[key] for key in names.split() if key in row}


def receive(z, plan, physical, baseline):
    sources = {}

    def document(name):
        data = z.read(name)
        sources[name] = {'bytes': len(data), 'sha256': sha256(data).hexdigest()}
        return json.loads(data)

    names = z.namelist()
    old.check(len(names) == len(set(names)), 'Duplicate archive member')
    raw = document(old.OUTPUT)
    old.check(raw['archive'] == physical['archive'] and raw['producer'] == physical['producer']
              and raw['producer_plan'] == physical['producer_plan']
              and raw['source_integrations_performed'] == raw['new_path_controls'] == 0,
              'Different physical run or source of the numerical receipt')
    rows = {}
    for item in raw.get('directions', []):
        row = item
        if 'leaf' in item:
            name = item['leaf']
            row = document(name)
            old.check(sources[name]['sha256'] == item['sha256'] and row['i'] == item['i']
                      and row['source'] == item['source'] and len(row['trials']) == item['count'],
                      'Different signed direction sidecar')
        old.check(row['i'] not in rows, 'Duplicate direction')
        rows[row['i']] = row

    p = raw.get('persisted', {})
    committed = p.get('actual_updates', [])
    earlier = baseline['persisted']['actual_updates']
    prefix = None
    if p.get('accepted_state_member') is not None:
        prefix = committed[:len(earlier)] == earlier
    steps = []
    for h in committed:
        direction = rows.get(h['i'])
        if direction is None and not raw.get('read_complete'):
            steps.append(dict(h, measured_decision=None))
            continue
        decisions = [t['decision'] for t in direction['trials']
                     if t.get('decision') and t['decision']['record']['accepted']]
        old.check(len(decisions) == 1, 'Different accepted trial count')
        dec = decisions[0]['record']
        old.check((dec['x'], dec['d'], dec['alpha'], dec['balance']) ==
                  (h['x'], h['d'], h['alpha'], h['residual']), 'Different committed field')
        steps.append(dict(h, parent_x=direction['parent_x'], delta=direction['delta'],
                          slope_Nmm=direction['slope_Nmm'], measured_decision=fields(dec,
                          'parent_Nmm measured_Nmm difference_Nmm armijo_work_Nmm accepted'),
                          decision_source=decisions[0]['source']))
    latest = rows[max(rows)] if rows else None
    summaries = [dict(fields(r, 'i parent_x d parent_projected delta mode source slope_Nmm'),
                      trial_count=len(r['trials'])) for r in rows.values()]
    current = fields(p, 'x d accepted_state_member stage step_stop rules faces adjacent_material_outputs')
    measured = p.get('current_reported')
    if measured:
        current['producer_reported_field'] = measured
        current['reported_matches_pointer'] = (
            (measured.get('x_sha256'), measured.get('d_sha256')) == (p.get('x'), p.get('d')))
    old_trial = baseline['directions'][-1]['trials'][-1]
    matching = next((t for r in rows.values() for t in r['trials']
                     if (r['delta'], t['x'], t['d'], t['alpha']) ==
                     (baseline['directions'][-1]['delta'], old_trial['x'], old_trial['d'], old_trial['alpha'])), None)
    pending = [m for m in raw.get('material_updates', []) if any(
        item and item['done'] < item['total'] for item in
        (m.get('uniform_tiles'), m.get('positive_rectangles')))]
    stop = raw.get('producer_stop')
    return dict(read_archive=plan['archive'], physical_archive=raw['archive'], physical_plan=raw['producer_plan'],
                previous_receipt=physical['previous_measured_run'], pure_receipt_members=sources,
                source_read_complete=raw.get('read_complete'), source_reader_error=raw.get('reader_error'),
                original_endpoint=raw['initial_endpoint'], original_x=raw['initial_x'], fixed_d=raw['fixed_d'],
                restart_record=(raw.get('restart_record') or {}).get('source'), producer_stop=fields(stop or {}, 'type error'),
                physical_stop_bytes_sha256=raw.get('producer_stop_member'),
                accepted_prefix_matches=prefix, earlier_accepted_count=len(earlier), accepted_steps=steps,
                current=current, directions=summaries,
                latest_direction=(dict(fields(latest, 'i parent_x d parent_projected delta mode slope_Nmm source'),
                                       trials=latest['trials']) if latest else None),
                resumed_trial_at_397=matching, incomplete_material_cursors=pending)


def run(a):
    plan = old.signed([str(a.plan), a.plan_sha256])
    old.earlier.fixed_file(plan['reader'])
    physical = old.signed(plan['read_plan'])
    b = physical['previous_measured_run']
    baseline = old.signed([b['path'], b['sha256']])
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp) / 'received.zip'
        arc = plan['archive']
        old.earlier.prior.transport.archive_download(arc, path)
        old.check(path.stat().st_size == arc['archive_bytes'] and
                  sha256(path.read_bytes()).hexdigest() == arc['archive_sha256'], 'Different receipt archive')
        with ZipFile(path) as z:
            result = receive(z, plan, physical, baseline)
    dest = a.out / 'actual_H040_fixed_sync_return105_current_field_and_measured_search.json'
    data = json.dumps(result, ensure_ascii=False, separators=(',', ':')).encode() + b'\n'
    if len(data) >= 90000:
        for key in ('latest_direction', 'current', 'incomplete_material_cursors'):
            value = result.get(key)
            if value is None:
                continue
            chunks = value if isinstance(value, list) else list(value.items())
            leaves = []
            for i, part in enumerate(chunks):
                leaf = key + '_' + str(i) + '.json'
                body = json.dumps(part, separators=(',', ':')).encode() + b'\n'
                old.check(len(body) < 100000, 'Large field in source receipt: ' + key)
                (a.out / leaf).write_bytes(body)
                leaves.append([leaf, len(body), sha256(body).hexdigest()])
            result[key] = dict(type=type(value).__name__, members=leaves)
        data = json.dumps(result, ensure_ascii=False, separators=(',', ':')).encode() + b'\n'
    old.check(len(data) < 100000, 'Large compact receipt')
    dest.write_bytes(data)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    run(cli.parse_args())
