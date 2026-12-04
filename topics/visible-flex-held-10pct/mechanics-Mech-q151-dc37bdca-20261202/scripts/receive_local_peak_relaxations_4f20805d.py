"""Accept source-qualified local meridian comparisons from the original Actions outputs."""
import argparse
import hashlib
import json
from pathlib import Path


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def load(folder, name, digest):
    raw = (folder/name).read_bytes()
    check(hashlib.sha256(raw).hexdigest()==digest,'Changed registered file '+str(name))
    return json.loads(raw)


def receive(base, spec):
    folder = base/spec['directory']
    manifest = load(folder,'run.json',spec['manifest_sha256'])
    args = manifest['job']['args']
    plan = load(base,args[args.index('--plan')+1],spec['plan_sha256'])
    check(str(manifest['run_id'])==str(spec['run_id']) and manifest['case']==spec['case'] and
          manifest['source_sha']==spec['source_sha'] and manifest['solver_step']==spec.get('expected_solver_step','success') and
          manifest['script_sha256']==spec['entry_sha256'] and args[args.index('--plan-sha')+1]==spec['plan_sha256'],
          'Different numerical producer or execution scope')
    members = manifest['outputs']
    def read(n):
        return load(folder/'output',n,members[n]['sha256'])
    summary,source,metric = (read(n) for n in ('summary.json','source.json','physical_metric.json'))
    if spec.get('expected_solver_step', 'success') != 'success':
        failure = load(folder/'output', 'incomplete.json', spec['incomplete_sha256'])
        check(manifest['solver_step'] == 'failure' and members['incomplete.json']['sha256'] == spec['incomplete_sha256']
              and failure == {'exception': 'ValueError', 'reason': 'Changed native preconditioner checkpoint', 'status': 'failure'}
              and sorted(summary['final']) == sorted(spec['assessed_fields'])
              and set(summary['G3_states']) == set(spec['assessed_fields']),
              'Different failure stage or completed field set')
    check(summary['contract']==source['contract'] and source['fixed_phase_dictionary']=='original F15'
          and metric['parent_metric_producer']==plan['metric_owner'] and
          metric['extended']['exact_old_matrix_sha256']==plan['components_sha256'] and metric['extended']['source_blocks']==328,
          'Wrong original physical basis or natural reference')
    rows = {}
    for name,signed_parent in plan['fields'].items():
        rec = summary['final'].get(name)
        if rec is None:
            rows[name] = dict(status='pending',saved_G3=summary['G3_states'].get(name))
            continue
        d = read(rec['result'])
        f = d['actual_field']
        check(rec['sha256']==members[rec['result']]['sha256'] and rec['field']==f and d['case']==name and
              d['parent_point_sha256']==signed_parent['point_sha256'] and d['parent']==source['parents'][name]['original'] and
              d['h_mm']==signed_parent['h_mm'] and members[f['member']]['sha256']==f['npz_sha256'] and
              members[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'], 'Changed parent or corrected field '+name)
        sealed = {}
        for half,location in d['source_accumulators'].items():
            pointer = read(location+'/cursor.json')
            member = location+'/'+pointer['file']
            check(pointer['blocks']==556 and members[member]['sha256']==pointer['sha256'],'Unfinished signed G5 source')
            sealed[half] = dict(member=member,sha256=pointer['sha256'])
        raw = d['source_G5_256']
        check(set(sealed)=={'odd','even'} and raw['retained_source_dimension']==d['retained_coordinate_count'] and
              bool(all(d['complete_and_retained_stationarity'].values())) == rec['source_stationarity'],
              'Changed fixed-amplitude source assessment')
        compares = {}
        for name_key in ('adjacent_space_same_field_controls_G5_256','G3_vs_G5_same_128','G5_128_vs_256'):
            vals = d[name_key]
            for k,v in vals.items():
                # The source comparisons retain the solver's original treatment of exact zeros.
                if 'fine_relative' in v and v['fine_relative'] is not None and v['fine']!=0:
                    calc = abs(v['coarse']-v['fine'])/abs(v['fine'])
                    check(abs(calc-v['fine_relative']) <= 1e-12*max(1.,calc),'Different comparison '+k)
            compares[name_key]=dict(failed=[k for k,v in vals.items() if v['pass_2pct'] is False],
                    zero_or_inapplicable=[k for k,v in vals.items() if v['pass_2pct'] is None])
        rows[name]=dict(status='assessed',source_stationary=rec['source_stationarity'],control=d['control'],
            original_field=d['parent'],actual_field=f,source_member=rec,retained_dimension=d['retained_coordinate_count'],
            dimension=d['actual_coordinate_count'],h_mm=d['h_mm'],G5_archive=sealed,
            G3_G5_qualification=d['complete_and_retained_stationarity'],full_gradient_inf=raw['projected_inf'],
            retained_gradient_inf=raw['retained_source_projected_inf'],gauge=raw['physical_gauge_residuals'],
            same_source_adjacent_space=d['adjacent_space_same_field_controls_G5_256'],scope_by_axis=compares,
            peak_scope=d['trace_origin'],deformed_stability=d['deformed_stability_assessed'])
    return dict(producer=spec,source_rule=source['radial_rules'],physical_material_rings=source['material_rings'],
                natural_reference=metric['reference'],component_signatures=metric['extended']['component_sha256'],
                complete_reference_action_errors=metric['extended']['complete_action_relative'],fields=rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--registration',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    p=json.loads((a.base/a.registration).read_bytes())
    if 'producers' in p:
        result = {'producers': [receive(a.base, item) for item in p['producers']]}
    else:
        result = receive(a.base, p)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
