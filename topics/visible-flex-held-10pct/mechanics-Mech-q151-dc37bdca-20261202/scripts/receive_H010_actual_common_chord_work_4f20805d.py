"""Receive the measured fixed-azimuth chord work on two physical 0.1 mm shell states."""
import argparse
import hashlib
import json
import math
from pathlib import Path

def read(path, sha):
    buf=path.read_bytes()
    if hashlib.sha256(buf).hexdigest()!=sha:
        raise ValueError('Changed registered input '+str(path))
    return json.loads(buf)

def check(ok, message):
    if not ok:
        raise ValueError(message)

def receive(root, spec):
    run,attempt,case,_,_=spec['producer'].split('/')
    folder=root/'results'/'runs'/run/f'extension-{attempt}-{case}'
    manifest=read(folder/'run.json',spec['manifest_sha256'])
    check(str(manifest['run_id'])==run and manifest['attempt']==attempt and manifest['case']==case
          and manifest['source_sha']==spec['source_sha'] and manifest['solver_step']=='success'
          and manifest['job']['args'][7]==spec['plan_sha256'],'Different source manifest')
    doc=read(folder/'output/two_field_chord.json',manifest['outputs']['two_field_chord.json']['sha256'])
    ident=doc['identity']
    check(ident['plan']==spec['plan_sha256'] and ident['full_g']==spec['gradient_sha256']
          and [f['x_sha256'] for f in ident['fields']]==spec['field_sha256']
          and doc['tolerance_scale']==2.e-5 and doc['no_equilibrium_or_deformed_tangent'],
          'Different registered fields')
    for level,member,blocks in [('canonical_natural_chord','canonical_G3',328),
                                ('W2_natural_chord','W2_G3',654),('common_G5','common_G5',1110)]:
        receipt=doc['receipts'][level]
        check(receipt['blocks']==blocks and receipt['sha256']==manifest['outputs'][f'chord/{member}.npz']['sha256'],
              'Changed integrated chord action')
    rows=[]
    for i,(label,r) in enumerate(zip(('canonical_F5','W2_F1p875'),doc['fields'],strict=True)):
        check(r['source']==ident['sources'][i] and r['x']==spec['field_sha256'][i] and
              all(abs(v)<1e-10 for j,v in enumerate(r['controls']['actual_variation_pose_C_S']) if j!=6)
              and r['controls']['minimum_trial_C_mm']>0,'Different endpoint or control')
        signed=r['analytic_total_work_Nmm']
        error=r['fd_discrepancy_and_roundoff_Nmm']
        norm=r['natural_norm']
        bound=max(0.,(abs(signed)-error)/norm-r['reconciled_old_dual_l2_upper'])
        check(math.isclose(bound,r['diagnostic_new_direction_unit_work_lower'],rel_tol=1e-12) and
              math.isclose(signed,sum(r['analytic_membrane_bending_work_Nmm']),abs_tol=1e-16)
              and r['exceeds_original_stationarity_scale']==(bound>doc['tolerance_scale']),
              'Different first variation or residual scale')
        steps=[dict(fraction=t,membrane_change_J=em,bending_change_J=eb,total_change_J=em+eb,
                    minimum_area_ratio=area) for t,(em,eb),area in zip(r['chord_fractions'],
                    r['direct_membrane_bending_energy_changes_J'],r['minimum_trial_area_ratio'],strict=True)]
        check(min(s['minimum_area_ratio'] for s in steps)>0 and min(s['total_change_J'] for s in steps)<0
              and r['feasible_energy_decrease_measured'],'Missing measured finite feasible descent')
        rows.append(dict(space=label,x_sha256=r['x'],gradient_sha256=ident['full_g'][i],
                         source=r['source'],C_mm=r['controls']['cs'][0],S_mm=r['controls']['cs'][1],
                         G5_membrane_bending_J=r['G5_membrane_bending_J'],
                         signed_unit_chord_work=signed/norm,dual_lower_after_old_force_and_fd=bound,
                         old_residual_dual_upper=r['reconciled_old_dual_l2_upper'],
                         natural_chord_norm=norm,finite_difference_uncertainty_Nmm=error,
                         membrane_bending_work_Nmm=r['analytic_membrane_bending_work_Nmm'],steps=steps))
    return dict(producer=spec['producer'],manifest_sha256=spec['manifest_sha256'],source_sha=spec['source_sha'],
                original_result_sha256=manifest['outputs']['two_field_chord.json']['sha256'],
                h_mm=.1,phase_degrees=5.,wall_control='S fixed, C positive and free',engineering_gate=2e-5,
                endpoints=rows,largest_two_membrane_difference_spans=doc['membrane_difference_by_actual_source_span'][:2],
                measured_descent_at_both_endpoints=all(r['dual_lower_after_old_force_and_fd']>2.e-5 for r in rows),
                new_equilibrium_count=0)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--archive-root',type=Path)
    ap.add_argument('--out',type=Path)
    a=ap.parse_args()
    spec=json.loads((a.base/'parameters/receive_H010_actual_common_chord_work_4f20805d.json').read_bytes())
    result=receive(a.archive_root or a.base,spec)
    (a.out or a.base/spec['output']).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
