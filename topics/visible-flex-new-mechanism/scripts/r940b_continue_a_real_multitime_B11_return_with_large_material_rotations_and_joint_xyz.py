"""Continue a returned B11 motion with a large material rotation and genuine joint Cartesian fields."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    DeformedSurface,witnessed_material_rotations,Labels,gather,key,reading,combined,merit,endpoint_shape)
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes,solve,speed
from r940b_three_physical_fibre_translations_of_true_material_constellations import Anchors,UnitSpeedBend
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,Rotor,SCIENCE,listify,measured)
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_simultaneous_cartesian_observations_at_several_true_times_on_one_measured_energy_orbit import JointPlanes
from r940b_free_first_geometric_speed_and_whole_body_physical_Dirichlet_scaling import TrueEnergy
from r940b_full_time_bounds_on_composed_multitime_rotations_and_the_actual_energy_scale import Orbit
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import SpatialWave
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import label
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK


def restore(quad,energy,energy_state,joint,joint_state):
    i=0;m=ReturnedModel(quad,energy,i);en=TrueEnergy(m)
    b=energy_state['branches'][i];first=returned_path(m,energy,i,b,en)
    current=next(x for x in joint_state['branches'] if x['index']==i)
    null=JointPlanes([],[],[])
    if not current['new_spatial']:return Orbit(first,[null],[(0.,.35)],0.,None,0.),current
    win=current['joint_windows'];ops=[]
    for k in range(len(win)):
        ops.append(JointPlanes(joint[f'accepted_joint_e_{i}_{k}'],joint[f'accepted_joint_h_{i}_{k}'],joint[f'accepted_joint_angles_{i}_{k}']))
    op=Rotor(joint[f'accepted_first_generator_{i}']) if f'accepted_first_generator_{i}' in joint else None
    p=Orbit(first,ops,win,current['joint_gain'],op,current['free_first_gain'],en if current['recomputed_whole_space_energy_scale'] else None)
    if current['extra_cartesian_field_after_that_scale']:
        p.wave=SpatialWave(joint[f'accepted_actual_cartesian_wave_times_{i}'],joint[f'accepted_actual_cartesian_wave_{i}'])
        p.wave_gain=current['accepted_nonorthogonal_field_gain']
    return p,current


def main(donor,previous,jointfolder,out):
    out.mkdir(parents=True,exist_ok=True)
    st=dict(parent_joint_run=46575635667,prior_energy_run=46561892234,branch_index=0,fixed_metric=ID,complete=False,
        accepted_spatial=0,accepted_material=0,axis_trials=[],joint_trials=[],full=[],pareto=[],
        continuous_metric_verified=False,continuous_material_verified=False,whole_reach_verified=False,unlabelled_congruence_gap_verified=False)
    data={};run_clock={}
    @checkpoint_io
    def save():
        st['science']=SCIENCE
        settled=sum(v['exclusive_ns'] for v in SCIENCE.values())
        frame=STACK[-1] if STACK else None
        running=max(0,perf_counter_ns()-run_clock['start']-frame[0]) if frame is not None and frame is run_clock.get('frame') else 0
        st.update(settled_exclusive_scientific_ns=settled,open_outer_exclusive_ns_at_checkpoint=running,exclusive_scientific_ns=settled+running)
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'swing.tmp.npz';np.savez_compressed(p,**data);p.replace(out/'large-material-and-cartesian-state.npz')
    try:
        ep,eb=source(previous,'two-unitary-exact-position-arcs.npz');jp,jb=source(jointfolder,'joint-material-time-xyz-rotations.npz')
        if (eb['complete'] or eb['fixed_metric']!=ID or eb['source_run']!=46551835164 or len(eb['branches'])!=1
            or not jb['complete'] or jb['fixed_metric']!=ID or int(jb['parent'])!=46561892234 or jb['continued_branch_indices']!=[0]):
            raise ValueError('wrong physical donors for the complete large material rotation')
        with np.load(ep,allow_pickle=False) as f:source_energy={k:f[k] for k in f.files}
        with np.load(jp,allow_pickle=False) as f:source_joint={k:f[k] for k in f.files}
        @measured('B11_actual_closed_material_swing_complete_joint_spatial_fitting_and_finite_geometry')
        def compute():
            run_clock.update(frame=STACK[-1],start=perf_counter_ns())
            w,_=actual(donor);fields=Fields();surface=DeformedSurface(w,fields,source_energy)
            path,current=restore(MomentProjection(w,source_energy),source_energy,eb,source_joint,jb)
            extra,pairs,aliases=gather(eb['branches'][0],current,jb)
            witnesses=witnessed_material_rotations(surface,path)
            extra=sorted(set(extra).union(key(v) for group in witnesses for v in group['source_material']))
            st['native_large_swing_witnesses']=witnesses;save()
            gs=[Labels(surface,fields,rule,extra,pairs,witnesses,budget) for rule,budget in (
                ((49,56,.343),590),((69,80,.192),None),((91,112,.716),None))]
            end_pair=[key(v) for _,v in jb['initial_D_witness']['sites']]
            for grid in gs:grid.large_pairs=[tuple(grid.index[v] for v in end_pair)]
            pts=np.vstack([g.Y[ConvexHull(g.Y[:,0]).vertices,0] for g in gs])
            D=max(float(jb['sampled_D']),float(diameter(pts)[0]))
            st.update(sampled_D=D,carried_distinct_material_pairs=len(pairs),welded_seam_aliases=aliases,original_material_labels=extra,
                inherited_spatial=int(current['new_spatial']),independent_rule_counts=[g.n for g in gs],fixed_initial_body=True)
            g=gs[0];carriers={}
            def specimen(g,t,j,axis,angle):
                if j not in carriers:return endpoint_shape(surface,g,path,t,axis,angle)
                op=carriers[j]
                base,inv=endpoint_shape(surface,g,path,t,(1.,0.,0.),0.)
                z,checks=op.apply(base,t,[g.index[key(v)] for v in op.labels])
                return z,dict(inv,physical_anchor_transport=checks,
                    actual_world_transport_max_position_change=float(np.max(np.linalg.norm(z[:,0]-base[:,0],axis=1))))
            end={}
            # Principal axes and genuinely off-axis turns can all transport labels across the curved seams.
            axes=((1.,0.,0.),(0.,1.,0.),(.45,.40,.80),(-.60,.65,.25))
            proposals=[(group['axis'],group['angle'],'true labeled anchor constellation') for group in witnesses]
            proposals.extend((axis,turn,'fixed off-axis and principal material turns') for axis in axes for turn in (-2.50,-1.25,.68,1.65,2.85))
            for axis,turn,kind in proposals:
                y,inv=endpoint_shape(surface,g,path,1.,axis,turn);m=reading(g,y,D,1.)
                i=len(st['axis_trials']);end[i]=y
                st['axis_trials'].append(dict(axis=axis,angle=turn,actual_endpoint=m,inverse=inv,seed_type=kind));save()
            pair=[key(v) for _,v in jb['initial_D_witness']['sites']]
            absolute=[(pair,'diameter contraction',width,c,None,None,slow)
                      for width,c,slow in ((.43,.30,False),(.82,.30,True),(.82,.38,False),(.43,.47,False))]
            if witnesses:
                mx=max(witnesses,key=lambda w:w['half_absolute_actual_chord_difference'])
                tags=[key(mx['source_material'][v]) for v in mx['signed_pair_indices']]
                if len(set(tags))==2:absolute.append((tags,'selected material chord',.82,None,mx['axis'],mx['angle'],False))
                strongest=max(witnesses,key=lambda w:min(w['equal_mass_both_parities']))
                absolute.append(([key(v) for v in strongest['source_material']],'selected true labelled constellation',.72,None,
                                 strongest['axis'],strongest['angle'],False))
            for tags,kind,width,c,ax,turn,slow in absolute:
                try:
                    op=Anchors(surface,path,tags,kind,width,c,ax,turn,slow);j=len(st['axis_trials'])
                    carriers[j]=op
                    y,inv=specimen(g,1.,j,(1.,0.,0.),0.);m=reading(g,y,D,1.)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    carriers.pop(len(st['axis_trials']),None)
                    st.setdefault('unusable_individual_transports',[]).append(dict(kind=kind,width=width,
                        contraction=c,error=type(exc).__name__+': '+str(exc)))
                    continue
                end[j]=y
                st['axis_trials'].append(dict(axis=(1.,0.,0.),angle=0.,actual_endpoint=m,inverse=inv,seed_type=kind,
                                              ambient_transport=op.info));save()
            for c,width,angular,hand,slow in ((.30,.11,0.,1,False),(.30,.17,.5*np.pi,-1,True),(.38,.15,.25*np.pi,1,False)):
                try:
                    op=UnitSpeedBend(surface,path,pair,c,width,angular,hand,slow);j=len(st['axis_trials'])
                    carriers[j]=op
                    y,inv=specimen(g,1.,j,(1.,0.,0.),0.);m=reading(g,y,D,1.)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    carriers.pop(len(st['axis_trials']),None)
                    st.setdefault('unusable_individual_transports',[]).append(dict(kind='unit-speed contracted material chord',
                        width=width,contraction=c,error=type(exc).__name__+': '+str(exc)))
                    continue
                end[j]=y
                st['axis_trials'].append(dict(axis=(1.,0.,0.),angle=0.,actual_endpoint=m,inverse=inv,
                                              seed_type=op.kind,ambient_transport=op.info));save()
            orders=[lambda i:-st['axis_trials'][i]['actual_endpoint']['material_lower'],
                lambda i:st['axis_trials'][i]['actual_endpoint']['eta']+8*max(0.,.3-st['axis_trials'][i]['actual_endpoint']['material_lower']/D),
                lambda i:st['axis_trials'][i]['actual_endpoint']['eta']+2*max(0.,.3-st['axis_trials'][i]['actual_endpoint']['material_lower']/D)]
            chosen=[]
            for f in orders:
                i=next(j for j in sorted(end,key=f) if j not in chosen);chosen.append(i)
            for collection in ([j for j in end if j not in carriers],
                               [j for j in carriers if carriers[j].kind=='diameter contraction'],
                               [j for j in carriers if carriers[j].kind=='unit-speed contracted material chord'],
                               [j for j in carriers if carriers[j].kind not in ('diameter contraction','unit-speed contracted material chord')]):
                if collection and not any(j in chosen for j in collection):
                    chosen.append(min(collection,key=lambda j:merit(combined([st['axis_trials'][j]['actual_endpoint']],D),D)))
            coarse={};coarse_phases={};fields0={};st['selected_material_seeds']=chosen;save()
            for j in chosen:
                rec=st['axis_trials'][j];axis=rec['axis'];angle=rec['angle'];times=(.20,.43,.68,.84,1.)
                samples=[];inverses=[];initial_rows=[];contact_rows=[]
                original={(i,k) for i,k,sg in g.carry}
                for t in times:
                    if t==1.:
                        y=end[j];inv=rec['inverse'];row=rec['actual_endpoint']
                    else:
                        y,inv=specimen(g,t,j,axis,angle);row=reading(g,y,D,t)
                    observed={(g.index[key(v['source'])],g.index[key(v['target'])])
                              for v in row['all_eight_ordered_and_signed_contact_extrema']}
                    contact_rows.append(sorted(original|observed));initial_rows.append(row)
                    samples.append((t,y));inverses.append(inv)
                b,models,info=solve(g.Y,g.h,g.sphere,samples,D,contact_rows)
                st.setdefault('fit',[]).append(dict(seed=j,projection=info,inverse_charts=inverses))
                data[f'centres_{j}']=b.centres
                inherited_mark=current.get('marked_noncongruence') or {}
                slow_allowed=j not in carriers or carriers[j].slow_start
                versions=[(co,detail,False) for co,detail in models]
                if slow_allowed and inherited_mark.get('strict_velocity') and models:
                    co,detail=models[-1]
                    versions.append((co,dict(detail,slow_release='extra path preserving the registered first marker variation'),True))
                for k,(co,detail,slow) in enumerate(versions):
                    data[f'coeff_{j}_{k}']=co;fields0[j,k]=(b,co,slow)
                    gains=(0.,.05,.25,.60,1.) if k==0 else (.05,.25,.60,1.)
                    for gain in gains:
                        rows=initial_rows if gain==0. else [reading(g,y+gain*((1.-(1.-speed(t))**8) if slow else 1.)*b.delta(t,co),D,t) for t,y in samples]
                        idx=(j,k,gain);z=combined(rows,D);coarse[idx]=z;coarse_phases[idx]=rows
                        st['joint_trials'].append(dict(index=idx,fit=detail,actual=z))
                save()
            # Distinguish descent from a feasible high-amplitude proposal on the original fixed material.
            shortlisted=[]
            for order in (lambda key:merit(coarse[key],D),
                          lambda key:coarse[key]['eta']+4*max(0.,coarse[key]['curvature']-1.)+18*max(0.,.3-coarse[key]['material_lower_over_sampled_D']),
                          lambda key:-coarse[key]['material_lower_over_sampled_D']+.4*max(0.,coarse[key]['curvature']-1.)):
                for candidate in sorted(coarse,key=order):
                    if candidate not in shortlisted:
                        shortlisted.append(candidate);break
            for collection in ([k for k in coarse if k[0] not in carriers],[k for k in coarse if k[0] in carriers]):
                if collection and not any(k in shortlisted for k in collection):
                    shortlisted.append(min(collection,key=lambda k:merit(coarse[k],D)))
            pure=[k for k in coarse if k[0] in carriers and k[2]==0. and coarse[k]['material_lower_over_sampled_D']>=.3]
            if pure and not any(k in pure for k in shortlisted):
                shortlisted.append(min(pure,key=lambda k:merit(coarse[k],D)))
            st['shortlist']=shortlisted;save()
            measures={k:list(coarse_phases[k]) for k in shortlisted}
            oldrows=[]
            for t in (.20,.43,.68,.84,1.):
                y,_=endpoint_shape(surface,g,path,t,(1.,0.,0.),0.)
                oldrows.append(reading(g,y,D,t))
            for g,nt in zip(gs[1:],(9,13),strict=True):
                local={};baseline=[]
                for t in np.linspace(0.,1.,nt):
                    t=float(t);base,_=endpoint_shape(surface,g,path,t,(1.,0.,0.),0.)
                    baseline.append(reading(g,base,D,t))
                    cache={}
                    for key0 in shortlisted:
                        j,k,gain=key0;rec=st['axis_trials'][j]
                        if j not in cache:cache[j]=specimen(g,t,j,rec['axis'],rec['angle'])
                        h,inv=cache[j];sp,co,slow=fields0[j,k]
                        if j not in local:local[j]=SpatialModes(g.sphere,sp.centres,sp.width,sp.degree)
                        amplitude=gain*((1.-(1.-speed(t))**8) if slow else 1.)
                        displacement=amplitude*local[j].delta(t,co);z=h+displacement
                        row=reading(g,z,D,t);row['actual_nonregistration_position_change']=float(np.max(np.linalg.norm(displacement[:,0],axis=1)));row['native_inverse_errors']=inv['position_and_two_jet_inverse_chart_errors']
                        if j in carriers:
                            row['actual_physical_anchor_checks_before_the_distributed_step']=inv.get('physical_anchor_transport')
                            row['actual_world_transport_max_position_change_before_extra_xyz']=inv['actual_world_transport_max_position_change']
                        measures[key0].append(row)
                    st['full']=[dict(index=kk,actual=vv) for kk,vv in measures.items()];save()
                oldrows.extend(baseline);st['inherited_new_rules']=oldrows;save()
            base=combined(oldrows,D);st['inherited_union']=base;best=None
            for key0,rows in measures.items():
                p=combined(rows,D)
                kept=p['curvature']<=max(1.,base['curvature'])+4.e-8 and p['ball']<=max(3.e-8,base['ball'])+2.e-10
                entry=dict(index=key0,union=p,kept_prior_sampled_geometry=bool(kept),
                           sampled_geometry_within_requested_bounds=bool(p['curvature']<=1. and p['ball']<=3.e-8),
                           original_merit=merit(p,D))
                j,k,gain=key0
                slow=fields0[j,k][2];mark=current.get('marked_noncongruence') or {}
                keeps_initial_image_variation=(j not in carriers or carriers[j].slow_start) and (gain==0. or slow)
                entry['retains_directed_marked_noncongruence_under_registered_embedding_hypotheses']=bool(
                    keeps_initial_image_variation and mark.get('strict_velocity'))
                entry['spatial_release_order_two_in_original_geometric_clock']=bool(slow)
                st['pareto'].append(entry)
                if kept and merit(p,D)<merit(base,D)-1.e-9 and (best is None or merit(p,D)<best[0]):best=(merit(p,D),key0)
            high=[r for r in st['pareto'] if r['union']['material_lower_over_sampled_D']>=.3 and r['sampled_geometry_within_requested_bounds']]
            if high:st['independent_large_amplitude_proposal']=min(high,key=lambda r:r['union']['eta'])
            all_large=[r for r in st['pareto'] if r['union']['material_lower_over_sampled_D']>=.3]
            if all_large:st['measured_large_amplitude_trial_and_its_actual_geometry']=min(all_large,key=lambda r:r['original_merit'])
            if all_large:
                seed=st['measured_large_amplitude_trial_and_its_actual_geometry'];j,k,gain=seed['index']
                st['recoverable_large_motion_restoration_seed']=dict(index=seed['index'],parent_joint_run=st['parent_joint_run'],
                    full_spatial_coefficients_key=f'coeff_{j}_{k}',spatial_kernel_centres_key=f'centres_{j}',
                    spatial_slow_release=fields0[j,k][2],
                    ambient_motion=carriers[j].info if j in carriers else None,original_material_turn=st['axis_trials'][j]['angle'],
                    actual_measured_union=seed['union'],requested_geometry_observed=seed['sampled_geometry_within_requested_bounds'],
                    retained_as_exploratory=not seed['sampled_geometry_within_requested_bounds'])
            if best is not None:
                j,k,gain=best[1]
                changed=max(r.get('actual_nonregistration_position_change',0.) for r in measures[best[1]])>0.
                st.update(accepted_spatial=int(changed or j in carriers),accepted_material=int(j not in carriers),chosen=dict(
                    physical_transport_record_in_axis_trials=(j if j in carriers else None),
                    index=best[1],axis=st['axis_trials'][j]['axis'],angle=st['axis_trials'][j]['angle'],
                    gain=gain,width=fields0[j,k][0].width,degree=fields0[j,k][0].degree,spatial_slow_release=fields0[j,k][2]))
            st['complete']=True
        compute()
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('parent_joint_run','complete','error','sampled_D','accepted_spatial',
            'accepted_material','inherited_union','pareto','independent_large_amplitude_proposal','measured_large_amplitude_trial_and_its_actual_geometry','chosen','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('donor','previous','joint','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();main(a.donor,a.previous,a.joint,a.out)
