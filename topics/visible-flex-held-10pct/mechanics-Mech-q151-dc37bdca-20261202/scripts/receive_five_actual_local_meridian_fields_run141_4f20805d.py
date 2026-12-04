"""Read five new fixed-amplitude meridian results and verify their two signed G5 accumulators."""
import argparse
import json
from pathlib import Path

from receive_local_peak_relaxations_4f20805d import check, load


def group(base, runs, reg):
    folder=runs/reg['directory']
    mf=load(folder,'run.json',reg['manifest_sha256'])
    args=mf['job']['args']
    cfg=load(base,args[args.index('--plan')+1],reg['plan_sha256'])
    check(int(mf['run_id'])==reg['run_id'] and mf['case']==reg['case'] and mf['source_sha']==reg['source_sha'] and
          mf['solver_step']=='success' and mf['script_sha256']==reg['entry_sha256'] and
          args[args.index('--plan-sha')+1]==reg['plan_sha256'],'Different numerical producer')
    out=mf['outputs']
    def read(n):
        return load(folder/'output',n,out[n]['sha256'])
    summary,source,metric=[read(n) for n in ('summary.json','source.json','physical_metric.json')]
    old_points={}
    if 'physical_plan' in cfg:
        physics=load(base,*cfg['physical_plan'])
        check(sorted(cfg['remaining_labels'])==sorted(reg['fields']) and len(reg['fields'])==2,
              'Repeated an already accepted source field or omitted an unfinished field')
        old_points={n:physics['fields'][n]['point_sha256'] for n in reg['fields']}
    else:
        physics=cfg
        prior=load(base,*physics['location_receipt'])
        for row in prior['rows']:
            if row['field'] in reg['fields']:
                name=row['field']
                check(name not in old_points or old_points[name]==row['point_sha256'][1],'Inconsistent measured parent')
                old_points[name]=row['point_sha256'][1]
    check(set(old_points)==set(reg['fields']) and summary['all_requested_returned'] and
          source['contract']==summary['contract'] and source['fixed_phase_dictionary']=='original F15' and
          metric['extended']['exact_old_matrix_sha256']==physics['components_sha256'] and
          metric['parent_metric_producer']==physics['metric_owner'] and metric['extended']['source_blocks']==328,
          'Different actual source field set or parent natural metric')
    fields={}
    for name in reg['fields']:
        row=summary['final'][name]
        doc=read(row['result'])
        state=doc['actual_field']
        check(row['field']==state and doc['case']==name and doc['parent_point_sha256']==old_points[name] and
              doc['parent']==source['parents'][name]['original'] and row['sha256']==out[row['result']]['sha256'] and
              out[state['member']]['sha256']==state['npz_sha256'] and
              out[state['member']]['npy_raw_payload_sha256']['x.npy']==state['x_sha256'], 'Different state: '+name)
        phases={}
        for half,loc in doc['source_accumulators'].items():
            cursor=read(loc+'/cursor.json')
            member=loc+'/'+cursor['file']
            check(cursor['blocks']==556 and out[member]['sha256']==cursor['sha256'], 'Incomplete actual G5 field')
            phases[half]=dict(cursor_sha256=out[loc+'/cursor.json']['sha256'],member=member,sha256=cursor['sha256'])
        check(set(phases)=={'even','odd'} and bool(all(doc['complete_and_retained_stationarity'].values()))==row['source_stationarity'],
              'Missing fixed-section assessment')
        comp=doc['adjacent_space_same_field_controls_G5_256']
        for label in ('adjacent_space_same_field_controls_G5_256','G3_vs_G5_same_128','G5_128_vs_256'):
            for key,v in doc[label].items():
                if v['fine']!=0 and v.get('fine_relative') is not None:
                    delta=abs(v['fine']-v['coarse'])
                    check(abs(delta/abs(v['fine'])-v['fine_relative'])<=1e-12*max(1.,v['fine_relative']),
                          'Incorrect fine relative change: '+key)
        fields[name]=dict(actual_field=state,actual_parent_field=doc['parent'],parent_point_sha256=old_points[name],
               h_mm=doc['h_mm'],control=doc['control'],old_new_dimensions=[doc['retained_coordinate_count'],doc['actual_coordinate_count']],
               stationarity_by_source=doc['complete_and_retained_stationarity'],
               G5_full_and_retained_g_inf=[doc['source_G5_256'][n] for n in ('projected_inf','retained_source_projected_inf')],
               adjacent_space_G5_256=comp,source_rule_failed={lab:[k for k,v in doc[lab].items() if v['pass_2pct'] is False]
                    for lab in ('G3_vs_G5_same_128','G5_128_vs_256')},
               G5_peaks_with_traces=doc['G5_256_peaks_including_material_traces'],source_accumulators=phases,
               result_sha256=row['sha256'],deformed_stability_assessed=doc['deformed_stability_assessed'])
    return dict(producer=reg,actual_source_rules=source['radial_rules'],source_natural_action_errors=metric['extended']['complete_action_relative'],
                omitted_previously_accepted=sorted(set(summary['final'])-set(fields)),fields=fields)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--run-files',type=Path)
    ap.add_argument('--registration',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    reg=json.loads((a.base/a.registration).read_bytes())
    cases=[group(a.base,a.run_files or a.base,r) for r in reg['groups']]
    labels=[k for c in cases for k in c['fields']]
    check(len(labels)==len(set(labels))==5,'Wrong count of newly measured fields')
    doc=dict(originating_run=47417867513,new_fixed_fields=5,groups=cases,
             independently_checked_phase_dictionary=False,coverage='Measured meridian displacement differences at these controls.')
    a.out.write_text(json.dumps(doc,indent=2)+'\n')


if __name__=='__main__':
    main()
