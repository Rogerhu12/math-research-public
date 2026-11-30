"""Freeze the selected three-component radial B target and fit physical spatial changes against that same field."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_select_a_complete_positive_radial_metric_and_an_actual_spatial_shape import rules,cut
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import Global,Material,Tables,read,latitude_diagnostics
from r940b_frozen_radial_metric_intrinsic_curvature_and_joint_whole_Cartesian_jet_fits import characteristics,fit,reference_check
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify


def main(src,out):
    f=next(src.rglob('r940b-released-radial-design-and-physical-state.npz'))
    rep=json.loads(f.with_name('summary.json').read_text())
    if not rep['complete'] or not rep['accepted_new_target_for_separate_fixed_metric_followup']:
        raise ValueError('no accepted frozen design target from the actual preceding run')
    w,a=restore(f);mat=Material(a['design_radial_edges']);co=a['design_radial_controls'].copy()
    tag=hashlib.sha256(b'R940B-released-profile-v1\0'+MATERIAL.encode()+mat.edges.astype('<f8').tobytes()+co.astype('<f8').tobytes()).hexdigest()
    if tag!=rep['proposed_material_identity']:raise ValueError('the full immutable target coefficients differ')
    for i in range(len(rep['rounds'])):
        j=str(i)
        if 'design_shape_edges_'+j in a:
            sp=Global(a['design_shape_edges_'+j],int(a['design_shape_angular_'+j]))
            w=Applied(w,[Field(sp,a['design_shape_co_'+j])],[1.])
    out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,parent_run=46443231206,fixed_material=tag,original_B=MATERIAL,
               design_updates=rep['accepted_design_updates'],accepted=[],rounds=[],continuous_isometry_verified=False)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(x['exclusive_ns'] for x in SCIENCE.values())
        p=out/'summary.partial';p.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        p.replace(out/'summary.json');np.savez_compressed(out/'r940b-frozen-selected-metric-and-whole-shape.npz',**a)
    try:
        gs=rules()+[parent.Rule(89,211,.57).blocks]
        raw=simple(w,gs);gg=enlarged(w,raw,97);gg2=geometry_all_angles(w,raw)
        rr=read(w,mat,co,gs)
        if abs(rr[-1]['eta']-rep['candidate_material_holdout']['eta'])>8e-8:raise ValueError('true selected state fails to replay')
        cc=characteristics(mat,co,{k for group in gs for k,t,p,g in group},gg['sampled_D'])
        err=reference_check(w,mat,co,gs)
        if not np.isfinite(err) or err>1e-8:raise ValueError('inconsistent true spectra in the two coordinate frames')
        state['initial']=dict(rows=rr,geometry=gg,alternate_geometry=gg2,material_characteristics=cc,frame_error=err);save()
        for it in range(4):
            edges=cut(20+3*it);count=13+2*it;sp=Global(edges,count)
            cs,record=fit(w,sp,mat,co,[gs[0],gs[1],gs[4],gs[5],gs[-1]],gg['sampled_D'],it)
            fields=[Field(sp,c) for c in cs];tables=Tables(w,mat,gs,fields)
            loop=dict(model=record,preview=[],full=[]);state['rounds'].append(loop)
            old=max(q['eta'] for q in rr);rank=[]
            for i,candidate in enumerate(fields):
                for scale in (1.,.51,.24,.11,.049,.020,.008,.003,-.027):
                    obs=tables.results(co,i,scale);e=max(r['eta'] for r in obs)
                    loop['preview'].append(dict(i=i,scale=scale,eta=e))
                    if e<old-max(3e-7,abs(scale)*2e-5):rank.append((e,i,scale,obs))
            winners=[]
            for e,i,scale,obs in sorted(rank,key=lambda v:v[0])[:10]:
                ww=Applied(w,[fields[i]],[scale]);phys=simple(ww,gs)
                g=enlarged(ww,phys,97);g2=geometry_all_angles(ww,phys)
                loop['full'].append(dict(i=i,scale=scale,eta=e,geometry=g,other=g2))
                if g['passed'] and g2['passed']:winners.append((e,i,scale,obs,g,ww));break
            if not winners:
                loop['exit']='no true physical update improved the new fixed target under both geometry rules';save();break
            e,i,h,rr,gg,w=winners[0];j=str(it)
            a['frozen_jet_edges_'+j]=edges;a['frozen_jet_count_'+j]=count;a['frozen_jet_co_'+j]=h*fields[i].co
            state['accepted'].append(dict(spatial=True,real_material_change=False,direction=i,gain=h,eta=e,geometry=gg));save()
        ho=parent.Rule(101,239,.62).blocks;hold=read(w,mat,co,[ho]);true=simple(w,gs+[ho]);ff=enlarged(w,true,107)
        state.update(complete=True,held_out=hold[0],held_out_geometry=ff,final=rr,
                     final_latitudes_239=latitude_diagnostics(w,ho),frozen_metric_controls_unchanged=np.array_equal(co,a['design_radial_controls']))
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],material=tag,
            target_curvature=state.get('initial',{}).get('material_characteristics'),final=state.get('final'),held_out=state.get('held_out'),
            geometry=state.get('held_out_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
