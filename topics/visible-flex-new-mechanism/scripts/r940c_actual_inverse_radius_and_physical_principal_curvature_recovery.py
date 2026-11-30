"""Physically refine the five-update C sphere using its fixed spherical directions and exact affine radial cones."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940c_complete_meridian_tilt_rate_and_principal_curvature_intervals import Profile,ControlCircle
from r940c_real_tilt_rate_control_and_the_retained_noncircular_spatial_field import Distal
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import SurfaceSpace
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID
from r940c_fixed_metric_squared_distance_and_true_sphere_map_on_the_five_spatial_updates import (
    basis,rules,screening,SavedJets,fixed_support,error)
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import RadialDirection,diagnose
from r940c_elimination_of_the_radius_at_the_actual_spherical_directions import construct,diagnose_radii
from r940c_affine_physical_radius_at_a_fixed_spherical_map_and_its_finite_curvature_cones import DirectRadius,solve_cones
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import material_rule
from r940c_local_normal_curvature_radial_rescue_on_actual_shifted_material_labels import augment,neighborhood
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def restore(src):
    f=next(src.rglob('r940c-squared-distance-and-spherical-map-physical-state.npz'))
    p=json.loads(f.with_name('summary.json').read_text())
    if p['material']!=ID or not p['complete'] or p['accepted'] or p['parent_run']!=46443983025:
        raise ValueError('expected the unchanged actual five-update spherical-direction body')
    with np.load(f,allow_pickle=False) as z:a={k:z[k].copy() for k in z.files}
    w=ControlCircle(Profile(a['controlled_rate_cuts']),a['controlled_rate_coefficients'],int(a['controlled_center_cells']))
    sp=SurfaceSpace(a['retained_tilt_Cglobal_breaks_0'],int(a['retained_tilt_Cglobal_count_0']))
    lo,hi,d=a['distal_guide_parameters'];w=Applied(w,[Field(sp,a['retained_tilt_Cglobal_shape_0']),Distal(lo,hi)],[1.,d])
    for i in range(3):
        j=str(i);sp=SurfaceSpace(a['Cglobal_breaks_'+j],int(a['Cglobal_count_'+j]))
        w=Applied(w,[Field(sp,a['Cglobal_shape_'+j])],[1.])
    return w,a,p


class SavedSpace:
    def __init__(self,space,grids):
        self.base=space;self.size=space.size
        self.labels={(k,id(t),id(p)):(t,p) for group in grids for k,t,p,_ in group}
        self.cache={}
    def at(self,k,t,p):
        key=(k,id(t),id(p))
        if key not in self.labels:return self.base.at(k,t,p)
        if key not in self.cache:self.cache[key]=self.base.at(k,t,p)
        return self.cache[key]


def shape(world,sp,q,c,direct):
    return (DirectRadius if direct else RadialDirection)(world,sp,q,c)


@measured('true_metric_and_physical_curvature_screen_with_full_gain_backtracking')
def previews(base,sp,choices,c,small,full_tau,original,baseline_ratio):
    rank=[];table=[]
    for i,(co,model) in enumerate(choices):
        direct=model.get('affine_radius',False)
        for gain in (1.,.60,.32,.16,.08,.035,.015,.007,.003,.001,.0004):
            q=co.copy()
            if direct:q[:,0]*=gain
            else:q*=gain
            w=shape(base,sp,q,c,direct)
            try:row=simple(w,small)[0]
            except (ValueError,ArithmeticError) as exc:
                table.append(dict(direction=i,gain=gain,rejected=str(exc)));continue
            e,k=row['eta'],row['max_principal']*full_tau
            table.append(dict(direction=i,gain=gain,eta=e,curvature_at_previous_tau=k))
            need_repair=baseline_ratio>1.
            confirms=(k<baseline_ratio-.00006 and e<=original+.004) if need_repair else (e<original-.00000004 and k<1.001)
            if np.isfinite([e,k]).all() and confirms:
                rank.append(((max(0.,k-.998)+.28*e) if need_repair else e,i,gain,q))
    return rank,table


def main(src,out):
    out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,material=ID,parent_run=46449482980,spatial_parent_count=5,parent_maps=0,rounds=[],accepted=[],
               continuous_reach_verified=False,continuous_metric_verified=False);arr={}
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        f=out/'summary.partial';f.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        f.replace(out/'summary.json');np.savez_compressed(out/'r940c-spherical-direction-inverse-radius-and-physical-cones.npz',**arr)
    try:
        w,arr,parent=restore(src);c=np.asarray(parent['selected_center'])
        gs=rules()+[material_rule(97,227,.47)];w=SavedJets(w,gs)
        # The actual body and all these observations were retained by the public parent run.
        rr=parent['final']+[parent['held_out']];geom=parent['held_out_geometry'];ds=parent['fixed_g_scalar_final']
        ds=ds+diagnose(w,[gs[-1]],c,geom['tau'])
        state['previous_direction_checks_and_exit']=[dict(checks=r['direction_checks'],exit=r.get('exit'),
            preview_count=len(r['previews']),actual_trial_count=len(r['trials'])) for r in parent['rounds']]
        state['initial']=dict(rows=rr,geometry=geom,direction_radii=diagnose_radii(w,[gs[1],gs[5],gs[-1]],c));save()
        for it in range(4):
            sm=screening(gs,rr,ds)
            nb,seed_peaks=neighborhood(w,sm[0],geom['tau'])
            if nb:
                # Within each trial retain every original and newly discovered material label.
                sm=[sm[0]+nb]
            baseline=simple(w,sm);full=gs+sm;fullrows=rr+baseline
            geom=observe(w,fullrows,103);old=error(fullrows)
            base=SavedJets(w,full);original_space,cuts,count=basis(it)
            raw,local_records,local_fields=augment(base,original_space,sm[0],c,geom['tau'])
            sp=SavedSpace(raw,sm)
            fitgroups=[gs[0],gs[1],gs[5],gs[7],sm[0]]
            choices,model=construct(base,sp,fitgroups,c)
            ang=[np.zeros((sp.size,3))]
            if choices:
                others=[co[:,1:] for co,info in choices if info['angular_profile']>0]
                if others:ang.append(.45*others[0])
            records=[]
            for v in ang:
                pp,info=solve_cones(base,sp,fitgroups,c,v,old,geom['tau']);choices+=pp;records.append(info)
            choices.extend(local_fields)
            rd=dict(zero_step_expanded=baseline,zero_step_geometry=geom,seed_peaks=seed_peaks,local_records=local_records,
                    elimination_model=model,affine_cones=records,actual=[],direction_count=len(choices))
            state['rounds'].append(rd);save()
            rank,rd['previews']=previews(base,sp,choices,c,sm,geom['tau'],old,geom['curvature_ratio'])
            # Include the best candidate per independent physical direction before taking further gains from that direction.
            rank.sort(key=lambda a:a[0]);selected=[];seen=set()
            for row in rank:
                if row[1] not in seen:selected.append(row);seen.add(row[1])
            chosen={(r[1],r[2]) for r in selected};selected.extend(r for r in rank if (r[1],r[2]) not in chosen)
            winners=[]
            for _,i,gain,q in selected[:24]:
                srcinfo=choices[i][1];direct=srcinfo.get('affine_radius',False)
                ww=shape(base,sp,q,c,direct);rows=simple(ww,full);er=error(rows)
                trial=dict(direction=i,gain=gain,affine_radius=direct,model=srcinfo,eta=er);rd['actual'].append(trial)
                if geom['finite_pass'] and er>=old-max(1.e-7,2.e-5*gain):continue
                if er>old+.004:continue
                gg=observe(ww,rows,103);su=fixed_support(ww,[gs[0],gs[5],sm[0],gs[9]],c)
                trial.update(geometry=gg,support=su)
                if not (gg['grip_pass'] and gg['held_fraction']>=.30 and gg['partner_margin']>=0 and su['minimum']>gg['tau']):continue
                if gg['ball_defect']>max(2e-8,geom['ball_defect']+2e-9):continue
                ok=gg['finite_pass'] or (not geom['finite_pass'] and gg['curvature_ratio']<geom['curvature_ratio']-.00008)
                if ok:winners.append((not gg['finite_pass'],max(0.,gg['curvature_ratio']-.998)+.28*er,q,gg,rows,trial))
            if not winners:
                rd['exit']='no true joint, radial or local curvature-recovery step passed the measured comparison';gs=full;rr=fullrows;save();break
            _,_,q,geom,rr,tr=min(winners,key=lambda a:a[:2]);key=str(it);direct=tr['affine_radius']
            gs=full;w=shape(w,raw,q,c,direct);ds=diagnose(w,gs,c,geom['tau'])
            arr['local_parts_'+key]=np.asarray([z[0] for z in local_records],dtype='U16')
            arr['local_parameters_'+key]=np.asarray([z[1:] for z in local_records],dtype=float).reshape(-1,7)
            arr['eliminated_radius_edges_'+key]=cuts;arr['eliminated_radius_count_'+key]=count
            arr['eliminated_radius_controls_'+key]=q;arr['eliminated_radius_direct_'+key]=int(direct)
            arr['eliminated_radius_center_'+key]=c
            state['accepted'].append(dict(physical=True,material_map=False,trial=tr));save()
        h=simple(w,[material_rule(113,251,.54)]);ff=observe(w,rr+h,111)
        state.update(complete=True,final=rr,held_out=h[0],held_out_geometry=ff,
                     final_radius_field=diagnose_radii(w,[gs[1],gs[5],gs[-1]],c))
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
            old_direction_checks=state.get('previous_direction_checks_and_exit'),
            actual_zero_step_neighborhoods=[v['zero_step_expanded'] for v in state['rounds']],
            actual_zero_step_geometries=[v['zero_step_geometry'] for v in state['rounds']],
            round_coverage=[dict(previews=len(v.get('previews',[])),full_trials=len(v['actual']),exit=v.get('exit')) for v in state['rounds']],final=state.get('final'),
            held_out=state.get('held_out'),geometry=state.get('held_out_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
