"""Read the signed K57 phase equilibrium, actual K49 transfer, and its three material rules."""
import argparse
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
RUN='47168598134'
CASE='H010-phase5-real-K57-restore-phase-chart-or-true-K41-seed'
SHA='718e570b9abdaf02315e702a1fdda1d46e35ec4816a021b9b440fbde75e8a7e1'


def checked(path,sha):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=sha:raise ValueError('Different input '+str(path))
    return json.loads(raw)


def receive(base):
    parent=base/'results/runs'/RUN/('extension-1-'+CASE)
    mf=checked(parent/'run.json',SHA);members=mf['outputs']
    if str(mf['run_id'])!=RUN or mf['case']!=CASE or mf['solver_step']!='success':raise ValueError('Different K57 producer')
    def source(name):return checked(parent/'output'/name,members[name]['sha256'])
    d=source('K57_result.json')
    chart=source('physical_phase_chart/selected.json')['selected']
    n='physical_phase_chart/normalization.npz'
    field=d['correction']
    if not (d['complete'] and d['status']=='evaluated' and d['route']=='direct_signed_K49_after_exact_transform_recovery' and
            d['h_mm']==.1 and d['M']==5 and d['degree']==5 and d['fixed_phase_spacing_deg']==1.875 and
            d['actual_seed_K']==d['comparison_K']==49 and d['target_K']==57 and
            d['comparison_K49_x_sha256']==d['seed_x_sha256'] and d['reported_K49_and_K57_share_actual_direct_parent'] and
            d['same_carrier_transform'] and d['original_native_samples_exact'] and
            d['selected_phase_Gauss_checks']['all_normalized_sources_resolved'] and
            all(d[k]['identified'] for k in ('target_native_rank','target_G3_rank','target_G3_half_rank')) and
            members[n]['sha256']==chart['payload_sha256'] and
            members[n]['npy_raw_payload_sha256']['transform.npy']==chart['change_of_coordinates_sha256'] and
            members[n]['npy_raw_payload_sha256']['raw_mask.npy']==chart['frequency_mask_sha256_complex'] and
            members[field['member']]['sha256']==field['npz_sha256'] and
            members[field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256']):
        raise ValueError('Field, gauge, phase coordinates or source order changed')
    metrics=['membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs',
        'maximum_surface_abs','C_mm','torque_Nm','S_constraint_reaction_N']
    for name in ('K49_to_K57','G3_to_G5','G5_to_half_step'):
        for k in metrics:
            entry=d[name]['observables'][k]
            fine,coarse=entry['fine'],entry['coarse']
            if fine==0 or entry['relative_to_abs_fine']!=abs(fine-coarse)/abs(fine) or entry['passes_fine_2pct']!=(entry['relative_to_abs_fine']<=.02):
                raise ValueError('Changed fine-denominator comparison '+name+'/'+k)
    read={}
    for k in ('G3','G5','G5_half'):
        o=d[k]
        if not (max(o['retained_K49_projected_inf'],o['projected_inf'])<=o['stationarity_gate'] and
                o['constraint_pose_pass'] and o['stationarity_pass'] and o['min_area_ratio']>0):
            raise ValueError('Invalid phase-only equilibrium '+k)
        read[k]={j:o[j] for j in metrics if j in o}
        read[k].update(maximum_surface_abs=max(o['quadrature_exterior_abs'],o['quadrature_interior_abs']),
            C_over_C0=o['C_over_C0'],projected_inf=o['projected_inf'],retained_K49_projected_inf=o['retained_K49_projected_inf'])
    comp={k:{m:v['relative_to_abs_fine'] for m,v in d[k]['observables'].items()} for k in ('K49_to_K57','G3_to_G5','G5_to_half_step')}
    return dict(producer=dict(run=RUN,case=CASE,job=144475539011,artifact=15768424788,archive_bytes=265368,
        archive_sha256='85b1893ce23f60cd2e2a2dda969114f717f3c077e4423b2abde530bcd0d53e40',revision=mf['source_sha'],
        script_sha256=mf['script_sha256'],manifest_sha256=SHA,result_sha256=members['K57_result.json']['sha256']),
        H150_h_mm=.1,angle_deg=5,M=5,phase_spacing_deg=1.875,route=d['route'],material_ring_q=chart['ring_q'],
        actual_seed_K49_x_sha256=d['seed_x_sha256'],actual_seed_npz_sha256=d['seed_npz_sha256'],
        retained_dimension=d['retained_K49_dimension'],added_meridian_dimension=d['added_to_K49'],
        original_native_material_samples_exact=d['original_native_samples_exact'],transfer_six_jet_relative=d['six_jet_relative'],
        actual_chart_file=n,chart_sha256=chart['payload_sha256'],transform_sha256=chart['change_of_coordinates_sha256'],
        raw_frequency_mask_sha256=chart['frequency_mask_sha256_complex'],source_K57_correction=field,
        new_state_three_rule_readouts=read,adjacent_relative_to_abs_fine=comp,
        K_axis_failed_quantities=[k for k in metrics if not d['K49_to_K57']['observables'][k]['passes_fine_2pct']],
        dual_radial_and_offset_all_stationary=d['source_stationarity_all_three'],
        source_G3_G5_all_primary_2pct=d['G3_to_G5']['all_primary_2pct'],
        source_G5_offset_all_primary_2pct=d['G5_to_half_step']['all_primary_2pct'],
        radial_space_qualified=d['radial_space_qualified'],complete_deformed_stability_measured=False,
        other_thicknesses_or_angles_assessed=False,checkpoint_binaries_reopened_by_receiver=False)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--base',type=Path,default=BASE)
    p.add_argument('--out',type=Path,default=BASE/'results/free_shell_H010_phase5_F1875_K57_actual_received_4f20805d.json')
    a=p.parse_args();a.out.write_text(json.dumps(receive(a.base),indent=2,ensure_ascii=False,allow_nan=False)+'\n')
