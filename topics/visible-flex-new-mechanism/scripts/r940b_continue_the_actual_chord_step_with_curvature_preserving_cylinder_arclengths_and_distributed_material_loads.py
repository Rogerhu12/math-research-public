"""Continue the measured chord-graph state with spatial cylinder bends, full Cartesian fields and both orientations of material loads."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns

import numpy as np
from scipy.spatial import ConvexHull

from r940b_restore_the_returned_distributed_chord_spatial_positions import read
from r940b_osculating_cylinder_maps_and_their_full_spatial_two_jets import apply_sequence
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample,repairs,broad
from r940b_reachable_terminal_covariance_of_a_reverse_material_load_on_a_shared_spatial_field import compensate
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import support
from r940b_intrinsic_chord_graph_and_distributed_material_loads import Chords
from r940b_shared_spatial_coefficients_for_the_chord_graph_and_all_phase_metric import next_step
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)


ARGS=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords')
ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def main(paths,out):
    out.mkdir(parents=True,exist_ok=True)
    st=dict(source_run=46629491813,complete=False,new_physical=0,new_material=0,qualified=False,
            whole_metric_verified=False,all_time_reach_verified=False,global_unlabelled_gap_verified=False,
            continuous_initial_diameter_verified=False,branches=[])
    arrays={};active={}
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        more=max(0,perf_counter_ns()-active['start']-fr[0]) if fr is not None and fr is active.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(r['exclusive_ns'] for r in SCIENCE.values())+more)
        p=out/'working.json';p.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        p=out/'working.npz';np.savez_compressed(p,**arrays);p.replace(out/'fermi-cylinders-and-shared-cartesian-weights.npz')
    @measured('B0_all_spatial_cylinder_and_Cartesian_updates_from_the_true_distributed_chord_parent')
    def run():
        active.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,parents,tags,pairs=read(*paths)
        peaks=[(key(p),float(t),float(k)) for p,t,k in old['physical_parent_curvature_peaks_used_in_training']]
        for obs in old['selected_observations']:
            for row in sorted(obs['phases'],key=lambda r:-r['curvature'])[:3]:
                peaks.append((key(row['curvature_label']),float(row['time']),float(row['curvature'])))
        peaks=sorted(set(peaks),key=lambda r:-r[2]);near=set()
        for (name,u,a),t,k in peaks:
            near.add(key((name,u,a)))
            if name=='tube':
                for du in (-.085,-.035,-.012,0.,.012,.035,.085):
                    for da in (-.14,-.055,-.017,0.,.017,.055,.14):
                        near.add(key((name,np.clip(u+du,0.,6.5),a+da)))
        pair0=[key(p) for p in old['material_pair']]
        preserve=[pair0,[key(p) for p in old['new_diameter_pair']]]
        tags=sorted(set(tags)|near|set(sum(preserve,[])))
        rules=((63,89,.34),(83,127,.21),(109,163,.417));budgets=(990,1470,None)
        def make():
            return [Labels(shell,f,r,tags,pairs,lb['native_large_swing_witnesses'],n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        labs=[key(label(g,int(i))) for g,idx in zip(grids,ii,strict=True) for i in idx]
        d,ij=diameter(np.vstack([g.Y[idx,0] for g,idx in zip(grids,ii,strict=True)]))
        dp=[labs[int(i)] for i in ij];D=max(float(d),float(old['sampled_D']))
        tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for grid in grids:grid.large_pairs=[tuple(grid.index[p] for p in points) for points in preserve+[dp]]
        clocks=[sorted(set(tt)|set(extra)) for tt,extra in zip(old['clocks'],((.322,.625,.643,.871),(.623,.647),(.617,.637,.652)),strict=True)]
        clocks[0]=sorted(set(clocks[0])|{t for p,t,k in peaks}|{0.,1.})
        st.update(parent_ns=old['exclusive_scientific_ns'],parent_selected=old['accepted'],parent_wide=old.get('independent_large'),
                  sampled_D=D,new_diameter_pair=dp,material_pair=pair0,carried_labels=tags,carried_pairs=pairs,
                  inherited_moving_curvature_extrema=peaks,clocks=clocks)
        verts=np.array(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
        model=FullWeights(verts,1.8,2,3,D);st['cartesian_model']=model.spec()
        fields={p:model.field(p.sphere) for p in grids}
        zero=np.zeros((model.count,3));cache={}
        def donor(bi,p,t):
            cache_key=(bi,p,t)
            if cache_key not in cache:cache[cache_key]=parents[bi][1].at(p,t)
            return cache[cache_key]
        def view(bi,p,tt,seq=(),q=None):
            rows=[]
            for t in tt:
                y=apply_sequence(donor(bi,p,t),t,seq)
                if q is not None and np.any(q):y=model.apply(y,fields[p],t,q)
                rows.append(reading(p,y,D,t))
            return rows
        base=[view(0,p,tt) for p,tt in zip(grids,clocks,strict=True)]
        previous=combined(sum(base,[]),D)
        st.update(actual_selected=previous,selected_observations=[compact(v,D) for v in base],
                  original_initial_at_whole_first_rule=compact([base[0][clocks[0].index(0.)]],D))
        from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
        sites=sorted(near);site_idx=np.asarray([g.index[p] for p in sites],int)
        kk=spectra(donor(0,g,0.)[site_idx],g.h[site_idx])[1]
        st['initial_curvature_product_at_all_retained_peak_neighbors']=[(p,float(k)) for p,k in zip(sites,.1*D*np.max(abs(kk),axis=1),strict=True)]
        save()
        finalists=[]
        for bi,(name,body) in enumerate(parents):
            train=base[0] if bi==0 else view(bi,g,clocks[0])
            focus={g.index[p] for p in near};ordered={(i,j) for i,j,sg in g.carry if i!=j}
            for row in train:
                focus.update(g.index[key(row[k])] for k in ('metric_label','curvature_label'))
                for hit in row['all_eight_ordered_and_signed_contact_extrema']:
                    i=g.index[key(hit['source'])];j=g.index[key(hit['target'])]
                    if i!=j:ordered.add((i,j))
            ordered|={(j,i) for i,j in ordered}
            for i,j in ordered:focus.update((i,j))
            for i,j in g.large_pairs:focus.update((i,j))
            ids=np.unique(np.r_[np.linspace(0,g.n-1,180,dtype=int),list(focus)]).astype(int)
            local={int(i):j for j,i in enumerate(ids)}
            signed=np.array([(local[i],local[j]) for i,j in sorted(ordered)],int).reshape(-1,2)
            sample_times=sorted({0.,.31,.60,.625,.643,.77,.88,1.}|{t for _,t,_ in peaks})
            rows=[donor(bi,g,t)[ids] for t in sample_times]
            x0=g.Y[ids,0];root6=g.Y[ids];metric=g.h[ids];F=fields[g][ids]
            sample=Sample(rows,sample_times,metric,D,signed,donor(len(parents)-1,g,1.)[ids])
            graph=Chords(x0,D,signed);mask=np.array([.9 if i in focus else 0. for i in ids])
            doc=dict(parent=name,local_labels=[label(g,int(i)) for i in ids],both_orientations_of_all_retained_pairs=signed,
                     local_times=sample_times,load_sources=sample.force_reports,conditional_chord_graph=graph.scope,
                     offers=[],models=[],full_measurements=[],independent=[])
            st['branches'].append(doc)
            # Register the unmodified path even if a newly proposed local chart is singular.
            tight=[];candidates=[('original',[])]
            try:
                tight,hist=repairs(sample);spread,wide,moves=broad(sample,tight)
                doc.update(local_curvature_search=hist,large_bend_search=moves)
                if tight:candidates.append(('curvature',tight))
                if spread and len(spread)>len(tight):candidates.append(('distributed',spread))
                if wide is not None:candidates.append(('wide',wide))
            except ERRORS as error:
                doc['cylinder_search_error']=str(error)
                if tight and len(candidates)==1:candidates.append(('curvature',tight))
            local_best=[];seen=set()
            for name_seq,seq in candidates:
                tag_base=f'branch{bi}_{name_seq}'
                fingerprint=json.dumps([op.spec() for op in seq],sort_keys=True)
                if fingerprint in seen:continue
                seen.add(fingerprint)
                descriptor=dict(name=tag_base,operations=[op.spec() for op in seq],world_bounds=[op.global_bounds() for op in seq],trials=[])
                doc['models'].append(descriptor)
                try:
                    yy=sample.at(seq);measure=sample.assess(yy)
                except ERRORS as error:
                    descriptor['error']=str(error);continue
                reg=[(t,y,root6,metric,F,mask) for t,y in zip(sample_times,yy,strict=True)]
                sources=[('base',zero)]
                try:
                    step,direction=next_step(model,reg,graph,zero,.065,0.,None);descriptor['unconstrained']=direction
                    sources.append(('free',step))
                    K=model.at_time(F,1.)[:,0]
                    mass=np.maximum(.025,np.sqrt(np.mean(K*K,axis=0)))
                    for reverse,w in sample.forces['wide']:
                        y=yy[-1][:,0]
                        here=support(w,y,x0)[0] if reverse else support(w,x0,y)[0]
                        for objective,ask in (('increment',max(0.,here)+.016*D),('macro',.3*D)):
                            adjusted,info=compensate(step,K,x0,y,w,reverse,ask,mass)
                            descriptor.setdefault('terminal_loads',[]).append(dict(backward=reverse,objective=objective,requested=ask,details=info))
                            if adjusted is not None:sources.append((f'{objective}_{int(reverse)}',adjusted))
                except ERRORS as error:descriptor['spatial_model_error']=str(error)
                for mode,q in sources:
                    for gain in ((1.,) if mode=='base' else (.006,.035,.16,.5,1.)):
                        c=gain*q
                        try:
                            post=[model.apply(y,F,t,c) for t,y in zip(sample_times,yy,strict=True)] if np.any(c) else yy
                            score=sample.assess(post);loss=sample.objective(score,2.)
                            if not np.isfinite(loss):raise ArithmeticError('non-finite finite score')
                        except ERRORS as error:
                            descriptor['trials'].append(dict(mode=mode,gain=gain,error=str(error)));continue
                        tag=f'{tag_base}_{mode}_{gain:g}'
                        descriptor['trials'].append(dict(tag=tag,mode=mode,gain=gain,value=score))
                        local_best.append((loss,score['usable_absolute_load_ratio'],tag,seq,c))
            if not local_best:save();continue
            select=[min(local_best,key=lambda r:r[0]),max(local_best,key=lambda r:r[1])]
            changed=[r for r in local_best if r[3] or np.any(r[4])]
            if changed:select.append(min(changed,key=lambda r:r[0]))
            wide=[r for r in local_best if r[1]>=.295]
            if wide:select.append(min(wide,key=lambda r:r[0]))
            # Include bare cylinder repair even when a polynomial update ranks better at the local points.
            bare=[r for r in local_best if r[3] and not np.any(r[4])]
            if bare:select.append(min(bare,key=lambda r:r[0]))
            full=[]
            for loss,lbnd,tag,seq,q in {r[2]:r for r in select}.values():
                try:
                    a=view(bi,g,clocks[0],seq,q);b=view(bi,h,clocks[1],seq,q)
                    z=combined(a+b,D)
                except ERRORS as error:
                    doc['full_measurements'].append(dict(tag=tag,error=str(error)));continue
                arrays[tag]=q;doc['full_measurements'].append(dict(tag=tag,operations=[op.spec() for op in seq],union=z,
                    training=compact(a,D),validation=compact(b,D)))
                full.append((tag,seq,q,a+b,z));save()
            if full:
                choose=[min(full,key=lambda r:merit(r[-1],D)),max(full,key=lambda r:r[-1]['material_lower_over_sampled_D'])]
                changed=[r for r in full if r[1] or np.any(r[2])]
                if changed:choose.append(min(changed,key=lambda r:merit(r[-1],D)))
                for tag,seq,q,prior,z in {r[0]:r for r in choose}.values():
                    try:
                        last=view(bi,fine,clocks[2],seq,q);end=combined(prior+last,D)
                    except ERRORS as error:
                        doc['independent'].append(dict(tag=tag,error=str(error)));continue
                    doc['independent'].append(dict(tag=tag,operations=[op.spec() for op in seq],union=end,held=compact(last,D)))
                    changed=bool(seq or np.any(q))
                    finalists.append((bi,tag,end,changed));save()
            # Do not hold the wide donor's full independent grid after completing its own measurements.
            if bi>0:cache.clear()
        feasible=[r for r in finalists if r[3] and r[2]['curvature']<=max(1.,previous['curvature'])+1.e-8 and
                  r[2]['ball']<=max(3.e-8,previous['ball'])+1.e-10 and merit(r[2],D)<merit(previous,D)-1.e-9]
        if feasible:st.update(accepted=min(feasible,key=lambda r:merit(r[2],D))[:3],new_physical=1)
        wide=[r for r in finalists if r[2]['material_lower_over_sampled_D']>=.3]
        if wide:st['independent_large']=min(wide,key=lambda r:merit(r[2],D))[:3]
        st.update(complete=True,finite_results=finalists)
    try:run()
    except Exception as error:st['error']=type(error).__name__+': '+str(error);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('source_run','complete','error','new_physical','new_material','actual_selected','accepted',
              'independent_large','finite_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ARGS+('out',):p.add_argument(name,type=Path)
    args=p.parse_args()
    main([getattr(args,n) for n in ARGS],args.out)
