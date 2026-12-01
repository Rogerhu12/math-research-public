"""Repair the worst material-time Gram discrepancy of the received complete position and frozen metric."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
from fractions import Fraction
import numpy as np
from r938_solve_the_coherent_strong_sphere_from_the_full_image_and_material_return import digest,temporal_weights
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import prior_cover
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import CoherentLoops
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import install
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import install_jets
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_complete_physical_observations_with_two_moving_endpoints_of_the_coherent_sphere import global_wide_embedding
from r938_compact_tangent_corrections_at_the_actual_directional_metric_supports import (
    TangentAmbient,TangentShell,distinct_centers,amplitude_bounds,frame_update)
from r938_outward_four_time_material_tangents_of_the_actual_coherent_position import certify,ordered_tube,endpoint_chord
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import RADIUS
from r938_consecutive_schur_supports_for_a_joint_correction_of_two_physical_metric_frames import collect,spectral_step
from r938_four_direction_two_time_and_alternating_material_stresses import witnesses,affine_packet
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock as cubic_clock

def archive(path,pin,name):
    if path.stat().st_size!=pin['bytes']:raise ValueError('wrong original archive size')
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('wrong original archive hash')
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if Path(n).name==name]
        if len(names)!=1:raise ValueError('different original member list')
        raw=z.read(names[0])
        if 'member_sha256' in pin and (len(raw)!=pin['member_bytes'] or hashlib.sha256(raw).hexdigest()!=pin['member_sha256']):
            raise ValueError('the retained official state member differs')
        return json.loads(raw)

def controls(d,p):
    v=np.concatenate((np.asarray(d['node_coefficients'],dtype='<f8'),np.asarray(d['temporal_bubble_coefficients'],dtype='<f8')),axis=0)
    if d['identity']!=p['identity'] or digest(v)!=p['coefficient_sha256'] or d['coefficient_sha256']!=p['coefficient_sha256'] or d['total_exclusive_ns']!=p['exclusive_ns'] or d['working_retained']!=p['working_retained']:
        raise ValueError('original physical controls or received costs differ')
    return v

def main():
    ap=argparse.ArgumentParser()
    for k in ('request','partial','native','cover','transfer','selected','out'):ap.add_argument(k,type=Path)
    args=ap.parse_args();cfg=json.loads(args.request.read_bytes());args.out.mkdir(exist_ok=True,parents=True)
    parent=cfg['parent'];donor=archive(args.partial,parent,'state.json');q=controls(donor,parent)
    origin=cfg['underlying_92_geometry'];source=archive(args.native,origin,'state.json');f=controls(source,origin)
    receipt=archive(args.transfer,cfg['spine_transfer'],'summary.json')
    if donor['parent']!=origin or donor['source_time_convention']!='physical t = 1 - solver geometric parameter':
        raise ValueError('coherent orientation or original target changed')
    if (donor['physical_normal_radius']!=.082 or donor['physical_initial_whole_D_cap']!='41/50'
        or donor['time_nodes']!=cfg['times'] or donor['trials']!=parent['trials'] or donor['cursor']!=parent['cursor']
        or receipt['identity']!=cfg['spine_transfer']['identity'] or donor['previous_transfer_exclusive_ns']!=receipt['total_exclusive_ns']
        or np.any(q[0,:-3]) or not np.array_equal(q[0,-3:],np.eye(3))):
        raise ValueError('the actual wide generator, sampled path, or compact-end convention changed')
    dp=cfg['parent_design'];selected=archive(args.selected,dp,'state.json')
    previous=np.asarray(selected['complete_design_coordinates'],dtype='<f8')
    if (selected['identity']!=dp['identity'] or selected['parent']!=parent or selected['underlying_92_geometry']!=origin
            or selected['coefficient_sha256']!=dp['coefficient_sha256'] or digest(previous)!=dp['coefficient_sha256']
            or selected['working_retained']!=dp['working_retained'] or selected['total_exclusive_ns']!=dp['exclusive_ns']
            or selected['cursor']!=dp['cursor'] or selected['trials']!=dp['trials']
            or selected['selected_metric_identity']!=dp['selected_metric_identity']
            or selected['original_control_sha256']!=digest(q) or selected['frozen_wide_coefficient_sha256']!=digest(previous[0])
            or not np.array_equal(np.asarray(selected['frozen_wide_coefficients']),previous[0])
            or selected['status']!='finished'):
        raise ValueError('selected physical endpoint, induced metric or received account differs')
    original_cuts=[]
    for event in selected['history']:
        model=event.get('model',{});cuts=[]
        for row in event.get('attempts',[]):
            bound=row.get('bounds',{})
            D=Fraction(bound['complete_compact_diameter_upper']);a=Fraction(bound['material_lower']);b=Fraction(bound['image_lower'])
            cuts.append(dict(fraction=row['fraction'],retained=row['retained'],whole_initial_D_pass=D<=Fraction(41,50),
                material_pass=a>=3*D/10,image_pass=b>0,wide_embedding=bound['wide_geometry']['embedded_immersion_on_all_material'],
                wide_actual_change=bound['wide_displacement'],compact_new_bound=bound['compact_nonrigid_displacement'],
                reached_both_actual_grids=('peak_gram' in row),saved_geometry_if_measured={k:row[k] for k in
                    ('score','peak_gram','peak_curvature','peak_ball') if k in row}))
        original_cuts.append(dict(visit=event['visit'],selecting_material=event['selecting_material'],recorded_error=event.get('error'),
            recorded_model_separations=model.get('largest_model_remainders'),recorded_model_slacks=model.get('slack'),attempts=cuts))
    if len(original_cuts)!=dp['cursor'] or sum(len(e['attempts']) for e in original_cuts)!=dp['trials']:
        raise ValueError('incomplete received trial ledger')
    print('R938_PAID_ENDPOINT_SELECTION_HISTORY',json.dumps(original_cuts),flush=True)
    times=np.asarray(cfg['times']);end=len(times)-1;windows=donor['time_bubbles']
    def inherited(t):return np.einsum('i,ijd->jd',temporal_weights(times,windows,float(t)),q,optimize=True)
    cost={};stack=[];admin=0;start=time.perf_counter_ns();C=np.zeros((4,64,3));frozen=None
    visits=accept=trials=0;hist=[];reports=[];samples=[];certificate=None;endpoint={};center_labels=[];centers=[]
    original_contraction=Fraction(cfg['compact_contraction']);contraction=original_contraction;linear_labels=[];linear_centers=[];center_errors=[];strict_rows=[];strict_geometry=[]
    linear_radius=float(Fraction(cfg['first_jet_radius']))
    def pay(name,fn):
        tick=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-tick;cost[name]=cost.get(name,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def io(fn):
        nonlocal admin
        tick=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-tick;admin+=dt
            if stack:stack[-1]+=dt
    def fixed_identity(wide):
        n=len(previous[0])
        if np.array_equal(wide[:n],previous[0]) and not np.any(wide[n:]):return selected['selected_metric_identity']
        spec=dict(source=dp['source'],wide_coefficients=digest(wide),first_jet_labels=linear_labels,
            first_jet_centers=np.asarray(linear_centers).tolist(),first_jet_radius=linear_radius,
            source_shapes=[cfg['source_sha256'][k] for k in sorted(cfg['source_sha256']) if k.endswith('.py')])
        return hashlib.sha256(json.dumps(spec,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    def save(tag):
        fees={**cost,'unitemized_numerical_control':max(0,time.perf_counter_ns()-start-admin-sum(cost.values()))}
        out=dict(identity=cfg['identity'],parent=parent,underlying_92_geometry=origin,status=tag,original_control_sha256=digest(q),
            physical_time='physical t=1-geometric s',physical_initial_whole_D_cap='4/5',normal_radius='2/25',compact_contraction=str(contraction),
            recovered_patch_labels=center_labels,physical_material_centers=np.asarray(centers).tolist(),absolute_patch_radius=RADIUS,
            received_selected_material=dp,received_rejection_summary=original_cuts,first_jet_labels=linear_labels,first_jet_centers=np.asarray(linear_centers).tolist(),
            first_jet_center_errors=center_errors,first_jet_radius=linear_radius,strict_material_stresses=strict_rows,
            strict_geometry_at_actual_material_pairs=strict_geometry,
            wide_target='first form of the wide coherent position plus the stored first spatial Bernstein coefficient block',
            complete_design_coordinates=C.tolist(),coefficient_sha256=digest(C),frozen_wide_coefficients=None if frozen is None else frozen.tolist(),
            selected_metric_identity=None if frozen is None else fixed_identity(frozen),
            frozen_wide_coefficient_sha256=None if frozen is None else digest(frozen),parent_compact_q_sha256=digest(q[end]),actual_new_compact_modes_sha256=digest(C[-1]),
            newly_designed_physical_endpoints=endpoint,receiver_certificate=certificate,observations=samples,summaries=reports,
            history=hist,cursor=visits,trials=trials,working_retained=accept,total_exclusive_ns=sum(fees.values()),cost_ns=fees,continuous_solution=False)
        def write():
            path=args.out/'stage.tmp';path.write_text(json.dumps(out,allow_nan=False)+'\n');os.replace(path,args.out/'state.json')
        io(write);return out
    try:
        center_labels=selected['recovered_patch_labels'];centers=np.asarray(selected['physical_material_centers'])
        if previous.shape!=(4,64+6*len(centers),3):raise ValueError('saved physical control count differs')
        last_marks=selected['summaries'][-1]['free_common_metric_directional_tests']
        ranked=sorted((w for group in last_marks for w in group['witnesses']),key=lambda v:-v['trial_ratio'])
        old_samples=selected['observations']
        fixed_peaks=sorted(old_samples,key=lambda v:-v['operator'])
        labs=[fixed_peaks[0]['gram_peak'][0],ranked[0]['label'],fixed_peaks[0]['minimum'][0]]
        for i,r in enumerate(fixed_peaks):
            labs.extend((r['gram_peak'][0],ranked[i%len(ranked)]['label'],r['minimum'][0]))
        for r in sorted(old_samples,key=lambda v:-v['curvature'][0]):labs.append(r['curvature'][1])
        linear_labels,linear_centers,center_errors=pay('select_disjoint_tangent_fields_from_observed_four_time_supports',
            lambda:distinct_centers(labs,cfg['linear_center_count'],linear_radius))
        C=np.pad(previous,((0,0),(0,3*len(linear_centers)),(0,0)))
        strict_cost=Fraction(receipt['transfers']['beta_total_upper'])
        domain=prior_cover(args.cover,cfg['material_cover'])
        reg=[tuple(v) for v in source['registration_basis_labels']]
        loops=[tuple(v) for v in source['normal_disk_centers']];mobile=[tuple(v) for v in source['mobile_support_labels']]
        local=[tuple(v) for v in source['localized_cartesian_jet_centers']]
        previous_pairs=cfg['comparison_pairs']
        def setup():
            h=set(reg+loops+mobile+local+list(map(tuple,linear_labels)))
            for pair in previous_pairs:h.update(map(tuple,pair['labels']))
            for r in old_samples:h.update(map(tuple,(r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],*r['diameter'])))
            for d in (source,donor):
                for r in d['selected']+d['independent']:
                    h.update(tuple(v) for v in (r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],*r['diameter']))
            model=TangentAmbient(source,f[end],domain[2],centers,float(contraction),linear_centers,linear_radius)
            nets=[]
            for i,n in enumerate(cfg['grids']):
                m=CoherentLoops(n,h,chart(reg)[:,0],loops,independent=i==2)
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[end],domain[2])
                if m.nvar!=q.shape[1]:raise ValueError('partial cohort coordinates differ')
                nets.append(TangentShell(m,model,inherited,.080))
            return nets
        nets=pay('restore_true_closed_fields_and_construct_the_global_cubic_cartesian_basis',setup)
        certificate=selected['receiver_certificate']
        if certificate['endpoint_sha256']!=digest(q[end]) or not certificate['both_orientation_specific_endpoint_tests']:
            raise ValueError('the selected shape gives the wrong full-surface endpoint antecedent')
        Dold=Fraction(certificate['physical_initial_diameter_upper'])
        def endpoint_controls(value):
            compact_budget=amplitude_bounds(value[-1],len(centers),linear_radius)
            need=max(original_contraction,1-(Fraction(4,5)-2*compact_budget['absolute_position'])/Dold)
            scale=1<<30
            d=Fraction(-(-need.numerator*scale//need.denominator),scale)
            return d,compact_budget
        def supports(value):
            first=previous.shape[1]
            if np.any(value[0,64:first]):raise ArithmeticError('old centered quadratic fields must vanish on the wide end')
            broad=global_wide_embedding(value[0,:64]);wide=amplitude_bounds(value[0],len(centers),linear_radius)
            m=Fraction(broad['full_chord_lower_factor'])-wide['added_first_derivative']
            g=dict(broad,local_wide_derivative=str(wide['added_first_derivative']),
                actual_global_chord_lower=str(m),embedded_immersion_on_all_material=bool(m>0))
            d,margins=endpoint_controls(value);e0=margins['absolute_position'];e1=wide['absolute_position']
            e=e0+e1+d*Dold;D=(1-d)*Dold+2*e0
            a=Fraction(certificate['material_lower'])-e;b=Fraction(certificate['physical_delta_E_lower'])-e
            return dict(first_jet_bounds={k:str(v) for k,v in margins.items()},wide_geometry=g,
                complete_compact_diameter_upper=str(D),material_lower=str(a),image_lower=str(b),actual_contraction=str(d),
                required_radius_upper=str(D/10),both_amplitudes=bool(0<=d<=Fraction(1,16) and a>=3*D/10 and b>0 and D<=Fraction(4,5)),
                compact_nonrigid_displacement=str(e0),wide_displacement=str(e1),contraction_cost_after_translation=str(d*Dold),
                independently_moving_compact_controls_sha256=digest(value[-1]),received_compact_coefficients=digest(q[end]))
        endpoint=pay('complete_wide_end_embedding_and_two_endpoint_amplitudes',lambda:supports(C))
        if not endpoint['both_amplitudes'] or not endpoint['wide_geometry']['embedded_immersion_on_all_material']:
            raise ArithmeticError('the contracted initial shape or wide embedding exceeds the declared global endpoint budget')
        current_packets={};trial_packets={};trial_input=None;trial_contraction=contraction
        def evaluate(net,t,value):
            nonlocal trial_packets,trial_input,trial_contraction
            if value is C:
                net.ambient.contraction=float(contraction);bag=current_packets
            else:
                if trial_input is not value:
                    trial_packets={};trial_input=value;trial_contraction=endpoint_controls(value)[0]
                net.ambient.contraction=float(trial_contraction);bag=trial_packets
            key=(id(net),float(t))
            if key not in bag:
                bag[key]=pay('actual_frozen_metric_six_spatial_jets_curvatures_and_ordered_contacts',lambda:net.evaluate(float(t),value))
            return bag[key]
        observed=sorted({float(r['solver_geometric_time']) for r in donor['selected']+donor['independent']})
        def record(tag,value):
            output=[];witness_sets=[]
            for cnt,net in enumerate(nets[1:]):
                extra_t=[(a+b)/2 for a,b in zip(times[:-1],times[1:])] if cnt else []
                ts=sorted(set(observed+extra_t));tangents=[]
                for t in ts:
                    row,packet=evaluate(net,t,value)
                    output.append(dict(row,net='independent' if cnt else 'working'))
                    tangents.append(packet['Y'][:,1:3].copy())
                marks=pay('all_observed_times_four_balanced_directions_on_the_actual_first_forms',
                    lambda:witnesses(ts,tangents,packet['W'],net.labels))
                witness_sets.append(dict(net='independent' if cnt else 'working',witnesses=marks))
            samples[:]=output
            def peak(g):
                r=max(output,key=g);return [float(g(r)),r['physical_time'],r['net']]
            s=dict(stage=tag,accepted=accept,cursor=visits,peak_metric=peak(lambda r:r['operator']),
                peak_curvature=peak(lambda r:r['curvature'][0]),peak_ball=peak(lambda r:r['balls'][0]),
                minimum_normalized_gram_eigenvalue=min(r['minimum'][1] for r in output),wide_target_sha256=digest(value[0]),endpoint=endpoint,free_common_metric_directional_tests=witness_sets)
            reports.append(s);io(lambda:print('R938_TWO_MOVING_GRAMS_CHECK',json.dumps(s),flush=True));save(tag)
        save('restored original partial, global embedding and both endpoint amplitudes')
        record('restored complete field and its frozen wide metric with zero tangent corrections',C)
        schedule=time.monotonic()
        for visit in range(cfg['joint_visits']):
            if time.monotonic()-schedule>=cfg['wall_seconds']:break
            design=(visit<cfg['design_visits'] and time.monotonic()-schedule<cfg['design_seconds'])
            if not design and frozen is None:frozen=C[0].copy();save('froze the physically attained wide metric')
            def key(r):return 1.5*r['operator']+max(0.,r['curvature'][0]-1.,r['balls'][0]-1.)
            bad=sorted(samples,key=key,reverse=True)
            mark=ranked[visit%min(8,len(ranked))]
            mark_times=[a['time'] for group in ('positive','negative') for a in mark[group]]
            peakrow=max(samples,key=lambda r:r['operator'])
            active=[0.,1.,peakrow['solver_geometric_time'],*mark_times,previous_pairs[visit%len(previous_pairs)]['geometric_time']]
            for j in (visit%min(10,len(bad)),(visit*7+4)%len(bad)):
                t=bad[j]['solver_geometric_time']
                if all(abs(t-v)>.018 for v in active):active.append(t)
            if len(active)<3:active.append(float(times[1+visit%(len(times)-2)]))
            active=sorted(set(active))
            guard=sorted(set(active+[observed[(visit*3+4)%len(observed)],observed[(visit*11+7)%len(observed)]]))
            def read(value):
                return [evaluate(net,t,value)[0] for net in nets[1:] for t in guard]
            before=read(C)
            def score(rs):
                v=np.array([1.35*np.log1p(r['operator'])+.9*np.log1p(r['curvature'][0])+np.log1p(r['balls'][0])
                    +.4*max(0.,-np.log(max(1.e-14,r['minimum'][1]))) for r in rs])
                return float(v.mean()+.6*v.max())
            old=score(before)
            # Two fresh complete geometry grids contribute actual matrix rows. No measurement at a
            # different target is used as an objective value. The full guard repeats at proposed c.
            packets=[]
            for net in (nets[0],nets[2]):
                packets.append({t:evaluate(net,t,C)[1] for t in active})
            def slab():
                strength=np.zeros(C.shape[1])
                for net,rows in zip((nets[0],nets[2]),packets,strict=True):
                    for t in active:
                        y=rows[t];G=y['W']@y['Y'][:,1:3];ev=np.linalg.eigvalsh(G@G.transpose(0,2,1))
                        ids=np.unique(np.r_[np.argsort(ev[:,0])[:7],np.argsort(-ev[:,1])[:7],np.argsort(-abs(y['k']).max(axis=1))[:7]])
                        strength+=np.linalg.norm(net.bernstein[ids,1:3],axis=(0,1))
                g=visit%len(centers)
                which=np.unique(np.r_[np.argsort(-strength[:64])[:12],np.roll(np.arange(64),-7*visit)[:8],
                    np.arange(64+6*g,70+6*g),np.argsort(-strength[64:])[:6]+64])
                first_col=previous.shape[1]
                which=np.unique(np.r_[which,first_col+np.argsort(-strength[first_col:])[:9],
                    first_col+np.arange(3)+3*(visit%len(linear_centers))])
                u,l=cfg['fixed_gram_targets'][visit%len(cfg['fixed_gram_targets'])]
                if visit%2==0:
                    return frame_update(nets[0],active,packets[0],cubic_clock,C,linear_labels,which,l,u,cfg['trust'][visit%len(cfg['trust'])],select_wide=design)
                data=[];geom=[];stress=[];marks=[]
                for net,rs in zip((nets[0],nets[2]),packets,strict=True):
                    offset=len(data)
                    selected=witnesses(active,[rs[t]['Y'][:,1:3] for t in active],rs[active[0]]['W'],net.labels)
                    for mark in selected:
                        ix=offset+active.index(mark['positive'][0]['time'])
                        stress.append((ix,affine_packet(mark,rs,net.bernstein,which,cubic_clock)))
                    marks.append(selected)
                    data.extend(collect(net,rs,C,active,which,cfg['sites']))
                    geom.extend(net.geo_rows(rs[t],t,C,which,cfg['contact_sites']) for t in active)
                u,l=cfg['fixed_gram_targets'][visit%len(cfg['fixed_gram_targets'])]
                delta,metadata=spectral_step(data,geom,C,which,cfg['wide_control_bound'],cfg['trust'][visit%len(cfg['trust'])],l,u,freeze_wide=not design,stresses=stress)
                metadata['finite_four_frame_supports']=marks
                return delta,metadata
            attempt=dict(visit=visit,selecting_material=design,actual_geometric_times=active,guard_times=guard,attempts=[])
            hist.append(attempt);visits+=1
            try:
                delta,model=pay('two_moving_full_gram_schur_cones_and_real_normal_geometry_in_one_three_dimensional_step',slab)
                attempt['model']=model
                save('the physical endpoint design direction is available')
                for f0 in cfg['fractions']:
                    new=C+f0*delta;trials+=1
                    if frozen is not None and not np.array_equal(new[0],frozen):raise ArithmeticError('fixed metric changed')
                    proof=pay('whole_perturbation_of_the_wide_endpoint_and_new_strict_amplitudes',lambda:supports(new))
                    allowed=proof['both_amplitudes'] and proof['wide_geometry']['embedded_immersion_on_all_material']
                    if not allowed:
                        attempt['attempts'].append(dict(fraction=f0,bounds=proof,retained=False));continue
                    after=read(new);value=score(after)
                    envelope=all(max(g(r) for r in after)<=1.025*max(1.,max(g(r) for r in before))
                        for g in (lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0]))
                    keep=bool(max(r['operator'] for r in after)<max(r['operator'] for r in samples)-1.e-9 and envelope and not any(r['coincidences'] for r in after))
                    attempt['attempts'].append(dict(fraction=f0,bounds=proof,score=value,retained=keep,
                        peak_gram=max(r['operator'] for r in after),peak_curvature=max(r['curvature'][0] for r in after),peak_ball=max(r['balls'][0] for r in after)))
                    if keep:
                        full=[]
                        for netname,net in zip(('working','independent'),nets[1:],strict=True):
                            for stamp in sorted({r['solver_geometric_time'] for r in samples if r['net']==netname}):
                                rr=evaluate(net,stamp,new)[0];full.append(dict(rr,net=netname))
                        def maxima(ob):
                            return [max(r['operator'] for r in ob),max(r['curvature'][0] for r in ob),max(r['balls'][0] for r in ob)]
                        prevmax=maxima(samples);nextmax=maxima(full)
                        keep=(nextmax[0]<prevmax[0]-1.e-9 and all(n<=1.025*max(1.,p) for n,p in zip(nextmax[1:],prevmax[1:],strict=True))
                              and not any(r['coincidences'] for r in full))
                        attempt['attempts'][-1].update(full_sample_before=prevmax,full_sample_after=nextmax,retained=bool(keep))
                        if keep:
                            C=new;endpoint=proof;contraction=Fraction(proof['actual_contraction']);accept+=1;samples[:]=full
                            current_packets=trial_packets;trial_packets={};trial_input=None
                            save('reduced the actual maximum Gram error on both full sampled space-time grids')
                            break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:attempt['error']=repr(ex)
            save('evaluated coupled actual physical trial')
            if visit%4==3:record('coupled visit '+str(visit+1),C)
        if frozen is None:frozen=C[0].copy()
        record('final after freezing the truly attained wide metric',C)
        final_marks=reports[-1]['free_common_metric_directional_tests']
        tested=set()
        for group in final_marks:
            for witness in group['witnesses'][:cfg['strict_witnesses_per_net']]:
                label=tuple(witness['label'])
                if label in tested:continue
                tested.add(label)
                try:
                    proof=pay('outward_coherent_tangents_at_every_actual_stress_time',
                        lambda:certify(witness,source,f[end],domain[2],times,windows,q,strict_cost,
                            design=C,quadratic_centers=centers,contraction=contraction,
                            linear_centers=linear_centers,linear_radius=linear_radius))
                    strict_rows.append(dict(net=group['net'],coefficient_sha256=digest(C),certificate=proof))
                except (ArithmeticError,ValueError,OverflowError) as ex:
                    strict_rows.append(dict(net=group['net'],label=list(label),coefficient_sha256=digest(C),unresolved=repr(ex)))
                save('retained actual labelled derivative enclosure')
        if accept and ranked:
            received=np.pad(previous,((0,0),(0,3*len(linear_centers)),(0,0)))
            original_mark=ranked[0]
            try:
                bound=pay('first_outward_read_of_the_received_dominating_two_time_tangent',
                    lambda:certify(original_mark,source,f[end],domain[2],times,windows,q,strict_cost,
                        design=received,quadratic_centers=centers,contraction=original_contraction,
                        linear_centers=linear_centers,linear_radius=linear_radius))
                strict_rows.append(dict(source='received 28-visit position',coefficient_sha256=digest(previous),certificate=bound))
            except (ArithmeticError,ValueError,OverflowError) as ex:
                strict_rows.append(dict(source='received 28-visit position',label=original_mark['label'],unresolved=repr(ex)))
            save('outward receipt of the original 28-visit material tangent')
        common=dict(design=C,quadratic_centers=centers,contraction=contraction,linear_centers=linear_centers,
            linear_radius=linear_radius)
        args_world=(source,f[end],domain[2],times,windows,q,strict_cost)
        dr=max((r for r in samples if r['physical_time']==0.),key=lambda row:row['finite_diameter'])
        try:
            physical_D=pay('outward_distance_of_two_actual_compact_endpoint_labels',
                lambda:endpoint_chord(*dr['diameter'],1.,*args_world,**common))
            strict_geometry.append(dict(kind='physical initial diameter lower from two true labels',bound=physical_D))
        except (ArithmeticError,ValueError,OverflowError) as ex:
            strict_geometry.append(dict(kind='physical initial diameter lower',unresolved=repr(ex)))
        save('actual compact endpoint lower and preceding tangent enclosure')
        # Each source order uses its own implicit cofactor normal. The two labels giving the
        # original outward violation and an original one-ulp pair remain independently identifiable.
        worst=max(samples,key=lambda r:r['balls'][0])
        requests=[dict(labels=worst['balls'][1:3],geometric_time=worst['solver_geometric_time'],halfwidth=2.**-16),
            *previous_pairs]
        seen=set()
        for a in requests:
            key=(tuple(map(tuple,a['labels'])),a['geometric_time'],a['halfwidth'])
            if key in seen:continue
            seen.add(key)
            try:
                read=pay('two_outward_material_orders_with_rational_scaled_one_ulp_ray_differences',
                    lambda:ordered_tube(*a['labels'],a['geometric_time'],a['halfwidth'],*args_world,
                        radius=Fraction(2,25),**common))
                strict_geometry.append(dict(kind='whole continuous ordered pair and time window',bound=read))
            except (ArithmeticError,ValueError,OverflowError) as ex:
                strict_geometry.append(dict(kind='whole ordered pair and time window',request=a,unresolved=repr(ex)))
            save('retained both directional ball results or their unresolved enclosure')
        out=save('finished');io(lambda:print('R938_TWO_MOVING_GRAMS_FINAL',json.dumps({k:out[k] for k in ('identity','selected_metric_identity','coefficient_sha256','working_retained','cursor','trials','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as ex:
        save('failed with real retained design state: '+repr(ex));raise

if __name__=='__main__':main()
