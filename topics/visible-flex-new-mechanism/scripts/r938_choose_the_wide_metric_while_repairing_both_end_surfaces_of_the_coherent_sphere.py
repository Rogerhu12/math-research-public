"""Choose a physical wide-end reference together with the path, then freeze that exact field."""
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
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes,CompactInitial
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_complete_physical_observations_with_two_moving_endpoints_of_the_coherent_sphere import DesignAmbient,DesignShell,global_wide_embedding,whole_endpoint_perturbation
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import patch_centers,RADIUS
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
    for k in ('request','partial','native','cover','transfer','out'):ap.add_argument(k,type=Path)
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
    times=np.asarray(cfg['times']);end=len(times)-1;windows=donor['time_bubbles']
    def inherited(t):return np.einsum('i,ijd->jd',temporal_weights(times,windows,float(t)),q,optimize=True)
    cost={};stack=[];admin=0;start=time.perf_counter_ns();C=np.zeros((4,64,3));frozen=None
    visits=accept=trials=0;hist=[];reports=[];samples=[];certificate=None;endpoint={};center_labels=[];centers=[]
    contraction=Fraction(cfg['compact_contraction'])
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
        spec=dict(position_model=cfg['wide_physical_generator'],source_sha256=cfg['source_sha256'],
                  geometric_source=origin['source'],wide_coefficient_sha256=digest(wide),underlying_wide_q_sha256=digest(q[0]))
        return hashlib.sha256(json.dumps(spec,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    def save(tag):
        fees={**cost,'unitemized_numerical_control':max(0,time.perf_counter_ns()-start-admin-sum(cost.values()))}
        out=dict(identity=cfg['identity'],parent=parent,underlying_92_geometry=origin,status=tag,original_control_sha256=digest(q),
            physical_time='physical t=1-geometric s',physical_initial_whole_D_cap='41/50',normal_radius='41/500',compact_contraction=str(contraction),
            recovered_patch_labels=center_labels,physical_material_centers=np.asarray(centers).tolist(),absolute_patch_radius=RADIUS,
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
        center_labels,centers=pay('recover_separated_real_curvature_peaks_including_the_compact_initial_endpoint',lambda:patch_centers(donor,cfg['maximum_local_patches']))
        C=np.zeros((4,64+6*len(centers),3))
        domain=prior_cover(args.cover,cfg['material_cover'])
        reg=[tuple(v) for v in source['registration_basis_labels']]
        loops=[tuple(v) for v in source['normal_disk_centers']];mobile=[tuple(v) for v in source['mobile_support_labels']]
        local=[tuple(v) for v in source['localized_cartesian_jet_centers']]
        def setup():
            h=set(reg+loops+mobile+local)
            for d in (source,donor):
                for r in d['selected']+d['independent']:
                    h.update(tuple(v) for v in (r['gram_peak'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],*r['diameter']))
            model=DesignAmbient(source,f[end],domain[2],centers,float(contraction))
            nets=[]
            for i,n in enumerate(cfg['grids']):
                m=CoherentLoops(n,h,chart(reg)[:,0],loops,independent=i==2)
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[end],domain[2])
                if m.nvar!=q.shape[1]:raise ValueError('partial cohort coordinates differ')
                nets.append(DesignShell(m,model,inherited,.082))
            return nets
        nets=pay('restore_true_closed_fields_and_construct_the_global_cubic_cartesian_basis',setup)
        certificate=next((r for r in reversed(donor['whole_endpoint_checks']) if r.get('endpoint_sha256')==digest(q[end]) and r.get('both_orientation_specific_endpoint_tests')),None)
        if certificate is None:
            ef={k:{j:Fraction(w) for j,w in v.items()} for k,v in receipt['transfers']['spines'].items()}
            ref=float(donor['wide_reference_whole_diameter_bound'])
            def recompute():
                box=CompactInitial(domain,source,f[end],domain[2],ef,ref,True)
                center=nets[1].parent(1.)[:,0].mean(axis=0)
                return dict(box.strict(q[end],center,cfg['reversal_children']),endpoint_sha256=digest(q[end]))
            certificate=pay('complete_bounds_for_a_changed_actual_partial_endpoint',recompute)
        def supports(value):
            if np.any(value[0,64:]):raise ArithmeticError('centered local patches must vanish on the smoothly embedded wide end')
            g=global_wide_embedding(value[0,:64]);e1=Fraction(g['whole_endpoint_displacement_upper'])
            e0=whole_endpoint_perturbation(value[-1]);Dold=Fraction(certificate['physical_initial_diameter_upper'])
            # Recenter about any single old compact-image point by a rigid translation.
            # Then the contraction costs at most contraction*Dold at the endpoint.
            e=e0+e1+contraction*Dold
            D=(1-contraction)*Dold+2*e0
            a=Fraction(certificate['material_lower'])-e
            b=Fraction(certificate['physical_delta_E_lower'])-e
            return dict(wide_geometry=g,complete_compact_diameter_upper=str(D),material_lower=str(a),image_lower=str(b),
                required_radius_upper=str(D/10),both_amplitudes=bool(a>=3*D/10 and b>0 and D<=Fraction(41,50)),
                compact_nonrigid_displacement=str(e0),wide_displacement=str(e1),contraction_cost_after_translation=str(contraction*Dold),
                independently_moving_compact_controls_sha256=digest(value[-1]),received_compact_coefficients=digest(q[end]))
        endpoint=pay('complete_wide_end_embedding_and_two_endpoint_amplitudes',lambda:supports(C))
        if not endpoint['both_amplitudes'] or not endpoint['wide_geometry']['embedded_immersion_on_all_material']:
            raise ArithmeticError('the contracted initial shape or wide embedding exceeds the declared global endpoint budget')
        def evaluate(net,t,value):
            return pay('actual_selected_wide_metric_all_six_spatial_jets_curvatures_and_two_ordered_contact_directions',lambda:net.evaluate(float(t),value))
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
                minimum_stretch=peak(lambda r:-r['minimum'][1]),wide_target_sha256=digest(value[0]),endpoint=endpoint,free_common_metric_directional_tests=witness_sets)
            reports.append(s);io(lambda:print('R938_TWO_MOVING_GRAMS_CHECK',json.dumps(s),flush=True));save(tag)
        save('restored original partial, global embedding and both endpoint amplitudes')
        record('same inherited controls with the new smooth compact-end contraction before material selection',C)
        schedule=time.monotonic()
        for visit in range(cfg['joint_visits']):
            if time.monotonic()-schedule>=cfg['wall_seconds']:break
            design=(visit<cfg['design_visits'] and (time.monotonic()-schedule)<cfg['design_seconds'])
            if not design and frozen is None:
                frozen=C[0].copy();save('fixed the selected wide-end first fundamental form')
            def key(r):return max(r['operator'],r['curvature'][0]-1,r['balls'][0]-1,.35-r['minimum'][1])
            bad=sorted(samples,key=key,reverse=True)
            active=[0.,1.]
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
                    keep=bool(value<old-1.e-8 and envelope and not any(r['coincidences'] for r in after))
                    attempt['attempts'].append(dict(fraction=f0,bounds=proof,score=value,retained=keep,
                        peak_gram=max(r['operator'] for r in after),peak_curvature=max(r['curvature'][0] for r in after),peak_ball=max(r['balls'][0] for r in after)))
                    if keep:
                        C=new;endpoint=proof;accept+=1;break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:attempt['error']=repr(ex)
            save('evaluated coupled actual physical trial')
            if visit%4==3:record('coupled visit '+str(visit+1),C)
        if frozen is None:frozen=C[0].copy()
        record('final same frozen material',C)
        out=save('finished');io(lambda:print('R938_TWO_MOVING_GRAMS_FINAL',json.dumps({k:out[k] for k in ('identity','selected_metric_identity','coefficient_sha256','working_retained','cursor','trials','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as ex:
        save('failed with real retained design state: '+repr(ex));raise

if __name__=='__main__':main()
