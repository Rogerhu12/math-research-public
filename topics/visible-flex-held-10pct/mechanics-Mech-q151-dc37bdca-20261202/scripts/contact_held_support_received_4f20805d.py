"""Compact the already computed 145-state held-hand reaction audit; no shell evaluation."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from types import SimpleNamespace
import tempfile

from amplitude_nested_spectrum_4f20805d import fetch_members

BASE=Path(__file__).resolve().parents[1]
PRODUCER='46953509948/1/yaw-h060-compliant-sync-L2/15683732224/0a04ce52f36a01898af28da01149edcfdf85e9d0e36c975f90b5ccc10121f793'
RECEIPT_SHA='2025c5c61ab0c7adc6e73c63df7425a5f15e43a9e507a48bd829b5aa3322f965'
SOURCE_SHA='ec322244797d24ce08ba07fecd62ff6b347c6af8'
AUDIT_SHA='c5ca462003dd2da235874475294e692d26466e39b003a0aedad06e8a2957ffc6'
FIELD_SHA='7cbc795eb7ec127d1271329d26556234085ec95db89146bd161216114d51cd6b'
WORKER_SHA='f78f635f9e6d832fe90153fa5446c7d06553c7309b6bb9653079c2b8fcf39ad5'

def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def vector(row,key,n):
    value=row[key]
    if len(value)!=n or not all(math.isfinite(float(x)) for x in value):
        raise ValueError('Invalid existing vector '+key)
    return [float(x) for x in value]

def store(path,body):
    path.write_text(json.dumps(body,indent=2,allow_nan=False)+'\n')

def compact(a):
    run,attempt,case,_,_=PRODUCER.split('/')
    receipt=a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)/'run.json'
    if sha(receipt)!=RECEIPT_SHA:
        raise ValueError('Different previously computed reaction receipt')
    official=json.loads(receipt.read_bytes())
    if official['source_sha']!=SOURCE_SHA or official['outputs']['yaw.json']['sha256']!=FIELD_SHA:
        raise ValueError('Different reaction producer')
    with tempfile.TemporaryDirectory(prefix='q151-held-support-') as name:
        root,identity=fetch_members(SimpleNamespace(base=a.base),PRODUCER,
                                    ['yaw.json','archive_audit.json'],Path(name))
        if sha(root/'yaw.json')!=FIELD_SHA or sha(root/'archive_audit.json')!=AUDIT_SHA:
            raise ValueError('Reaction archive member identity differs')
        data=json.loads((root/'yaw.json').read_bytes())
        audit=json.loads((root/'archive_audit.json').read_bytes())
    if audit['yaw_worker_sha256']!=WORKER_SHA or audit['yaw_result_sha256']!=FIELD_SHA:
        raise ValueError('Different virtual-work definition')
    if data['cycle_sha256']!=audit['original_cycle_sha256'] or data['states_sha256']!=audit['original_states_sha256']:
        raise ValueError('Reactions do not belong to the original cycle')
    rows=data['states']
    if len(rows)!=145 or [r['index'] for r in rows]!=list(range(145)):
        raise ValueError('Expected the existing full 145-state loading and unloading cycle')
    expected=[5.0*i for i in range(73)]+[355.0-5.0*i for i in range(72)]
    if any(abs(r['theta_deg']-t)>1.e-9 for r,t in zip(rows,expected)):
        raise ValueError('Different cycle angle ordering')
    lever=float(data['lever_mm'])
    if not math.isfinite(lever) or lever<=0:
        raise ValueError('Invalid existing tilt normalization')
    compact_rows=[]
    checks=[]
    max_scaled_difference=0.
    for row in rows:
        force=vector(row,'force_N',3)
        tilt=vector(row,'tilt_derivative_Nmm',2)
        scaled=vector(row,'scaled_gradient_N',5)
        eigen=vector(row,'translation_eigenvalues_N_per_mm',3)
        reference=force+[t/lever for t in tilt]
        max_scaled_difference=max(max_scaled_difference,max(abs(x-y) for x,y in zip(reference,scaled)))
        item=dict(index=row['index'],direction=row['direction'],theta_deg=row['theta_deg'],
                  potential_J=row['total_J'],
                  dU_dx_N=force[0],dU_dy_N=force[1],dU_dz_N=force[2],
                  force_norm_N=math.sqrt(sum(x*x for x in force)),
                  yaw_preserving_dU_dtilt1_Nm=tilt[0]/1000,
                  yaw_preserving_dU_dtilt2_Nm=tilt[1]/1000,
                  yaw_preserving_tilt_norm_Nm=math.hypot(*tilt)/1000,
                  scaled_pose_gradient_inf_N=max(map(abs,scaled)),
                  active_nodes=row['active_nodes'],
                  translation_lambda_min_N_per_mm=min(eigen),
                  duplicate_contact_energy_abs_Nmm=row['duplicate_contact_energy_abs_Nmm'],
                  duplicate_contact_force_error_N=row['duplicate_contact_force_error_N'])
        compact_rows.append(item)
        if 'five_eigenvalues_N_per_mm' in row:
            checks.append(dict(index=row['index'],direction=row['direction'],theta_deg=row['theta_deg'],
                eigenvalues_N_per_mm=row['five_eigenvalues_N_per_mm'],
                paired_energy_curvatures_N_per_mm=row['paired_energy_curvatures_N_per_mm'],
                halfstep_eigendirection_discrepancy_N_per_mm=row['halfstep_eigendirection_discrepancy_N_per_mm'],
                numeric_tolerance_N_per_mm=row['numeric_tolerance_N_per_mm'],
                negative_on_admissible_trial=row['negative_on_admissible_trial'],
                verification=row['verification']))
    if max_scaled_difference>1.e-10:
        raise ValueError('Saved scaled gradient does not match the five actual reactions')
    if [r['index'] for r in checks]!=[0,9,18,72]:
        raise ValueError('Unexpected subset of already computed curvature checks')
    a.out.mkdir(parents=True,exist_ok=True)
    csv_path=a.out/'held_support_cycle.csv'
    with csv_path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(compact_rows[0]))
        writer.writeheader()
        writer.writerows(compact_rows)
    peaks={}
    for key in ('force_norm_N','yaw_preserving_tilt_norm_Nm','scaled_pose_gradient_inf_N'):
        peaks[key]=max(compact_rows,key=lambda r:r[key])
    for key in ('dU_dx_N','dU_dy_N','dU_dz_N',
                'yaw_preserving_dU_dtilt1_Nm','yaw_preserving_dU_dtilt2_Nm'):
        peaks[key]=max(compact_rows,key=lambda r:abs(r[key]))
    payload=dict(schema='q151-held-hand-existing-reactions-v1',
        description='H150 h=0.6 mm compliant waist gap and synchronous lower yaw; existing L2 cycle',
        operation='Read existing virtual-work output only: zero new equilibria, integrations, or tangent evaluations',
        receipt_sha256=RECEIPT_SHA,source_commit=SOURCE_SHA,source=identity,
        archive_audit_sha256=AUDIT_SHA,yaw_result_sha256=FIELD_SHA,
        yaw_worker_sha256=WORKER_SHA,postprocessor_sha256=sha(Path(__file__)),
        original_cycle_sha256=data['cycle_sha256'],original_states_sha256=data['states_sha256'],
        physical_parameters={k:v for k,v in data['parameters'].items() if k not in ('cache','out','grid_dir')},
        pose_coordinates=data['pose_coordinates'],tilt_normalization_lever_mm=lever,
        reaction_convention='These are dU/dq. The external hand on the shell must apply +dU/dq to hold the pose; the shell on the hand has the opposite sign.',
        tilt_convention='The two generalized tilt moments preserve the prescribed projected upper yaw and compensate lower synchronous yaw. They are not the first two entries of the ordinary laboratory torque vector.',
        boundary_interpretation='Nonzero reactions are legitimate loads on the pinching hand when it holds mean position and tilt. They are residual forces if those five physical supports are released.',
        completion_scope='The source L2 cycle is not a spatially or angular-step-converged hand-play conclusion. The reactions inherit that limitation.',
        restricted_stability_scope='The four pose Hessians hold shape and finger travel fixed apart from the recorded synchronous-yaw compensation. Negative admissible curvature is an escape diagnostic; a positive restricted block is not a full coupled stability claim.',
        number_of_existing_states=145,number_of_existing_curvature_checks=len(checks),
        peaks=peaks,existing_curvature_checks=checks,
        maximum_scaled_gradient_reconstruction_error_N=max_scaled_difference,
        maximum_duplicate_contact_energy_error_Nmm=max(r['duplicate_contact_energy_abs_Nmm'] for r in compact_rows),
        maximum_duplicate_contact_force_error_N=max(r['duplicate_contact_force_error_N'] for r in compact_rows),
        outputs={csv_path.name:dict(bytes=csv_path.stat().st_size,sha256=sha(csv_path))})
    store(a.out/'held_support_summary.json',payload)
    for path in (csv_path,a.out/'held_support_summary.json'):
        if path.stat().st_size>=100000:
            raise ValueError('Compact reaction output exceeds small-text limit')
    print(json.dumps(dict(states=len(rows),force_peak_N=peaks['force_norm_N']['force_norm_N'],
        tilt_peak_Nm=peaks['yaw_preserving_tilt_norm_Nm']['yaw_preserving_tilt_norm_Nm'],
        csv_sha256=sha(csv_path)),allow_nan=False),flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=BASE)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    compact(a)

if __name__=='__main__':
    main()
