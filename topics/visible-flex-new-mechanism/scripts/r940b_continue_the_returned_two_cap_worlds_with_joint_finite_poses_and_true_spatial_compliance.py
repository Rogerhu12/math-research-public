"""Continue the two saved B1 bodies using independent finite cap poses and their regularized interior response."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import receive
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import fit
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import coverage
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,LENGTH,key,label,reading,combined,merit
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify


def whole(rows,raw,D):
    reg=combined(sum(rows,[]),D);sp=combined(sum(raw,[]),D)
    reg['curvature']=max(reg['curvature'],sp['curvature']);reg['ball']=max(reg['ball'],sp['ball'])
    return reg


def main(donor,energy,twist,latest,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};timer={}
    st=dict(source_run=46600136897,complete=False,qualified=False,new_spatial=0,new_material=0,branches=[],
            whole_material_amplitude_certified=False,whole_reach_certified=False,whole_fixed_metric_certified=False)
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        pending=max(0,perf_counter_ns()-timer['start']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+pending;st['science']=SCIENCE
        a=out/'summary.tmp';a.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');a.replace(out/'summary.json')
        a=out/'fields.tmp.npz';np.savez_compressed(a,**arrays);a.replace(out/'returned-cap-poses-and-interior.npz')
    @measured('B1_two_true_finite_cap_poses_joint_with_the_complete_spatial_correction_and_full_rigid_registration')
    def run():
        timer.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,fields,old,orig,sources,base,tags,pairs=receive(donor,energy,twist,latest)
        rules=((47,69,.263),(63,93,.573),(88,131,.307));budgets=(930,1460,None)
        def grids():return [Labels(shell,fields,r,tags,pairs,[],n) for r,n in zip(rules,budgets,strict=True)]
        gs=grids();ii=[ConvexHull(g.Y[:,0]).vertices for g in gs];alltags=[key(label(h,int(j))) for h,v in zip(gs,ii,strict=True) for j in v]
        dd,ij=diameter(np.vstack([g.Y[j,0] for g,j in zip(gs,ii,strict=True)]));dp=[alltags[int(i)] for i in ij]
        D=max(float(dd),old['sampled_D']);tags=sorted(set(tags)|set(dp));gs=grids()
        for g in gs:
            g.large_pairs=[tuple(g.index[key(w)] for w in pair) for pair in (old['current_diameter_labels'],dp)]
            g.cap_packets=[np.array([g.index[key(p)] for p in group]) for group in orig['cap_labels']]
        clock=(tuple(sorted(set(old['phase_rules'][0])|{.375})),tuple(sorted(set(old['phase_rules'][1])|{.755})),
               tuple(sorted(set(old['phase_rules'][2])|{.436,.934})))
        st.update(fixed_metric=old['fixed_metric'],spent_in_parent_ns=old['exclusive_scientific_ns'],
            actual_source_branches=old['independent_branch_returns'],received_selected=old['selected_final'],
            sampled_D=D,old_diameter_pair=old['current_diameter_labels'],new_diameter_pair=dp,
            carried_labels=tags,carried_pairs=pairs,clocks=clock)
        g,h,fine=gs
        def read(src,model,co,r,tt,registered):
            out=[]
            for t in tt:
                y,S=src.at(r,t,registered)
                if model is not None:y=model.apply(y,model.fields(S),t,co)
                obs=reading(r,y,D,t)
                packet=packet_certificate(r.Y[:,0],y[:,0],r.cap_packets)
                obs['material_lower']=max(obs['material_lower'],packet['absolute_lower'])
                out.append(obs)
            return out
        def both(src,model,c,grid,tt):
            a=read(src,model,c,grid,tt,True)
            b=read(src,model,c,grid,tt,False) if src.mp else a
            return a,b
        before=[both(base,None,None,r,ts) for r,ts in zip(gs,clock,strict=True)]
        baseline=whole([v[0] for v in before],[v[1] for v in before],D);st['actual_accepted_base']=baseline;save()
        trials=[];physical_change={}
        for k,src in enumerate(sources):
            start=[both(src,None,None,r,ts) for r,ts in zip(gs[:2],clock[:2],strict=True)]
            centers=[];priority=set();obs_pairs=set(g.carry)
            for registered,rows in zip((True,False),start[0],strict=True):
                for v in rows:
                    for name in ('metric_label','curvature_label'):
                        i=g.index[key(v[name])];priority.add(i)
                        _,S=src.at(g,v['time'],registered);c=S[i,0]
                        if all(c@z<.984 for z in centers):centers.append(c.copy())
                    for w in v['all_eight_ordered_and_signed_contact_extrema']:
                        a,b=g.index[key(w['source'])],g.index[key(w['target'])];priority.update((a,b))
                        if a!=b:obs_pairs.add((a,b,int(w['sign'])))
            priority.update(g.index[w] for w in dp)
            # Both packets are read at their original labels on the same physical cap and in the old material map.
            for p in g.cap_packets:
                priority.update(p[np.linspace(0,len(p)-1,min(18,len(p)),dtype=int)])
            end,ms=src.at(g,1.,True);plus=np.flatnonzero(ms[:,0,2]>=np.cos(np.pi*.32/LENGTH))
            minus=np.flatnonzero(ms[:,0,2]<=-np.cos(np.pi*1.16/LENGTH))
            endpoint=None
            if len(plus) and len(minus):
                dist=np.sum((g.Y[plus,0,None,:]-g.Y[minus,0][None,:,:])**2,axis=2)
                i,j=np.unravel_index(np.argmax(dist),dist.shape);ia,ib=int(plus[i]),int(minus[j]);priority.update((ia,ib))
                endpoint=(ia,ib)
            ids=np.unique(np.r_[np.linspace(0,g.n-1,235,dtype=int),list(priority)]).astype(int);idx={int(v):i for i,v in enumerate(ids)}
            ordered=np.array([(idx[a],idx[b],s) for a,b,s in sorted(obs_pairs) if a in idx and b in idx],int).reshape(-1,3)
            # Fixed rotation centers belong to this solver's coordinate system and are saved with the actual proposal.
            origins=np.stack([g.Y[np.argmax(g.sphere[:,0,2]),0],g.Y[np.argmin(g.sphere[:,0,2]),0]])
            doc=dict(source_branch=k,initial=whole([v[0] for v in start],[v[1] for v in start],D),
                     actual_original_corrections=len(src.sp),actual_material_maps=len(src.mp),models=[])
            st['branches'].append(doc)
            candidates=[]
            for freecap in (False,True):
                model=PoseBasis(centers[:12],origins,D,degree=3,width=.285,shoulder=min(3.25,.43*(LENGTH-1.48)),free_caps=freecap)
                rec=dict(free_caps=freecap,model=model.spec(),fits=[]);doc['models'].append(rec)
                records=[]
                for t in clock[0]:
                    for reg in ((True,False) if src.mp else (True,)):
                        y,S=src.at(g,t,reg);S=S[ids]
                        records.append((t,y[ids],S,g.h[ids],g.Y[ids,0],g.orientation[ids],ordered,reg,model.fields(S)))
                starts=[('received',np.zeros(model.count))]
                if endpoint is not None and not freecap:
                    ia,ib=endpoint;x0=g.Y[[ia,ib],0];y=end[[ia,ib],0]
                    chord=np.linalg.norm(x0[1]-x0[0]);d=np.linalg.norm(y[1]-y[0]);e=(y[1]-y[0])/max(d,1.e-14)
                    if d>1.e-9*D:
                        targets=[('contracted',chord-.605*D)] if chord>.635*D else [('expanded',chord+.605*D)]
                        for name,target in targets:
                            q=np.zeros(model.count);dpos=(d-target)*e/(2.*D);q[3:6]=dpos;q[9:12]=-dpos
                            starts.append((name,q))
                            rec['true_pair_for_finite_pose']=dict(labels=[label(g,ia),label(g,ib)],initial_chord=chord,
                                previous_terminal_chord=d,requested_terminal_chord=target,materially_mapped_poles=ms[[ia,ib],0])
                for name,initial in starts:
                    q,fitlog=fit(model,records,D,initial)
                    # The open-cap finite construction also remains available if a small near-parent least-squares step loses amplitude.
                    options=[('fitted',q)]
                    if np.any(initial) and (q!=initial).any():options.append(('original_finite_pose',initial))
                    one=dict(initialization=name,iterations=fitlog,actual=[]);rec['fits'].append(one)
                    for label0,c in options:
                        tr,b0=both(src,model,c,g,clock[0]);vr,b1=both(src,model,c,h,clock[1])
                        z=whole([tr,vr],[b0,b1],D);tag=f'{k}_{int(freecap)}_{name}_{label0}'
                        arrays['co_'+tag]=c
                        physical_change[tag]=bool(np.any(c)) or (src is not base and bool(src.explore or src.sp))
                        one['actual'].append(dict(tag=tag,combined=z,training=compact(tr,D),validation=compact(vr,D)))
                        candidates.append((model,c,tag,z,tr,b0,vr,b1))
                    save()
            selected=[min(candidates,key=lambda c:merit(c[3],D))]
            large=[c for c in candidates if c[3]['material_lower_over_sampled_D']>=.3]
            if large:selected.append(min(large,key=lambda c:merit(c[3],D)))
            doc['independent']=[]
            for model,c,tag,z,tr,b0,vr,b1 in {z[2]:z for z in selected}.values():
                rows,raw=both(src,model,c,fine,clock[2]);u=whole([tr,vr,rows],[b0,b1,raw],D)
                w=max(rows,key=lambda r:r['material_lower']);t=float(w['time']);y,S=src.at(fine,t,True)
                yy=model.apply(y,model.fields(S),t,c)
                groups=[np.linspace(0,fine.n-1,min(210,fine.n),dtype=int),np.asarray(fine.large_pairs).ravel()]
                groups.extend(a[::max(1,len(a)//30)] for a in fine.cap_packets)
                ix=np.unique(np.concatenate(groups)).astype(int)
                _,proof=coverage(fine.Y[ix,0],yy[ix,0],D,.3,210)
                if proof['double_cover']:u['material_lower_over_sampled_D']=max(.3,u['material_lower_over_sampled_D'])
                doc['independent'].append(dict(tag=tag,full_union=u,registered=compact(rows,D),original_physical=compact(raw,D),
                    double_rigid_cells=proof,certificate_time=t,whole_embedding_verified=False,
                    old_marker_first_coefficient_preserved_by_rigid_motion_on_actual_open_cap=not model.free_caps,
                    actual_previous_marker_result=old['branches'][k].get('directed_singular_tetrahedron')))
                trials.append((k,tag,u));save()
        best=min(trials,key=lambda z:merit(z[2],D));st['best_actual']=best
        feasible=[z for z in trials if physical_change[z[1]] and z[2]['curvature']<=max(1.,baseline['curvature'])+1.e-8 and
            z[2]['ball']<=max(3.e-8,baseline['ball'])+1.e-10 and merit(z[2],D)<merit(baseline,D)-1.e-9]
        if feasible:st['new_spatial']=1;st['accepted']=min(feasible,key=lambda z:merit(z[2],D))
        wide=[z for z in trials if z[2]['material_lower_over_sampled_D']>=.3]
        if wide:st['wide_actual']=min(wide,key=lambda z:merit(z[2],D))
        st['complete']=True
    try:run()
    except Exception as er:st['error']=type(er).__name__+': '+str(er);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('complete','error','new_spatial','new_material','actual_accepted_base',
              'best_actual','accepted','wide_actual','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('donor','energy','twist','latest','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();main(a.donor,a.energy,a.twist,a.latest,a.out)
