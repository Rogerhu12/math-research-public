"""Signed compact curves, extrema, releases and independent gates from an already completed contact cycle."""
import argparse
import csv
import gzip
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def raw(field):
    return hashlib.sha256(np.ascontiguousarray(field).tobytes()).hexdigest()


def check(ok,message):
    if not ok:
        raise ValueError(message)


def publish(path,text):
    payload=text.encode('utf8')
    check(len(payload)<100_000,'Compact table exceeds its published size limit: '+path.name)
    tmp=path.with_name(path.name+'.tmp')
    tmp.write_bytes(payload);tmp.replace(path)


def strict_global(rec):
    ratios={};zero=[]
    for name in ('membrane_J','bending_J','shell_J','middle_min','middle_max','exterior_min','exterior_max','interior_min','interior_max'):
        if name.endswith('_J'):
            low,high=(rec[k][name] for k in ('coarse','fine'))
        else:
            low,high=(rec[k]['extrema'][name]['strain'] for k in ('coarse','fine'))
        if high==0.:
            zero.append(dict(field=name,coarse=low,fine=high,absolute=abs(low-high)))
        else:
            ratios[name]=abs(low-high)/abs(high)
    failed=[k for k,v in ratios.items() if v>.02]
    grade='failed' if failed else 'undefined_zero_fine' if zero else 'passed'
    return grade,ratios,zero


def spectrum_label(row):
    s=row.get('stability_check') or {}
    if not s.get('converged'):
        return 'unresolved'
    value=s.get('least_ritz_curvature');tol=s.get('tolerance')
    if value is None or tol is None:
        return 'unresolved'
    if value>tol:
        return 'positive_at_reported_resolution'
    if value<-tol:
        return 'negative_at_reported_resolution'
    return 'neutral_or_unresolved'


def extrema(rows,key):
    pool=[r for r in rows if r[key] is not None]
    if not pool:
        return None
    def location(r):
        return [r['index'],r['theta_deg'],r['direction'],r[key],r['independent_producer_pass'],r['strict_global']]
    low=min(pool,key=lambda r:r[key]);high=max(pool,key=lambda r:r[key])
    return dict(min=location(low),max=location(high),max_abs=location(max(pool,key=lambda r:abs(r[key]))))


def balance(rows):
    sweep={}
    for left,right in zip(rows,rows[1:]):
        dw=math.radians(right['theta_deg']-left['theta_deg'])*(left['drive_torque_Nm']+right['drive_torque_Nm'])/2
        du=right['total_potential_J']-left['total_potential_J']
        rec=sweep.setdefault(right['direction'],dict(work=[],delta=[],max_abs_step_defect_J=0.))
        rec['work'].append(dw);rec['delta'].append(du)
        rec['max_abs_step_defect_J']=max(rec['max_abs_step_defect_J'],abs(dw-du))
    for value in sweep.values():
        value['work_J']=math.fsum(value.pop('work'));value['delta_potential_J']=math.fsum(value.pop('delta'))
        value['work_minus_delta_J']=value['work_J']-value['delta_potential_J']
    work=math.fsum(v['work_J'] for v in sweep.values());change=rows[-1]['total_potential_J']-rows[0]['total_potential_J']
    mid=len(rows)//2
    check(all(abs(rows[i]['theta_deg']-rows[-1-i]['theta_deg'])<1.e-9 for i in range(mid+1)),
          'Loaded angles are not a paired outgoing/return cycle')
    pair=[]
    for i in range(mid+1):
        l,r=rows[i],rows[len(rows)-1-i]
        width=.5*(rows[min(i+1,mid)]['theta_deg']-rows[max(i-1,0)]['theta_deg'])
        dm=l['drive_torque_Nm']-r['drive_torque_Nm']
        pair.append(dict(theta_deg=l['theta_deg'],out_index=l['index'],return_index=r['index'],
                    torque_difference_Nm=dm,work_contribution_J=math.radians(width)*dm,
                    both_original_independent=bool(l['independent_producer_pass'] and r['independent_producer_pass'])))
    pair_sum=math.fsum(p['work_contribution_J'] for p in pair)
    check(abs(pair_sum-work)<1.e-11*max(1.,abs(work)),'Paired torque work disagrees with the signed path integral')
    return dict(sweeps=sweep,work_J=work,delta_potential_J=change,work_minus_delta_J=work-change,
                paired_torque_contribution_sum_J=pair_sum,
                largest_absolute_paired_contributions=sorted(pair,key=lambda p:abs(p['work_contribution_J']),reverse=True)[:8])


def summarize(out):
    out=Path(out)
    state=out/'states.npz';cycfile=out/'cycle.json';reader=out/'readback.json.gz'
    data=json.loads(cycfile.read_bytes())
    with gzip.open(reader,'rt') as f:
        field=json.load(f)
    hcycle=sha(cycfile);hnpz=sha(state)
    check(field['cycle_sha256']==hcycle and field['state_archive_sha256']==hnpz and field.get('all_requested_fields_read') is True,
          'Independent readback is incomplete or points to different bytes')
    by={(r['group'],r['index']):r for r in field['records']}
    check(len(by)==len(field['records']),'Repeated readback identity')
    C0=data['natural_projected_C_mm']
    gate_details={};curve=[];releases=[]
    with np.load(state,allow_pickle=False) as archive:
        check(json.loads(archive['metadata'].item())==data,'Cycle and checkpoint metadata differ')
        for group,rows,xkey,dkey in (('loaded',data['states'],'x','d'),('release',data['releases'],'release_x','release_d')):
            xx,dd=archive[xkey],archive[dkey]
            check(len(rows)==len(xx)==len(dd),'Array cardinality differs')
            metrics=[];gap_names=Counter();zero_names=Counter();region_errors=Counter()
            for i,row in enumerate(rows):
                f=by[(group,i)];xh=raw(xx[i])
                check(xh==f['coefficient_raw_sha256'] and np.array_equal(dd[i],f['finger_travel_mm']),'Wrong independently read field')
                grade,ratios,zeros=strict_global(f)
                gap_names.update(k for k,v in ratios.items() if v>.02);zero_names.update(v['field'] for v in zeros)
                region_bad=[zone+'/'+k for zone,b in f['regional_comparison'].items() for k,test in b.items() if not test['passes']]
                region_errors.update(region_bad)
                fingers=row['fingers']
                rec=dict(group=group,index=i,from_index=row.get('from_index'),theta_deg=row['theta_deg'],
                    direction=row.get('direction') if group=='loaded' else row['release'],x_sha256=xh,
                    stationary=bool(row['stationary']),proper=bool(row['proper_pose']),grad_inf=row['grad_inf_scaled'],
                    producer_spectrum=row['stability_status'],ritz_resolution=spectrum_label(row),
                    independent_producer_pass=bool(f['passes_discrete_2pct']),strict_global=grade,
                    producer_regions_pass=not region_bad,strict_global_and_producer_regions=bool(grade=='passed' and not region_bad),
                    projected_C_mm=row['projected_C_mm'],C_over_C0=row['projected_C_mm']/C0,
                    amplitude_ratio=row['projected_amplitude_ratio'])
                for k in ('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','membrane_J','bending_J','contact_J',
                          'finger_J','total_potential_J','mid_min','mid_max','exterior_min','exterior_max','interior_min','interior_max','surface_abs'):
                    rec[k]=row[k]
                for k in ('membrane_J','bending_J','shell_J'):
                    rec['independent_fine_'+k]=f['fine'][k]
                for k in ('middle_min','middle_max','exterior_min','exterior_max','interior_min','interior_max'):
                    rec['independent_fine_'+k]=f['fine']['extrema'][k]['strain']
                rec['independent_fine_surface_abs']=max(abs(rec['independent_fine_'+k]) for k in
                    ('exterior_min','exterior_max','interior_min','interior_max'))
                for j,side in enumerate(('plus','minus')):
                    for key,short in (('outward_center_force_N','force_N'),('pressure_normal_force_N','pressure_N'),
                                     ('active_area_mm2','area_mm2'),('peak_overlap_mm','overlap_mm'),('center_travel_mm','travel_mm')):
                        rec[side+'_'+short]=fingers[j][key] if len(fingers)>j else None
                metrics.append(rec)
            gate_details[group]=dict(count=len(rows),native_stationary=sum(r['stationary'] for r in metrics),
                proper=sum(r['proper'] for r in metrics),producer_spectral_labels=dict(Counter(r['producer_spectrum'] for r in metrics)),
                least_Ritz_relative_to_reported_tolerance=dict(Counter(r['ritz_resolution'] for r in metrics)),
                independent_producer_pass=sum(r['independent_producer_pass'] for r in metrics),
                strict_global=dict(Counter(r['strict_global'] for r in metrics)),
                strict_global_and_producer_regions=sum(r['strict_global_and_producer_regions'] for r in metrics),
                strict_global_regions_and_native_stationary=sum(r['strict_global_and_producer_regions'] and r['stationary'] for r in metrics),
                strict_global_failures_by_field=dict(gap_names),zero_fine_denominators_by_field=dict(zero_names),
                original_regional_failures_by_field=dict(region_errors))
            if group=='loaded':
                curve=metrics
            else:
                releases=metrics
    check(len(by)==len(curve)+len(releases) and len(curve)==145,'Expected the complete 5-degree cycle and all released fields')
    work=balance(curve)
    for k in ('work_J','delta_potential_J','work_minus_delta_J'):
        check(np.isclose(work[k],data['external_work'][k],rtol=1.e-11,atol=1.e-13),'Stored and calculated work differ')
    fields=('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','plus_force_N','minus_force_N',
        'plus_pressure_N','minus_pressure_N','plus_area_mm2','minus_area_mm2','plus_overlap_mm','minus_overlap_mm',
        'plus_travel_mm','minus_travel_mm','membrane_J','bending_J','contact_J','finger_J','total_potential_J',
        'projected_C_mm','C_over_C0','amplitude_ratio','surface_abs','mid_min','mid_max','exterior_min','exterior_max',
        'interior_min','interior_max')
    report=dict(schema='q151-complete-held-compact-summary-v1',summarizer_sha256=sha(__file__),
        original_model_sources=data['model_source_sha256'],parameters=data['parameters'],
        source_sha256=dict(cycle=hcycle,states=hnpz,independent_readback=sha(reader)),C0_mm=C0,
        units=dict(energies='J',torques='Nm',forces='N',length='mm',strain='dimensionless',angle='degrees'),
        counts_and_gates=gate_details,extremum_tuple=['load index','angle deg','direction','signed value','original independent pass','strict global class'],
        loaded_extrema={k:extrema(curve,k) for k in fields},
        independent_fine_loaded_extrema={k:extrema(curve,k) for k in curve[0] if k.startswith('independent_fine_')},
        external_work=work,releases=releases,
        all_rows_stationary_strict_global_and_original_regions=bool(all(r['stationary'] and r['strict_global_and_producer_regions'] for r in curve+releases)),
        postprocessing_equilibrium_solves=0)
    import io
    buffer=io.StringIO(newline='')
    fields_csv=['group','index','from_index','theta_deg','direction','x_sha256','stationary','proper','grad_inf','producer_spectrum',
        'independent_producer_pass','strict_global','producer_regions_pass','drive_torque_Nm','upper_drive_torque_Nm',
        'lower_drive_torque_Nm','plus_force_N','minus_force_N','plus_travel_mm','minus_travel_mm','membrane_J','bending_J',
        'contact_J','finger_J','total_potential_J','C_over_C0','amplitude_ratio','surface_abs']
    writer=csv.DictWriter(buffer,fieldnames=fields_csv,extrasaction='ignore',lineterminator='\n')
    writer.writeheader();writer.writerows(curve+releases)
    csv_path=out/'contact_held_complete_curve_small.csv'
    publish(csv_path,buffer.getvalue())
    report['compact_csv_sha256']=sha(csv_path)
    json_path=out/'contact_held_complete_small.json'
    publish(json_path,json.dumps(report,allow_nan=False,indent=2)+'\n')
    return dict(json=json_path.name,json_sha256=sha(json_path),json_bytes=json_path.stat().st_size,
                csv=csv_path.name,csv_sha256=sha(csv_path),csv_bytes=csv_path.stat().st_size)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    print(json.dumps(summarize(parser.parse_args().out),sort_keys=True))
