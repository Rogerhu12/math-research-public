"""Fit broad materially localized rotations and translations with one unrestricted Cartesian surface, on the returned B0 trajectory."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_two_full_sphere_trajectories_after_the_normal_phase_return import restore
from r940b_material_local_proper_poses_and_common_hemisphere_spatial_dual_quaternions import prepare,Bank
from r940b_joint_whole_surface_dual_quaternion_translations_and_finite_cartesian_geometry_steps import fields,deformed,steps
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import FullWeights
from r940b_one_cartesian_trajectory_for_the_positive_scale_and_a_measured_spatial_rotation import quadrature
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)

STATES=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords','fermi','normal')
ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def main(paths,original_run,out):
    out.mkdir(parents=True,exist_ok=True);counters={};arrays={}
    st=dict(source_run=original_run,complete=False,qualified=False,new_physical=0,new_material=0,
            whole_reach_verified=False,continuous_same_metric_verified=False,unlabelled_gap_verified=False,
            pilot=[],optimization=[],actual_full_observations=[],independent=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        plus=max(0,perf_counter_ns()-counters['start']-fr[0]) if fr is not None and fr is counters.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+plus)
        z=out/'working.json';z.write_text(json.dumps(st,separators=(',',':'),allow_nan=False,default=listify)+'\n');z.replace(out/'summary.json')
        z=out/'working.npz';np.savez_compressed(z,**arrays);z.replace(out/'distributed-physical-poses-and-global-cartesian-basis.npz')
    @measured('B0_complete_spatial_poses_and_shared_cartesian_updates_from_the_actual_selected_and_wide_normal_phase_spheres')
    def run():
        counters.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,(stable,wide),tags,pairs=restore(paths)
        witness=lb['native_large_swing_witnesses'];orig=list(map(key,old['material_pair']));olddp=list(map(key,old['new_diameter_pair']))
        rules=((69,103,.213),(89,137,.419),(117,173,.683));budgets=(920,1370,None)
        tags=sorted(set(tags)|set(orig)|set(olddp))
        def make():
            return [Labels(shell,f,r,tags,pairs,witness,n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();ii=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        names=[key(label(g,int(i))) for g,iv in zip(grids,ii,strict=True) for i in iv]
        size,ij=diameter(np.vstack([g.Y[iv,0] for g,iv in zip(grids,ii,strict=True)]))
        if size>=old['sampled_D']:D=float(size);dp=[names[int(i)] for i in ij]
        else:D=float(old['sampled_D']);dp=olddp
        tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for x in grids:x.large_pairs=[tuple(x.index[i] for i in ps) for ps in (orig,olddp,dp)]
        times=[sorted(set(t)|set(ex)) for t,ex in zip(old['clocks'],((.377,.632),(.619,.905),(.617,.647,.764)),strict=True)]
        st.update(sampled_D=D,new_diameter_pair=dp,material_pair=orig,carried_labels=tags,carried_pairs=pairs,clocks=times,
            original_archive_sha256='b201db26481e8205914fed67bb49059ff0f1a1641020958e329f183d9b886c31',
            parent_new_physical=old['new_physical'],parent_new_material=old['new_material'],parent_ns=old['exclusive_scientific_ns'],
            actual_parent=old['accepted'],separate_wide_parent=old['independent_large'])
        axes=np.array(((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)),float)/np.sqrt(3.)
        model=FullWeights(axes,1.65,3,3,D);st['cartesian_model']=model.spec()
        cached={};material_fields={};pose_fields={}
        def stable_at(grid,t):
            if (grid,t) not in cached:cached[grid,t]=stable.at(grid,t)
            return cached[grid,t]
        def views(grid,ts,bank=None,c=None):
            if bank is not None:
                if grid not in material_fields:material_fields[grid]=model.field(grid.sphere)
                # The three amplitude variants of one bank share exactly the same material weights.
                shape=(grid,bank.sharp,len(bank.axes))
                if shape not in pose_fields:pose_fields[shape]=bank.field(grid.sphere)
                wf=pose_fields[shape];mf=material_fields[grid]
            res=[]
            for t in ts:
                y=stable_at(grid,t)
                if bank is not None:y=deformed(bank,model,y,wf,mf,t,c)
                res.append(reading(grid,y,D,t))
            return res
        base=[views(x,tt) for x,tt in zip(grids,times,strict=True)]
        prev=combined(sum(base,[]),D);st.update(actual_selected=prev,selected_observations=[compact(r,D) for r in base]);save()
        qlabs,wt=quadrature(3,21,.437);needed=sorted(set(qlabs)|{key(v) for w in witness for v in w['source_material']})
        quad=Labels(shell,f,(3,5,.37),needed,[],witness,1);iq=np.array([quad.index[p] for p in qlabs],int)
        area=wt*np.linalg.norm(np.cross(quad.Y[iq,1],quad.Y[iq,2]),axis=1)
        if min(area)<=0.:raise ValueError('a native physical area mass vanished')
        banks,pose_report=prepare(quad.sphere[iq],stable.at(quad,1.)[iq,0],wide.at(quad,1.)[iq,0],area)
        ident=banks[0].spec();ident.update(translation_gain=0.,rotation_gain=0.);banks.insert(0,Bank(**ident))
        st.update(native_quadrature_labels=len(iq),native_area=float(area.sum()),pose_fit=pose_report,
            bank_specs=[b.spec() for b in banks],quaternion_denominator_lower=[b.den_lower for b in banks]);save()
        focus=set(sum((list(v) for v in g.large_pairs),[]));hit={(i,j) for i,j,s in g.carry if i!=j}
        for row in base[0]:
            focus.update(g.index[key(row[k])] for k in ('curvature_label','metric_label'))
            for x in row['all_eight_ordered_and_signed_contact_extrema']:
                i,j=g.index[key(x['source'])],g.index[key(x['target'])]
                if i!=j:hit.add((i,j))
        hit|={(j,i) for i,j in hit}
        for i,j in hit:focus.update((i,j))
        ids=np.unique(np.r_[np.linspace(0,g.n-1,126,dtype=int),list(focus)]).astype(int)
        ix={int(i):j for j,i in enumerate(ids)}
        both=np.array([(ix[i],ix[j]) for i,j in sorted(hit)],int).reshape(-1,2)
        ts=sorted(set((0.,.21,.425,.625,.643,.81,1.))|{r['time'] for r in sorted(base[0],key=lambda v:-v['curvature'])[:2]})
        ys=[stable_at(g,t)[ids] for t in ts];yw=wide.at(g,1.)[ids];sph=g.sphere[ids]
        sample=Sample(ys,ts,g.h[ids],D,both,yw)
        st.update(local_material_labels=[label(g,int(i)) for i in ids],local_times=ts,local_pairs=both,
            actual_terminal_supports=sample.force_reports)
        options=[];pilot={};localfields={}
        for s,bank in enumerate(banks):
            n=3*(len(bank.axes)+model.count);w,F=fields(bank,model,sph);localfields[s]=(w,F)
            c=np.zeros(n)
            try:read=sample.assess([deformed(bank,model,y,w,F,t,c) for y,t in zip(ys,ts,strict=True)])
            except ERRORS as e:st['pilot'].append(dict(bank=s,error=str(e)));continue
            rank=sample.objective(read,3.);st['pilot'].append(dict(bank=s,score=read));pilot[s]=read
            if s:options.append((f'bank{s}',s,c,rank,read['usable_absolute_load_ratio'],read['curvature'],read['eta']))
        group=[s for s in pilot if s]
        chosen=[0]
        if group:
            chosen.extend((min(group,key=lambda s:sample.objective(pilot[s],3.)),
                           max(group,key=lambda s:pilot[s]['usable_absolute_load_ratio'])))
        for s in dict.fromkeys(chosen):
            bank=banks[s];w,F=localfields[s]
            try:
                offers,log=steps(bank,model,sph,g.Y[ids],g.h[ids],ys,ts,both,sample.forces['wide'],yw[:,0])
                st['optimization'].append(dict(bank=s,details=log))
            except ERRORS as e:st['optimization'].append(dict(bank=s,error=str(e)));continue
            for b,v in offers:
                for scale in (.025,.18,.55,1.):
                    c=scale*v;tag=f'bank{s}_{b}_{scale:g}'
                    try:read=sample.assess([deformed(bank,model,y,w,F,t,c) for y,t in zip(ys,ts,strict=True)])
                    except ERRORS as e:st['pilot'].append(dict(tag=tag,error=str(e)));continue
                    st['pilot'].append(dict(tag=tag,score=read))
                    options.append((tag,s,c,sample.objective(read,3.),read['usable_absolute_load_ratio'],read['curvature'],read['eta']))
            save()
        if not options:st.update(complete=True,finite_results=[],reason='all reconstructed pose trajectories failed the local geometry');return
        seeds=[min(options,key=lambda v:v[3]),max(options,key=lambda v:v[4]),min(options,key=lambda v:v[5]),min(options,key=lambda v:v[6])]
        for select in (lambda v:v[4]>=.3,lambda v:v[1]==0):
            sub=[v for v in options if select(v)]
            if sub:seeds.append(min(sub,key=lambda v:v[3]))
        full=[]
        for tag,s,c,*_ in {p[0]:p for p in seeds}.values():
            try:
                a=views(g,times[0],banks[s],c);b=views(h,times[1],banks[s],c);score=combined(a+b,D)
            except ERRORS as e:st['actual_full_observations'].append(dict(tag=tag,error=str(e)));continue
            st['actual_full_observations'].append(dict(tag=tag,bank=s,union=score,first=compact(a,D),second=compact(b,D)))
            arrays[tag]=c;full.append((tag,s,c,a+b,score));save()
        result=[]
        if full:
            shortlist=[min(full,key=lambda v:merit(v[4],D)),max(full,key=lambda v:v[4]['material_lower_over_sampled_D']),
                       min(full,key=lambda v:v[4]['curvature']),min(full,key=lambda v:v[4]['eta'])]
            for tag,s,c,b,score in {p[0]:p for p in shortlist}.values():
                try:a=views(fine,times[2],banks[s],c);score=combined(b+a,D)
                except ERRORS as e:st['independent'].append(dict(tag=tag,error=str(e)));continue
                st['independent'].append(dict(tag=tag,bank=s,union=score,held=compact(a,D)));result.append((tag,s,score));save()
        keep=[p for p in result if p[2]['curvature']<=max(1.,prev['curvature'])+1.e-8 and
              p[2]['ball']<=max(3.e-8,prev['ball'])+1.e-10 and merit(p[2],D)<merit(prev,D)]
        if keep:st.update(accepted=min(keep,key=lambda v:merit(v[2],D)),new_physical=1)
        big=[v for v in result if v[2]['material_lower_over_sampled_D']>=.3]
        if big:st['independent_large']=min(big,key=lambda v:merit(v[2],D))
        st.update(complete=True,finite_results=result)
    try:run()
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('source_run','complete','error','new_physical','new_material','actual_selected',
            'accepted','independent_large','finite_results','exclusive_scientific_ns')},separators=(',',':'),default=listify),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in STATES:p.add_argument(s,type=Path)
    p.add_argument('original_run',type=int);p.add_argument('out',type=Path);args=p.parse_args()
    main([getattr(args,k) for k in STATES],args.original_run,args.out)
