"""Fit actual common B0 spatial coordinates at every clock to intrinsic chord intervals, both rigid-component material loads, three Gram entries and curvature."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_actual_closed_sphere_weight_polynomial_positions import read
from r940b_intrinsic_chord_graph_and_distributed_material_loads import Chords,loads
from r940b_shared_spatial_coefficients_for_the_chord_graph_and_all_phase_metric import next_step,load_values,merit_at
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import assembly
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights,proposed
from r940b_finite_metric_and_ordered_contact_supports_for_polynomial_spatial_weights import cuts
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)


def main(donor,energy,joint,large,beam,two,quotient,chart,polynomial,out):
    out.mkdir(parents=True,exist_ok=True);timer={};arr={}
    st=dict(source_run=46620326282,complete=False,qualified=False,new_physical=0,new_material=0,
            global_reach_verified=False,global_relative_metric_verified=False,all_times_material_amplitude_verified=False,branches=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-timer['begin']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        d=out/'tmp.json';d.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');d.replace(out/'summary.json')
        d=out/'tmp.npz';np.savez_compressed(d,**arr);d.replace(out/'whole-spatial-positions-with-distributed-chord-loads.npz')
    @measured('B0_common_all_phase_spatial_positions_with_distributed_intrinsic_chord_targets_and_two_material_component_loads')
    def run():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,branches,guide,tags,pairs=read(donor,energy,joint,large,beam,two,quotient,chart,polynomial)
        ends=[key(p) for p in old['material_pair']]
        rules=((61,83,.217),(80,119,.359),(107,157,.443));limits=(980,1510,None)
        make=lambda:[Labels(shell,f,r,tags,pairs,lb['native_large_swing_witnesses'],n) for r,n in zip(rules,limits,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        labels=[key(label(g,int(i))) for g,j in zip(grids,ii,strict=True) for i in j]
        d,ij=diameter(np.vstack([g.Y[j,0] for g,j in zip(grids,ii,strict=True)]));dp=[labels[int(i)] for i in ij]
        D=max(d,old['sampled_D']);tags=sorted(set(tags)|set(dp)|set(ends));grids=make();g,h,fine=grids
        for grid in grids:grid.large_pairs=[tuple(grid.index[key(i)] for i in pair) for pair in (ends,dp,old['new_diameter_pair'])]
        clocks=tuple(tuple(sorted(set(tt)|set(x))) for tt,x in zip(old['clocks'],((.449,),(.627,),(.587,.807)),strict=True))
        inherited_peaks=[]
        for rule in old['selected_observations']:
            for v in sorted(rule.get('phases',[]),key=lambda row:row['curvature'],reverse=True)[:3]:
                inherited_peaks.append((key(v['curvature_label']),float(v['time']),float(v['curvature'])))
        clocks=(tuple(sorted(set(clocks[0])|{t for _,t,k in inherited_peaks})),*clocks[1:])
        st['physical_parent_curvature_peaks_used_in_training']=inherited_peaks
        checkpoint_io(lambda: print('B0_RECEIVED_PARENT_CURVATURE_PEAKS',json.dumps(inherited_peaks,default=listify,separators=(',',':')),flush=True))()
        st.update(parent_science_ns=old['exclusive_scientific_ns'],parent_selected=old.get('accepted'),parent_wide=old.get('independent_large'),
                  sampled_D=D,new_diameter_pair=dp,material_pair=ends,carried_labels=tags,carried_pairs=pairs,clocks=clocks)
        fields={}
        def view(body,p,times,model=None,q=None):
            if model is not None and (model,p) not in fields:fields[model,p]=model.field(p.sphere)
            F=fields[model,p] if model is not None else None
            return [reading(p,body.at(p,t) if model is None else model.apply(body.at(p,t),F,t,q),D,t) for t in times]
        base=[view(branches[0][1],p,tt) for p,tt in zip(grids,clocks,strict=True)]
        previous=combined(sum(base,[]),D);st['actual_selected']=previous;st['selected_observations']=[compact(v,D) for v in base];save()
        finalists=[]
        for bi,(name,body) in enumerate(branches):
            train=base[0] if bi==0 else view(body,g,clocks[0])
            focus=set(g.large_pairs[0]);ordered={(i,j) for i,j,s in g.carry if i!=j}
            focus.update(g.index[p] for p,_,_ in inherited_peaks)
            for row in train:
                focus.update(g.index[key(row[k])] for k in ('curvature_label','metric_label'))
                for hit in row['all_eight_ordered_and_signed_contact_extrema']:
                    i,j=g.index[key(hit['source'])],g.index[key(hit['target'])]
                    if i!=j:ordered.add((i,j))
            for i,j in ordered:focus.update((i,j))
            ids=np.unique(np.r_[np.linspace(0,g.n-1,290,dtype=int),list(focus)]).astype(int)
            ix={int(d):k for k,d in enumerate(ids)}
            pairs_local=[(ix[i],ix[j]) for i,j in ordered]
            graph=Chords(g.Y[ids,0],D,pairs_local)
            x0=g.Y[ids,0]; end=body.at(g,1.)[ids,0]
            prefers=[('own',end),('saved_large_reference',guide.at(g,1.)[ids,0])]
            branch=dict(source=name,graph=graph.scope,material_indices=[label(g,i) for i in ids],models=[],independent=[])
            st['branches'].append(branch);final=[]
            scalar_mask=np.array([.6 if k in focus else 0. for k in ids])
            verts=np.asarray(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
            targets=[]
            for kind,Y in prefers:
                ss,doc=loads(x0,Y);targets.append((kind,ss,doc))
            branch['distributed_loads']=[(k,doc) for k,ss,doc in targets]
            for j,(degree,sharp) in enumerate(((2,1.6),(4,2.3))):
                model=FullWeights(verts,sharp,degree,3,D)
                F=model.field(g.sphere[ids])
                rec=[(t,body.at(g,t)[ids],g.Y[ids],g.h[ids],F,scalar_mask) for t in clocks[0]]
                signed=np.array([(i,k,p) for i,k in pairs_local for p in (-1,1)],int).reshape(-1,3)
                jets=[(t,Y,g.sphere[ids],h,g.Y[ids,0],g.orientation[ids],signed,True,F) for t,Y,X,h,F,m in rec]
                desc=dict(model=model.spec(),paths=[]);branch['models'].append(desc)
                def evaluations(q,eta,target,supports):
                    summary=assembly(model,q,jets,D,False)
                    shells=[graph.project(model.apply(Y,F,t,q)[:,0],eta)[1] for t,Y,_,_,F,_ in rec]
                    last=model.apply(rec[-1][1],F,rec[-1][0],q)[:,0]
                    loads_now=load_values(supports,last,D)
                    return merit_at(summary,shells,D,eta,target,loads_now),dict(metric_and_geometry=summary,
                        intervals=shells,loads=loads_now)
                modes=[('free',None,0.)]+[(k,ss,.30) for k,ss,_ in targets if ss is not None]
                for mode,ss,target in modes:
                    q=np.zeros((model.count,3));track=dict(mode=mode,required=target,rounds=[]);desc['paths'].append(track)
                    for it in range(4):
                        eta=min(.9,max(1.e-6,.72*combined(train,D)['eta']))
                        step,doc=next_step(model,rec,graph,q,eta,target,ss)
                        row=dict(direction=doc,measurements=[]);track['rounds'].append(row)
                        if step is None:break
                        initial,why=evaluations(q,eta,target,ss);win=None
                        # For a mandatory distributed load, retain the full affine step as a separate large proposal.
                        for gain in (1.,.4,.14,.035):
                            trial=q+gain*step
                            try:value,measure=evaluations(trial,eta,target,ss)
                            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as error:
                                row['measurements'].append(dict(gain=gain,error=str(error)));continue
                            row['measurements'].append(dict(gain=gain,loss=value,**measure))
                            if value<initial-1.e-11 and (win is None or value<win[0]):win=value,gain,trial
                            if it==0 and target and gain==1.:
                                tag=f'{bi}_{j}_{mode}_affine_large';arr[tag]=trial
                                ta=view(body,g,clocks[0],model,trial);va=view(body,h,clocks[1],model,trial)
                                z=combined(ta+va,D);track.setdefault('measured',[]).append(dict(tag=tag,union=z,training=compact(ta,D),validation=compact(va,D)))
                                final.append((tag,j,model,trial,ta+va,z))
                        if win is None:break
                        _,s,q=win;row['chosen']=s;save()
                    tag=f'{bi}_{j}_{mode}_final';arr[tag]=q
                    ta=view(body,g,clocks[0],model,q);va=view(body,h,clocks[1],model,q);z=combined(ta+va,D)
                    track.setdefault('measured',[]).append(dict(tag=tag,union=z,training=compact(ta,D),validation=compact(va,D)))
                    final.append((tag,j,model,q,ta+va,z));save()
            if not final:continue
            choose=[min(final,key=lambda p:merit(p[-1],D))]
            wide=[p for p in final if p[-1]['material_lower_over_sampled_D']>=.3]
            if wide:choose.append(min(wide,key=lambda p:merit(p[-1],D)))
            for tag,j,model,q,priorrows,z in {p[0]:p for p in choose}.values():
                fine_rows=view(body,fine,clocks[2],model,q);u=combined(priorrows+fine_rows,D)
                branch['independent'].append(dict(tag=tag,model=j,union=u,held=compact(fine_rows,D)))
                finalists.append((bi,j,tag,u,bi!=0 or bool(np.any(q))));save()
        ok=[v for v in finalists if v[4] and v[3]['curvature']<=max(1.,previous['curvature'])+1.e-8 and
            v[3]['ball']<=max(3.e-8,previous['ball'])+1.e-10 and merit(v[3],D)<merit(previous,D)-1.e-9]
        if ok:st.update(accepted=min(ok,key=lambda q:merit(q[3],D))[:4],new_physical=1)
        wide=[v for v in finalists if v[3]['material_lower_over_sampled_D']>=.3]
        if wide:st['independent_large']=min(wide,key=lambda q:merit(q[3],D))[:4]
        st.update(complete=True,finite_results=[q[:4] for q in finalists])
    try:run()
    except Exception as error:st['error']=type(error).__name__+': '+str(error);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','source_run','new_physical','physical_parent_curvature_peaks_used_in_training','actual_selected','accepted','independent_large','finite_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('donor','energy','joint','large','beam','two','quotient','chart','polynomial','out'):p.add_argument(name,type=Path)
    main(**vars(p.parse_args()))
