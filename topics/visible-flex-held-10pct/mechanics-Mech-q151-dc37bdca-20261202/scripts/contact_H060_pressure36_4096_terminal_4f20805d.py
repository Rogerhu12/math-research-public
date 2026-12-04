"""Reproduce the measured 4096-angle H.6 equilibrium and its independent 2048-angle read from the official archive."""
import argparse
import json
from pathlib import Path

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def received(q,archives):
    run,pack=archive(q,archives)
    with pack as z:
        name='footprint_angular_summary.json'
        s=json.loads(member(z,run,name));f=s['final']
        pt=json.loads(member(z,run,'progress.json'));sp=json.loads(member(z,run,'angular_spectrum.json'))['spectrum']
        loc=json.loads(member(z,run,'actual_contact_indentation.json'))
        state=raw_arrays(z,run,s['endpoint'])
        md=json.loads(state['metadata'].item());x,d=state['x'],state['d']
        c=pt['model_contract'];original=c
        while 'previous' in original:original=original['previous']
        check(s['stage']=='complete' and s['source_rule']==c['source']=='g5t4096' and
              run['script_sha256']==s['producer_sha256']==c['producer_sha256']==q['producer_sha256'] and
              s['plan_sha256']==q['plan_sha256'] and run['outputs'][name]['sha256']==q['summary_sha256'] and
              s['endpoint']==pt['file'] and md['model_contract']==c and md['observed']==f==pt['observed'] and
              x.shape==(4155,) and np.array_equal(d,np.zeros(2)) and raw(x)==f['x_sha256']==pt['x_sha256'] and
              raw(d)==f['d_sha256']==pt['d_sha256'] and pt['state_sha256']==run['outputs'][s['endpoint']]['sha256'],
              'Different measured coefficient state or G5 source owner')
        check((original['K'],original['M'],original['h'],original['contact'],original['theta'])==
              (24,28,.6,[96,3072,256.],80.) and len(original['local_basis'])==2 and
              s['new_displacement_columns']==0 and s['face_grid']==[96,512] and
              s['first_4096_on_signed_2048']['x_sha256']==s['original_2048']['x_sha256']!=raw(x),
              'Wrong material basis, actuator, contact law or predecessor')
        for k,shape in [('shell_gradient',(4155,)),('contact_gradient',(4155,)),('contact_travel_gradient',(2,)),('projected_total',(4149,))]:
            spec=s['terminal_arrays'][k];a=raw_arrays(z,run,spec['path'])['values']
            check(a.shape==shape and raw(a)==spec['raw_sha256'] and run['outputs'][spec['path']]['sha256']==spec['npz_sha256'],
                  'Different measured terminal derivative '+k)
            if k=='projected_total':check(np.isclose(max(abs(a)),f['projected_inf'],atol=1.e-12,rtol=0),'Terminal virtual work differs')
        h=s['spectrum_head'];ee=np.asarray(sp['sorted_eigenvalues']);ind=s['independent']['g5t2048']
        check(s['spectrum_sha256']==run['outputs']['angular_spectrum.json']['sha256'] and
              all(h[k]==sp[k] for k in h) and len(ee)==h['dimension']==4149 and (np.diff(ee)>=0).all()
              and ee[0]==h['active_side_lowest']>h['tolerance'] and h['classification']=='resolved_positive'
              and f['projected_inf']<=2.e-5 and f['proper_pose'] and f['constraint_residual']<1.e-7
              and ind['stationary'] and ind['observed']['projected_inf']<=2.e-5 and
              ind['observed']['x_sha256']==raw(x) and ind['observed']['d_sha256']==raw(d),
              'Different angular residual, held pose or loaded spectrum')
        check(run['outputs']['actual_contact_indentation.json']['sha256']==s['local_indentation_sha256']
              and loc['x_sha256']==raw(x) and loc['finger_travel_sha256']==raw(d),'Different local exterior skin field')
    return dict(schema='q151-received-H060-pressure36-angular-4096-v1',registration=q,
       archive_endpoint=dict(file=s['endpoint'],state_sha256=pt['state_sha256'],x_sha256=raw(x),d_sha256=raw(d)),
       registered_2048_parent=s['parent'],source_4096_initial_inf=s['first_4096_on_signed_2048']['projected_inf'],
       final_4096_inf=f['projected_inf'],same_field_2048_inf=ind['observed']['projected_inf'],
       physical_displacement_coordinates=len(x),allowed_displacements=len(ee),new_displacements=0,
       operator=dict(K=24,M=28,local_columns=36,controls=6,theta_deg=80.,finger_travel_mm=d.tolist(),
                     finger_grid=[96,3072],penalty_N_per_mm3=256.,pressure_patches=original['local_basis']),
       reported_state={k:f[k] for k in ('finger_N','finger_area_mm2','drive_torque_Nm','C_over_C0','projected_S_mm',
                     'amplitude_ratio','membrane_J','bending_J','shell_J','contact_J','total_potential_J')},
       fingers=s['hand'],local_indentations=[dict(available=r['available'],measurements=r.get('measurements')) for r in loc['fingers']],
       true_loaded_spectrum=h,full_derivatives=s['terminal_arrays'],
       stationary_source_2048_to_4096={k:s['stationary_2048_to_4096'][k] for k in ('membrane_J','bending_J',
            'total_potential_J','drive_torque_Nm','amplitude_ratio','finger_N_0','finger_N_1')},
       matched_surface_grid=s['face_grid'],surface_peak_changes={k:v for k,v in s['face_adjacent'].items() if k.endswith('strain')},
       peak_coordinates=s['peak_coordinates'],controlling_extrema=s['peak_locations']['controlling'],
       distances_to_nearest_pressure_peak_mm={k:min(v['current_midsurface_chord_to_pressure_peak_mm'].values())
                           for k,v in s['peak_locations']['signed_principal_extrema'].items()},
       prior_radial_scope=s['previous_radial_source_observation'],current_radial_scope=s['current_radial_scope'],
       current_independent_peak_grid_scope=s['face_read_source'],
       scope='The 2048 and 4096 angular equilibrium values and two projected residuals test the source angular rule on the existing displacement space. Each surface peak here uses the common 96 by 512 grid. Spatial convergence after adding the 36 contact-region shapes remains a separate comparison.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','archives','out'):parser.add_argument('--'+n,type=Path,required=True)
    a=parser.parse_args();save(a.out,received(json.loads(a.plan.read_bytes()),a.archives))

