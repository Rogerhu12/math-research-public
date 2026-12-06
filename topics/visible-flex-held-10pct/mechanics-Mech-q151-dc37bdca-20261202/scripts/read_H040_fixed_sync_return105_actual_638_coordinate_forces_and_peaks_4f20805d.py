"""Recover the computed 638-coordinate return-105 equilibrium, its two pad forces and three actual surface peaks."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transfer

check=transfer.require
RESPONSE='actual_105_pressure_displacement_comparison.json'
PREFIX='peak_field/'
FACES=('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')
VALUES=('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
        'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')


def raw(values):
    return sha256(np.asarray(values,dtype='<f8').tobytes(order='C')).hexdigest()


def verify_change(data,before,after,near_zero=False):
    delta=abs(after-before)
    check(data['parent']==before and data['current']==after and data['absolute_difference']==delta,
          'Different measured comparison endpoints')
    ratio=None if after==0 or (near_zero and max(abs(before),abs(after))<1e-12) else delta/abs(after)
    expect=None if near_zero and max(abs(before),abs(after))<1e-12 else (ratio<=.02 if ratio is not None else delta==0)
    check(data['relative_to_current']==ratio and data['within_two_percent']==expect,'Different measured adjacent-level change')


def receive(p,z):
    check(len(z.namelist())==len(set(z.namelist())),'Duplicate original archive member')
    members={}
    def read(name):
        body=z.read(name)
        members[name]=dict(bytes=len(body),sha256=sha256(body).hexdigest())
        return body
    def signed(ref):
        return json.loads(transfer.original(transfer.BASE/ref[0],ref[1]))
    job=signed(p['original_job'])
    plan=signed(p['original_plan'])
    old=signed(plan['formal'])
    check(job['name']==p['case'] and job['script']==p['entry'][0].split('/')[-1] and
          job['args'][:4]==['--plan','{task}/'+p['original_plan'][0],'--plan-sha256',p['original_plan'][1]]
          and plan['operators'][p['entry'][0]]==p['entry'][1],'Different original 638-coordinate source request')
    transfer.original(transfer.BASE/p['entry'][0],p['entry'][1])
    r=json.loads(read(RESPONSE))
    t=json.loads(read(PREFIX+'terminal.json'))
    ptr=json.loads(read(PREFIX+'progress.json'))
    rings=json.loads(read('return105_two_ring_cartesian_observations.json'))
    path=PREFIX+t['endpoint']
    with np.load(BytesIO(read(path)),allow_pickle=False) as stored:
        x=stored['x'].copy();d=stored['d'].copy()
        meta=json.loads(stored['metadata'].item())
    check(old['origin']==ptr['origin']==meta['origin']==t['origin'] and t['origin']['index']==123 and
          abs(t['origin']['theta_deg']-105.)<1e-12 and t['origin']['direction']=='decreasing' and
          meta['rule']==ptr['rule']==r['source']=='g5t512' and r['allowed_dimensions']==[632,638] and
          r['physical_dimensions']==[639,645] and x.shape==(645,) and np.array_equal(d,np.zeros(2)) and t['full_allowed']==638 and
          t['stage']=='real source field' and r['stage']=='adjacent displacement space measured' and
          meta['observed']==ptr['observed']==t['final']==r['current'] and
          t['endpoint']==ptr['file'] and r['endpoint']==t['endpoint_sha256']==ptr['state_sha256']==members[path]['sha256'] and
          raw(x)==meta['x_sha256']==ptr['x_sha256']==t['final']['x_sha256'] and
          raw(d)==meta['d_sha256']==ptr['d_sha256']==t['final']['d_sha256'] and
          ptr['model_contract']==meta['model_contract'] and ptr['model_contract']['parent']==r['parent'] and
          r['parent']['endpoint']==old['current_endpoint'] and r['parent']['plan']==p['original_plan'][1]
          and r['original_response']==old['current_equilibrium'] and r['original_face']['envelope']==old['face_envelope']
          and r['original_face']['coordinates']==old['peak_material_positions'] and
          r['original_face']['grid']==r['current_face']['grid']==[48,512] and
          rings['original_endpoint']==old['current_endpoint'] and all(rings['checks'].values()),
          'Different measured constrained field, common grid or original pad-contact owner')
    sizes={'projected_total':638,'shell_gradient':645,'contact_gradient':645,'fixed_gap_travel':2,'contact_travel_gradient':2}
    check(set(t['gradient_arrays'])==set(sizes),'Different original reaction components')
    endpoint_norm=None
    for key,rec in t['gradient_arrays'].items():
        name=PREFIX+rec['path']
        with np.load(BytesIO(read(name)),allow_pickle=False) as stored:
            v=stored['values']
            check(rec['npz_sha256']==members[name]['sha256'] and list(v.shape)==rec['shape']==[sizes[key]]
                  and raw(v)==rec['raw_sha256'],'Changed original reaction '+key)
            if key=='projected_total':endpoint_norm=float(np.max(np.abs(v)))
    check(np.isclose(endpoint_norm,t['final']['projected_inf'],rtol=2e-7,atol=2e-8),'Different stored residual norm')
    check(r['current_family_fit']==t['hand']['fit'] and len(r['original_fingers'])==2 and
          r['current_fingers']==t['hand']['fingers'] and
          r['current_vectors']['x_sha256']==raw(x) and r['current_vectors']['d_sha256']==raw(d) and
          len(r['sites']['pressure_anchors'])==2 and len(r['new_projected_work'])==6,'Different pad fields or shape fits')
    for key in FACES:verify_change(r['comparison'][key],r['original_face']['envelope'][key],r['current_face']['envelope'][key])
    for key in VALUES:verify_change(r['comparison'][key],r['original_response'][key],r['current'][key],near_zero=key.endswith('_Nm'))
    for i in (0,1):verify_change(r['comparison']['finger_N'][i],r['original_response']['finger_N'][i],r['current']['finger_N'][i])
    return dict(archive=p['archive'],producer=p['original_plan'],members=members,origin=t['origin'],
        model_contract=ptr['model_contract'],operator=t['operator'],endpoint=r['endpoint'],x=raw(x),fixed_travel=raw(d),
        original_632_receipt=plan['formal'],physical_dimensions=r['physical_dimensions'],allowed_dimensions=r['allowed_dimensions'],
        source=r['source'],projected_inf=endpoint_norm,new_projected_work=r['new_projected_work'],natural_frame=r['natural_frame'],
        original=r['original_response'],current=r['current'],adjacent=r['comparison'],
        original_face=r['original_face'],current_face=r['current_face'],original_family_fit=r['original_family_fit'],
        current_family_fit=r['current_family_fit'],original_fingers=r['original_fingers'],current_fingers=r['current_fingers'],
        current_vectors=r['current_vectors'],source_and_face_grid=r['source_and_face_scope'],
        material_field_moved=r['material_field_moved'],maximum_native_position_change_mm=r['maximum_native_position_change_mm'],
        coordinate_change_l2=r['coordinate_change_l2'],ring_checks=rings['checks'],source_axes=t['source_axes'],
        new_source_integrations=0,new_equilibria=0,new_held_history_nodes=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    a=parser.parse_args()
    p=json.loads(transfer.original(a.plan,a.plan_sha256))
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        file=Path(folder)/'measured_638.zip'
        transfer.archive_download(p['archive'],file)
        with ZipFile(file) as z:result=receive(p,z)
    transfer.save(a.out/'received_H040_fixed_sync_return105_actual_pressure_space.json',result)
    print(json.dumps(dict(x=result['x'],residual=result['projected_inf'],finger_N=result['current']['finger_N'],
                          total_Nm=result['current']['drive_torque_Nm'],adjacent=result['adjacent'])))


if __name__=='__main__':main()
