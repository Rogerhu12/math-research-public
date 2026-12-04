"""Receive the two actual H150/.1 3975-to-4239 same-source states and their physical gauge checks."""
import argparse
import hashlib
import json
from pathlib import Path


def signed(root, name, sha):
    raw=(root/name).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=sha:
        raise ValueError('Changed numerical receipt '+name)
    return json.loads(raw)


def receive(root, p):
    manifest=signed(root,'run.json',p['run_sha256'])
    if (str(manifest['run_id'])!=str(p['run']) or manifest['case']!=p['case'] or
        manifest['source_sha']!=p['source_sha'] or manifest['solver_step']!='success' or
        manifest['script_sha256']!=p['driver_sha256']):
        raise ValueError('Different numerical stage or producer')
    def doc(name):
        return signed(root/'output',name,manifest['outputs'][name]['sha256'])
    report=doc('summary.json');metric=doc('complete_gauge_metric.json');restore=doc('reference_recovery.json')
    if (report['original_source_count']!=2 or not report['all_requested_returned'] or
        report['contract']!=restore['physical_contract'] or restore['numerical_entry']!=p['driver_sha256'] or
        restore['original_producer']!=p['original_reference'] or
        metric['physical_reference_sha256']!=p['original_reference_matrix_sha256'] or
        metric['coordinates']!=4233 or metric['discarded_displacement_directions']!=0 or metric['eigenvalue_floor_used'] or
        metric['measured_whitening_identity_infinity_norm']>=1e-5 or metric['whitened_gauge_maximum']>=1e-8):
        raise ValueError('Incomplete physical reference recovery')
    rows=[]
    def projection(obs):
        return {k:obs[k] for k in ('complete_gradient_sha256','physical_gauge_residuals','projected_inf','projected_l2',
                                   'retained_3975_projected_inf','retained_3975_projected_l2')}
    for case,final in report['final'].items():
        d=doc(final['result']);initial=doc('points/'+case+'/initial.json')
        obs=d['source_G5_256']
        member=manifest['outputs'][final['field']['member']]
        if (member['sha256']!=final['field']['npz_sha256'] or member['npy_raw_payload_sha256']['x.npy']!=final['field']['x_sha256'] or
            manifest['outputs'][final['result']]['sha256']!=final['sha256'] or d['case']!=case or d['h_mm']!=.1 or d['actual_field']!=final['field'] or
            d['actual_field']==d['parent'] or d['deformed_stability_assessed'] or
            not all(d['complete_and_retained_stationarity'][k] for k in ('G3','G5_128','G5_256')) or
            not final['source_stationarity'] or len(obs['physical_gauge_residuals'])!=6 or
            not obs['constraint_pose_pass'] or not obs['stationarity_pass']):
            raise ValueError('Different actual field or unqualified source at '+case)
        source_comparisons={k:d[k] for k in ('G3_vs_G5_same_128','G5_128_vs_256')}
        failures={k:[n for n,v in g.items() if not v['pass_2pct']] for k,g in source_comparisons.items()}
        space=d['space_3975_to_4239_same_G5_256']
        failures['space']=[n for n,v in space.items() if not v['pass_2pct']]
        accepted={k:obs[k] for k in ('membrane_J','bending_J','total_J','C_mm','S_mm','C_reaction_N',
                                     'S_constraint_reaction_N','torque_Nm','B_registered_rms_mm','min_area_ratio')}
        accepted.update(d['G5_256_peaks_including_material_traces'])
        rows.append(dict(case=case, degree=d['control']['degree'], control=d['control'], iterations=final['field']['iteration'],
            field=final['field'], parent=d['parent'], parent_point_sha256=d['parent_point_sha256'],
            point_result=final['result'], result_sha256=final['sha256'], G5_256=accepted,
            initial_G3_projected=projection(initial['observables']),
            final_G5_256_projected=projection(obs), initial_new_space_pass=initial['qualifies_new_space'],
            complete_and_retained_stationarity=d['complete_and_retained_stationarity'],failures_by_axis=failures,
            same_source_space_difference=space, angular_comparison=source_comparisons['G5_128_vs_256'],
            G3_G5_comparison=source_comparisons['G3_vs_G5_same_128'],peak_scope=d['trace_origin']))
    return dict(registration=p, physical_contract=report['contract'], dimensions=[3975,4239],
                reference_recovery=restore,complete_physical_gauge=metric,rows=rows,
                independent_complete_material_phase_or_angular_displacement_order_assessed=False,
                deformed_stability_assessed=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path);parser.add_argument('plan',type=Path);parser.add_argument('dest',type=Path)
    a=parser.parse_args();p=json.loads(a.plan.read_bytes())
    a.dest.write_text(json.dumps(receive(a.base/p['directory'],p),indent=2,sort_keys=True,allow_nan=False)+'\n')
