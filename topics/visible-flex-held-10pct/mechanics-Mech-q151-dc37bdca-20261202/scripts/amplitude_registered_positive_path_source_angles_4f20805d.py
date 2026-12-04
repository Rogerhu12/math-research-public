"""Use the original even accumulators of five H150 histories and one common new odd orbit."""
import csv
import hashlib
import json

import amplitude_fixed_path_angular_source_4f20805d as reader
from amplitude_actual_registered_path_groups_source_orbit_4f20805d import pooled_fields
from fold_K65_angular_deformed_border_4f20805d import bound


def checked_manifest(base, group):
    run, attempt, case, _, _ = group['parent']['producer'].split('/')
    path = base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    data = path.read_bytes()
    blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    reader.require([len(data),blob] == group['git_manifest'], 'Different complete official producer manifest')
    manifest = json.loads(data)
    reader.require(manifest['solver_step']=='success' and manifest['case']==case and
                   manifest['source_sha']==group['parent']['revision'], 'Different path producer')
    for name, key in [('path_summary.json','summary_sha256'),('source.json','source_sha256')]:
        reader.require(manifest['outputs'][name]['sha256']==group['parent'][key],
                       'Source or path summary differs from the actual producer')
    run_dir = path.parent/'output'
    return run_dir, manifest, hashlib.sha256(data).hexdigest()


def expand(a, plan):
    previous = plan['previous_sixty']
    previous_file = a.base/previous['path']
    reader.require(previous_file.stat().st_size==previous['bytes'] and
                   reader.radial.sha(previous_file)==previous['sha256'], 'Different earlier material-angle measurements')
    with previous_file.open(newline='') as stream:
        earlier = list(csv.DictReader(stream))
    earlier_ids = {r['point'] for r in earlier}
    earlier_x = {r['x_sha256'] for r in earlier}
    reader.require(len(earlier_ids)==len(earlier_x)==len(earlier)==60, 'Earlier measurements are incomplete')
    new_x = set()
    all_points = {}
    for g in plan['families']:
        folder, manifest, digest = checked_manifest(a.base, g)
        g['parent'].update(manifest_sha256=digest,entry_sha256=manifest['script_sha256'])
        file = folder/'path_summary.json'
        reader.require(reader.radial.sha(file)==g['parent']['summary_sha256'], 'Different saved path states')
        states = json.loads(file.read_bytes())['states']
        lo,hi = g['indices']
        names = {f"{g['case']}-a{angle}-i{index:02}" for angle in g['angles'] for index in range(lo,hi+1)}
        reader.require(set(states)==names and len(names)==g['expected_measured_fields'] and
                       all(s['chain_source_qualified'] for s in states.values()),
                       'A requested physical control or qualified history is missing')
        xs = {v['field']['x_sha256'] for v in states.values()}
        reader.require(len(xs)==len(names) and not (names & (earlier_ids | all_points.keys())) and
                       not (xs & (earlier_x | new_x)), 'A physical field was already measured')
        new_x.update(xs)
        g['point_receipts'] = {name:states[name]['result_sha256'] for name in sorted(names)}
        all_points.update(g['point_receipts'])
    reader.require(len(new_x)==len(all_points)==plan['expected_measured_fields']==150,
                   'The expected five distinct physical inventories were not recovered')
    # Check the entire registered positive-amplitude 3..23 interval, including the 60 earlier fields.
    target = {f'H150_h{h:03}-a{angle}-i{i:02}' for h in (10,20) for angle in (0,30,45,60,90) for i in range(3,24)}
    reader.require(set(all_points) | earlier_ids == target, 'Gap in the two measured thicknesses and five angles')
    plan['point_receipts'] = all_points
    return plan


def compact(folder):
    source = folder/'angular_path_fields.csv'
    with source.open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    reader.require(len(rows)==150, 'Incomplete combined-angle result')
    def measured(row):
        return row['combined_stationary'].lower()=='true'
    failures = {}
    for key in reader.METRICS:
        changed = []
        zero = []
        for row in rows:
            fine = float(row[key+'_256'])
            absolute = float(row[key+'_absdiff'])
            if fine==0:
                zero.append([row['point'],absolute])
            elif absolute/abs(fine)>.02:
                changed.append([row['point'],absolute/abs(fine)])
        failures[key] = dict(over_2pct=changed,zero_denominator_absolute=zero)
    reader.write_json(folder/'angular_observable_exceptions.json',dict(points=len(rows),earlier_even_integrations=0,
        original_measurement_rows_sha256=reader.radial.sha(source),
        unresolved_stationarity=[dict(point=r['point'],full=float(r['combined_full_grad_inf']),
            retained=float(r['combined_retained_grad_inf'])) for r in rows if not measured(r)],
        observables=failures))


def run(a, plan, tmp):
    plan = expand(a, plan)
    restore = bound(reader.restore,__file__=__file__)
    calculate = bound(reader.run,__file__=__file__,restore=restore)
    calculate.__globals__['original'] = pooled_fields
    calculate(a,plan,tmp)
    compact(a.out)


if __name__=='__main__':
    bound(reader.main,__file__=__file__,run=run)()
