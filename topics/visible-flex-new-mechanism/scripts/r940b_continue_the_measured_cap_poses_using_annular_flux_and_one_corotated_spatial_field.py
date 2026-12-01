"""Use the measured annular flux and the two earned cap states to construct a complete Cartesian motion."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_two_cap_flux_weights_and_the_full_relative_center_ellipsoid import BoundaryBudget,pick
from r940b_integrable_corotated_traces_and_symmetric_hessians_of_the_joint_cap_motion import prolong
from r940b_restore_the_actual_finite_cap_poses_and_read_their_true_boundary_traces import receive
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import PoseBasis
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import fit
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,LENGTH,key,label,reading,combined,merit
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import profiles
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import coverage


def total(material,geometry,D):
    x=combined(material,D);z=combined(geometry,D)
    x['curvature']=max(x['curvature'],z['curvature']);x['ball']=max(x['ball'],z['ball'])
    return x


def main(donor,energy,twist,shear,pose,out):
    out.mkdir(parents=True,exist_ok=True);timer={};arr={}
    st=dict(source_run=46608362758,complete=False,new_spatial=0,new_material=0,qualified=False,
        directed_flux_inequalities_certified=False,continuous_three_Gram_verified=False,continuous_reach_verified=False,branches=[])
    @checkpoint_io
    def save():
        frame=STACK[-1] if STACK else None
        pending=max(0,perf_counter_ns()-timer['begin']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
        st.update(exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+pending,science=SCIENCE)
        p=out/'tmp.json';p.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        p=out/'tmp.npz';np.savez_compressed(p,**arr);p.replace(out/'annular-flux-cap-pose-and-interior.npz')
    @measured('B1_annular_flux_relative_pose_and_single_integrable_corotated_cartesian_lift_on_both_actual_returned_bodies')
    def compute():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,sources,tags,pairs=receive(donor,energy,twist,shear,pose)
        rules=((53,74,.441),(72,103,.229),(94,139,.607));limits=(1020,1660,None)
        def grids():return [Labels(shell,f,k,tags,pairs,[],n) for k,n in zip(rules,limits,strict=True)]
        gs=grids();idx=[ConvexHull(g.Y[:,0]).vertices for g in gs];alltags=[key(label(g,int(i))) for g,ii in zip(gs,idx,strict=True) for i in ii]
        D0,ij=diameter(np.vstack([g.Y[ii,0] for g,ii in zip(gs,idx,strict=True)]));newdp=[alltags[i] for i in ij]
        D=max(float(D0),old['sampled_D']);tags=sorted(set(tags)|set(newdp));gs=grids();g,h,fine=gs
        for gg in gs:
            gg.cap_packets=[np.array([gg.index[key(x)] for x in v],int) for v in orig['cap_labels']]
            gg.large_pairs=[tuple(gg.index[key(x)] for x in v) for v in (newdp,old['new_diameter_pair'],old['old_diameter_pair'])]
        clocks=(tuple(sorted(set(old['clocks'][0])|{.47})),tuple(sorted(set(old['clocks'][1])|{.593})),
                tuple(sorted(set(old['clocks'][2])|{.279,.897})))
        st.update(previous_selected=old.get('accepted'),previous_wide=old.get('wide_actual'),previous_exclusive_ns=old['exclusive_scientific_ns'],
            fixed_metric=old['fixed_metric'],sampled_D=D,new_diameter_pair=newdp,carried_contacts=pairs,carried_labels=tags,phase_rules=clocks)
        def read(src,model,c,grid,times):
            def one(registered):
                ans=[]
                for t in times:
                    y,S=src.at(grid,t,registered)
                    if model is not None:y=model.apply(y,model.fields(S),t,c)
                    v=reading(grid,y,D,t)
                    certificate=packet_certificate(grid.Y[:,0],y[:,0],grid.cap_packets)
                    v['material_lower']=max(v['material_lower'],certificate['absolute_lower']);ans.append(v)
                return ans
            rr=one(True)
            return rr,one(False) if src.mp else rr
        initial=[read(sources[0][1],None,None,gg,tt) for gg,tt in zip(gs,clocks,strict=True)]
        base=total(sum([x[0] for x in initial],[]),sum([x[1] for x in initial],[]),D)
        st['actual_accepted_trajectory']=base;results=[];save()
        for bi,(source_key,src) in enumerate(sources):
            rr,pp=initial[0] if bi==0 else read(src,None,None,g,clocks[0])
            focus=set();contacts=set(g.carry);cent=[]
            for reg,table in zip((True,False),(rr,pp),strict=True):
                for r in table:
                    _,mapped=src.at(g,r['time'],reg)
                    for name in ('curvature_label','metric_label'):
                        i=g.index[key(r[name])];focus.add(i);p=mapped[i,0]
                        if all(p@x<.984 for x in cent):cent.append(p.copy())
                    for w in r['all_eight_ordered_and_signed_contact_extrema']:
                        a,b=g.index[key(w['source'])],g.index[key(w['target'])];focus.update((a,b))
                        if a!=b:contacts.add((a,b,int(w['sign'])))
            piv=np.stack([g.Y[np.argmax(g.sphere[:,0,2]),0],g.Y[np.argmin(g.sphere[:,0,2]),0]])
            targets=[];docs=[]
            for t in (.8,1.):
                y,S=src.at(g,t,True);I=np.flatnonzero(S[:,0,2]>=np.cos(np.pi*.32/LENGTH))
                J=np.flatnonzero(S[:,0,2]<=-np.cos(np.pi*1.16/LENGTH))
                if not len(I) or not len(J):continue
                chord=np.sum((g.Y[I,0,None,:]-g.Y[J,0][None,:,:])**2,axis=2)
                i,j=np.unravel_index(np.argmax(chord),chord.shape);i,j=int(I[i]),int(J[j]);focus.update((i,j))
                mats=[BoundaryBudget(shell,t,src.mp,src.raw,k) for k in ((5,33,3,.213),(8,47,5,.419))]
                sets,report=pick(*mats,piv,y[[i,j],0],float(np.linalg.norm(g.Y[i,0]-g.Y[j,0])),D)
                report.update(phase=t,real_material_endpoints=[label(g,i),label(g,j)],pose_offers=sets);docs.append(report)
                for q in sets:targets.append((t,i,j,q))
            for group in g.cap_packets:focus.update(group[::max(1,len(group)//20)])
            ii=np.unique(np.r_[np.linspace(0,g.n-1,245,dtype=int),list(focus)]).astype(int);loc={int(a):i for i,a in enumerate(ii)}
            pair_array=np.asarray([(loc[a],loc[b],s) for a,b,s in sorted(contacts) if a in loc and b in loc],int).reshape(-1,3)
            model=PoseBasis(cent[:14],piv,D,4,.28,min(3.45,.44*(LENGTH-1.48)),False);records=[]
            for t in clocks[0]:
                for reg in ((True,False) if src.mp else (True,)):
                    y,S=src.at(g,t,reg);S=S[ii]
                    records.append((t,y[ii],S,g.h[ii],g.Y[ii,0],g.orientation[ii],pair_array,reg,model.fields(S)))
            cand=[];doc=dict(source_choice=source_key,flux=docs,physical_model=model.spec(),seeds=[],fine=[]);st['branches'].append(doc)
            best_by={}
            for target in targets:
                t,i,j,v=target
                name=(v['lower_ratio_from_chord']>=.3,v['kind'])
                if name not in best_by or v['pose_score']<best_by[name][-1]['pose_score']:best_by[name]=target
            shortlist=sorted(best_by.values(),key=lambda a:a[-1]['pose_score'])[:3]
            starts=[('returned',np.zeros(model.count),None)]
            for count,(t,i,j,pa) in enumerate(shortlist):
                q=np.zeros(model.count);p=profiles(t);q[:24].reshape(2,2,6)[:]=p[:,None,None]/(p@p)*np.column_stack((pa['rotvec'],pa['shifts']/D))[None,:,:]
                q,rep=prolong(model,records,q)
                raw,S=src.at(g,t,True);ys=model.apply(raw[[i,j]],model.fields(S[[i,j]]),t,q)
                rep['requested_chord']=pa['chord'];rep['actual_after_full_spatial_lift']=np.linalg.norm(ys[1,0]-ys[0,0])
                rep['material_labels']=[label(g,i),label(g,j)];rep['phase']=t
                starts.append(('flux_'+str(count),q,rep))
            for origin,q0,lift in starts:
                q,hist=fit(model,records,D,q0);ss=dict(name=origin,lift=lift,iterations=hist,actual=[]);doc['seeds'].append(ss)
                for kind,c in [('relaxed',q)]+([('flux_lift',q0)] if lift is not None and np.any(q!=q0) else []):
                    a,b=read(src,model,c,g,clocks[0]);a1,b1=read(src,model,c,h,clocks[1]);z=total(a+a1,b+b1,D)
                    tag=f'{bi}_{origin}_{kind}';arr[tag]=c
                    ss['actual'].append(dict(tag=tag,union=z,training=compact(a,D),validation=compact(a1,D)))
                    cand.append((tag,c,z,a+a1,b+b1))
                save()
            select=[min(cand,key=lambda a:merit(a[2],D))]
            wide=[v for v in cand if v[2]['material_lower_over_sampled_D']>=.3]
            if wide:select.append(min(wide,key=lambda a:merit(a[2],D)))
            for tag,c,z,m0,p0 in {v[0]:v for v in select}.values():
                a,b=read(src,model,c,fine,clocks[2]);z=total(m0+a,p0+b,D);best=max(a,key=lambda a:a['material_lower'])
                t=best['time'];y,S=src.at(fine,t,True);y=model.apply(y,model.fields(S),t,c)
                samples=np.unique(np.concatenate([np.linspace(0,fine.n-1,235,dtype=int),np.array(fine.large_pairs).ravel(),*fine.cap_packets]))
                _,cert=coverage(fine.Y[samples,0],y[samples,0],D,.3,230)
                if cert['double_cover']:z['material_lower_over_sampled_D']=max(.3,z['material_lower_over_sampled_D'])
                doc['fine'].append(dict(tag=tag,union=z,physical=compact(b,D),material=compact(a,D),binary_rigid_cells=cert,certificate_phase=t))
                results.append((bi,tag,z,bool(np.any(c)) or bi!=0));save()
        feasible=[v for v in results if v[3] and v[2]['curvature']<=max(1.,base['curvature'])+1.e-8 and
            v[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(v[2],D)<merit(base,D)-1.e-9]
        if feasible:st['new_spatial']=1;st['accepted']=min(feasible,key=lambda v:merit(v[2],D))[:3]
        wide=[v for v in results if v[2]['material_lower_over_sampled_D']>=.3]
        if wide:st['wide_actual']=min(wide,key=lambda v:merit(v[2],D))[:3]
        st.update(complete=True,actual_results=[v[:3] for v in results])
    try:compute()
    except Exception as er:st['error']=type(er).__name__+': '+str(er);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','new_spatial','accepted','wide_actual',
            'actual_accepted_trajectory','actual_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','twist','shear','pose','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.energy,a.twist,a.shear,a.pose,a.out)
