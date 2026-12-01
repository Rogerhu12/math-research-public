"""Continue the three returned physical changes with oriented facets, area and free space-time controls."""
from r938_two_measured_grid_spectra_and_strict_implicit_endpoints_after_the_906_facet_return import new_envelopes,endpoint
from r938_an_entire_time_chord_axis_area_field_and_its_native_cubic_helical_motion import AllTimeArea
from r938_full_time_relative_gram_spectra_of_the_implicit_chord_area_motion import AreaGram,exactly_at_terminal
from r938_a_six_parameter_positive_metric_step_of_the_actual_cubic_helical_end_and_its_inner_support import solve_metric
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world
from r938_actual_inner_facet_chains_at_moving_material_points_of_the_cubic_helix import Facets
from r938_joint_cartesian_facet_depth_and_chord_fixed_endpoint_area_of_the_cubic_helix import ChordArea,choose_direction
import argparse
import hashlib
import zipfile
from fractions import Fraction
import json
import os
from pathlib import Path
import time
import numpy as np
from r938_fit_the_77_change_helical_return_on_its_original_metric_at_multiple_real_times import receive,digest,marks
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues
from r938_real_cubic_helical_position_corrections_on_the_material_and_on_short_integral_paths import (
    Physical,choose,observation_times,signed_chords,summary)
from r938_complete_endpoint_matrix_differentials_for_the_cubic_helical_coordinate_fields import AffineControls,MovingEnds,append_pair_rows
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import ArcGram,gradient_step


from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import cartesian
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import dot

from r938_two_true_curvature_integrals_and_their_cartesian_differentials_on_the_helical_cubed_sphere import EndCurvature,quadrature


def receive_state(path,pin):
    if path.stat().st_size!=pin['bytes']:raise ValueError('incorrect official archive size')
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('wrong received official digest')
    with zipfile.ZipFile(path) as archive:
        entries=[p for p in archive.namelist() if Path(p).name=='state.json']
        if len(entries)!=1:raise ValueError('a single full state is required')
        r=json.loads(archive.read(entries[0]))
    q=np.asarray(r['new_controls'])
    if (r['identity']!=pin['identity'] or r['new_sha256']!=pin['q'] or digest(q)!=pin['q']
        or r['working_retained']!=pin['accepted'] or r['cursor']!=pin['cursor']
        or r['trials']!=pin['trials'] or len(r['history'])!=r['cursor']
        or r['total_exclusive_ns']!=pin['exclusive_ns'] or sum(r['cost_ns'].values())!=pin['exclusive_ns']):
        raise ValueError('different physical coefficients or actual scientific cost')
    return r,q


class ReceivedValues:
    def __init__(self,parent):
        self.parent=parent

    def positions(self,material,coefficients):
        f,g,b=self.parent.values(material)
        return f,[x+dot(b,coefficients[:,j]) for j,x in enumerate(g)]


class ValueLayer:
    def __init__(self,parent,old,sites,radius):
        self.parent=parent;self.old=old;self.sites=frames(sites);self.radius=radius

    def positions(self,M,addition):
        f,g=self.parent.positions(M,self.old)
        b=f+[y-x for x,y in zip(f,g,strict=True)]+cartesian(M,self.sites,self.radius)
        return f,[x+dot(b,addition[:,j]) for j,x in enumerate(g)]


def main():
    p=argparse.ArgumentParser()
    for x in ('request','parent','endpoint','achieved','faceted','failed','out'):p.add_argument(x,type=Path)
    a=p.parse_args();c=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    donor,last=receive_state(a.parent,c['parent']);affine=np.asarray(donor['received_affine'])
    old=np.asarray(donor['original_controls']);retained=np.asarray(donor['received_changes'])
    bounds=donor['material_endpoint_comparisons'][-1]['bounds']
    prior_field=np.asarray(donor['received_final_layer'])
    slab=donor['received_terminal_polytope'];initial_slab=donor['whole_initial_section_supports'];tau=c['radius']
    if (donor['radius']!=tau or donor['parent']!=c['prior_14'] or digest(affine)!=c['prior_19']['q'] or digest(affine)!=donor['received_affine_sha256'] or
        donor['initial_field'] is None or digest(retained)!=donor['received_change_sha256']
        or digest(retained)!=c['prior_24']['q'] or digest(old)!=donor['original_sha256']
        or digest(old)!=c['prior_six']['q'] or any(np.any(x[0]) for x in (old,retained,affine,last))
        or donor['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']
        or not bounds['material_proved'] or not bounds['radius_097_suffices']
        or digest(prior_field)!=c['prior_14']['q'] or digest(prior_field)!=donor['received_final_sha256']
        or np.any(prior_field[0]) or slab['normals']!=initial_slab['normals']
        or len(slab['support_upper'])!=len(slab['normals']) or len(initial_slab['support_upper'])!=len(slab['normals'])
        or Fraction(str(tau))<Fraction(bounds['initial_diameter_upper'])/10):
        raise ValueError('different material, radius, endpoint receipt or unfinished cover')
    attained,q23=receive_state(a.achieved,c['achieved'])
    current_receipt=attained['material_endpoint_comparisons'][-1]['bounds']
    received_vertices=attained['current_terminal_polytope']
    if (attained['parent']!=c['parent'] or attained['received_outer_sha256']!=digest(last) or
        attained['radius']!=tau or attained['new_radius']!=c['new_radius'] or np.any(q23[0]) or
        received_vertices['coefficient_sha256']!=digest(q23) or not current_receipt['material_proved'] or
        not current_receipt['radius_097_suffices'] or attained['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']):
        raise ValueError('different returned twenty-three-control endpoint')
    received,q3=receive_state(a.faceted,c['faceted'])
    first3=received['material_endpoint_comparisons'][-1]['bounds']
    if (not first3['image_proved'] or not first3['material_proved'] or not first3['radius_097_suffices']
        or received['radius']!=tau or received['received_twenty_three']!=c['achieved']
        or received['received_23_sha256']!=digest(q23) or not received['current_facet_chain']
        or received['current_terminal_polytope']['coefficient_sha256']!=digest(q3)
        or received['new_radius']!=c['new_radius'] or np.any(q3[0])):
        raise ValueError('different actual three-change endpoint or its two complete motion bounds')
    pin=c['failed_setup']
    if a.failed.stat().st_size!=pin['bytes'] or hashlib.sha256(a.failed.read_bytes()).hexdigest()!=pin['sha256']:
        raise ValueError('different official saved failed area setup')
    with zipfile.ZipFile(a.failed) as z:
        names=[k for k in z.namelist() if Path(k).name=='state.json']
        if len(names)!=1:raise ValueError('one saved area reconstruction is required')
        saved_raw=z.read(names[0]);failed=json.loads(saved_raw)
    saved_q=np.asarray(failed['new_controls']);old_fee=failed['total_exclusive_ns']
    if (failed['identity']!=pin['identity'] or 'zip() argument 2 is longer than argument 1' not in failed['status']
        or failed['received_three']!=c['faceted'] or failed['received_3_sha256']!=digest(q3)
        or failed['parent']!=c['parent'] or failed['received_twenty_three']!=c['achieved'] or failed['physical_clock']!=received['physical_clock']
        or failed['working_retained'] or failed['trials'] or failed['cursor'] or failed['history']
        or failed['area_gain']!=0. or failed['endpoint_area_corrected_controls'] is not None
        or failed['material_endpoint_comparisons'] or failed['full_parameter_companion'] or not failed['current_observations']
        or failed['new_sha256']!=digest(saved_q) or failed['initial_field']!=received['initial_field']
        or sum(failed['cost_ns'].values())!=old_fee or old_fee<=0):
        raise ValueError('unexpected partial result, account or shape in the returned failed setup')
    old_account=dict(run=pin['run'],job=pin['job'],state_sha256=hashlib.sha256(saved_raw).hexdigest(),coefficients=digest(saved_q),
                     saved_grid_rows=len(failed['current_observations']),saved_exclusive_ns=old_fee,cost_ns=failed['cost_ns'])
    print('R938_ORIGINAL_CUBIC_AREA_SETUP_ACCOUNT',json.dumps(old_account),flush=True)
    previous=received['current_observations'];half=len(previous)//2
    seed=dict(measured=[previous[:half],previous[half:]])
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['nodes']);pose=donor['registered_pose']
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different physical clock')
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
    chosen_gain=0.;current_axis_pair=first3['material_pair'];time_cover=[];last_root_checks=[];end_controls=None
    kept_chain=None;q=None;centers=[];trials=accepted=0;source_outer=initial_slab;mean_history=[];active_V=None;best_space=None
    def io(fn):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;admin+=dt
            if stack:stack[-1]+=dt
    def pay(k,fn):
        t=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            dt=time.perf_counter_ns()-t;fees[k]=fees.get(k,0)+dt-stack.pop()
            if stack:stack[-1]+=dt
    def save(status):
        fee=dict(fees);fee['remaining_numerical_control']=max(0,time.perf_counter_ns()-numerical-admin-sum(fee.values()))
        def write():
            state=dict(identity=c['identity'],status=status,received_failed_setup=old_account,parent=c['parent'],nonlinear_endpoint_parent=c['nonlinear_endpoint_parent'],
                initial_field=donor['initial_field'],registered_pose=pose,phase_seed=donor['phase_seed'],
                angle_phases=donor['angle_phases'],original_centers=donor['original_centers'],original_radius=donor['original_radius'],
                received_adjacent_centers=donor['received_adjacent_centers'],received_adjacent_radius=donor['received_adjacent_radius'],
                received_changes=retained.tolist(),received_change_sha256=digest(retained),
                received_affine=affine.tolist(),received_affine_sha256=digest(affine),
                received_affine_centers=donor['received_affine_centers'],received_affine_radius=donor['received_affine_radius'],
                received_final_layer=prior_field.tolist(),received_final_sha256=digest(prior_field),received_final_centers=donor['received_final_centers'],
                received_outer_layer=last.tolist(),received_outer_sha256=digest(last),received_outer_centers=donor['new_centers'],
                received_outer_radius=donor['new_radius'],received_whole_mixed_supports=attained['whole_mixed_supports'],signed_mean_curvature_history=mean_history,
                terminal_depth_material_fan=attained['terminal_depth_material_fan'],
                current_facet_chain=kept_chain,
                current_terminal_polytope=(None if active_V is None else dict(coefficient_sha256=digest(q),gauge='one common translation of the terminal image relative to the inherited support slabs',
                    permitted_use='translation-invariant convex-hull, radius, width and depth comparisons only; original-world point boxes require an absolute anchor',
                    lower=active_V.lo.tolist(),upper=active_V.hi.tolist())),
                received_final_radius=donor['received_final_radius'],received_bounds=bounds,initial_circumradius=attained['initial_circumradius'],
                received_terminal_polytope=attained['received_terminal_polytope'],whole_initial_section_supports=source_outer,best_physical_report=best_space,
                nodes=nodes.tolist(),physical_clock=donor['physical_clock'],original_controls=old.tolist(),original_sha256=digest(old),
                received_three=c['faceted'],received_3_controls=q3.tolist(),received_3_sha256=digest(q3),received_3_centers=received['new_centers'],
                area_gain=chosen_gain,axis_labels=current_axis_pair,area_regularization=2.**-32,
                finite_area_rule_mesh=0,full_parameter_companion=time_cover,
                area_regularization_scope='For root lambda the ordinary endpoint-area discrepancy relative to the ordinary initial target is at most the measured smooth residual plus (1+lambda)*epsilon*sum(weights) on the defining finite rule. Damped gains need the remaining measured smooth residual.',
                endpoint_area_corrected_controls=None if end_controls is None else end_controls.tolist(),
                endpoint_area_corrected_sha256=None if end_controls is None else digest(end_controls),
                area_comparisons=last_root_checks,received_twenty_three=c['achieved'],received_23_controls=q23.tolist(),received_23_sha256=digest(q23),
                received_23_centers=attained['new_centers'],received_23_bounds=current_receipt,
                new_centers=centers,new_radius=c['new_radius'],new_controls=None if q is None else q.tolist(),
                new_sha256=None if q is None else digest(q),current_observations=rows,whole_time_gram=hulls,
                reports=reports,history=history,material_endpoint_comparisons=ends,
                exact_binary_marked_curvature_and_spheres=exact,radius=tau,working_retained=accepted,trials=trials,cursor=len(history),
                total_exclusive_ns=sum(fee.values()),cost_ns=fee,continuous_solution=False)
            f=a.out/'state.tmp';f.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
            return state
        return io(write)
    try:
        centers=list(map(tuple,failed['new_centers']))
        old_src=tuple(first3['facet_chain']['source'])
        if centers[:len(received['new_centers'])]!=list(map(tuple,received['new_centers'])) or old_src not in centers:
            raise ValueError('different saved extension of the three-change radius dictionary')
        old_centers=donor['original_centers'];end=endpoints[len(REFERENCE_TIMES)-1]
        hot=set(map(tuple,old_centers))|set(centers)|set(map(tuple,bounds['material_pair']))|set(map(tuple,donor['new_centers']))|set(map(tuple,donor['received_adjacent_centers']))|set(map(tuple,donor['received_affine_centers']))|set(map(tuple,donor['received_final_centers']))
        hot.update(map(tuple,current_receipt['material_pair']))
        hot.update(map(tuple,attained['terminal_depth_material_fan']['partner_labels']))
        hot.update(map(tuple,first3['material_pair']))
        hot.update(map(tuple,received['current_facet_chain']['labels']))
        for row in previous:
            hot.update(tuple(v) for v in (row['gram_peak'][0],row['minimum'][0],row['component'][0],row['curvature'][1],*row['balls'][1:3]))
        quadratures=pay('construct_two_independent_complete_six_face_quadrature_rules',lambda:[quadrature(n) for n in c['curvature_cubatures']])
        def setup():
            shells=[]
            for i,n in enumerate(c['grids']):
                m=CartesianPath(n,'helix',hot|set(quadratures[i][0]),independent=bool(i))
                m.receive_endpoint(end,tuple(donor['phase_seed']),tuple(donor['angle_phases']),tau)
                m.set_path(end,np.asarray(pose['rotation']),np.asarray(pose['translation']),nodes)
                install(m,old_centers,donor['original_radius'])
                layer0=Physical(m,nodes,old,donor['received_adjacent_centers'],donor['received_adjacent_radius'],tau)
                layer24=AffineControls(layer0,retained,donor['received_affine_centers'],donor['received_affine_radius'],tau)
                layer19=AffineControls(layer24,affine,donor['received_final_centers'],donor['received_final_radius'],tau)
                layer14=AffineControls(layer19,prior_field,donor['new_centers'],donor['new_radius'],tau)
                newest=AffineControls(layer14,last,centers,c['new_radius'],tau)
                shells.append(newest)
            return shells
        shells=pay('restore_the_twenty_three_update_cubic_return_and_add_current_material_disks',setup)
        nc=shells[0].B.shape[2]
        if q23.shape[0]!=len(old) or q3.shape[1]>nc:raise ValueError('wrong retained cubic chart')
        expected=np.pad(q3,((0,0),(0,nc-q3.shape[1]),(0,0)))
        if not np.array_equal(expected,saved_q):raise ValueError('saved widened controls do not equal the true cubic3 field')
        q=saved_q.copy();initial_terminal=q[-1].copy()
        source_outer=attained['whole_initial_section_supports']
        outer3=received['current_terminal_polytope'];V23=Box(np.asarray(outer3['lower']),np.asarray(outer3['upper']))
        active_V=V23
        mean_objects=pay('actual_initial_signed_mean_curvature_and_areas_on_both_closed_face_rules',
                         lambda:[EndCurvature(shell,rule,len(nodes)-1,tau,c['desired_operator_error'])
                                 for shell,rule in zip(shells,quadratures,strict=True)])
        terminal=np.concatenate((old[-1,:-6],np.zeros((7,3)),old[-1,-6:]))
        def make_model():
            params=dict(donor,jet_support_radius=donor['original_radius'])
            base=EndValues(shells[0].mesh,params,end,terminal,frames(old_centers),frames(donor['received_adjacent_centers']),donor['received_adjacent_radius'])
            layer24=ValueLayer(base,retained[-1],donor['received_affine_centers'],donor['received_affine_radius'])
            layer19=ValueLayer(layer24,affine[-1],donor['received_final_centers'],donor['received_final_radius'])
            prior=ValueLayer(layer19,prior_field[-1],donor['new_centers'],donor['new_radius'])
            current=MovingEnds(prior,last[-1],frames(centers),c['new_radius'],bounds)
            return prior,current
        prior_model,proof=pay('one_exact_endpoint_function_for_all_received_and_new_cartesian_layers',make_model)
        facets=pay('select_actual_surface_sources_and_build_outward_partner_position_maps',
                   lambda:Facets(shells[-1],proof,q[-1],old_src,c['facet_sources'],c['facet_extra_vertices'],c['initial_depth_upper']))

        gram=pay('native_cubic_control_and_true_contact_direction_geometry',
                 lambda:[ArcGram(s.mesh,nodes,s.original,s.B,c['depth']) for s in shells])
        # The two entire endpoints of this actual three-change parent already carry both strict amplitudes.
        # Every new Cartesian control and inferred scalar path has its own actual position evaluation.
        times=sorted(set(observation_times(nodes,seed))|set(c['additional_geometric_times']))
        pair=current_axis_pair
        def make(x,gain):
            return AllTimeArea(shells[0],mean_objects[0],x,pair,gain)
        def measured(op):
            return [op.observe(sh,t) for sh in shells for t in times]
        def areas(op):
            return [op.endpoint_rule(s,z,1.) for s,z in zip(shells,mean_objects,strict=True)]
        def signed(x):
            return [m.read(x,False)[0] for m in mean_objects]
        def physical_peaks(rr):
            v=summary(rr)['values']
            return np.asarray([v[0],v[1],v[2],1.+v[3]])
        def guards(rr):
            return any(v['coincidences'] for v in rr)
        def domain(op,x):
            return new_envelopes(op,shells,x,c['implicit_depth'])
        def bounds_for(op,x):
            if x[-1].shape!=initial_terminal.shape or initial_terminal.ndim!=2 or initial_terminal.shape[1]!=3:
                raise ValueError('the terminal drift compares two matching Cartesian coefficient matrices')
            return endpoint(shells[0],op,x,proof,facets,first3,initial_terminal,[pair])
        op=pay('restore_true_3_whole_chord_axis_and_shared_positive_area_rule',lambda:make(q,0.))
        rows=failed['current_observations']
        if len(rows)!=len(shells)*len(times) or any(abs(row['geometric_time']-t)>2.e-14 for row,t in zip(rows,times*len(shells),strict=True)):
            raise ValueError('the saved paid observer times do not match this actual reconstruction')
        end_controls,restored,_=pay('receive_two_complete_motion_bounds_and_current_surface_source',lambda:bounds_for(op,q))
        if not restored['material_proved'] or not restored['image_proved']:raise ValueError('restored endpoints lost a proved amplitude')
        ends.append(dict(tag='restored',bounds=restored));kept_chain=facets.chain
        original_peaks=physical_peaks(rows);last_root_checks=pay('two_terminal_areas_of_received_three',lambda:areas(op))
        initial_area=list(last_root_checks);mean_history.append(dict(tag='restored',by_grid=pay('actual_received_signed_mean_pair',lambda:signed(end_controls))))
        time_cover=pay('whole_parameter_relative_spectra_on_two_finite_control_sets_at_the_true_start',lambda:domain(op,q))
        def score(v):
            return max((w.get('error',float('inf')) if w['all_time_finite_material_covered'] else float('inf')) for w in v)
        def deficit(a):
            return max(abs(z['relative_area']-1.) for z in a)
        io(lambda:print('R938_CUBIC_FREE_AREA_INPUT',json.dumps(dict(peaks=original_peaks.tolist(),endpoint=restored,area=last_root_checks,
              companion=[{k:v for k,v in z.items() if k!='arcs'} for z in time_cover])),flush=True))
        save('received actual three')
        clock=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-clock>c['search_seconds']:break
            selected=summary(rows);active={0.,1.,*selected['geometric_times']}
            for z0 in time_cover:active.update(z0.get('actual_time_proposals',[]))
            tmp=physical_peaks(rows);scales=np.maximum(tmp,1.e-6)
            mode=visit%4;trust=c['metric_trust'][visit%len(c['metric_trust'])]
            rec=dict(visit=visit,mode=mode,trust=trust,active=sorted(active),trials=[]);history.append(rec)
            # Generate a direction in the actual full Cartesian coefficient family; the subsequent
            # finite update recomputes the moving axis and common implicit area root on all phases.
            d=np.zeros_like(q)
            if mode==0 or mode==3:
                proposal,record=pay('six_variable_positive_cartesian_matrix_with_all_inner_faces_curvatures_metric_and_area',
                    lambda:solve_metric(shells,q,mean_objects,facets,rows,pair,scales,tau,1+visit%3,trust,c['area_increase']))
                rec['end_matrix']=record
                if proposal is not None:d=proposal
            if mode==1 or mode==2 or not np.any(d):
                def directions():
                    plane=[]
                    for ar in gram:
                        _,all_rows=ar.read(q,np.zeros_like(q),True)
                        groups={}
                        for v,e0,s,J in all_rows:
                            sub=groups.setdefault((e0,s),[])
                            if len(sub)<c['per_edge']:sub.append((v,e0,s,J,np.zeros_like(J)))
                        for x in groups.values():plane.extend(x)
                    physical=[]
                    for sh in shells:
                        for t in sorted(active):
                            # These columns linearize the raw cubic; all actual comparisons include the updated scalar.
                            _,rr=sh.observe(t,q,True);physical.extend(rr)
                    return choose_direction(q,plane,physical,scales,facets,mean_objects,
                          c['depth_trust'][visit%len(c['depth_trust'])],1+(visit//2)%3,c['depth_weights'][visit%len(c['depth_weights'])],
                          c['area_weights'][visit%len(c['area_weights'])])
                proposal,details=pay('full_spatial_position_differential_at_both_old_and_new_time_spectral_peaks',directions)
                rec['free_spatial']=details
                if proposal is not None:d+=proposal
            ref=physical_peaks(rows);base_area=deficit(last_root_checks);base_box=score(time_cover)
            for f in c['fractions']:
                trial=q+f*d
                # Include a genuinely nonlinear whole-time position field. Alternate free-shape-only
                # and positive/negative scalar changes; damping is part of the actual stored field.
                rates=c['area_gain_increments']
                new_gain=float(np.clip(chosen_gain+f*rates[visit%len(rates)],0.,1.))
                if new_gain==chosen_gain and not np.any(trial!=q):continue
                trials+=1;line=dict(fraction=f,new_gain=new_gain);rec['trials'].append(line)
                model=pay('actual_tangent_controls_and_moving_material_chord_for_trial',lambda:make(trial,new_gain))
                early=pay('measure_actual_positions_at_all_active_physical_extrema',lambda:[model.observe(s,t) for s in shells for t in sorted(active)])
                ev=physical_peaks(early)
                if guards(early) or any(ev>1.012*original_peaks):
                    line.update(reason='attained active physical envelope',active_peaks=ev.tolist());continue
                rr=pay('complete_two_physical_grids_including_native_integrated_short_pairs_at_trial',lambda:measured(model))
                now=physical_peaks(rr);eval_area=pay('both_complete_endpoint_rules_after_true_time_root',lambda:areas(model))
                line.update(measured=summary(rr),areas=eval_area)
                if guards(rr) or any(now>1.012*original_peaks):
                    line['reason']='complete measured peak';continue
                area_improved=deficit(eval_area)<base_area-.0001
                physical_improved=np.max(now/scales)<=1.0002 and np.sum(now/scales)<np.sum(ref/scales)-.0002
                if not (physical_improved or (area_improved and now[0]<ref[0]+.002 and np.max(now/scales)<1.004)):
                    line['reason']='joint area and physical comparisons';continue
                bb=pay('whole_parameter_monotone_area_root_and_two_relative_spectral_bounds_on_both_finite_control_sets',
                       lambda:domain(model,trial))
                if score(bb)>base_box+.0025 or not np.isfinite(score(bb)):
                    line.update(reason='whole parameter companion',root_gram_cover=[{k:v for k,v in u.items() if k!='arcs'} for u in bb]);continue
                actual_end,support,delta=pay('full_true_end_witnesses_and_outward_transfer_of_the_implicit_root',
                                           lambda:bounds_for(model,trial))
                line['endpoint']=support
                if not (support['material_proved'] and support['image_proved'] and support['radius_097_suffices']):
                    line['reason']='complete endpoint bounds';continue
                q=trial;op=model;chosen_gain=new_gain;rows=rr;time_cover=bb;last_root_checks=eval_area
                end_controls=actual_end;kept_chain=facets.chain
                radius=np.nextafter(float(delta),np.inf)
                active_V=V23+Box(-radius,radius)
                accepted+=1;ends.append(dict(tag='update '+str(accepted),bounds=support))
                mean_history.append(dict(tag=str(accepted),by_grid=pay('actual_signed_mean_on_rounded_endpoint_companion',lambda:signed(actual_end))))
                line['kept']=True
                io(lambda:print('R938_CUBIC_FREE_AREA_KEPT',json.dumps(dict(working_retained=accepted,peaks=now.tolist(),gain=chosen_gain,
                        area=last_root_checks,bounds=support,companion=[{k:v for k,v in u.items() if k!='arcs'} for u in time_cover])),flush=True))
                break
            save('visit complete')
        st=save('finished')
        io(lambda:print('R938_CUBIC_FREE_AREA_FINAL',json.dumps(dict(identity=c['identity'],q=digest(q),cursor=len(history),outer=digest(end_controls),
                retained=accepted,trials=trials,total_exclusive_ns=st['total_exclusive_ns'],gain=chosen_gain,
                endpoint=ends[-1],metrics=summary(rows),areas=last_root_checks,
                companion=[{k:v for k,v in u.items() if k!='arcs'} for u in time_cover])),flush=True))
    except BaseException as exc:
        save('error with all retained true shape controls: '+repr(exc));raise

if __name__=='__main__':main()
