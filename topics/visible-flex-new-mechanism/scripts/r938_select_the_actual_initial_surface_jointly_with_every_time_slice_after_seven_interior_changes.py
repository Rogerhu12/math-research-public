"""Choose a new compact reference by a true second-form correction and continue with its metric fixed."""
import hashlib
from r938_physical_triangular_replacement_of_the_two_signed_curvature_patches_on_the_compact_sphere import ConvexPatchMotion,canonical,patches
from r938_two_moving_cartesian_frames_and_both_reference_gauss_products_on_the_complete_time_family import bind_initial,endpoint_peaks,initial_load,priority,make_step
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
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import TimePulses,patches_at_return,solve_joint,curvature_product
from collections import Counter
from r938_marked_positive_angular_area_transport_on_the_actual_compact_sphere import AreaCharts,make_plan,separated_axes,unit_jets
from r938_compact_metric_displacements_of_both_free_endpoints_and_the_full_angular_area_map import lock_bounds,two_endpoints


def main():
    p=argparse.ArgumentParser()
    for name in ('request','attained','partial','original','cover','previous','bands','registered','coupled','interrupted','four','fourteen','selected_seven','out'):p.add_argument(name,type=Path)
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


    four_pin=c['four'];four=archive(a.four,four_pin,'state.json')
    four_Q=np.asarray(four['appended_controls'],dtype=float)
    if (four['identity']!=four_pin['identity'] or four['coupled']!=seven_pin or four['interrupted']!=resume_pin
            or four['frozen_compact_metric']!=target_provenance or four['radius']!=c['radius']
            or four['phase_knots']!=nodes.tolist() or four['spatial_patches']!=prior['spatial_patches']
            or digest(four_Q)!=four_pin['q'] or four['coefficient_sha256']!=four_pin['q']
            or four_Q.shape!=prior_Q.shape or four['visits']!=four_pin['cursor'] or len(four['search_history'])!=four_pin['cursor']
            or four['trials']!=four_pin['trials'] or four['endpoint_and_interior_changes']!=four_pin['accepted']
            or four['physical_changes']!=4 or four['coupled_updates']!=1 or len(four['material_changes'])!=26
            or four['material_changes'][-25:]!=prior['material_changes']
            or four['exclusive_ns']!=four_pin['exclusive_ns'] or sum(four['cost_ns'].values())!=four_pin['exclusive_ns']
            or not four['strict_endpoint_supports']['qualified']):
        raise ValueError('different four-change coefficients, registered material, fixed target, endpoint receipt or fee')
    fourteen_pin=c['fourteen'];fourteen=archive(a.fourteen,fourteen_pin,'state.json')
    got=np.asarray(fourteen['appended_controls'])
    if (fourteen['identity']!=fourteen_pin['identity'] or fourteen['four']!=four_pin or
        fourteen['frozen_metric_identity']!=target_provenance['identity'] or fourteen['phase_knots']!=nodes.tolist() or
        fourteen['interior_geometric_pulses']!=c['interior_geometric_pulses'] or fourteen['radius']!=c['radius']
        or fourteen['material_changes']!=four['material_changes'] or fourteen['received_maps']!=26
        or fourteen['spatial_patches'][:len(four['spatial_patches'])]!=four['spatial_patches']
        or fourteen['coefficient_sha256']!=fourteen_pin['q'] or digest(got)!=fourteen_pin['q']
        or fourteen['accepted']!=fourteen_pin['accepted'] or fourteen['trials']!=fourteen_pin['trials']
        or fourteen['visits']!=fourteen_pin['cursor'] or len(fourteen['search_history'])!=fourteen_pin['cursor']
        or fourteen['exclusive_ns']!=fourteen_pin['exclusive_ns'] or sum(fourteen['cost_ns'].values())!=fourteen_pin['exclusive_ns']
        or not fourteen['strict_endpoint_supports']['qualified']):
        raise ValueError('different fourteen-change physical endpoints, two-jet representation, reference, or fee')
    recent_pin=c['selected_seven'];recent=archive(a.selected_seven,recent_pin,'state.json')
    recent_q=np.asarray(recent['appended_controls'])
    if (recent['identity']!=recent_pin['identity'] or recent['fourteen']!=fourteen_pin or
        recent['frozen_metric_identity']!=recent_pin['metric'] or recent['coefficient_sha256']!=recent_pin['q'] or
        digest(recent_q)!=recent_pin['q'] or recent['phase_knots']!=nodes.tolist() or recent['radius']!=c['radius'] or
        recent['material_changes']!=fourteen['material_changes'] or recent['interior_geometric_pulses']!=c['interior_geometric_pulses'] or
        recent['spatial_patches'][:len(fourteen['spatial_patches'])]!=fourteen['spatial_patches'] or
        (recent['accepted'],recent['trials'],recent['visits'])!=(recent_pin['accepted'],recent_pin['trials'],recent_pin['cursor']) or
        recent['physical_initial_changes']!=0 or recent['physical_terminal_changes']!=0 or
        recent['exclusive_ns']!=recent_pin['exclusive_ns'] or sum(recent['cost_ns'].values())!=recent_pin['exclusive_ns'] or
        not recent['strict_endpoint_supports']['qualified']):
        raise ValueError('inconsistent seven-change initial reference, endpoints, traces or exclusive ledger')
    received_target=recent['frozen_compact_metric'];target_provenance={'identity':recent_pin['metric']}
    frozen_charts=list(recent['material_changes']);Q=recent_q.copy();gp=list(recent['spatial_patches'])
    if Q.shape!=(len(nodes)+len(c['interior_geometric_pulses']),10*len(gp),3):
        raise ValueError('inconsistent restored displacement dictionary')
    retained_charts=list(frozen_charts);pulses=c['interior_geometric_pulses']
    history=[];summaries=[];curvature_at_ends=[];records={};times=[]
    proof=recent['strict_endpoint_supports'];new_sites=[];groups=None;lock_data=None
    chart_count=len(frozen_charts);target_q=None;selection={};initial_curvature_witness=[]
    specs=[];strength=0.;endpoint_moves=[0,0];trials=0;accepted=0
    fees={};stack=[];admin=0;trials=0;accepted=0;endpoint_moves=[0,0]
    numerical=time.perf_counter_ns()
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
            result=dict(identity=c['identity'],selected_seven=recent_pin,triangles=specs,patch_strength=strength,fourteen=fourteen_pin,received_frozen_metric=received_target,reference_selection=selection,
                selected_initial_reference_q=None if target_q is None else target_q.tolist(),initial_curvature_witness=initial_curvature_witness,four=four_pin,interrupted=resume_pin,coupled=seven_pin,
                frozen_compact_metric=target_provenance,frozen_metric_identity=target_provenance['identity'],
                radius=c['radius'],phase_knots=nodes.tolist(),interior_geometric_pulses=pulses,
                received_maps=chart_count,material_changes=retained_charts,spatial_patches=gp,
                new_spatial_patches=new_sites,appended_controls=Q.tolist(),coefficient_sha256=digest(Q),
                endpoint_indices=[0,len(nodes)-1],physical_initial_changes=endpoint_moves[0],
                positive_width_initial_patch_selected=int(strength>0.),
                total_initial_shape_updates=int(strength>0.)+endpoint_moves[0],
                physical_terminal_changes=endpoint_moves[1],observed_times=times,observations=list(records.values()),
                strict_endpoint_supports=proof,summaries=summaries,search_history=history,
                measured_curvature_products_at_both_ends=curvature_at_ends,visits=len(history),accepted=accepted,trials=trials,cost_ns=cost,exclusive_ns=sum(cost.values()),
                status=status,continuous_solution=False)
            tmp=a.out/'state.tmp';tmp.write_text(json.dumps(result,allow_nan=False)+'\n');os.replace(tmp,a.out/'state.json')
            return result
        return io(write)
    def stamp(msg):
        found=scores(records.values());summaries.append(dict(stage=msg,visits=len(history),accepted=accepted,**found))
        io(lambda:print('R938_FIVE_PHYSICAL_CONTROLS',json.dumps(summaries[-1]),flush=True))
        return save(msg)
    try:
        domain=io(lambda:prior_cover(a.cover,c['material_cover']))
        old_sites=recent['spatial_patches']
        def parent(t):return np.einsum('i,ijk->jk',temporal_weights(stamps,windows,float(t)),q,optimize=True)
        raw=pay('restore_coherent_ambient_parent',lambda:TangentAmbient(source,f[len(stamps)-1],domain[2],np.asarray(saved['physical_material_centers']),
                float(Fraction(saved['compact_contraction'])),np.asarray(saved['first_jet_centers']),float(saved['first_jet_radius'])))
        centers=list(dict.fromkeys(tuple(z['values'][0]['label']) for z in recent['measured_curvature_products_at_both_ends'] if z['physical_time']==0.))
        if len(centers)<2:raise ValueError('the two signed reference regions were not restored')
        initial_curvature_witness=list(recent['measured_curvature_products_at_both_ends'])
        extras=patches_at_return(recent,nodes,c['region_spatial_radii'],c['region_new_sites'])
        oldmotion=TimePulses(raw,parent,C,old_sites,nodes,pulses);oldmotion.q=recent_q;oldmotion.changes=frozen_charts
        physical_centers=[]
        for lab in centers:
            axis,side,u0,v0=lab
            for x,y in ((0,0),(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,1)):
                L=canonical(axis,side,(u0+.055*x,v0+.055*y))
                physical_centers.append(L)
        for t in (1.,0.):
            points=oldmotion.rechart(chart(physical_centers),t)[0][:,0]
            for L,p0 in zip(physical_centers,points,strict=True):
                extras.append(dict(label=list(L),center=p0.tolist(),radii=c['region_spatial_radii'],
                                   source_geometric_time=t,source='returned signed-curvature patch and its physical transition ring'))
        new_sites=extras;gp=old_sites+new_sites
        def extend_existing(table):
            out=np.zeros((len(nodes)+len(pulses),10*len(gp),3))
            out[:len(table),:table.shape[1]]=table
            return out
        Q=extend_existing(recent_q);reference_Q=extend_existing(operand)[:len(nodes)].copy()
        groups=pay('whole_material_intersections_of_all_returned_and_new_compact_disks',lambda:maximal_box_overlaps(gp))
        lock_data=pay('physical_marked_material_positions_for_the_augmented_endpoint_dictionary',lambda:lock_bounds(gp,locked))
        def ends(candidate):
            return two_endpoints(receipt,seven['strict_endpoint_supports'],reference_Q,candidate[:len(nodes)],groups,lock_data)
        regs,loops,mobile,local=[list(map(tuple,source[k])) for k in ('registration_basis_labels',
            'normal_disk_centers','mobile_support_labels','localized_cartesian_jet_centers')]
        pair_labels=list(map(tuple,c['physical_contact_labels']));pair_time=c['physical_contact_geometric_time']
        hot=set(regs+loops+mobile+local+extrema(saved)+list(map(tuple,previous['locked_old_support_labels']))+pair_labels+stencil(*pair_labels))
        hot.update(tuple(row['label']) for row in gp)
        hot.update(map(tuple,returned['transition_labels']));hot.update(map(tuple,seven['transition_labels']));hot.update(locked)
        for row in list(saved['observations'])+list(previous['observed'])+list(bands['observations'])+list(returned['observations'])+list(seven['observations']):
            hot.update(tuple(k) for k in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],
                                              *row['balls'][1:3],*row['diameter']))
        for r in recent['observations']:
            hot.update(tuple(k) for k in (r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3],*r['diameter']))
        for lab in centers:
            axis,side,u0,v0=lab
            for radius in c['region_widths']:
                for x in (-1,-.5,0,.5,1):
                    for y in (-1,-.5,0,.5,1):hot.add(canonical(axis,side,(u0+radius*x,v0+radius*y)))
        hot.update((2,sg,0.,0.) for sg in (-1,1))
        def setup():
            motion=ConvexPatchMotion(raw,parent,C,gp,nodes,pulses);motion.configure([],0.)
            motion.q=Q;motion.changes=frozen_charts
            nets=[]
            for i,n in enumerate(c['grids']):
                m=CoherentLoops(n,hot,chart(regs)[:,0],loops,independent=bool(i))
                install(m,mobile);install_jets(m,local,source['jet_radius']);m.rebuild(source)
                add_physical_modes(m,source,f[len(stamps)-1],domain[2])
                observer=Observed(TangentShell(m,raw,parent,c['radius']),motion)
                # Temporary comparison during selection; the accepted new reference is installed below.
                observer.wide=observer.geometry(1.,False).copy()
                observer.signed_windows=[(lab,float(max(c['region_widths']))) for lab in centers]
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

        times=recent['observed_times'];last=len(nodes)-1
        selected_data={'choices':[]};selection=selected_data
        def identify():
            nonlocal target_q,target_provenance
            target_q=Q[last].copy()
            if not strength and np.array_equal(target_q[:recent_q.shape[1]],recent_q[last]) and not np.any(target_q[recent_q.shape[1]:]):
                target_provenance=received_target;return
            data=dict(reference_control_sha=digest(target_q),source=recent_pin['q'],spatial_dictionary=gp,
                      material_maps=frozen_charts,triangles=specs,patch_strength=strength,physical_initial_geometric_time=1.)
            identity=hashlib.sha256(json.dumps(data,separators=(',',':'),sort_keys=True).encode()).hexdigest()
            target_provenance=dict(identity=identity,selection_complete=True,physical_initial_reference=data,
                source_scope='Each trial uses the metric induced by its own physical initial sphere on all unchanged material labels and every time slice. Changing it is selection of a new input.')
        def endpoint_measure():
            bind_initial(nets)
            return endpoint_peaks(nets,float(Fraction(proof['diameter_upper'])/10))
        curvature_at_ends=pay('reconstruct_new_observers_and_the_actual_curvature_signs_on_both_received_endpoints',endpoint_measure)
        baseline=initial_load(curvature_at_ends);best=baseline.copy()
        selection['received_endpoint_read']=curvature_at_ends
        more=[]
        for z in curvature_at_ends[0]:
            more.extend(tuple(z[k]['label']) for k in ('minimum','maximum'))
            more.append(tuple(z['curvature_label']))
        def class_better(x,b):
            return bool(np.all(x<=np.maximum(.995,b)+1.e-10) and np.any(x<np.maximum(.995,b)-1.e-7) and
                        priority(x,[0,0,0])<priority(b,[0,0,0]))
        for width in c['region_widths']:
            for turn in c['triangle_turns']:
                # Earlier auxiliary replacements act first. Both original opposite-signed patches
                # have the final two positions in the composition wherever these supports occur.
                names=list(dict.fromkeys(x for x in more if x not in centers))+centers
                plans=patches(names,locked,width,c['flat_fraction'],turn)
                if not set(centers)<=set(tuple(p['label']) for p in plans):continue
                for gain in c['region_amounts']:
                    row=dict(width=width,turn=turn,strength=gain);selection['choices'].append(row)
                    motion.configure(plans,gain)
                    try:
                        z=pay('complete_new_reference_both_signs_curvature_and_ordered_balls_both_grids_and_ends',endpoint_measure)
                        x=initial_load(z);row['four_initial_loads']=x.tolist()
                        if class_better(x,best):
                            specs=list(plans);strength=gain;best=x;curvature_at_ends=z;row['retained']=True
                    except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                        row['error']=repr(exc)
        motion.configure(specs,strength);bind_initial(nets);identify()
        selection.update(selected_normalized_products_and_contacts=best.tolist(),all_four_initial_tests_below_one=bool(np.max(best)<1.))
        records=pay('all_phase_actual_positions_against_their_own_common_initial_metric',lambda:read(times))
        reference=scores(records.values())
        stamp('selected full material patches and restored every physical time on the same initial metric')
        mid=np.arange(len(nodes),len(nodes)+len(pulses),dtype=int);slots_all=np.r_[last,0,mid].astype(int)
        anchors=np.r_[1.,0.,np.asarray(pulses)[:,0]]
        start=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-start>=c['search_seconds']:break
            choices=c['control_groups'][visit%len(c['control_groups'])]
            slots=slots_all[choices];before=scores(records.values())
            active=sorted(set([1.,0.,*anchors[choices],*before['geometric_times']]))
            affected=times if last in slots else [t for t in times if np.any(motion.weights(t)[slots]!=0.)]
            event=dict(visit=visit,slots=slots.tolist(),model_times=active,affected=affected,attempts=[])
            history.append(event);old_initial=initial_load(curvature_at_ends)
            try:
                step,diagnostic=pay('both_first_frame_derivatives_with_physical_shape_curvature_and_ordered_contacts',
                    lambda:make_step(nets,active,slots,before['values'],c['trust'][visit%len(c['trust'])],
                                     c['rows_per_family'],float(Fraction(proof['diameter_upper'])/10)))
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                event['error']=repr(exc);save('physical direction failed at a preserved state');continue
            event['model']=diagnostic
            if step is None or not np.any(step):
                save('no supported physical direction');continue
            for fraction in c['fractions']:
                trial=Q.copy();trial[slots]+=fraction*step
                altered=[int(k) for k in slots if not np.array_equal(trial[k],Q[k])]
                line=dict(fraction=fraction,altered=altered);event['attempts'].append(line);trials+=1
                if not altered:continue
                end_changed=last in altered or 0 in altered
                cert=pay('both_actual_endpoint_supports_and_complete_initial_convex_containment',
                         lambda:ends(trial)) if end_changed else proof
                line['endpoints']=cert
                if not cert['qualified']:continue
                motion.q=trial
                try:
                    if last in altered:bind_initial(nets)
                    z=pay('actual_initial_and_terminal_curvature_products_and_full_observed_normal_balls',
                          lambda:endpoint_peaks(nets,float(Fraction(cert['diameter_upper'])/10))) if end_changed else curvature_at_ends
                    rates=initial_load(z);line['initial_four']=rates.tolist()
                    if np.any(rates>np.maximum(.995,old_initial)+1.e-10):continue
                    updated=pay('new_common_initial_metric_and_all_affected_shapes_with_ordered_partner_exchange',lambda:read(affected))
                    post=scores((records|updated).values());line['full']=post
                    target_gain=class_better(rates,old_initial)
                    gram_gain=post['values'][0]<before['values'][0]-1.e-8
                    geom_ok=np.all(np.asarray(post['values'][1:])<=1.003*np.asarray(before['values'][1:]))
                    geom_gain=max(post['values'][1:])<max(before['values'][1:])-1.e-7
                    take=geom_ok and ((target_gain and post['values'][0]<=1.002*before['values'][0]) or gram_gain or
                                      (geom_gain and post['values'][0]<=before['values'][0]+1.e-10))
                    line['retained']=bool(take)
                    if take:
                        Q=trial;proof=cert;records|=updated;curvature_at_ends=z;accepted+=1
                        endpoint_moves[0]+=int(last in altered);endpoint_moves[1]+=int(0 in altered);identify()
                        stamp('accepted one genuine joint physical change with its own common initial metric');break
                except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                    line['error']=repr(exc)
                finally:
                    motion.q=Q
                    if last in altered:bind_initial(nets)
            save('completed a coupled physical step')
        curvature_at_ends=pay('all_signed_positive_and_negative_products_and_ordered_contacts_at_the_two_actual_ends',endpoint_measure)
        result=stamp('finished')
        io(lambda:print('R938_BOTH_SIGNED_PATCHES_AND_ITS_OWN_INITIAL_METRIC_FINAL',json.dumps({k:result[k] for k in
            ('identity','selected_seven','triangles','patch_strength','frozen_metric_identity','coefficient_sha256','strict_endpoint_supports','accepted','visits',
             'positive_width_initial_patch_selected','physical_initial_changes','total_initial_shape_updates','physical_terminal_changes','measured_curvature_products_at_both_ends','trials','exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed after recorded physical work: '+repr(exc));raise
if __name__=='__main__':main()
