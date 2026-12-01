"""Move both actual cap packets and the complete surface using unrestricted endpoint covariance at fixed initial metric."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_full_positions_and_material_packets_after_the_measured_covariance_transfers import read
from r940b_physical_two_jet_cost_and_weighted_variance_directions_for_moving_material_packets import metric_cost
from r940b_unrestricted_endpoint_cross_covariance_and_both_rigid_parities_in_the_spatial_cost_ellipsoid import proposals,fit_two_positions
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
        f=out/'new.npz';np.savez_compressed(f,**values);f.replace(out/'unrestricted-endpoint-covariance-and-complete-spatial-positions.npz')
    @measured('R940B1_unrestricted_end_covariance_and_all_shared_regularized_physical_columns_and_integrated_material_time_poles_on_the_measured_two_cap_sphere')
    def solve():
        tim.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,donors,tags,pairs,inherited_packets=read(*paths)
        rule=((66,97,.151),(88,133,.367),(115,171,.609))
        clocks=[sorted(set(ts)|set(t)|{float(v['time']) for v in inherited_packets}) for ts,t in zip(old['time_grids'],((.387,.651),(.709,),(.691,.927)),strict=True)]
        tags=sorted(set(tags)|{key(p) for group in orig['cap_labels'] for p in group})
        def make():
            return [Labels(shell,f,r,tags,pairs,[],n) for r,n in zip(rule,(910,1480,None),strict=True)]
        gg=make();idx=[ConvexHull(g.Y[:,0]).vertices for g in gg]
        all_labels=[key(label(g,int(k))) for g,ix in zip(gg,idx,strict=True) for k in ix]
        ds,ix=diameter(np.vstack([g.Y[v,0] for g,v in zip(gg,idx,strict=True)]))
        dp=[all_labels[int(i)] for i in ix] if ds>=old['sampled_D'] else list(map(key,old['new_diameter_pair']))
        tags=sorted(set(tags)|set(dp))
        low=Labels(shell,f,rule[0],tags,pairs,[],910)
        # Later packet sets use actual low-grid extrema as well as the 180 distributed labels.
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
        state.update(fixed_metric=old['fixed_metric'],previous_selected=old.get('accepted'),previous_wide=old.get('wide_actual'),
                     previous_exclusive_scientific_ns=old['exclusive_scientific_ns'],parent_new_spatial=old['new_physical'],inherited_packet_time_labels=inherited_packets,
                     sampled_D=D,new_diameter_pair=dp,carried_labels=tags,carried_contacts=pairs,
                     grids=rule,time_grids=clocks,refinement_carried_low_grid_labels=len(refined_tags),cartesian_model=model.spec())
        results=[];base=None
        # The measured 0.2845-D trajectory provides the second full spatial seed. The 1.1047-D
        # trajectory supplies endpoint targets only; its measured curvature product exceeded 465,000.
        state['separate_wide_position_only']=donors[2][0]
        state['intermediate_complete_spatial_seed']=donors[1][0]
        for bi,(saved,src) in enumerate(donors[:2]):
            b=dict(index=bi,received_selection=saved,local_records=[],full=[],fine=[]);state['branches'].append(b)
            # Cache the full low-resolution donor and the much cheaper material basis there. For the independent
            # grid discard full arrays after each individual time to keep memory independent of trajectory depth.
            g0=gg[0];cache={};field_cache={}
            def at(g,t,reg):
                k=(t,reg)
                if g is g0 and k in cache:return cache[k]
                Y,_=src.at(g,t,reg)
                S=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
                if g is g0:cache[k]=(Y,S)
                return Y,S
            def native(g,t,reg,q):
                Y,S=at(g,t,reg)
                if q is None or t==0.:return Y
                if g is g0:
                    cachekey=(t,reg)
                    if cachekey not in field_cache:field_cache[cachekey]=model.field(S)
                    return model.apply(Y,field_cache[cachekey],t,q)
                out=np.empty_like(Y)
                for start in range(0,len(Y),768):
                    ix=slice(start,start+768);out[ix]=model.apply(Y[ix],model.field(S[ix]),t,q)
                return out
            def actual(g,tt,q,observation=None):
                def once(reg):
                    rows=[]
                    for t in tt:
                        Y=native(g,t,reg,q);r=reading(g,Y,D,t)
                        if reg:
                            z=packet_certificate(g.Y[:,0],Y[:,0],g.cap_packets)
                            r['material_lower']=max(r['material_lower'],z['absolute_lower'])
                            for observed in inherited_packets+([observation] if observation else []):
                                if abs(t-observed['time'])>=1.e-13:continue
                                for group in observed['packets']:
                                    ids=[g.index[key(tag)] for tag in group['labels']];w=np.asarray(group['w'],float)
                                    h,_=squared_parities(centered(g.Y[ids,0],w),centered(Y[ids,0],w),w)
                                    r['material_lower']=max(r['material_lower'],float(np.sqrt(h.min())))
                        rows.append(r)
                    return rows
                a=once(True);return (a,once(False) if src.mp else a)
            ref=actual(g0,clocks[0],None)
            if bi==0:
                other=[actual(g,t,None) for g,t in zip(gg[1:],clocks[1:],strict=True)]
                a=sum([x[0] for x in [ref,*other]],[]);b0=sum([x[1] for x in [ref,*other]],[])
                base=total(a,b0,D);state.update(measured_parent=base,
                     parent_observations=[dict(material=compact(a,D),physical=compact(v,D)) for a,v in [ref,*other]])
                save()
            focus=set();ij={(i,j) for i,j,_ in g0.carry if i!=j}
            for row in ref[0]+ref[1]:
                focus.update(g0.index[key(row[k])] for k in ('metric_label','curvature_label'))
                for v in row['all_eight_ordered_and_signed_contact_extrema']:
                    i=g0.index[key(v['source'])];j=g0.index[key(v['target'])]
                    if i!=j:ij.add((i,j))
            for p in ij:focus.update(p)
            for group in g0.cap_packets:focus.update(map(int,group))
            ids=np.unique(np.r_[np.linspace(0,g0.n-1,180,dtype=int),list(focus)]).astype(int)
            ords={int(x):i for i,x in enumerate(ids)};ij|={(j,i) for i,j in ij}
            pairs_i=np.asarray([(ords[i],ords[j]) for i,j in ij],int).reshape(-1,2)
            caps=[np.array([ords[int(i)] for i in group]) for group in g0.cap_packets]
            tstar=max(ref[0],key=lambda v:v['material_lower'])['time']
            if not tstar>0.:tstar=1.
            im_times=sorted(set((.18,.35,.55,.75,1.,tstar))|{v['time'] for v in sorted(ref[0]+ref[1],key=lambda v:-v['curvature'])[:2]})
            records=[];sources={}
            for t in im_times:
                for reg in ((True,False) if src.mp else (True,)):
                    Y,S=at(g0,t,reg);Y=Y[ids];S=S[ids];F=model.field(S)
                    records.append((t,Y,S,g0.h[ids],pairs_i,F))
                    if reg:sources[t]=(Y,F)
            try:H,q,details=metric_cost(model,records,D)
            except ERR as err:b['unresolved_spatial_cost']=str(err);save();continue
            b.update(spatial_cost=details,material_time=tstar,local_labels=[label(g0,int(i)) for i in ids])
            x=g0.Y[ids,0];y,F=sources[tstar];k=model.at_time(F,tstar)[:,0]
            other=donors[1 if bi==0 else 0][1]
            other_y=other.at(g0,tstar,True)[0][ids,0] if other is not src else y[:,0]
            try:offers,reports=proposals(H,q,x,y[:,0],other_y,k,caps,D)
            except ERR as err:
                offers=[('unrestricted',q)];reports=[];b['unresolved_packet_step']=str(err)
            if other is not src:
                samples=[]
                for clock_value in (.55,1.):
                    yy,field=sources[clock_value]
                    other_position=other.at(g0,clock_value,True)[0][ids,0]
                    samples.append((clock_value,yy[:,0],other_position,model.at_time(field,clock_value)[:,0]))
                try:
                    motion,motion_report=fit_two_positions(H,q,samples,caps,D)
                    offers+=motion;b['two_measured_keyframe_targets']=motion_report
                    if bi==0:
                        extreme=[(tt,yy,donors[2][1].at(g0,tt,True)[0][ids,0],kk) for tt,yy,_,kk in samples]
                        motion,wide_report=fit_two_positions(H,q,extreme,caps,D)
                        offers.extend(('wide_position_only_'+name,v) for name,v in motion)
                        b['separate_wide_endpoint_position_targets']=wide_report
                except ERR as err:b['two_keyframe_fit_error']=str(err)
            b['weighted_proposals']=reports
            packet_specs={v['group']:dict(labels=[key(label(g0,int(ids[int(i)]))) for i in v['ids']],w=np.asarray(v['weights'])/np.sum(v['weights'])) for v in reports}
            if not packet_specs:
                packet_specs['whole_fallback']=dict(labels=[key(label(g0,int(i))) for i in ids],w=np.full(len(ids),1./len(ids)))
            obs=dict(time=tstar,packets=list(packet_specs.values()))
            # Compare every new weight certificate against the same stable spatial parent.
            # Otherwise a newly optimized label weight could be mistaken for physical motion.
            stable_positions=(y[:,0] if bi==0 else donors[0][1].at(g0,tstar,True)[0][ids,0])
            base_packet=0.
            for group in obs['packets']:
                ii=[ords[g0.index[tag]] for tag in group['labels']]
                w=group['w']
                sq,_=squared_parities(centered(x[ii],w),centered(stable_positions[ii],w),w)
                base_packet=max(base_packet,float(np.sqrt(min(sq)))/D)
            base['material_lower_over_sampled_D']=max(base['material_lower_over_sampled_D'],base_packet)
            b['stable_parent_lower_over_sampled_D_on_these_same_weights']=base_packet
            # The true packet label set and weights are retained on every later grid.
            b['witnesses']=obs
            pilots=[]
            for name,raw in offers:
                for gain in (.025,.17,.56,1.):
                    co=gain*raw.reshape(model.count,3);e=0.;cur=0.;ball=0.
                    try:
                        for t,Y,S,h,pp,F in records:
                            out=model.apply(Y,F,t,co);E,K,_,_,N=spectra(out,h);e=max(e,float(np.max(abs(E))))
                            cur=max(cur,float(.1*D*np.max(abs(K))))
                            if len(pp):
                                i,j=pp.T;d=out[j,0]-out[i,0];dd=np.sum(d*d,axis=1)
                                ball=max(ball,float(np.max(.2*D*abs(np.einsum('ij,ij->i',d,N[i]))-dd)))
                        end=y[:,0]+k@co;lower=0.
                        for v in packet_specs.values():
                            ii=[ords[g0.index[z]] for z in v['labels']];w=v['w']
                            sq,_=squared_parities(centered(x[ii],w),centered(end[ii],w),w)
                            lower=max(lower,float(np.sqrt(min(sq))))
                        z=dict(eta=e,curvature=cur,ball=ball,material_lower_over_sampled_D=lower/D)
                        if not np.isfinite(list(z.values())).all():raise ArithmeticError('nonfinite physical preview')
                        b['local_records'].append(dict(name=name,gain=gain,union=z))
                        pilots.append((name,gain,co,z))
                    except ERR as err:b['local_records'].append(dict(name=name,gain=gain,error=str(err)))
            if not pilots:save();continue
            order=[min(pilots,key=lambda e:merit(e[3],D)),min(pilots,key=lambda e:e[3]['eta']),
                   min(pilots,key=lambda e:e[3]['curvature']),max(pilots,key=lambda e:e[3]['material_lower_over_sampled_D'])]
            large=[z for z in pilots if z[3]['material_lower_over_sampled_D']>=.3]
            if large:order.append(min(large,key=lambda e:merit(e[3],D)))
            shortlist={(p[0],p[1]):p for p in order};selected=[]
            for i,(name,gain,co,local) in enumerate(shortlist.values()):
                code=f'b{bi}_q{i}';values[code]=co
                try:
                    a,v=actual(g0,clocks[0],co,obs);u,w=actual(gg[1],sorted(set(clocks[1])|{tstar}),co,obs)
                    z=total(a+u,v+w,D);b['full'].append(dict(tag=code,name=name,gain=gain,material=compact(a+u,D),physical=compact(v+w,D),union=z))
                    selected.append((code,co,z,a+u,v+w))
                except ERR as err:b['full'].append(dict(tag=code,error=str(err)))
                save()
            if not selected:continue
            hold=[min(selected,key=lambda v:merit(v[2],D)),max(selected,key=lambda v:v[2]['material_lower_over_sampled_D'])]
            for code,co,z,a,v in {t[0]:t for t in hold}.values():
                try:
                    u,w=actual(gg[2],sorted(set(clocks[2])|{tstar}),co,obs)
                    metrics=total(a+u,v+w,D)
                    b['fine'].append(dict(tag=code,material=compact(u,D),physical=compact(w,D),union=metrics))
                    results.append((bi,code,metrics))
                except ERR as err:b['fine'].append(dict(tag=code,error=str(err)))
                save()
        candidates=[z for z in results if z[2]['curvature']<=max(1.,base['curvature'])+1.e-8
             and z[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(z[2],D)<merit(base,D)-1.e-9]
        if candidates:state.update(accepted=min(candidates,key=lambda z:merit(z[2],D)),new_physical=1)
        large=[z for z in results if z[2]['material_lower_over_sampled_D']>=.3]
        if large:state['wide_actual']=min(large,key=lambda z:merit(z[2],D))
        state.update(complete=True,results=results)
    try:solve()
    except Exception as err:state['error']=type(err).__name__+': '+str(err);raise
    finally:
        save();print(json.dumps({k:state.get(k) for k in ('parent_run','complete','error','new_physical','measured_parent',
             'accepted','wide_actual','results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('paths',nargs=9,type=Path);parser.add_argument('parent_run',type=int);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.paths,args.parent_run,args.out)
