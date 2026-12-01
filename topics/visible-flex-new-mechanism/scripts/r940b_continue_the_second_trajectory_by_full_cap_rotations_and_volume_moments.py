"""Use the actual B11 Gaussian return to rotate both cap packets through the entire physical shell."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,SCIENCE,listify,measured)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_restore_the_saved_exact_gradient_basis_and_the_actual_returned_orthogonal_trajectory import ReturnedModel,returned_path
from r940b_true_dirichlet_rescaling_and_free_initial_speed_on_both_quaternion_trajectories import TrueEnergy
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    DeformedSurface,Labels,reading,key,label,merit,combined)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940b_integrate_three_moving_spatial_frames_on_the_whole_closed_B11_body import MovingFrames
from r940b_restore_the_second_stable_energy_trajectory_under_a_finite_unit_speed_chord_bend import MeasuredBody
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes,solve
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import (
    phase,cap_blocks,axis_parameters,packet_certificate,MovingAxis,fit_rate,volume_inertia)


def readable(g,rows,D):
    return dict(union=combined(rows,D),phases=[dict(time=r['time'],eta=r['eta'],metric_label=r['metric_label'],
        curvature=r['curvature'],curvature_label=r['curvature_label'],ball=r['ball'],free_ball=r['free_ball'],
        ordered=r['all_eight_ordered_and_signed_contact_extrema'],carried=r['original_ordered_contact'],
        material_lower=r['material_lower'],finite_upper_on_its_registration_labels=r['material_finite_upper'],
        packets=r['packets']) for r in rows],material_labels=g.n)


def restore(surface,path,source_state,arrays):
    if not source_state['accepted_physical']:return None,[]
    j=source_state['selected_seed'];rec=source_state['proposals'][j]
    op=MovingFrames(surface,path,source_state['actual_original_pair'],*rec['parameters'],steps=10,slow=True)
    stage=next(t for t in source_state['stages'] if t['seed']==j);steps=[]
    for i,r in enumerate(stage['rounds']):
        if 'chosen' not in r:continue
        steps.append((arrays[f'centres_{j}_{i}'],r['width'],r['degree'],arrays[f'coefficients_{j}_{i}'],r['gain'],False))
    if len(steps)!=source_state['selected_exploratory_steps']:raise ValueError('incomplete accepted Gaussian constituent')
    return op,steps


def carried(source_state):
    tags={key(p) for p in source_state['carried_material_points']};pairs=set()
    for a,b,s in source_state['carried_ordered_pairs']:pairs.add((key(a),key(b),int(s)))
    for report in source_state.get('stable_on_new_rules',[])+([source_state['fine']] if 'fine' in source_state else []):
        for r in report['per_phase']:
            tags.update((key(r['metric_label']),key(r['curvature_label'])))
            for row in r['ordered']:
                a=key(row['source']);b=key(row['target']);tags.update((a,b))
                if a!=b:pairs.add((a,b,int(row['sign'])))
    return tags,pairs


def quadrature(surface,fields,n,k,handles):
    sites=[];weights=[];xx,ww=np.polynomial.legendre.leggauss(n)
    panels=(('lower-flat',[0.,.32]),('lower',[0.,.25,.5,.75,1.]),('tube',[0.,.22,1.2,2.6,4.,5.1,6.3,6.5]),
            ('upper',[0.,.25,.5,.75,1.]),('upper-flat',[1.13,1.16]),('upper-disk',[0.,.025,.09,.19,.31,.7,1.13]))
    angles=2.*np.pi*(np.arange(k)+.381)/k
    for name,cuts in panels:
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            for t,w in zip((a+b)/2.+(b-a)*xx/2.,(b-a)*ww/2.,strict=True):
                sites.extend([key((name,t,p)) for p in angles]);weights.extend([w*(2.*np.pi/k)]*k)
    grid=Labels(surface,fields,(2,1,.4),list(dict.fromkeys(sites+handles)),[],[],budget=0)
    ix=np.array([grid.index[p] for p in sites])
    if len(np.unique(ix))!=len(ix):raise ValueError('duplicated interior quadrature labels')
    # The recovered Gaussian source asks for its two original material handles on every grid.
    # Add them to the reader with zero integration weight when they are not quadrature nodes.
    weights_by_key=np.zeros(grid.n);weights_by_key[ix]=weights
    return grid,weights_by_key


def main(donor,energy,observed,out):
    out.mkdir(parents=True,exist_ok=True)
    par,src=source(energy,'two-unitary-exact-position-arcs.npz')
    prev,obs=source(observed,'gaussian-frame-trajectory.npz')
    saved_keys=('complete','error','selected_seed','selected_exploratory_steps','accepted_physical','material',
                'sampled_geometric_conditions','final_union','exclusive_scientific_ns','sampled_D')
    old_receipt={k:obs.get(k) for k in saved_keys}
    old_receipt['actual_proposals']=[dict(index=v['index'],error=v.get('error'),union=v.get('observed',{}).get('union'))
                                    for v in obs.get('proposals',[])]
    old_receipt['step_doubling_on_original_labels']=obs.get('handle_integration_at_true_physically_extremal_labels')
    print('SAVED_GAUSSIAN_RETURN '+json.dumps(old_receipt,default=listify,separators=(',',':')),flush=True)
    if (not obs['complete'] or obs['stable_spatial_input']!=46573662390 or obs['fixed_metric']!=ID or
        obs['input_run']!=46582365525 or not src['complete'] or src['branches'][1]['new_spatial']!=1):
        raise ValueError('expected the true naturally completed Gaussian B1 and its actual fixed metric')
    with np.load(par,allow_pickle=False) as z:raw={k:z[k] for k in z.files}
    with np.load(prev,allow_pickle=False) as z:gaussian={k:z[k] for k in z.files}
    st=dict(complete=False,previous_run=46587462699,fixed_metric=ID,branch_index=1,previous_new_updates=obs['accepted_physical'],
        previous_cost_ns=obs['exclusive_scientific_ns'],qualified=False,continuous_reach_verified=False,continuous_Gram_verified=False,
        continuous_D_upper_verified=False,global_physical_on_all_patches=True,design=[],branches=[],new_spatial=0)
    arr={};timer={}
    @checkpoint_io
    def save():
        f=STACK[-1] if STACK else None
        open_ns=max(0,perf_counter_ns()-timer['begin']-f[0]) if f is not None and f is timer.get('frame') else 0
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+open_ns
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'data.tmp.npz';np.savez_compressed(p,**arr);p.replace(out/'physical-height-packets.npz')
    @measured('B11_whole_cap_packet_twist_and_actual_cartesian_repairs_with_the_two_endpoints_and_volume_moment')
    def run():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        world,_=actual(donor);f=Fields();surface=DeformedSurface(world,f,raw)
        model=ReturnedModel(MomentProjection(world,raw),raw,1)
        oldpath=returned_path(model,raw,1,src['branches'][1],TrueEnergy(model));base=MeasuredBody(surface,oldpath)
        previous,prior_steps=restore(surface,oldpath,obs,gaussian)
        cache={}
        def physical(g,t):
            r,_=phase(t);k=g,float(r)
            if k not in cache:cache[k]=base.measured(g,r,previous,prior_steps)[0]
            return cache[k]
        tags,pairs=carried(obs);packets=cap_blocks()
        for block in packets:tags.update(key(v) for v in block)
        for a,b,_ in pairs:tags.update((a,b))
        oldpair=[key(v) for v in obs['actual_original_pair']];tags.update(oldpair)
        g,h,j=[Labels(surface,f,rule,sorted(tags),sorted(pairs),[],budget) for rule,budget in
            (((36,58,.481),760),((52,82,.723),1350),((79,114,.231),None))]
        pids={k:[np.array([k.index[key(v)] for v in block]) for block in packets] for k in (g,h,j)}
        for k in (g,h,j):k.large_pairs=[tuple(k.index[p] for p in oldpair)]
        D=max(obs['sampled_D'],float(diameter(np.vstack([k.Y[ConvexHull(k.Y[:,0]).vertices,0] for k in (g,h,j)]))[0]))
        clocks=((.16,.38,.60,.80,.90,1.),(.11,.29,.49,.68,.80,.86,.90,.95,1.),tuple(np.unique(np.r_[np.linspace(0.,1.,15),.80,.90])))
        newfields={}
        def shape(k,t,op,updates):
            y=physical(k,t)
            if op is not None:y=op.apply(y,t)
            for centres,width,degree,co,gain in updates:
                mk=k,centres.tobytes(),float(width),int(degree)
                if mk not in newfields:newfields[mk]=SpatialModes(k.sphere,centres,width,degree)
                y=y+gain*newfields[mk].delta(t,co)
            return y
        def sample(k,ts,op,updates):
            rows=[]
            for t in ts:
                y=shape(k,float(t),op,updates);r=reading(k,y,D,float(t))
                v=packet_certificate(k.Y[:,0],y[:,0],pids[k]);r['packets']=v
                r['material_lower']=max(r['material_lower'],v['absolute_lower']);rows.append(r)
            return rows
        ref=[sample(k,ts,None,[]) for k,ts in zip((g,h,j),clocks,strict=True)]
        st.update(previous_on_new_rules=[readable(k,r,D) for k,r in zip((g,h,j),ref,strict=True)],sampled_D=D,
            carried_material_labels=sorted(tags),ordered_contacts=sorted(pairs),cap_labels=packets);save()
        records=[]
        for t,rec in zip(clocks[0],ref[0],strict=True):
            Y=physical(g,t);E,K,*_=spectra(Y,g.h)
            ids=np.unique(np.r_[np.argsort(abs(E).max(axis=1))[-60:],np.argsort(abs(K).max(axis=1))[-45:],
                np.linspace(0,g.n-1,215,dtype=int),*[g.index[key(rec[x])] for x in ('curvature_label','metric_label')]]).astype(int)
            records.append((Y[ids],g.h[ids],t))
        qr,qw=quadrature(surface,f,4,30,oldpair);qf,qfw=quadrature(surface,f,6,43,oldpair)
        initial_I=volume_inertia(qr.Y,qw,qr.orientation)
        initial_fine_I=volume_inertia(qf.Y,qfw,qf.orientation)
        st['initial_volume_moment_rules']=[initial_I,initial_fine_I]
        z=physical(g,1.);proposals=[]
        designs=((0.,0.,1.),(0.,0.,-1.),(.20,.10,1.),(-.20,-.10,-1.),(.12,-.24,.82),(-.12,.24,-.82),(.29,.26,.64),(-.29,-.26,-.64))
        for i,(tilt,shift,turns) in enumerate(designs):
            entry=dict(id=i,axis_tilt=tilt,transverse_offset_fraction=shift,total_turn_in_pi=turns)
            st['design'].append(entry)
            try:
                origin,e,v,profile=axis_parameters(z,pids[g],tilt,shift)
                seed=np.zeros(profile.count);seed[0]=turns*np.pi
                sweep=.009*D
                co,trace=fit_rate(records,e,origin,sweep*v,profile,seed,.1*D)
                op=MovingAxis(origin,e,v,profile,co,sweep)
                train=sample(g,clocks[0],op,[]);summary=combined(train,D)
                entry.update(origin=origin,axis=e,transverse_direction=v,lower=profile.lo,upper=profile.lo+profile.width,
                    sweep=sweep,co=co,rate_attempts=trace,training=readable(g,train,D))
                proposals.append((merit(summary,D),summary['material_lower_over_sampled_D'],i,op,train))
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as err:entry['unresolved']=str(err)
            save()
        if not proposals:st.update(complete=True,result='all physical axes or profile solves unresolved');return
        far=[x for x in proposals if x[1]>=.3]
        large=min(far,key=lambda x:x[0]) if far else max(proposals,key=lambda x:x[1])
        select={x[2]:x for x in (min(proposals,key=lambda x:x[0]),large)};runs=[]
        for _,_,i,op,train in select.values():
            valid=sample(h,clocks[1],op,[]);updates=[]
            row={'design':i,'rounds':[]};st['branches'].append(row)
            for r in range(3):
                raw_six=[(t,shape(g,t,op,updates)) for t in clocks[0]]
                contacts=[]
                for result in train:
                    q={(a,b) for a,b,_ in g.carry}
                    q.update((g.index[key(v['source'])],g.index[key(v['target'])]) for v in result['all_eight_ordered_and_signed_contact_extrema'])
                    contacts.append(sorted(q))
                modes,offers,meta=solve(g.Y,g.h,g.sphere,raw_six,D,contacts,degree=4+r,gauss_fit=True)
                vm=SpatialModes(qr.sphere,modes.centres,modes.width,modes.degree)
                measured_moments=[]
                for t in (.80,.90,1.):
                    datum=volume_inertia(shape(qr,t,op,updates),qw,qr.orientation,vm.time_rows(t)[:,0])
                    G=datum.pop('cartesian_derivative');gap=datum['centered_second_moment']-initial_I['centered_second_moment']
                    measured_moments.append((abs(gap),gap,t,G,datum))
                _,gap,tstar,G,_=max(measured_moments,key=lambda a:a[0]);norm=np.sum(G*G)
                adjusted=[]
                for co,info in offers:
                    deriv=np.sum(co*G)*np.sign(gap)
                    if norm>0. and deriv<0.:
                        adjusted.append((co-deriv*np.sign(gap)*G/norm,dict(info,keeps_first_variation_of_a_measured_volume_gap=True)))
                report=dict(model=meta,volume_source_phase=tstar,volume_source_signed_gap=gap,trials=[])
                row['rounds'].append(report);best=None
                oldcost=merit(combined(train+valid,D),D)
                for k,(co,info) in enumerate(offers+adjusted):
                    for gain in (1.,.38,.12):
                        ss=(modes.centres,modes.width,modes.degree,co,gain)
                        a=sample(g,clocks[0],op,updates+[ss]);ua=combined(a,D)
                        record=dict(offer=k,gain=gain,training=ua);report['trials'].append(record)
                        if merit(ua,D)>oldcost+.03:continue
                        b=sample(h,clocks[1],op,updates+[ss]);ub=combined(a+b,D);cost=merit(ub,D)
                        moment=volume_inertia(shape(qr,tstar,op,updates+[ss]),qw,qr.orientation)
                        record.update(both=ub,trial_signed_moment_difference=moment['centered_second_moment']-initial_I['centered_second_moment'])
                        if cost<oldcost-1e-9 and (best is None or cost<best[0]):best=(cost,ss,k,info,a,b)
                if best is None:save();break
                _,step,k,info,train,valid=best;updates.append(step)
                centers,width,degree,co,gain=step
                arr[f'centres_{i}_{r}']=centers;arr[f'co_{i}_{r}']=co
                report.update(chosen=k,info=info,degree=degree,width=width,gain=gain);save()
            runs.append((merit(combined(train+valid,D),D),i,op,train,valid,updates))
        _,i,op,train,valid,updates=min(runs,key=lambda k:k[0])
        fine=sample(j,clocks[2],op,updates);total=combined(train+valid+fine,D)
        moments=[]
        for t in (.80,.90,1.):
            a=volume_inertia(shape(qr,t,op,updates),qw,qr.orientation)
            b=volume_inertia(shape(qf,t,op,updates),qfw,qf.orientation)
            moments.append(dict(time=t,first=a,second=b,first_difference=a['centered_second_moment']-initial_I['centered_second_moment'],
                second_difference=b['centered_second_moment']-initial_fine_I['centered_second_moment']))
        good=total['curvature']<=1. and total['ball']<=3.e-8
        st.update(complete=True,selected_design=i,exploratory_updates=len(updates),final=total,true_independent=readable(j,fine,D),
            volume_results=moments,physical_gate_on_sampled_grids=good,new_spatial=int(good and merit(total,D)<merit(combined(sum(ref,[]),D),D)),
            analytic_three_center_argument_for_this_precise_family_if_donor_is_embedded=not updates,
            physical_status='the whole fixed g, continuous reach and normalized displacement require further validation')
    try:run()
    except Exception as err:st['error']=type(err).__name__+': '+str(err);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','selected_design','exploratory_updates','new_spatial',
            'final','physical_gate_on_sampled_grids','volume_results','exclusive_scientific_ns')},default=listify),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','observed','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.energy,a.observed,a.out)
