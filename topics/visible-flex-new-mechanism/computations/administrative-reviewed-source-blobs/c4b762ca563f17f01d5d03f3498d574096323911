"""A closed B0 sphere fitted to actual scale-and-phase reconstructions, retained ordered contacts and both directions of labelled motion."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns

import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_global_positions_after_the_measured_osculating_cylinder_trials import read
from r940b_material_window_normal_rotations_and_known_conformal_six_jet_comparison import conformal_identity
from r940b_one_cartesian_trajectory_for_the_positive_scale_and_a_measured_spatial_rotation import quadrature,Projection
from r940b_spatial_rotation_and_normal_targets_from_both_returned_sphere_trajectories import modes
from r940b_reachable_terminal_covariance_of_a_reverse_material_load_on_a_shared_spatial_field import compensate
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import support
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)


STATES=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords','fermi')
ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def mix(y,z,amount):
    if amount==0.:return y
    if amount==1.:return z
    return (1.-amount)*y+amount*z


def main(paths,original_run,out):
    out.mkdir(parents=True,exist_ok=True);counters={};arrays={}
    st=dict(source_run=original_run,complete=False,qualified=False,new_physical=0,new_material=0,actual_scalar_sphere_verified=False,
        whole_reach_verified=False,continuous_same_metric_verified=False,unlabelled_gap_verified=False,
        candidate_models=[],actual_full_observations=[],independent=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        plus=max(0,perf_counter_ns()-counters['start']-fr[0]) if fr is not None and fr is counters.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+plus)
        z=out/'working.json';z.write_text(json.dumps(st,separators=(',',':'),allow_nan=False,default=listify)+'\n');z.replace(out/'summary.json')
        z=out/'working.npz';np.savez_compressed(z,**arrays);z.replace(out/'normal-scale-and-phase-five-jet-spatial-position.npz')
    @measured('R940B0_complete_physical_position_from_two_whole_sphere_rotation_scales_and_free_material_normal_sheets')
    def run():
        counters.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,donors,tags,pairs=read(paths)
        # Each original fixed donor and the wide body share the same actual F0 and no new material map is introduced.
        orig=[key(p) for p in old['material_pair']];old_D=[key(p) for p in old['new_diameter_pair']]
        rules=((64,97,.273),(86,131,.397),(113,167,.463));budgets=(1000,1550,None)
        tags=sorted(set(tags)|set(orig)|set(old_D))
        def make():
            return [Labels(shell,f,r,tags,pairs,lb['native_large_swing_witnesses'],n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();corners=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        labels=[key(label(g,int(i))) for g,inds in zip(grids,corners,strict=True) for i in inds]
        local,ij=diameter(np.vstack([g.Y[q,0] for g,q in zip(grids,corners,strict=True)]));dp=[labels[int(i)] for i in ij]
        D=max(float(local),float(old['sampled_D']));tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for gg in grids:gg.large_pairs=[tuple(gg.index[i] for i in ps) for ps in (orig,old_D,dp)]
        times=[sorted(set(t)|set(ex)) for t,ex in zip(old['clocks'],((0.,.609,.641,.893,1.),(.615,.659),(.585,.629,.673,.811)),strict=True)]
        st.update(parent_new_physical=old['new_physical'],parent_ns=old['exclusive_scientific_ns'],parent_selected=old.get('accepted'),
            parent_large=old.get('independent_large'),sampled_D=D,new_diameter_pair=dp,material_pair=orig,
            carried_labels=tags,carried_pairs=pairs,clocks=times)
        arrays0={}
        def donors_at(grid,t):
            if (grid,t) not in arrays0:arrays0[grid,t]=tuple(s.at(grid,t) for s in donors)
            return arrays0[grid,t]
        def views(grid,clocks,model=None,q=None,fraction=0.):
            result=[]
            if model is not None and grid not in FIELDS:FIELDS[grid]=model.field(grid.sphere)
            for t in clocks:
                y=mix(*donors_at(grid,t),fraction)
                if q is not None:y=model.apply(y,FIELDS[grid],t,q)
                result.append(reading(grid,y,D,t))
            return result
        FIELDS={};base=[views(gg,tt) for gg,tt in zip(grids,times,strict=True)]
        previous=combined(sum(base,[]),D);st.update(actual_selected=previous,selected_observations=[compact(r,D) for r in base]);save()
        # Use a positive native material quadrature only for the scale and position equations. Neither mandatory
        # point clusters nor the reduced validation sample receive extra area mass in those equations.
        qlabs,wt=quadrature(4,23,.31);witnesses=lb['native_large_swing_witnesses']
        needed=sorted(set(qlabs)|{key(v) for w in witnesses for v in w['source_material']})
        quad=Labels(shell,f,(3,5,.61),needed,[],witnesses,1);iq=np.array([quad.index[p] for p in qlabs],int)
        problem=Projection(quad.Y[iq],quad.sphere[iq],wt,D);model=problem.model
        st.update(native_quadrature_labels=len(iq),quadrature_area=float(problem.area.sum()),cartesian_model=model.spec(),
                  conformal_test_on_original_six_jets=conformal_identity(problem.x,D))
        clocks=(.18,.36,.57,.625,.643,.79,.90,1.)
        snapshots=[tuple(y[iq] for y in donors_at(quad,t)) for t in clocks]
        eta=float(np.clip(.80*previous['eta'],1.e-6,.28))
        offerings,log=modes(problem,snapshots,clocks,quad.orientation[iq],eta,qlabs)
        st.update(quadrature_times=clocks,actual_normal_and_scalar_fields=log);save()
        focus=set(sum((list(p) for p in g.large_pairs),[]));pairs_ix={(i,j) for i,j,s in g.carry if i!=j}
        for row in base[0]:
            focus.update(g.index[key(row[k])] for k in ('curvature_label','metric_label'))
            for hit in row['all_eight_ordered_and_signed_contact_extrema']:
                i,j=g.index[key(hit['source'])],g.index[key(hit['target'])]
                if i!=j:pairs_ix.add((i,j))
        pairs_ix|={(j,i) for i,j in pairs_ix}
        for i,j in pairs_ix:focus.update((i,j))
        ids=np.unique(np.r_[np.linspace(0,g.n-1,200,dtype=int),list(focus)]).astype(int)
        ind={int(i):j for j,i in enumerate(ids)}
        both=np.asarray([(ind[i],ind[j]) for i,j in sorted(pairs_ix)],int).reshape(-1,2)
        t0=sorted(set((0.,.18,.36,.57,.625,.643,.79,.90,1.))|{row['time'] for row in sorted(base[0],key=lambda z:-z['curvature'])[:3]})
        xy=[tuple(y[ids] for y in donors_at(g,t)) for t in t0];x0=g.Y[ids,0]
        sample=Sample([p[0] for p in xy],t0,g.h[ids],D,both,xy[-1][1])
        st.update(local_time_labels=t0,local_material_labels=[label(g,int(i)) for i in ids],actual_terminal_supports=sample.force_reports)
        F=model.field(g.sphere[ids]);K=model.at_time(F,1.)[:,0];pilots=[]
        for bi,(fraction,source,step,mass) in enumerate(offerings):
            ys=[mix(y,z,fraction) for y,z in xy];rows=dict(id=bi,baseline=fraction,source=source,trials=[])
            st['candidate_models'].append(rows)
            variants=[('free',step)]
            # Compensate only two actual right hand sides per physical position fit, keeping the original free option.
            for reverse,w in sample.forces['wide']:
                z=ys[-1][:,0];v=support(w,z,x0)[0] if reverse else support(w,x0,z)[0]
                ask=max(.3*D,v) if fraction>=.3 else min(.3*D,max(0.,v)+.025*D)
                q,info=compensate(step,K,x0,z,w,reverse,ask,mass)
                rows.setdefault('compensation',[]).append(dict(reverse=reverse,asked=ask,details=info))
                if q is not None:variants.append((f'load{int(reverse)}',q))
            for mode,q in variants:
                for gain in (.013,.065,.25,.62,1.):
                    try:
                        co=gain*q;pos=[model.apply(z,F,t,co) for z,t in zip(ys,t0,strict=True)]
                        score=sample.assess(pos);score0=sample.objective(score,2.)
                        if not np.isfinite(score0):raise ArithmeticError('nonfinite local merit')
                    except ERRORS as error:
                        rows['trials'].append(dict(mode=mode,gain=gain,error=str(error)));continue
                    tag=f'model{bi}_{mode}_{gain:g}'
                    rows['trials'].append(dict(tag=tag,gain=gain,mode=mode,finite=score))
                    pilots.append((tag,fraction,co,score0,score['usable_absolute_load_ratio'],score['curvature'],score['eta']))
        if not pilots:
            st.update(complete=True,finite_results=[],reason='no finite reconstructed field reached the local readings');return
        short=[min(pilots,key=lambda v:v[3]),max(pilots,key=lambda v:v[4]),min(pilots,key=lambda v:v[5]),min(pilots,key=lambda v:v[6])]
        for frac in (0.,.30,1.):
            group=[p for p in pilots if p[1]==frac]
            if group:short.append(min(group,key=lambda v:v[3]))
        wide=[p for p in pilots if p[4]>=.299999]
        if wide:short.append(min(wide,key=lambda v:v[3]))
        full=[]
        for tag,fraction,co,*_ in {p[0]:p for p in short}.values():
            try:
                a=views(g,times[0],model,co,fraction);b=views(h,times[1],model,co,fraction);z=combined(a+b,D)
            except ERRORS as error:st['actual_full_observations'].append(dict(tag=tag,error=str(error)));continue
            arrays[tag]=co;st['actual_full_observations'].append(dict(tag=tag,baseline=fraction,union=z,first=compact(a,D),second=compact(b,D)))
            full.append((tag,fraction,co,a+b,z));save()
        results=[]
        if full:
            choose=[min(full,key=lambda r:merit(r[4],D)),max(full,key=lambda r:r[4]['material_lower_over_sampled_D']),
                    min(full,key=lambda r:r[4]['curvature']),min(full,key=lambda r:r[4]['eta'])]
            for tag,fraction,co,oldrows,z in {r[0]:r for r in choose}.values():
                try:
                    last=views(fine,times[2],model,co,fraction);score=combined(oldrows+last,D)
                except ERRORS as error:st['independent'].append(dict(tag=tag,error=str(error)));continue
                st['independent'].append(dict(tag=tag,baseline=fraction,union=score,held=compact(last,D)))
                results.append((tag,fraction,score));save()
        keep=[r for r in results if r[2]['curvature']<=max(1.,previous['curvature'])+1.e-8 and
              r[2]['ball']<=max(3.e-8,previous['ball'])+1.e-10 and merit(r[2],D)<merit(previous,D)-1.e-9]
        if keep:st.update(accepted=min(keep,key=lambda r:merit(r[2],D)),new_physical=1)
        large=[r for r in results if r[2]['material_lower_over_sampled_D']>=.3]
        if large:st['independent_large']=min(large,key=lambda r:merit(r[2],D))
        st.update(complete=True,finite_results=results)
    try:run()
    except Exception as error:st['error']=type(error).__name__+': '+str(error);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('source_run','complete','error','new_physical','new_material','actual_selected',
            'accepted','independent_large','finite_results','exclusive_scientific_ns')},separators=(',',':'),default=listify),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for keyname in STATES:parser.add_argument(keyname,type=Path)
    parser.add_argument('original_run',type=int);parser.add_argument('out',type=Path)
    args=parser.parse_args()
    main([getattr(args,k) for k in STATES],args.original_run,args.out)
