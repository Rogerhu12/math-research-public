"""Solve the moving-pole residue and keyframe equations on the complete fixed B1 material and release every Cartesian coefficient."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_actual_unrestricted_covariance_fields_and_a_stationary_fixed_metric_sphere import restore
from r940b_physical_two_jet_cost_and_weighted_variance_directions_for_moving_material_packets import metric_cost
from r940b_unrestricted_endpoint_cross_covariance_and_both_rigid_parities_in_the_spatial_cost_ellipsoid import fit_two_positions
from r940b_coupled_simple_gram_residues_on_globally_integrated_null_material_profiles import candidates
from r940b_two_reflected_material_sheets_and_finite_updates_of_transverse_time_profiles import Sheets,fit as fit_sheets
from r940b_minimum_spatial_cost_for_labelled_motion_at_constant_endpoint_cross_covariance import squared_parities,centered
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import full_model
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,reading,merit
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify
from r940b_continue_the_measured_cap_poses_using_annular_flux_and_one_corotated_spatial_field import total


ERR=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def main(paths,run_id,out):
    out.mkdir(parents=True,exist_ok=True);tim={};values={}
    state=dict(parent_run=run_id,complete=False,branches=[],new_physical=0,new_material=0,qualified=False,
               continuous_metric_verified=False,complete_reach_verified=False,whole_image_gap_verified=False)
    @checkpoint_io
    def save():
        hull=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-tim['start']-hull[0]) if hull is not None and hull is tim.get('frame') else 0
        state.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        f=out/'new.json';f.write_text(json.dumps(state,allow_nan=False,default=listify,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'new.npz';np.savez_compressed(f,**values);f.replace(out/'fixed-initial-null-material-profiles-and-unrestricted-real-space.npz')
    @measured('R940B1_complete_fixed_initial_null_material_profiles_evaluated_with_free_cartesian_updates_and_the_true_endpoint_keyframes')
    def solve():
        tim.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,donors,wide,medium,tags,pairs,inherited_packets=restore(paths)
        rule=((69,101,.293),(91,139,.481),(121,179,.715))
        clocks=[sorted(set(ts)|set(t)|{float(v['time']) for v in inherited_packets}) for ts,t in zip(old['time_grids'],((.433,.621),(.733,),(.683,.919)),strict=True)]
        tags=sorted(set(tags)|{key(p) for group in orig['cap_labels'] for p in group})
        def make():
            return [Labels(shell,f,r,tags,pairs,[],n) for r,n in zip(rule,(910,1480,None),strict=True)]
        gg=make();idx=[ConvexHull(g.Y[:,0]).vertices for g in gg]
        all_labels=[key(label(g,int(k))) for g,ix in zip(gg,idx,strict=True) for k in ix]
        ds,ix=diameter(np.vstack([g.Y[v,0] for g,v in zip(gg,idx,strict=True)]))
        dp=[all_labels[int(i)] for i in ix] if ds>=old['sampled_D'] else list(map(key,old['new_diameter_pair']))
        tags=sorted(set(tags)|set(dp))
        low=Labels(shell,f,rule[0],tags,pairs,[],910)
        # Later shape and packet rows use the actual low-grid extrema and distributed material labels.
        # Carry the whole finite low grid before either independent position grid is assembled.
        refined_tags=sorted(set(tags)|{key(label(low,i)) for i in range(low.n)})
        gg=[low]+[Labels(shell,f,r,refined_tags,pairs,[],n)
                  for r,n in zip(rule[1:],(1480,None),strict=True)]
        D=max(float(ds),float(old['sampled_D']))
        for g in gg:
            g.cap_packets=[np.asarray([g.index[key(v)] for v in group],int) for group in orig['cap_labels']]
            g.large_pairs=[tuple(g.index[key(v)] for v in pair) for pair in (dp,old['new_diameter_pair'])]
        axes=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3.)
        model=full_model(axes,D)
        paired=[Sheets(shell,f,model,which) for which in ((0,1),(2,3))]
        state['reflection_sheet_material']=[dict(axes=p.axes,label_pairs=list(zip(p.labels[:p.n],p.labels[p.n:],strict=True)),
            joint_coordinate_roundoff=p.error) for p in paired]
        state.update(fixed_metric=old['fixed_metric'],previous_selected=old.get('accepted'),previous_wide=old.get('wide_actual'),
                     previous_exclusive_scientific_ns=old['exclusive_scientific_ns'],parent_new_spatial=old['new_physical'],inherited_packet_time_labels=inherited_packets,
                     sampled_D=D,new_diameter_pair=dp,carried_labels=tags,carried_contacts=pairs,
                     grids=rule,time_grids=clocks,refinement_carried_low_grid_labels=len(refined_tags),cartesian_model=model.spec())
        state.update(parent_physical_targets=[dict(kind=n,received_selection=s) for n,s,_ in donors],
                     extreme_target_position_source=wide[0],earlier_medium_target=medium[0])
        results=[];base=None;g0=gg[0]
        for bi,(kind,saved,src) in enumerate(donors):
            b=dict(index=bi,kind=kind,received_selection=saved,local_records=[],full=[],fine=[]);state['branches'].append(b)
            cache={}
            def source_at(g,t,reg):
                k=(float(t),reg)
                if g is g0 and k in cache:return cache[k]
                y,_=src.at(g,t,reg)
                S=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
                if g is g0:cache[k]=(y,S)
                return y,S
            def native(g,t,reg,q):
                y,S=source_at(g,t,reg)
                if q is None or t==0.:return y
                out=np.empty_like(y)
                for k in range(0,len(y),768):
                    i=slice(k,k+768)
                    out[i]=model.apply(y[i],model.field(S[i]),t,q)
                return out
            def observe(g,times,q):
                groups=[]
                for reg in ((True,False) if src.mp else (True,)):
                    rows=[]
                    for t in times:
                        y=native(g,t,reg,q);r=reading(g,y,D,t)
                        if reg:
                            lower=packet_certificate(g.Y[:,0],y[:,0],g.cap_packets)['absolute_lower']
                            for obs in inherited_packets:
                                if abs(t-obs['time'])>=1.e-13:continue
                                for packet in obs['packets']:
                                    ii=[g.index[key(v)] for v in packet['labels']]
                                    w=np.asarray(packet['w'],float);w/=w.sum()
                                    both,_=squared_parities(centered(g.Y[ii,0],w),centered(y[ii,0],w),w)
                                    lower=max(lower,float(np.sqrt(both.min())))
                            r['material_lower']=max(r['material_lower'],lower)
                        rows.append(r)
                    groups.append(rows)
                return (groups[0],groups[-1])
            ref=observe(g0,clocks[0],None)
            if bi==0:
                obs=[ref]+[observe(g,t,None) for g,t in zip(gg[1:],clocks[1:],strict=True)]
                base=total(sum([v[0] for v in obs],[]),sum([v[1] for v in obs],[]),D)
                state.update(measured_parent=base,parent_observations=[
                    dict(material=compact(a,D),physical=compact(v,D)) for a,v in obs])
                save()
            contact={(i,j) for i,j,_ in g0.carry if i!=j}
            focus={g0.index[key(r[k])] for r in ref[0]+ref[1] for k in ('curvature_label','metric_label')}
            for r in ref[0]+ref[1]:
                for p in r['all_eight_ordered_and_signed_contact_extrema']:
                    i,j=g0.index[key(p['source'])],g0.index[key(p['target'])]
                    if i!=j:contact.update(((i,j),(j,i)))
            focus.update(int(i) for g in g0.cap_packets for i in g)
            focus.update(i for pair in contact for i in pair)
            ids=np.unique(np.r_[np.linspace(0,g0.n-1,211,dtype=int),list(focus)]).astype(int)
            index={int(k):i for i,k in enumerate(ids)};caps=[np.array([index[int(k)] for k in group]) for group in g0.cap_packets]
            pp=np.array([[index[i],index[j]] for i,j in contact],int).reshape(-1,2)
            chosen_times=sorted({.2,.38,.55,.78,1.,max(ref[0]+ref[1],key=lambda r:r['curvature'])['time']})
            target_times=(.38,.55,1.)
            x=g0.Y[ids];g=g0.h[ids];sphere=g0.sphere[ids]
            own_records=[]
            for t in chosen_times:
                for reg in ((True,False) if src.mp else (True,)):
                    y,S=source_at(g0,t,reg);own_records.append((t,y[ids],S[ids],g,pp,model.field(S[ids])))
            targets=[('medium',medium[1]),('actual',donors[2][2]),('wide',wide[1])]
            if bi==2:targets=[('selected',donors[0][2]),('wide',wide[1])]
            groups={}
            for name,body in targets:
                groups[name]=[(t,body.at(g0,t,True)[0][ids,0],wt) for t,wt in zip(target_times,(.45,.65,1.),strict=True)]
            offers=[];b['linear_systems']=[]
            if kind=='static_fixed_g':
                for name,os in groups.items():
                    try:
                        fitted,model_info=candidates(model,x,sphere,g,os)
                        b['linear_systems'].append(dict(target=name,directions=model_info,
                            local_costs=[dict(tag=tag,**details) for tag,_,details in fitted]))
                        offers.extend((name+'_'+tag,co) for tag,co,_ in fitted)
                    except ERR as err:b['linear_systems'].append(dict(target=name,error=str(err)))
            def preview(q):
                eta=cur=ball=lower=0.
                for t,y,S,h,p,F in own_records:
                    Y=model.apply(y,F,t,q);ev,k,_,_,N=spectra(Y,h)
                    eta=max(eta,float(np.max(abs(ev))));cur=max(cur,float(.1*D*np.max(abs(k))))
                    if len(p):
                        i,j=p.T;d=Y[j,0]-Y[i,0]
                        ball=max(ball,float(np.max(.2*D*abs(np.einsum('ij,ij->i',d,N[i]))-np.einsum('ij,ij->i',d,d))))
                    if t in target_times:
                        for ii in caps+[np.arange(len(x))]:
                            w=np.full(len(ii),1./len(ii))
                            a,_=squared_parities(centered(x[ii,0],w),centered(Y[ii,0],w),w)
                            lower=max(lower,float(np.sqrt(a.min())))
                return dict(eta=eta,curvature=cur,ball=ball,material_lower_over_sampled_D=lower/D)
            # Retain one seed with low strain and one with large real registered displacement before releasing all columns.
            starts=[('zero',np.zeros((model.count,3)))]
            scored=[]
            for name,q in offers:
                try:scored.append((name,q,preview(q)))
                except ERR as err:b['local_records'].append(dict(name=name,error=str(err)))
            if scored:
                a=min(scored,key=lambda r:merit(r[2],D));v=max(scored,key=lambda r:r[2]['material_lower_over_sampled_D'])
                starts.extend({k[0]:(k[0],k[1]) for k in (a,v)}.values())
            # Each finite update changes two full material profiles together. The remaining
            # two profiles and all existing spatial fields distinguish reflected material points.
            paired_report=[]
            extra_starts=[]
            goal_weights={.38:.65,.55:.9,1.:1.7}
            for target,body in (targets[:1] if kind!='static_fixed_g' else [targets[0],targets[-1]]):
                try:
                    frames=[[p.record(src,body,t) for t in chosen_times] for p in paired]
                    for tag,seed in starts[:2]:
                        proposal,history=fit_sheets(paired,frames,seed,goal_weights)
                        nm=tag+'_paired_'+target
                        stat=preview(proposal)
                        paired_report.append(dict(seed=tag,target=target,sweeps=history,actual=stat))
                        offers.append((nm,proposal));extra_starts.append((nm,proposal,stat))
                except ERR as err:paired_report.append(dict(target=target,error=str(err)))
            b['real_two_sheet_finite_profile_updates']=paired_report
            if extra_starts:
                z=min(extra_starts,key=lambda p:merit(p[2],D))
                starts.append((z[0],z[1]))
            for name,q0 in starts:
                try:
                    rec=[(t,model.apply(y,F,t,q0),S,h,p,F) for t,y,S,h,p,F in own_records]
                    H,dq,cost=metric_cost(model,rec,D);dq=dq.reshape(model.count,3)
                    b.setdefault('free_spatial_costs',[]).append(dict(seed=name,details=cost))
                    for gain in (.03,.25,1.):offers.append((name+'_free_'+str(gain),q0+gain*dq))
                    original_time={t:(Y,F) for t,Y,S,h,p,F in rec if t in target_times}
                    # Registered and geometric rows have different material coordinates when a donor has a map.
                    for t in target_times:
                        yy,ss=source_at(g0,t,True);ff=model.field(ss[ids])
                        original_time[t]=(model.apply(yy[ids],ff,t,q0),ff)
                    for label0,values0 in groups.items():
                        frames=[(t,original_time[t][0][:,0],target,model.at_time(original_time[t][1],t)[:,0])
                                for t,target,_ in values0]
                        a,report=fit_two_positions(H,dq.reshape(-1),frames,caps,D)
                        b.setdefault('free_target_fits',[]).append(dict(seed=name,target=label0,report=report))
                        for tag,d in a:offers.append((name+'_'+label0+'_'+tag,q0+d.reshape(model.count,3)))
                except ERR as err:b.setdefault('free_solve_errors',[]).append(dict(seed=name,error=str(err)))
            if kind!='static_fixed_g' and bi!=0:offers.append(('separately_restored_complete_spatial_seed',np.zeros((model.count,3))))
            trials=[]
            for name,q in offers:
                try:
                    local=preview(q)
                    if not np.isfinite(list(local.values())).all():raise ArithmeticError('nonfinite coupled spatial proposal')
                    trials.append((name,q,local));b['local_records'].append(dict(name=name,union=local))
                except ERR as err:b['local_records'].append(dict(name=name,error=str(err)))
            if not trials:save();continue
            moderate=[z for z in trials if z[2]['material_lower_over_sampled_D']>=.2]
            large=[z for z in trials if z[2]['material_lower_over_sampled_D']>=.3]
            picks=[min(trials,key=lambda z:merit(z[2],D)),min(trials,key=lambda z:z[2]['eta']),
                   max(trials,key=lambda z:z[2]['material_lower_over_sampled_D'])]
            if moderate:picks.append(min(moderate,key=lambda z:merit(z[2],D)))
            if large:picks.append(min(large,key=lambda z:merit(z[2],D)))
            full=[]
            for j,(name,q,local) in enumerate({z[0]:z for z in picks}.values()):
                code=f'b{bi}_q{j}';values[code]=q
                try:
                    a,v=observe(g0,clocks[0],q);u,w=observe(gg[1],clocks[1],q)
                    z=total(a+u,v+w,D)
                    b['full'].append(dict(tag=code,name=name,material=compact(a+u,D),physical=compact(v+w,D),union=z))
                    full.append((code,q,z,a+u,v+w))
                except ERR as err:b['full'].append(dict(tag=code,error=str(err)))
                save()
            if not full:continue
            low=min(full,key=lambda z:merit(z[2],D));high=max(full,key=lambda z:z[2]['material_lower_over_sampled_D'])
            for code,q,z,a,v in {z[0]:z for z in (low,high)}.values():
                try:
                    u,w=observe(gg[2],clocks[2],q);final=total(a+u,v+w,D)
                    b['fine'].append(dict(tag=code,material=compact(u,D),physical=compact(w,D),union=final))
                    results.append((bi,code,final))
                except ERR as err:b['fine'].append(dict(tag=code,error=str(err)))
                save()
        keep=[z for z in results if z[2]['curvature']<=max(1.,base['curvature'])+1.e-8
             and z[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(z[2],D)<merit(base,D)-1.e-9
             and (z[2]['material_lower_over_sampled_D']>=base['material_lower_over_sampled_D']-1.e-9
                  or z[2]['material_lower_over_sampled_D']>=.3)]
        if keep:state.update(accepted=min(keep,key=lambda z:merit(z[2],D)),new_physical=1)
        large=[z for z in results if z[2]['material_lower_over_sampled_D']>=.3]
        if large:state['wide_actual']=min(large,key=lambda z:merit(z[2],D))
        state.update(complete=True,results=results)
    try:solve()
    except Exception as err:state['error']=type(err).__name__+': '+str(err);raise
    finally:
        save();print(json.dumps({k:state.get(k) for k in ('parent_run','complete','error','new_physical','measured_parent',
             'accepted','wide_actual','results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('paths',nargs=10,type=Path);parser.add_argument('parent_run',type=int);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.paths,args.parent_run,args.out)
