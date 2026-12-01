"""Freeze the actual seven-update compact endpoint metric and fit both physical ends and marked global spherical area charts."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path
import time
import numpy as np
from r938_fit_the_two_physical_tangent_planes_of_the_returned_coherent_sphere import archive,controls
from r938_solve_the_coherent_strong_sphere_from_the_full_image_and_material_return import digest,temporal_weights
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import prior_cover
from r938_all_material_charts_and_cap_frames_of_the_coherent_reversed_strong_sphere import CoherentLoops
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import install
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import install_jets
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_compact_tangent_corrections_at_the_actual_directional_metric_supports import TangentAmbient,TangentShell
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import extrema
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import Observed,rows


from r938_unregistered_whole_image_chords_for_the_true_strong_sphere_and_its_ellipsoidal_corrections import stencil
from r938_actual_compact_endpoint_tangent_frames_and_a_complete_bound_for_overlapping_physical_fields import maximal_box_overlaps


from r938_independent_temporal_bands_for_the_physical_extrema_of_the_selected_sphere import TimeBands,whole_end,scores,direction,accept
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import Recharted,descriptor
from r938_axial_material_registration_preserving_the_complete_sphere_and_its_locked_amplitude_supports import support_labels
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_joint_positive_triangular_material_charts_and_cartesian_tangents_on_the_compact_strong_endpoint import CoupledCharts,cuts as joint_rows,solve as joint_direction
from collections import Counter
from r938_marked_positive_angular_area_transport_on_the_actual_compact_sphere import AreaCharts,make_plan,separated_axes,unit_jets
from r938_compact_metric_displacements_of_both_free_endpoints_and_the_full_angular_area_map import lock_bounds,two_endpoints


def main():
    p=argparse.ArgumentParser()
    for name in ('request','attained','partial','original','cover','previous','bands','registered','coupled','interrupted','out'):p.add_argument(name,type=Path)
    a=p.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    pin=c['parent'];saved=archive(a.attained,pin,'state.json')
    C=np.asarray(saved['complete_design_coordinates']);fixed=np.asarray(saved['frozen_wide_coefficients'])
    if (saved['identity']!=pin['identity'] or saved['selected_metric_identity']!=pin['selected_metric_identity']
            or saved['coefficient_sha256']!=pin['q'] or digest(C)!=pin['q'] or not np.array_equal(fixed,C[0])
            or digest(fixed)!=pin['wide_q'] or saved['frozen_wide_coefficient_sha256']!=pin['wide_q']
            or saved['cursor']!=pin['cursor'] or saved['working_retained']!=pin['accepted'] or saved['trials']!=pin['trials']
            or saved['total_exclusive_ns']!=pin['exclusive_ns'] or saved['parent']!=c['partial'] or saved['underlying_92_geometry']!=c['original']):
        raise ValueError('incomplete 3-change material, positions or fee')
    partial=archive(a.partial,c['partial'],'state.json');q=controls(partial,c['partial'])
    source=archive(a.original,c['original'],'state.json');f=controls(source,c['original'])
    stamps=np.asarray(partial['time_nodes']);windows=partial['time_bubbles']
    if saved['original_control_sha256']!=digest(q) or saved['parent_compact_q_sha256']!=digest(q[len(stamps)-1]):
        raise ValueError('wrong original controls in the material-selected return')
    previous=archive(a.previous,c['previous'],'state.json');pp=c['previous']
    if (previous['identity']!=pp['identity'] or previous['parent']!=pin or previous['received_fifty']!=c['fifty']
            or previous['frozen_metric_identity']!=pin['selected_metric_identity']
            or previous['cursor']!=pp['cursor'] or previous['trials']!=pp['trials']
            or previous['working_retained']!=pp['accepted'] or previous['total_exclusive_ns']!=pp['exclusive_ns']
            or previous['retained_design_sha256']!=digest(C) or previous['wide_sha256']!=pin['wide_q']):
        raise ValueError('incorrect thirty-six visit state or material')
    reg0=np.asarray(previous['registration']);sp0=np.asarray(previous['cartesian'])
    if (digest(reg0)!=pp['registration_q'] or digest(sp0)!=pp['cartesian_q']
            or digest(reg0)!=previous['registration_sha256'] or digest(sp0)!=previous['cartesian_sha256']
            or np.any(reg0) or np.any(sp0)):
        raise ValueError('the band reconstruction expects the actual zero retained additions')
    reasons=Counter();models=Counter();unsupported=[]
    for event in previous['history']:
        model=event['model'];models[model.get('strategy',model.get('message','other'))]+=1
        unsupported.extend(model.get('unsupported_active',[]))
        for trial in event.get('attempts',[]):
            key=('whole endpoint bounds' if not trial['endpoints'] else 'unregistered partner'
                if 'active_spectrum' not in trial else 'active Gram' if 'all_measured' not in trial else 'whole comparison')
            reasons[key]+=1
    if sum(reasons.values())!=pp['trials']:raise ValueError('incomplete saved trial history')
    print('R938_TRUE_36_REJECTIONS',json.dumps(dict(reasons=dict(reasons),models=dict(models),
        unsupported_peak_labels=unsupported,fee=previous['total_exclusive_ns'])),flush=True)
    receipt=saved['newly_designed_physical_endpoints'];gp=previous['spatial_patches']
    if sp0.shape!=(4,10*len(gp),3) or not previous['complete_endpoint_bounds']['qualified_endpoints']:
        raise ValueError('invalid retained spatial basis or endpoint certificate')
    nodes=np.asarray(c['phase_knots']);Q=np.zeros((len(nodes),sp0.shape[1],3))
    bp=c['bands'];bands=archive(a.bands,bp,'state.json');Q=np.asarray(bands['appended_controls'],dtype=float)
    if (bands['identity']!=bp['identity'] or bands['previous']!=pp or bands['attained']!=pin
            or bands['frozen_metric_identity']!=pin['selected_metric_identity'] or bands['phase_knots']!=nodes.tolist()
            or Q.shape!=(len(nodes),sp0.shape[1],3) or np.any(Q[0]) or digest(Q)!=bp['q']
            or bands['coefficient_sha256']!=bp['q'] or bands['visits']!=bp['cursor']
            or len(bands['search_history'])!=bp['cursor'] or bands['endpoint_and_interior_changes']!=bp['accepted']
            or bands['trials']!=bp['trials'] or bands['exclusive_ns']!=bp['exclusive_ns']
            or sum(bands['cost_ns'].values())!=bp['exclusive_ns'] or not bands['strict_endpoint_supports']['qualified']
            or bands['spatial_patches']!=gp or bands['radius']!=c['radius']):
        raise ValueError('different returned material, time-dependent physical field, endpoint receipt or scientific account')
    rp=c['registered'];returned=archive(a.registered,rp,'state.json');registeredQ=np.asarray(returned['appended_controls'],dtype=float)
    if (returned['identity']!=rp['identity'] or returned['bands']!=bp or returned['previous']!=pp
        or returned['frozen_metric_identity']!=pin['selected_metric_identity'] or returned['phase_knots']!=nodes.tolist()
        or returned['coefficient_sha256']!=rp['q'] or digest(registeredQ)!=rp['q'] or np.any(registeredQ[0])
        or returned['visits']!=rp['cursor'] or len(returned['search_history'])!=rp['cursor']
        or returned['trials']!=rp['trials'] or returned['endpoint_and_interior_changes']!=rp['accepted']
        or returned['registration_changes']!=rp['registration_changes'] or returned['physical_changes']!=rp['physical_changes']
        or len(returned['material_changes'])!=rp['registration_changes']
        or returned['exclusive_ns']!=rp['exclusive_ns'] or sum(returned['cost_ns'].values())!=rp['exclusive_ns']
        or returned['radius']!=c['radius'] or not returned['strict_endpoint_supports']['qualified']):
        raise ValueError('different registered sphere, measured coefficients or saved costs')
    Q=registeredQ;gp=returned['spatial_patches']
    if Q.shape!=(len(nodes),10*len(gp),3):raise ValueError('different ten-change physical dictionary')
    retained_charts=list(returned['material_changes']);plans=[];transition_labels=set();chart_accepts=0;space_accepts=0
    seven_pin=c['coupled'];seven=archive(a.coupled,seven_pin,'state.json');operand=np.asarray(seven['appended_controls'],dtype=float)
    if (seven['identity']!=seven_pin['identity'] or seven['registered']!=rp or seven['previous']!=pp
        or seven['frozen_metric_identity']!=pin['selected_metric_identity'] or seven['phase_knots']!=nodes.tolist()
        or digest(operand)!=seven_pin['q'] or seven['coefficient_sha256']!=seven_pin['q']
        or seven['exclusive_ns']!=seven_pin['exclusive_ns'] or sum(seven['cost_ns'].values())!=seven_pin['exclusive_ns']
        or seven['trials']!=seven_pin['trials'] or len(seven['search_history'])!=seven_pin['cursor']
        or seven['visits']!=seven_pin['cursor'] or seven['endpoint_and_interior_changes']!=seven_pin['accepted']
        or seven['accepted_material_steps']!=3 or seven['coupled_updates']!=3 or seven['physical_changes']!=7
        or seven['received_material_map_count']!=4 or seven['new_material_map_count']!=21
        or len(seven['material_changes'])!=seven['material_map_count'] or seven['material_map_count']!=25
        or np.any(operand[0]) or not seven['strict_endpoint_supports']['qualified'] or seven['radius']!=c['radius']):
        raise ValueError('different attained seven-update positions, material maps, time, endpoint receipt or cost')
    Q=operand.copy();gp=seven['spatial_patches'];retained_charts=list(seven['material_changes'])
    if Q.shape!=(len(nodes),10*len(gp),3):raise ValueError('inconsistent Cartesian atlas width')
    parent_band_q=digest(Q);mixed_steps=0;diagnostics={};target_provenance=c['frozen_target']
    locked=set(map(tuple,previous['locked_old_support_labels']))|set(support_labels(source))
    rotor=None;lock_data=None;reference_Q=None
    resume_pin=c['interrupted'];prior=archive(a.interrupted,resume_pin,'state.json')
    prior_Q=np.asarray(prior['appended_controls'])
    if (prior['identity']!=resume_pin['identity'] or prior['coupled']!=seven_pin or
        prior['frozen_compact_metric']!=target_provenance or prior['frozen_metric_identity']!=target_provenance['identity'] or
        prior['physical_endpoint_baseline']['source_atlas_count']!=25 or prior['phase_knots']!=nodes.tolist() or
        prior['radius']!=c['radius'] or prior['coefficient_sha256']!=digest(prior_Q) or
        prior['received_band_sha256']!=digest(operand) or not prior['strict_endpoint_supports']['qualified'] or
        prior['endpoint_and_interior_changes']!=2 or len(prior['search_history'])!=prior['visits'] or
        prior['trials']!=sum(len(v['attempts']) for v in prior['search_history']) or
        prior['material_map_count']!=len(prior['material_changes']) or prior['received_material_map_count']!=25 or
        prior['exclusive_ns']!=sum(prior['cost_ns'].values()) or not prior['status'].startswith('failed after recorded numerical work')):
        raise ValueError('different saved two-update positions, charts, frozen metric or fee')
    saved_history=dict(archive=resume_pin,q=digest(prior_Q),visits=prior['visits'],trials=prior['trials'],
        cost_ns=prior['cost_ns'],exclusive_ns=prior['exclusive_ns'],accepted=prior['endpoint_and_interior_changes'],
        marked_changes=prior['registration_changes'],physical_changes=prior['physical_changes'],material_maps=prior['material_map_count'],
        old_summary=prior['summaries'][-1],old_endpoint_receipt=prior['strict_endpoint_supports'],status=prior['status'])
    print('R938_TWO_UPDATE_PAID_LEDGER',json.dumps(saved_history),flush=True)

    numerical=time.perf_counter_ns();admin=0;fees={};stack=[]
    hist=[];progress=[];records={};trials=accepted=0;proof=None;times=[]
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(key,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[key]=fees.get(key,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        cost={**fees,'numerical_control':max(0,time.perf_counter_ns()-numerical-admin-sum(fees.values()))}
        def write():
            result=dict(interrupted=resume_pin,received_two_update_ledger=saved_history,coupled=seven_pin,frozen_compact_metric=target_provenance,physical_endpoint_baseline=diagnostics,registered=rp,coupled_updates=mixed_steps,identity=c['identity'],bands=bp,previous=pp,attained=pin,material_changes=retained_charts,received_band_sha256=parent_band_q,
                proposed_material_boxes=plans,transition_labels=[list(k) for k in sorted(transition_labels)],
                registration_changes=chart_accepts,accepted_material_steps=chart_accepts,physical_changes=space_accepts,
                received_material_map_count=prior['material_map_count'],
                new_material_map_count=len(retained_charts)-prior['material_map_count'],
                material_map_count=len(retained_charts),
                pure_material_steps=chart_accepts-mixed_steps,pure_physical_steps=space_accepts-mixed_steps,
                frozen_metric_identity=target_provenance['identity'],
                phase_knots=nodes.tolist(),appended_controls=Q.tolist(),coefficient_sha256=digest(Q),spatial_patches=gp,
                time_weights='adjacent quintic smoothstep on geometric knots; physical time is one minus geometric time',
                observed_times=times,observations=list(records.values()),strict_endpoint_supports=proof,previous_rejections=dict(reasons),
                search_history=hist,summaries=progress,endpoint_and_interior_changes=accepted,trials=trials,
                visits=len(hist),radius=c['radius'],exclusive_ns=sum(cost.values()),cost_ns=cost,status=status,continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(result,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json')
            return result
        return io(write)
    def stamp(tag):
        summary=scores(records.values());progress.append(dict(tag=tag,accepted=accepted,visits=len(hist),**summary))
        io(lambda:print('R938_INDEPENDENT_TIME_BANDS',json.dumps(progress[-1]),flush=True));save(tag)
    try:
        domain=io(lambda:prior_cover(a.cover,c['material_cover']))
        total_patches=prior['spatial_patches']
        if total_patches[:len(gp)]!=gp or prior_Q.shape!=(len(nodes),10*len(total_patches),3):
            raise ValueError('different spatial columns at the two-update checkpoint')
        Q=np.pad(operand,((0,0),(0,10*(len(total_patches)-len(gp))),(0,0)));gp=total_patches
        groups=pay('complete_material_support_overlaps',lambda:maximal_box_overlaps(gp))
        reference_Q=Q.copy()
        lock_data=pay('directed_cartesian_basis_at_every_inherited_material_witness',lambda:lock_bounds(gp,locked))
        rotor=pay('separate_all_marked_heights_for_both_global_axes',lambda:separated_axes(locked))
        def ends(candidate):
            return two_endpoints(receipt,seven['strict_endpoint_supports'],reference_Q,candidate,groups,lock_data)
        proof=prior['strict_endpoint_supports']
        regs,loops,mobile,local=[list(map(tuple,source[k])) for k in ('registration_basis_labels',
            'normal_disk_centers','mobile_support_labels','localized_cartesian_jet_centers')]
        pair_labels=list(map(tuple,c['physical_contact_labels']));pair_time=c['physical_contact_geometric_time']
        hot=set(regs+loops+mobile+local+extrema(saved)+list(map(tuple,previous['locked_old_support_labels']))+pair_labels+stencil(*pair_labels))
        hot.update(tuple(row['label']) for row in gp)
        hot.update(map(tuple,returned['transition_labels']));hot.update(map(tuple,seven['transition_labels']));hot.update(locked)
        for row in list(saved['observations'])+list(previous['observed'])+list(bands['observations'])+list(returned['observations'])+list(seven['observations']):
            hot.update(tuple(k) for k in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],
                                              *row['balls'][1:3],*row['diameter']))
        def parent(t):return np.einsum('i,ijk->jk',temporal_weights(stamps,windows,float(t)),q,optimize=True)
        def setup():
            raw=TangentAmbient(source,f[len(stamps)-1],domain[2],np.asarray(saved['physical_material_centers']),
                float(Fraction(saved['compact_contraction'])),np.asarray(saved['first_jet_centers']),float(saved['first_jet_radius']))
            motion=AreaCharts(raw,parent,C,gp,nodes);motion.q=Q;motion.changes=retained_charts
            nets=[]
            for i,n in enumerate(c['grids']):
                m=CoherentLoops(n,hot,chart(regs)[:,0],loops,independent=bool(i))
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[len(stamps)-1],domain[2])
                observer=Observed(TangentShell(m,raw,parent,c['radius']),motion)
                # Freeze the true received compact endpoint once. Both endpoint positions remain independently mutable.
                observer.wide=observer.geometry(1.,False).copy()
                observer.view.reference=observer.wide
                nets.append(observer)
            return motion,nets
        motion,nets=pay('construct_the_same_physical_parent_and_frozen_metric_on_both_full_grids',setup)
        times=sorted(set(seven['observed_times'])|set(returned['observed_times'])|set(bands['observed_times'])|{r['solver_geometric_time'] for r in previous['observed']}|set(map(float,nodes))|
                     {float((a+b)/2) for a,b in zip(nodes[:-1],nodes[1:])})
        last_read={}
        def read(ts):
            ans={}
            for i,net in enumerate(nets):
                for t in ts:
                    last_read.update(net=i,time=t)
                    r,packet,_=net.observe(t)
                    Y=packet['Y'];W=packet['W']
                    T=W@Y[:,1:3];ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
                    area=np.sqrt(np.maximum(0.,ev[:,0]*ev[:,1]))
                    ans[i,t]=dict(r,net=('working','independent')[i],area_ratio_range=[float(area.min()),float(area.max())],
                        relative_eigenvalue_ranges=[[float(z.min()),float(z.max())] for z in ev.T])
            return ans
        # Both observers froze the actual seven-update endpoint above, before
        # restoring the saved two changes in the search positions.
        Q=prior_Q.copy();retained_charts=list(prior['material_changes'])
        motion.q=Q;motion.changes=retained_charts;proof=prior['strict_endpoint_supports']
        if times!=prior['observed_times']:raise ValueError('different paid time grid')
        records={(0 if r['net']=='working' else 1,float(r['solver_geometric_time'])):r for r in prior['observations']}
        if set(records)!={(i,t) for i in range(len(nets)) for t in times}:raise ValueError('incomplete paid spatial-time table')
        diagnostics=dict(prior['physical_endpoint_baseline'])
        def rank_record(net,t):
            value=net.geometry(t,False)
            T=value[:,1:3];finite=np.isfinite(T).all(axis=(1,2));index=np.flatnonzero(finite)
            bad=np.flatnonzero(~finite)
            if len(bad):k=int(bad[0]);return dict(label=net.prior.labels[k],finite_tangents=False)
            sv=np.linalg.svd(T[index],compute_uv=False);ratio=sv[:,1]/np.maximum(sv[:,0],1.e-300)
            k=int(np.argmin(ratio));ix=int(index[k])
            Y=value[ix]
            def reported(v):
                return float(v) if np.isfinite(v) else None
            return dict(label=net.prior.labels[ix],finite_tangents=True,
                physical_time=1.-t,solver_time=t,singular_values=sv[k].tolist(),
                cross_norm=float(np.linalg.norm(np.cross(T[ix,0],T[ix,1]))),
                gram=[[reported(z) for z in v] for v in T[ix]@T[ix].T],two_jets=[[reported(z) for z in v] for v in Y])
        stamp('restored both accepted changes and the paid observer table on the fixed seven-update metric')
        initial=prior['summaries'][0]
        stop=time.monotonic()+c['search_seconds']
        for visit in range(c['visits']):
            j=prior['visits']+visit
            if time.monotonic()>stop:break
            baseline=scores(records.values())
            # Choose actual observed geometric times. Both terminal time-bands can be changed.
            target=0 if j%4!=3 else 1
            if j%6==2:tstar=0.
            elif j%6==4:tstar=1.
            else:tstar=baseline['geometric_times'][0 if target==0 else 1+(j//4)%2]
            node=int(np.argmax(motion.weights(tstar)))
            tnode=float(nodes[node]);affected=[t for t in times if motion.weights(t)[node]>0.]
            localbase=scores(r for (i,t),r in records.items() if t in affected)
            active=sorted(set([tnode,*localbase['geometric_times']]))
            new=[];model={};use_area=j%3!=2 and rotor is not None
            if use_area:
                desc,model=pay('fit_both_globally_positive_spherical_area_polynomials_to_the_actual_material_jets',
                    lambda:make_plan(nets,tnode,node,locked if node in (0,len(nodes)-1) else (),rotor,c['fit_degrees'][j%len(c['fit_degrees'])],
                                     c['angular_stages'][j%len(c['angular_stages'])]))
                if desc is not None:
                    new=[dict(desc,gain=c['area_gains'][j%len(c['area_gains'])])]
                    plans.append(dict(area_id=desc['area_id'],node=node,gain=new[0]['gain'],**model))
            motion.changes=new+retained_charts
            if new and node in (0,len(nodes)-1):
                marks=chart(sorted(locked))
                moved=pay('actual_marked_ray_positions_after_the_composed_positive_chart',
                          lambda:motion.rechart(marks,tnode)[0])
                model['binary_lock_position_error']=float(np.linalg.norm(moved[:,0]-marks[:,0],axis=1).max())
            # Registration may worsen the spectrum before an XYZ proposal. Fit the shape on that same changed chart.
            pks=np.maximum(1.e-9,np.asarray(localbase['values']))
            diagnostics_at={}
            def build():
                data=[]
                for t in active:
                    w=motion.weights(t)[node]
                    for gi,net in enumerate(nets):
                        diagnostics_at.update(net=gi,time=float(t))
                        _,packet,tangent=net.observe(t,True)
                        for kind,value,_,_,J in rows(net,t,packet,tangent,c['rows_per_family']):data.append((kind,value,w,J))
                return direction(data,pks,c['trust'][j%len(c['trust'])],target)
            event=dict(visit=j,node=node,physical_knot=1.-tnode,affected=affected,active=active,target=target,
                       area_model=model,interior_area_chart_free_of_endpoint_locks=bool(new and node not in (0,len(nodes)-1)),
                       candidate_failures=[],attempts=[]);hist.append(event)
            d=None;why={}
            if new:original_gain=new[0]['gain']
            for factor in ((1.,.25,.0625,0.) if new else (0.,)):
                offer=[dict(new[0],gain=original_gain*factor)] if factor and new else []
                motion.changes=offer+retained_charts;motion.q=Q
                try:
                    d,why=pay('minimax_true_xyz_tangents_curvature_and_contacts_on_the_candidate_chart',build)
                except (np.linalg.LinAlgError,ArithmeticError) as ex:
                    site=diagnostics_at.copy();net=nets[int(site.get('net',0))];t=site.get('time',tnode)
                    try:observed=pay('capture_actual_two_tangents_and_second_traces_at_the_conditioning_failure',lambda:rank_record(net,t))
                    except (np.linalg.LinAlgError,ArithmeticError,ValueError) as info:observed=dict(error=repr(info))
                    event['candidate_failures'].append(dict(gain_fraction=factor,exception=repr(ex),site=site,actual=observed))
                    continue
                new=offer;break
            else:
                motion.changes=retained_charts;motion.q=Q
                save('rejected temporary rank factorization; retained complete physical state');continue
            event.update(material_gain=new[0]['gain'] if new else 0.,shape_model=why)
            if d is None:d=np.zeros_like(Q[node])
            if not new and not np.any(d):
                motion.changes=retained_charts;save('no supported physical change');continue
            fractions=[*c['fractions'],0.] if new and np.any(d) else c['fractions'] if np.any(d) else [0.]
            for fstep in fractions:
                step=fstep*d;trial=Q.copy();trial[node]+=step;trials+=1
                line=dict(fraction=fstep,physical_change=float(np.max(np.abs(step))));event['attempts'].append(line)
                cert=pay('whole_diameter_and_both_endpoint_support_bounds_on_the_observed_physical_fields',
                    lambda:ends(trial)) if node in (0,len(nodes)-1) and np.any(step) else proof
                line['endpoints']=cert
                if not cert['qualified']:continue
                motion.q=trial
                try:
                    small=pay('signed_gram_of_both_actual_material_grids_at_each_active_time',
                              lambda:max(net.observe(t,only_gram=True)[0] for net in nets for t in active))
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    line['rejected_actual_gram_evaluation']=repr(exc);continue
                line['active_gram']=small
                if small>baseline['values'][0]+2.e-10:continue
                try:
                    changed=pay('all_affected_times_on_both_complete_grids_with_all_ordered_partners',lambda:read(affected))
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    site=last_read.copy();net=nets[int(site.get('net',0))];t=site.get('time',tnode)
                    try:actual=pay('actual_tangent_condition_at_the_rejected_physical_trial',lambda:rank_record(net,t))
                    except (ArithmeticError,np.linalg.LinAlgError,ValueError) as bad:actual=dict(error=repr(bad))
                    line['rejected_actual_physical_evaluation']=dict(exception=repr(exc),site=site,actual=actual);continue
                combined=records|changed;post=scores(combined.values());local=scores(changed.values())
                take,reason=accept(baseline,post,localbase,local,initial,target)
                line.update(full=post,local=local,retained=take,comparison=reason)
                if take:
                    Q=trial;retained_charts=new+retained_charts;proof=cert;records=combined;accepted+=1
                    chart_accepts+=int(bool(new));space_accepts+=int(np.any(step));mixed_steps+=int(bool(new) and np.any(step))
                    stamp('accepted a physical or marked-area proposal relative to the fixed compact reference');break
            motion.q=Q;motion.changes=retained_charts;save('completed an independent positive-area and physical visit')
        stamp('final');result=save('finished')
        io(lambda:print('R938_COMPACT_TWO_CONTINUATION_FINAL',json.dumps({k:result[k] for k in
            ('identity','registered','previous','phase_knots','coefficient_sha256','coupled_updates','strict_endpoint_supports','endpoint_and_interior_changes','registration_changes','accepted_material_steps','physical_changes','received_material_map_count','new_material_map_count','material_map_count','pure_material_steps','pure_physical_steps',
             'trials','visits','exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed after recorded numerical work: '+repr(exc));raise
if __name__=='__main__':main()
