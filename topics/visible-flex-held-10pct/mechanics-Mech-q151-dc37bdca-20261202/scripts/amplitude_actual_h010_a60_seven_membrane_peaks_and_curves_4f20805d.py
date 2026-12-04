"""Read seven measured midsurface peaks at 512 azimuths and render two existing thickness tables."""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import amplitude_selected_path_midplane_fields_4f20805d as fixed
from amplitude_registered_positive_path_source_angles_4f20805d import checked_manifest
from amplitude_shared_odd_angle_membrane_sweep_4f20805d import scan
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import signed

radial, require = fixed.radial, fixed.require


def actual_fields(a, p, tmp):
    pool = signed(a.base, p['angular_plan'], p['angular_plan_sha256'])
    parent = a.base / p['angular_directory']
    raw = (parent / 'run.json').read_bytes()
    git_hash = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    wanted = p['original_manifest']
    manifest = json.loads(raw)
    require(len(raw) == wanted['bytes'] and git_hash == wanted['git_blob'] and
            manifest['case'] == wanted['case'] and manifest['source_sha'] == wanted['source_revision'] and
            manifest['solver_step'] == 'success', 'Different original angular producer')
    out = parent / 'output'
    summary = signed(out, 'angular_path_summary.json', p['angular_summary_sha256'])
    source = signed(out, 'angular_source.json', p['angular_source_sha256'])
    errors = signed(out, 'angular_observable_exceptions.json', p['angular_exception_sha256'])
    receipt = signed(a.base, p['received_summary'], p['received_summary_sha256'])
    table = out / 'angular_path_fields.csv'
    require(table.stat().st_size == p['table_bytes'] and radial.sha(table) == p['actual_fields_sha256'] ==
            summary['fields_csv_sha256'] == receipt['fields_table_sha256'] ==
            errors['original_measurement_rows_sha256'] == manifest['outputs'][table.name]['sha256'] and
            source['contract'] == summary['contract'] and source['parent'] == pool['parent'] and
            source['request_sha256'] == p['angular_plan_sha256'], 'Different 150 measured source fields')
    with table.open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == summary['points'] == 150 and
            all(r['combined_stationary'].lower() == 'true' for r in rows), 'Incomplete signed angular table')
    selected = {r['point']: r for r in rows if float(r['quadrature_mid_abs_relative_to_256']) > .02}
    expect = dict(errors['observables']['quadrature_mid_abs']['over_2pct'])
    require({n:r['x_sha256'] for n,r in selected.items()} == p['measured_failing_fields'] and
            set(selected) == set(expect) and all(abs(float(row['quadrature_mid_abs_relative_to_256']) - expect[n])
            < 2e-14 for n,row in selected.items()), 'Mismatched thresholds or field identities')
    groups = [g for g in pool['families'] if g['parent']['producer'] == p['selected_parent']]
    require(len(groups) == 1, 'Selected fields do not have a unique original source')
    group = groups[0]
    _, original, digest = checked_manifest(a.base, group)
    group['parent'].update(manifest_sha256=digest, entry_sha256=original['script_sha256'])
    physical = signed(a.base, group['physical_plan'], group['physical_plan_sha256'])
    anchor = signed(a.base, physical['original_anchor_plan'], physical['original_anchor_plan_sha256'])
    _, _, model, _ = fixed.path.geom.hierarchy(a, anchor)
    data = fixed.selected(a, p, model, group, selected, tmp)
    rule = radial.RadialRule(model._geom, 5, 128, 32)
    rule, _ = fixed.previous.polynomial(rule, model._geom, source['even_rule'])
    require(rule.meta == source['even_rule'] and fixed.previous.half.half_rule(rule).meta == source['odd_rule'],
            'Different material azimuths or meridian quadrature')
    return model, rule, data, source['contract']


def peaks(a, p):
    label = p['label']
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp = Path(folder)
        if a.resume:
            run, attempt, case, _, _ = a.resume.split('/')
            m = json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}'/'run.json').read_bytes())
            require(m['script_sha256'] == a.entry_sha and p['label'], 'Changed peak-sampling program')
            rel = label+'/membrane_peak.json'
            if rel in m['outputs']:
                root, _ = fixed.previous.fetch(a, a.resume, [rel,'stage_summary.json'], tmp)
                stage = signed(root, 'stage_summary.json', m['outputs']['stage_summary.json']['sha256'])
                physical = signed(root, rel, m['outputs'][rel]['sha256'])
                require(stage['request_sha256'] == a.plan_sha and stage['peaks']['status'] == 'complete' and
                        stage['peaks']['file_sha256'] == m['outputs'][rel]['sha256'] and physical['complete'] and
                        {n:v['field']['x_sha256'] for n,v in physical['points'].items()} == p['measured_failing_fields'],
                        'Wrong completed peak sampling')
                (a.out/label).mkdir(exist_ok=True)
                (a.out/rel).write_bytes((root/rel).read_bytes())
                return stage['peaks']
        model, rule, fields, source = actual_fields(a, p, tmp)
        scan(a, label, model, rule, fields, source, tmp)
    result = a.out/label/'membrane_peak.json'
    data = json.loads(result.read_bytes())
    require(data['complete'] and data['physical_blocks'] == 1110 and
            {n:v['field']['x_sha256'] for n,v in data['points'].items()} == p['measured_failing_fields'],
            'Incomplete selected material peaks')
    return dict(status='complete', count=len(fields), file_sha256=radial.sha(result),
                passing_256_to_512=sum(v['G5_plus_exact_traces']['passes_2pct'] for v in data['points'].values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key, required=True, type=Path)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--minutes', type=float, default=260.)
    parser.add_argument('--resume')
    a = parser.parse_args()
    p = signed(a.base, a.plan, a.plan_sha)
    require(0 < a.minutes < float('inf') and all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),
            'Different source reader or time budget')
    a.entry_sha = radial.sha(Path(__file__))
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic()+60*a.minutes
    stages = dict(request_sha256=a.plan_sha)
    try:
        stages['peaks'] = peaks(a,p)
    except TimeoutError as e:
        stages['peaks'] = dict(status='time_budget', reason=str(e))
    except Exception as e:
        stages['peaks'] = dict(status='failed', exception=type(e).__name__, reason=str(e))
    radial.save(a.out/'stage_summary.json', stages)
    try:
        compiler = a.base/p['curve_compiler']
        require(radial.sha(compiler) == p['curve_compiler_sha256'], 'Different curve compiler')
        subprocess.run([sys.executable, str(compiler), '--base', str(a.base), '--plan', p['curve_request'],
                        '--plan-sha', p['curve_request_sha256'], '--out', str(a.out/'H150_positive_240')], check=True)
        stages['curves'] = dict(status='complete', source_compiler_sha256=radial.sha(compiler),
                               physical_source_integrations=0, equilibria=0)
    except Exception as e:
        stages['curves'] = dict(status='failed', exception=type(e).__name__, reason=str(e))
    radial.save(a.out/'stage_summary.json', stages)
    if stages['peaks']['status']=='failed' or stages['curves']['status']=='failed':
        raise RuntimeError('See independent physical peak and curve reception in stage_summary.json')


if __name__ == '__main__':
    main()
