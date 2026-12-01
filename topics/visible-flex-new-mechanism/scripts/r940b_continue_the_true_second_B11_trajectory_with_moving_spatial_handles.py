"""Integrate three moving spatial handles on the second B trajectory and restore a large labelled motion."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,SCIENCE,listify,measured)
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    DeformedSurface,Labels,gather,key,label,reading,combined,merit)
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import solve
from r940b_integrate_three_moving_spatial_frames_on_the_whole_closed_B11_body import MovingFrames
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK
from r940b_restore_the_second_stable_energy_trajectory_under_a_finite_unit_speed_chord_bend import MeasuredBody


def raw_labels(report):
    tags=set();pairs=set();aliases=[]
    for group in report['actual_previous_on_these_rules']+[report['actual_fine']]:
        for row in group['phase_rows']:
            tags.update((key(row['metric_label']),key(row['curvature_label'])))
            q=row['free_ball'];a=key(q['source']);b=key(q['target']);sg=int(q['sign']);tags.update((a,b))
            if a!=b:pairs.add((a,b,sg))
            else:aliases.append((q['source'],q['target'],sg))
    for a,b,sg in report['original_ordered_contacts']:
        a,b=key(a),key(b);tags.update((a,b))
        if a!=b:pairs.add((a,b,int(sg)))
    return tags,pairs,aliases


def chord_ball_projection(modes,co,current,pair,d0,D):
    # Among coefficient matrices with the requested terminal chord, this correction is orthogonal
    # in the Euclidean coefficient norm. Its direction and length can both change.
    ia,ib=pair
    row=modes.time_rows(1.)[ib,0]-modes.time_rows(1.)[ia,0]
    n2=float(row@row)
    if n2<1.e-16:return None,None
    delta=current[ib,0]-current[ia,0]
    trial=delta+row@co
    radius=d0-.602*D
    if radius<=0:return None,None
    length=float(np.linalg.norm(trial))
    target=trial if length<=radius else trial*(radius/length)
    value=co+row[:,None]*(target-trial)[None,:]/n2
    return value,dict(terminal_forward_chord_radius=radius,trial_before_projection=length,
                      unconstrained_terminal_direction=True,coefficient_step_after_projection=float(np.linalg.norm(value)))


def short(rows,D):
    return dict(union=combined(rows,D),per_phase=[dict(time=r['time'],eta=r['eta'],metric_label=r['metric_label'],
        curvature=r['curvature'],curvature_label=r['curvature_label'],ball=r['ball'],ordered=r['all_eight_ordered_and_signed_contact_extrema'],
        carried=r['original_ordered_contact'],material_lower=r['material_lower'],finite_upper_on_registration_labels=r['material_finite_upper'],
        actual_terminal_design_chord=r['single_chord_certificates'][-1],world=r['world']) for r in rows])


def main(donor,energy,previous,out):
    out.mkdir(parents=True,exist_ok=True)
    path,old=source(energy,'two-unitary-exact-position-arcs.npz')
    _,last=source(previous,'chord-constrained-restoration.npz')
    if (not last['complete'] or last['parent_run']!=46573662390 or last['branch_index']!=1 or last['accepted_physical_updates']!=0
        or old['fixed_metric']!=ID or not old['complete'] or old['branches'][1]['new_spatial']!=1):
        raise ValueError('the original accepted second trajectory and its failed large shape are both required')
    with np.load(path,allow_pickle=False) as z:data={k:z[k] for k in z.files}
    arr={};timer={}
    st=dict(input_run=46582365525,stable_spatial_input=46573662390,branch_index=1,fixed_metric=ID,
            previous_failed_seed_measures=last['final_union'],previous_failed_seed_ns=last['exclusive_scientific_ns'],
            true_world_family='Gaussian ODE with exact value, spin and zero Hessian at three distinct moving frames',
            finite_position_and_two_native_derivatives='one uniform classical RK4 map on every label at a given stage count',
            complete=False,accepted_physical=0,material=0,qualified=False,continuous_reach_verified=False,
            fixed_metric_convergence_verified=False,continuous_material_over_D_verified=False,proposals=[],stages=[])
    @checkpoint_io
    def save():
        frame=STACK[-1] if STACK else None
        ongoing=max(0,perf_counter_ns()-timer['start']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+ongoing
        st['science']=SCIENCE
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'state.tmp.npz';np.savez_compressed(p,**arr);p.replace(out/'gaussian-frame-trajectory.npz')

    @measured('R940B11_complete_three_dimensional_handle_flows_and_continuing_the_second_true_surface')
    def compute():
        timer.update(frame=STACK[-1],start=perf_counter_ns())
        world,_=actual(donor);f=Fields();s=DeformedSurface(world,f,data)
        model=ReturnedModel(MomentProjection(world,data),data,1)
        raw=old['branches'][1];path=returned_path(model,data,1,raw,TrueEnergy(model))
        body=MeasuredBody(s,path)
        tags,pcs,alias=raw_labels(last)
        more,original,seams=gather(raw,{'held_out':raw['held_out']},{'initial_D_witness':{'sites':[]}})
        pair=[key(q) for q in last['requested_two_material_labels']]
        tags=sorted(tags.union(more,pair));pcs=sorted(pcs.union(original))
        grids=[Labels(s,f,rule,tags,pcs,[],budget) for rule,budget in (
            ((39,56,.307),760),((59,80,.611),1400),((83,108,.307),None))]
        D=max(last['sampled_initial_D'],float(diameter(np.vstack([g.Y[ConvexHull(g.Y[:,0]).vertices,0] for g in grids]))[0]))
        for g in grids:g.large_pairs=[tuple(g.index[v] for v in pair)]
        g,h,fine=grids;times=((.20,.42,.63,.84,1.),(.11,.31,.51,.73,.91,1.),tuple(np.linspace(0.,1.,13)))
        def sample(g,times,op,updates):
            out=[]
            for t in times:
                y,info=body.measured(g,float(t),op,updates)
                v=reading(g,y,D,float(t));v['world']=info;out.append(v)
            return out
        st.update(sampled_D=D,actual_original_pair=pair,carried_material_points=tags,carried_ordered_pairs=pcs,
                  seam_aliases=alias+seams)
        base=[sample(grid,clock,None,[]) for grid,clock in zip(grids,times,strict=True)]
        original=combined(sum(base,[]),D);st['stable_on_new_rules']=[short(r,D) for r in base];save()
        # The middle frame is a genuine spatial control, independent of the point or material latitude reached there.
        designs=((.32,.20,.29,0.,1.28,0.),(.34,.26,-.30,.5*np.pi,-1.48,.34),
                 (.36,.22,.36,.25*np.pi,1.70,-.38),(.40,.24,-.24,.75*np.pi,-1.35,0.),
                 (.52,.30,.20,0.,.94,.42),(.68,.24,-.20,.5*np.pi,-.78,-.34),
                 (.80,.32,.15,.25*np.pi,.58,.52),(.91,.23,-.09,.75*np.pi,-.31,.62))
        offered=[]
        for i,v in enumerate(designs):
            rec=dict(index=i,parameters=v)
            try:
                op=MovingFrames(s,path,pair,*v,steps=10,slow=True)
                rows=sample(g,times[0],op,[]);res=combined(rows,D)
                rec.update(seed=op.info,observed=short(rows,D))
                offered.append((merit(res,D),i,op,rows))
            except (np.linalg.LinAlgError,ArithmeticError,ValueError) as e:rec['error']=str(e)
            st['proposals'].append(rec);save()
        if not offered:
            st.update(complete=True,reason='every moving-frame proposal was unresolved');return
        far=[a for a in offered if a[2].info['endpoint_displacement_lower_on_exact_flow']>=.3*D]
        tests=[min(far or offered,key=lambda x:x[0]),min(offered,key=lambda x:x[0])]
        unique={i:(i,op,rs) for _,i,op,rs in tests};candidates=[]
        for i,op,train in unique.values():
            valid=sample(h,times[1],op,[])
            st['proposals'][i]['second_grid']=short(valid,D);save()
            candidates.append((i,op,train,valid))
        winners=[]
        for i,op,train,valid in candidates:
            updates=[];branch=dict(seed=i,updates=0,rounds=[])
            st['stages'].append(branch)
            for it in range(3):
                yy=[(float(t),body.measured(g,float(t),op,updates)[0]) for t in times[0]]
                contacts=[]
                for r in train:
                    p0=set((a,b) for a,b,_ in g.carry)
                    p0.update((g.index[key(p['source'])],g.index[key(p['target'])]) for p in r['all_eight_ordered_and_signed_contact_extrema'])
                    contacts.append(sorted(p0))
                modes,dirs,meta=solve(g.Y,g.h,g.sphere,yy,D,contacts,degree=4+it,locked_pair=g.large_pairs[0],gauss_fit=True)
                extra=[]
                for co,d in dirs:
                    q,report=chord_ball_projection(modes,co,yy[-1][1],g.large_pairs[0],op.L0,D)
                    if q is not None and np.linalg.norm(q-co)>1.e-10:extra.append((q,dict(d,terminal_chord_ball_projection=report)))
                opts=dirs+extra;rec=dict(model=meta,trials=[]);branch['rounds'].append(rec)
                reference=merit(combined(train+valid,D),D);best=None
                for k,(co,info) in enumerate(opts):
                    for gain in (1.,.35,.10):
                        step=(modes.centres,modes.width,modes.degree,co,gain,False)
                        r=sample(g,times[0],op,updates+[step]);view=combined(r,D)
                        rec['trials'].append(dict(k=k,gain=gain,training=view))
                        if merit(view,D)>reference+.05:continue
                        v=sample(h,times[1],op,updates+[step]);view=combined(r+v,D);cost=merit(view,D)
                        rec['trials'][-1]['two_grids']=view
                        if cost<reference-1.e-9 and (best is None or cost<best[0]):best=(cost,step,k,info,r,v)
                if best is None:save();break
                _,step,idx,info,train,valid=best;updates.append(step)
                centres,width,degree,co,gain,_=step
                arr[f'centres_{i}_{it}']=centres;arr[f'coefficients_{i}_{it}']=co
                rec.update(chosen=idx,info=info,width=width,degree=degree,gain=gain)
                branch['updates']=len(updates);save()
            winners.append((merit(combined(train+valid,D),D),i,op,train,valid,updates))
        _,i,op,train,valid,updates=min(winners,key=lambda q:q[0])
        independent=sample(fine,times[2],op,updates);result=combined(train+valid+independent,D)
        audits=[]
        for r in independent:
            t=r['time'];idx={fine.index[key(r['metric_label'])],fine.index[key(r['curvature_label'])],*fine.large_pairs[0]}
            for p in r['all_eight_ordered_and_signed_contact_extrema']:idx.update((fine.index[key(p['source'])],fine.index[key(p['target'])]))
            idx=np.array(sorted(idx));Y=body.donor(fine,t)[idx]
            a=op.advance(Y,t,op.steps);b=op.advance(Y,t,2*op.steps)
            audits.append(dict(time=t,labels=[label(fine,k) for k in idx],
                position_tangent_Hessian_step_doubling=[float(np.max(abs(a[:,sl]-b[:,sl]))) for sl in (slice(0,1),slice(1,3),slice(3,6))]))
        ok=result['curvature']<=1. and result['ball']<=3.e-8
        st.update(complete=True,selected_seed=i,selected_source=op.info,selected_exploratory_steps=len(updates),
                  fine=short(independent,D),final_union=result,handle_integration_at_true_physically_extremal_labels=audits,
                  sampled_geometric_conditions=bool(ok),accepted_physical=int(ok and merit(result,D)<merit(original,D)),
                  numerical_RK_constituent_global_injectivity_verified=False,
                  flow_witness_requires_error_transfer_for_the_actual_whole_numerical_trajectory=True)
    try:compute()
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','selected_seed','selected_exploratory_steps',
            'accepted_physical','material','sampled_geometric_conditions','final_union','exclusive_scientific_ns')},default=listify,flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','previous','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.energy,a.previous,a.out)
