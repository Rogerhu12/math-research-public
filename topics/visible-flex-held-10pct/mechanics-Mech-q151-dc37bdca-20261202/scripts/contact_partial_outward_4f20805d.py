"""Read the full outward leg of each saved fixed-gap L2 prefix without running a solver."""
import argparse
from pathlib import Path
import json

import numpy as np

from contact_observed_tables_4f20805d import BASE, checked, digest, emit_csv, emit_json, equivalent, source
from contact_compare_4f20805d import phase_key

L1 = {
    "contact-h060-fixed-free-L2": {
        "run_id": "46921753317",
        "case": "contact-h060-fixed-free-L1",
        "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
        "receipt_sha256": "9f5c8c7fc4d5b66e2488a811bee6af444a0b982e6422b38ac636c2dc4dbf18e4",
        "artifact": {
            "id": 15627858159,
            "advertised_zip_sha256": "70348308a9b5c5d74a4d16bb073f3ae476a55475383fb7ad1c674cdda885b625",
            "bytes": 204809
        }
    },
    "contact-h060-fixed-sync-L2": {
        "run_id": "46921753317",
        "case": "contact-h060-fixed-sync-L1",
        "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
        "receipt_sha256": "a0f20d8cf465a764a9b4d9b3d01f876b1972694cc5524f65ab94f3a5211dc2f4",
        "artifact": {
            "id": 15628726531,
            "advertised_zip_sha256": "f9493b5f8620060e648bbe40050710542d7d1bced823ebda88d7e31121ecbcb0",
            "bytes": 211349
        }
    }
}


def values(r):
    data={k:r[k] for k in ('membrane_J','bending_J')}
    data['shell_J']=r['total_J']
    for k in ('total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
              'projected_C_mm','projected_S_mm','projected_amplitude_ratio','radius_R2_ratio'):
        data[k]=r[k]
    data['max_surface_abs']=r['surface_abs']
    for i,label in enumerate(('plus','minus')):
        data[label+'_center_force_N']=r['fingers'][i]['outward_center_force_N']
    for i,label in enumerate(('plus','minus')):
        data[label+'_penetration_mm']=r['fingers'][i]['peak_overlap_mm']
    return data


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=BASE)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--verify-directory',type=Path)
    a=parser.parse_args()
    if a.verify_directory and a.out.resolve()==a.verify_directory.resolve():
        parser.error('Use a separate directory for the regenerated output')
    a.out.mkdir(parents=True,exist_ok=True)
    parent_file='parameters/contact_resume_parents_4f20805d.json'
    parents=json.loads((a.base/parent_file).read_bytes())
    result=dict(schema='q151-saved-fixed-L2-outward-only-v1',source_parent_manifest=parent_file,
        scope='Native saved outward sweeps at h=0.6 mm and fixed waist sphere centers.',cases=[])
    table=[]
    for case,coarse_spec in L1.items():
        parent=parents['parents'][case]
        path=a.base/parent['run_receipt_path']
        receipt=checked(path,parent['run_receipt_sha256'])
        if (receipt['case'],receipt['source_sha'],receipt['solver_step'],receipt['outputs'])!=(
                case,parents['source_commit'],'failure',parent['outputs']):
            raise ValueError('Original failed job identity differs')
        out=path.parent/'output'
        wrapper=checked(out/'contact_run.json',receipt['outputs']['contact_run.json']['sha256'])
        fine=checked(out/'cycle.json',receipt['outputs']['cycle.json']['sha256'])
        if (wrapper['stage'],wrapper['status'],len(fine['states']),len(fine['releases']))!=(
                'cycle','time budget exhausted',parent['loaded_count'],0):
            raise ValueError('Invalid saved prefix')
        coarse,_,coarse_meta=source(a.base,coarse_spec)
        native=receipt['outputs']
        meta=dict(run_id=parents['run_id'],case=case,source_commit=parents['source_commit'],
            receipt=parent['run_receipt_path'],receipt_sha256=parent['run_receipt_sha256'],
            cycle_sha256=native['cycle.json']['sha256'],states_npz_sha256=native['states.npz']['sha256'],
            readback_gzip_sha256=None,checks_observed=['official receipt','committed cycle JSON verified against its receipt'],
            artifact=dict(id=parent['artifact_id'],advertised_zip_sha256=parent['zip_sha256'],bytes=parent['artifact_bytes']))
        low=[r for r in coarse['states'] if r['direction']=='increasing']
        high=[r for r in fine['states'] if r['direction']=='increasing']
        if len(low)!=37 or len(high)!=73 or [phase_key(r) for r in low]!=[phase_key(r) for r in high[::2]]:
            raise ValueError('Incomplete or unmatched outward sweeps')
        x,y=list(map(values,low)),list(map(values,high))
        metrics={}
        for k in y[0]:
            av=np.array([r[k] for r in x])
            bv=np.array([r[k] for r in y])
            i,j=int(bv.argmin()),int(bv.argmax())
            delta=abs(av-bv[::2])
            n=int(delta.argmax())
            norm=max(abs(av).max(),abs(bv).max())
            metrics[k]=dict(L2_min=bv[i],L2_min_angle_deg=high[i]['theta_deg'],L2_max=bv[j],
                L2_max_angle_deg=high[j]['theta_deg'],L1_min=av.min(),L1_max=av.max(),
                L1_L2_common_max_abs=delta[n],common_worst_angle_deg=low[n]['theta_deg'],
                common_peak_normalized=delta[n]/norm if norm else 0.)
        result['cases'].append(dict(case=case,sources=dict(L1=coarse_meta,L2=meta),
            native_L2_outward_samples=len(high),L1_outward_common_samples=len(low),
            native_L2_outward_inconclusive_spectrum_indices=[r['index'] for r in high if not r['stability_check']['converged']],
            metrics=metrics))
        for r,v in zip(high,y):
            table.append(dict(source_run=parents['run_id'],case=case,source_commit=parents['source_commit'],
                cycle_sha256=meta['cycle_sha256'],index=r['index'],theta_deg=r['theta_deg'],**v,native_spectrum=r['stability_status']))
    stem='contact_fixed_partial_outward_4f20805d'
    csv_path=a.out/(stem+'.csv')
    emit_csv(csv_path,table)
    result['curve_csv']=dict(file=csv_path.name,bytes=csv_path.stat().st_size,sha256=digest(csv_path))
    emit_json(a.out/(stem+'.json'),result)
    if a.verify_directory:
        other=json.loads((a.verify_directory/(stem+'.json')).read_bytes())
        equivalent(result['cases'],other['cases'],stem+'/cases')
        print('Matched both published outward-sweep tables')


if __name__=='__main__':
    main()
