"""Summarize the eleven separately corrected H.6 F15 source states after verifying their actual endpoint and derivative arrays."""
import argparse
import csv
import json
from pathlib import Path

from contact_F15_30deg_fine_4f20805d import check,digest,save
from contact_H060_source_progress_phase_parents_4f20805d import actual_fields
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_source_path_inputs_4f20805d import member


def receive(plan,folder):
    parents,fields,matrices=actual_fields(plan,folder)
    run,pack=branch_archive(plan['source_result'],folder);rows=[]
    with pack as z:
        s=json.loads(member(z,run,'three_fixture_summary.json'))
        for key,m in fields.items():
            prefix='fields/'+key+'/';t=json.loads(member(z,run,prefix+'terminal.json'));src=t['initial_G5'];f=t['final']
            axes=t['source_axes'];sp=t['spectrum_head'];surface=t['surface'];o=m['origin'];p=parents[m['fixture']]['parameters']
            check(m['original_status']==t['stage']=='complete measured source field' and
                  t['face_grid']==[48,512] and s['fields'][key]['final_summary_sha256']==run['outputs'][prefix+'terminal.json']['sha256']
                  and sp['dimension']==matrices['W_'+p['end']].shape[1]+(2 if p['gap']=='compliant' else 0),
                  'Different measured source endpoint or peak sampling')
            row=dict(field=key,index=o['index'],direction=o['direction'],angle_deg=o['theta_deg'],source_x=f['x_sha256'],source_d=f['d_sha256'],
                     raw_native_g5_projection_inf=src['projected_inf'],final_g5_projection_inf=f['projected_inf'],g3t512_projection_inf=axes['g3t512']['projected_inf'],
                     g5t256_projection_inf=axes['g5t256']['projected_inf'],allowed_dimension=sp['dimension'],spectrum_classification=sp['classification'],
                     lowest_loaded_curvature=sp['active_side_lowest'],membrane_J=f['membrane_J'],bending_J=f['bending_J'],contact_J=f['contact_J'],
                     finger_spring_J=f['finger_J'],total_potential_J=f['total_potential_J'],C_over_C0=f['C_over_C0'],amplitude_ratio=f['amplitude_ratio'],
                     torque_Nm=f['drive_torque_Nm'],upper_torque_Nm=f['upper_drive_torque_Nm'],lower_torque_Nm=f['lower_drive_torque_Nm'],
                     positive_finger_N=f['finger_N'][0],negative_finger_N=f['finger_N'][1],positive_travel_mm=f['finger_travel_mm'][0],negative_travel_mm=f['finger_travel_mm'][1],
                     middle_max_abs_strain=surface['middle_max_abs_strain'],exterior_max_abs_strain=surface['exterior_max_abs_strain'],
                     interior_max_abs_strain=surface['interior_max_abs_strain'],surface_most_tensile_strain=surface['surface_most_tensile_strain'],
                     surface_most_compressive_strain=surface['surface_most_compressive_strain'])
            rows.append(row)
    return dict(registration=plan['source_result'],measured=rows,source_grid='G5x512',common_peak_grid=[48,512],
                trial_space='K12/M8/F15 before the 12 direct material-phase directions',source_histories=len(rows),
                original_equilibria_with_independent_source_work_exceeding_2e_5=sum(r['raw_native_g5_projection_inf']>2.e-5 for r in rows),
                corrected_full_source_stationary=sum(r['final_g5_projection_inf']<=2.e-5 for r in rows),
                both_independent_source_stationary=sum(max(r['g3t512_projection_inf'],r['g5t256_projection_inf'])<=2.e-5 for r in rows),
                resolved_positive_full_spectra=sum(r['spectrum_classification']=='resolved_positive' for r in rows),
                scope='Eleven original peak and low-amplitude histories from three held fixtures. Each row retains its own corrected shape, two finger travels and original sequence index. The twelve extra material phases have not been included in these measurements.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path,required=True);p.add_argument('--plan-sha256',required=True)
    p.add_argument('--archives',type=Path,required=True);p.add_argument('--out-json',type=Path,required=True);p.add_argument('--out-csv',type=Path,required=True)
    a=p.parse_args();check(digest(a.plan)==a.plan_sha256,'Different H.6 actual field registration')
    result=receive(json.loads(a.plan.read_bytes()),a.archives);save(a.out_json,result)
    with a.out_csv.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(result['measured'][0]),lineterminator='\n');writer.writeheader();writer.writerows(result['measured'])
