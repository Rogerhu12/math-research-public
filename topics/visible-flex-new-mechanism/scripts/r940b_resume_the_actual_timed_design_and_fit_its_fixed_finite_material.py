"""Select and freeze one radial target from the actual persisted B design, then continue the same physical shell."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import Global,Material,Tables,mean_profile
from r940b_select_a_complete_positive_radial_metric_and_an_actual_spatial_shape import rules
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_frozen_radial_metric_intrinsic_curvature_and_joint_whole_Cartesian_jet_fits import characteristics
from r940b_fixed_selected_radial_metric_and_both_full_physical_wings import main as continue_fixed
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('B_real_partial_radial_profiles_smooth_positive_targets_and_full_released_operands')
def options(w,mat,co,groups):
    alt=mean_profile(w,mat,groups[:2]);D=np.diff(np.eye(mat.n),2,axis=0);I=np.eye(mat.n);out=[]
    for name,target in [('persisted',co),('true latitude mean',alt),('mean and persisted',.5*(alt+co))]:
        for lam in (0.,7.,90.):
            q=np.linalg.solve(I+lam*(D.T@D),target)
            for h in (1.,.70,.40,.20):
                x=q*h
                if mat.positive(x) and np.any(x):out.append((name,lam,h,x))
    return out


def main(source,out):
    f=next(source.rglob('r940b-released-radial-design-and-physical-state.npz'))
    old=json.loads(f.with_name('summary.json').read_text())
    if old['original_frozen_B']!=MATERIAL or old['parent_run']!=46438956185:raise ValueError('wrong seven-update spatial parent')
    w,arr=restore(f);mat=Material(arr['design_radial_edges']);start=arr['design_radial_controls'].copy()
    for i in range(len(old['rounds'])):
        j=str(i)
        if 'design_shape_edges_'+j in arr:
            sp=Global(arr['design_shape_edges_'+j],int(arr['design_shape_angular_'+j]))
            w=Applied(w,[Field(sp,arr['design_shape_co_'+j])],[1.])
    design=out/'design';design.mkdir(parents=True,exist_ok=True)
    st=dict(old);st.update(complete=False,continued_from_partial=True,previous_checkpoint_exclusive_ns=old['exclusive_scientific_ns'],
        prior_uncheckpointed_cost_unknown=True,original_old_material_retained=True,shortlist=[])
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        p=design/'summary.partial';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        p.replace(design/'summary.json');np.savez_compressed(design/f.name,**arr)
    try:
        gs=rules();ho=parent.Rule(89,211,.57).blocks;allg=gs+[ho];raw=simple(w,allg)
        phys=enlarged(w,raw,97);other=geometry_all_angles(w,raw);tables=Tables(w,mat,allg,[])
        baseline=tables.results(np.zeros_like(start));orig=max(x['eta'] for x in baseline[:-1])
        choices=options(w,mat,start,gs);rank=[];kinds={k for grid in allg for k,t,p,g in grid}
        for name,lam,scale,x in choices:
            rows=tables.results(x);objective=max(v['eta'] for v in rows[:-1])
            rec=dict(source=name,smoothing=lam,scale=scale,training_eta=objective,held_out=rows[-1])
            if not (objective<orig-.015 and rows[-1]['eta']<baseline[-1]['eta']-.015):continue
            cc=characteristics(mat,x,kinds,phys['sampled_D']);rec['target_characteristics']=cc
            st['shortlist'].append(rec)
            if cc['curvature_times_current_tau_squared']<1:rank.append((max(objective,rows[-1]['eta']),x,rows,rec))
        st.update(original_material_holdout=baseline[-1],final_geometry=phys,alternate_geometry=other)
        if not (rank and phys['passed'] and other['passed']):
            st.update(complete=True,accepted_new_target_for_separate_fixed_metric_followup=False,
                      selected_reason='no supported positive radial target earned the finite improvement and geometric conditions')
            return
        _,q,rows,rec=min(rank,key=lambda item:item[0]);arr['design_radial_controls']=q
        tag=hashlib.sha256(b'R940B-released-profile-v1\0'+MATERIAL.encode()+mat.edges.astype('<f8').tobytes()+q.astype('<f8').tobytes()).hexdigest()
        st.update(complete=True,accepted_new_target_for_separate_fixed_metric_followup=True,proposed_material_identity=tag,
                  candidate_material_holdout=rows[-1],final_training=rows[:-1],selected=rec)
        if not np.array_equal(q,start):st['accepted_design_updates']=list(old['accepted_design_updates'])+[dict(
            spatial=False,material=True,checkpoint_continuation=True,selection=rec['source'],smoothing=rec['smoothing'],scale=rec['scale'])]
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(design_complete=st['complete'],selected=st.get('proposed_material_identity'),
            accepted=st.get('accepted_design_updates'),original=st.get('original_material_holdout'),new=st.get('candidate_material_holdout'),
            exclusive_new_design_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False),flush=True)
    if st.get('accepted_new_target_for_separate_fixed_metric_followup'):
        SCIENCE.clear();continue_fixed(design,out/'fixed')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
