"""Continue the saved five-update cubic field using a common orientation of unlabelled tetrahedra."""
from r938_common_orientation_of_all_tetrahedra_on_complete_unlabelled_cubic_partner_cells import direction,OrientedFit
from r938_two_measured_grid_spectra_and_strict_implicit_endpoints_after_the_906_facet_return import new_envelopes,endpoint
from r938_an_entire_time_chord_axis_area_field_and_its_native_cubic_helical_motion import AllTimeArea
from r938_actual_inner_facet_chains_at_moving_material_points_of_the_cubic_helix import Facets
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
    for x in ('request','parent','endpoint','achieved','faceted','nine','unchanged','five','out'):p.add_argument(x,type=Path)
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
    nine, q9 = receive_state(a.nine, c['nine'])
    if (nine['received_three'] != c['faceted'] or nine['received_3_sha256'] != digest(q3)
        or nine['physical_clock'] != received['physical_clock'] or nine['initial_field'] != received['initial_field']
        or nine['received_twenty_three'] != c['achieved'] or nine['initial_field'] != donor['initial_field']
        or nine['new_radius'] != c['new_radius'] or nine['radius'] != tau or np.any(q9[0])
        or nine['axis_labels'] != first3['material_pair'] or nine['area_gain'] != c['nine_gain']
        or nine['endpoint_area_corrected_sha256'] != c['nine_applied_end']
        or nine['current_terminal_polytope']['coefficient_sha256'] != digest(q9)
        or nine['material_endpoint_comparisons'][-1]['tag'] != 'update 9'):
        raise ValueError('different nine-change material, area rule or certified endpoints')
    unchanged,q0=receive_state(a.unchanged,c['unchanged'])
    if (unchanged['received_nine']!=c['nine'] or unchanged['received_nine_control_sha256']!=digest(q9)
        or not np.array_equal(q0,q9) or unchanged['endpoint_area_corrected_sha256']!=c['nine_applied_end']
        or unchanged['radius']!=tau or unchanged['physical_clock']!=nine['physical_clock']
        or unchanged['initial_field']!=nine['initial_field'] or unchanged['area_gain']!=nine['area_gain']
        or unchanged['axis_labels']!=nine['axis_labels'] or unchanged['new_centers']!=nine['new_centers']
        or unchanged['new_radius']!=nine['new_radius'] or unchanged['working_retained']!=0
        or unchanged['material_endpoint_comparisons'][-1]['bounds']!=nine['material_endpoint_comparisons'][-1]['bounds']):
        raise ValueError('different retained zero-update shell, endpoints, or original metric')
    five,q5=receive_state(a.five,c['five'])
    saved=five['material_endpoint_comparisons'][-1]
    previous_end=np.asarray(five['endpoint_area_corrected_controls'])
    if (five['status']!='finished' or five['received_zero_update_solver']!=c['unchanged']
        or five['received_nine']!=c['nine'] or five['received_nine_control_sha256']!=digest(q9)
        or five['parent']!=c['parent'] or five['received_three']!=c['faceted']
        or five['received_twenty_three']!=c['achieved'] or five['nonlinear_endpoint_parent']!=c['nonlinear_endpoint_parent']
        or five['initial_field']!=unchanged['initial_field'] or five['physical_clock']!=unchanged['physical_clock']
        or five['radius']!=tau or five['area_gain']!=c['five_gain'] or five['new_radius']!=c['new_radius']
        or five['axis_labels']!=unchanged['axis_labels'] or five['new_centers'][:len(unchanged['new_centers'])]!=unchanged['new_centers']
        or np.any(q5[0]) or digest(previous_end)!=c['five_applied_end'] or digest(previous_end)!=five['endpoint_area_corrected_sha256']
        or five['current_terminal_polytope']['coefficient_sha256']!=digest(q5) or not five['current_facet_chain']
        or not all(saved['bounds'][k] for k in ('material_proved','image_proved','radius_097_suffices'))
        or saved['tag']!='update 5' or five['current_unlabelled_endpoint_graph']['lower']!='0'
        or len(five['full_parameter_companion'])!=2 or not all(x['all_time_finite_material_covered'] for x in five['full_parameter_companion'])):
        raise ValueError('different five-update position, frame, graph, endpoints or time-domain cover')
    latest_trials=[dict(visit=x['visit'],trials=[dict(fraction=t['fraction'],kept=t.get('kept',False),reason=t.get('reason')) for t in x['trials']]) for x in five['history']]
    if sum(len(x['trials']) for x in latest_trials)!=c['five']['trials'] or sum(t['kept'] for x in latest_trials for t in x['trials'])!=c['five']['accepted']:
        raise ValueError('different forty-two saved physical trial dispositions')
    paid_reasons=[dict(visit=r['visit'],direction=r['model'],trials=[
        {k:v for k,v in trial.items() if k in ('reason','active_peaks','root_gram_cover','fraction','measured')}
        for trial in r['trials']]) for r in unchanged['history']]
    if sum(len(v['trials']) for v in paid_reasons)!=c['unchanged']['trials']:
        raise ValueError('incomplete actual trial rejection ledger')
    print('R938_PREVIOUS_EIGHTEEN_ACTUAL_TRIALS',json.dumps(paid_reasons),flush=True)
    old_account = nine['received_failed_setup']
    previous=received['current_observations'];half=len(previous)//2
    seed=dict(measured=[previous[:half],previous[half:]])
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['nodes']);pose=donor['registered_pose']
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different physical clock')
    graph_receipts=[];current_graph=None;graph_labels=[]
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
    chosen_gain=float(five['area_gain']);current_axis_pair=five['axis_labels'];time_cover=[];last_root_checks=[];end_controls=None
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
            state=dict(identity=c['identity'],status=status,received_five=c['five'],previous_five_end=c['five_applied_end'],previous_distance_graph=five['current_unlabelled_endpoint_graph'],previous_forty_two_trials=latest_trials,received_zero_update_solver=c['unchanged'],paid_rejection_ledger=paid_reasons,unlabelled_graphs=graph_receipts,unregistered_landmarks=graph_labels,current_unlabelled_endpoint_graph=current_graph,received_nine=c['nine'],received_nine_control_sha256=digest(q9),received_failed_setup=old_account,parent=c['parent'],nonlinear_endpoint_parent=c['nonlinear_endpoint_parent'],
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
        centers=list(map(tuple,five['new_centers']))
        old_src=tuple(first3['facet_chain']['source'])
        if centers[:len(received['new_centers'])]!=list(map(tuple,received['new_centers'])) or old_src not in centers:
            raise ValueError('different saved extension of the three-change radius dictionary')
        additions=[]
        saved_rows=five['current_observations']
        choose=((lambda r:r['operator'],lambda r:[r['gram_peak'][0]]),
                (lambda r:r['curvature'][0],lambda r:[r['curvature'][1]]),
                (lambda r:r['balls'][0],lambda r:r['balls'][1:3]),
                (lambda r:-r['minimum'][1],lambda r:[r['minimum'][0]]))
        for score,labels in choose:
            for r in sorted(saved_rows,key=score,reverse=True)[:3]:
                for lab in labels(r):
                    lab=tuple(lab)
                    if lab not in centers and lab not in additions:additions.append(lab)
        for score,which in choose:
            r=max(saved_rows,key=score);face,sg,x,y=which(r)[0]
            for dx,dy in ((.03125,0.),(0.,-.03125)):
                lab=(face,sg,float(np.clip(x+dx,-1.,1.)),float(np.clip(y+dy,-1.,1.)))
                if lab not in centers and lab not in additions:additions.append(lab)
        for lab in five['unregistered_landmarks']:
            lab=tuple(lab)
            if lab not in centers and lab not in additions:additions.append(lab)
        centers+=additions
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
        extra=nc-q5.shape[1]
        if extra!=6*len(additions) or q5.shape[0]!=q3.shape[0] or extra<0:
            raise ValueError('different saved material-jet dictionary')
        q=np.pad(q5,((0,0),(0,extra),(0,0)));initial_terminal=expected[-1].copy()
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
                   lambda:Facets(shells[-1],proof,expected[-1],old_src,c['facet_sources'],c['facet_extra_vertices'],c['initial_depth_upper']))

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
        op=pay('reconstruct_nine_change_area_motion_and_moving_chord', lambda:make(q,chosen_gain))
        rows=pay('fresh_two_complete_grids_after_adding_the_observed_endpoint_and_interior_material_labels',lambda:measured(op))
        if len(rows)!=len(shells)*len(times) or any(abs(row['geometric_time']-t)>2.e-14 for row,t in zip(rows,times*len(shells),strict=True)):
            raise ValueError('the saved two physical grids or their times differ')
        end_controls=previous_end
        if digest(end_controls)!=c['five_applied_end']:
            raise ValueError('different transformed terminal coefficient frame')
        end_controls=np.pad(end_controls,((0,extra),(0,0)))
        restored=saved['bounds']
        if not (restored['material_proved'] and restored['image_proved'] and restored['radius_097_suffices']):
            raise ValueError('missing both certified physical amplitudes')
        kept_chain=five['current_facet_chain']
        ends.append(dict(tag='received actual five',bounds=restored))
        last_root_checks=pay('both_actual_endpoint_area_rules_on_the_retained_five',lambda:areas(op))
        # Adding previously independent labels to both observers changes their provenance.
        time_cover=pay('full_parameter_both_grids_at_the_retained_position_on_the_augmented_material_sets',lambda:domain(op,q))
        D0=Fraction(restored['initial_diameter_upper'])
        image_fit=pay('true_entire_initial_surface_cell_distances_and_actual_unlabelled_terminal_landmarks',
                      lambda:OrientedFit(facets,end_controls,c['distance_graph_levels'],c['landmarks']))
        graph_labels=image_fit.labels
        def unlabelled(actual,support):
            return image_fit.read(actual,D0,Fraction(support['transfer_oscillation']),c['distance_graph_ratios'],
                                  Fraction(c['true_initial_position_error']))
        current_graph=pay('complete_initial_partner_graph_at_the_restored_cubic_position',lambda:unlabelled(end_controls,restored))
        graph_receipts.append(dict(tag='restored',report=current_graph))
        ends[-1]['received_bounds']=dict(restored)
        restored=dict(restored,previous_shape_observable_lower=restored['image_lower'],
            unlabelled_distance_graph_lower=current_graph['lower'],
            image_lower=str(max(Fraction(restored['image_lower']),Fraction(current_graph['lower']))))
        ends[-1]['bounds']=restored
        active_V=Box(np.asarray(five['current_terminal_polytope']['lower']),np.asarray(five['current_terminal_polytope']['upper']))
        def report(rec):
            return [{k:v for k,v in x.items() if k!='arcs'} for x in rec]
        original_peaks=physical_peaks(rows)
        io(lambda:print('R938_FIVE_CUBIC_ACTUAL_RECEIPT',json.dumps(dict(peaks=original_peaks.tolist(),source=c['five'],received_trials=latest_trials,graph=current_graph,
            endpoint=restored,area=last_root_checks,companion=report(time_cover))),flush=True))
        save('restored the actual five-update state and intersected all signed tetrahedra with a common rigid orientation')
        clock=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-clock>c['search_seconds']:break
            selected=summary(rows)
            active={1., *selected['geometric_times']}
            for z in time_cover:active.update(z.get('actual_time_proposals',[]))
            # Alternate with the two original physical peak times to retain them
            # as the worst label changes. The actual observation set is unchanged.
            if visit%2==0:active.update(c['five_peak_times'])
            ref=physical_peaks(rows)
            trust=c['pullback_trust'][visit%len(c['pullback_trust'])]
            rec=dict(visit=visit,trust=trust,active=sorted(active),trials=[])
            history.append(rec)
            d,rec['model']=pay('true_spectral_curvature_and_short_pair_derivatives_through_shared_chord_and_positive_root',
                 lambda:direction(shells,op,pair,active,ref,trust,visit,current_graph.get('proposal'),float(D0)))
            if d is None or not np.any(d):
                save('no physical differential step on this visit')
                continue
            for f in c['fractions']:
                trial=q+f*d
                new_gain=chosen_gain
                if not np.any(trial!=q):continue
                trials+=1;line=dict(fraction=f,new_gain=new_gain);rec['trials'].append(line)
                model=pay('actual_tangent_controls_and_moving_material_chord_for_trial',lambda:make(trial,new_gain))
                early=pay('measure_actual_positions_at_all_active_physical_extrema',lambda:[model.observe(s,t) for s in shells for t in sorted(active)])
                ev=physical_peaks(early)
                if guards(early) or (ev[0]>1.002*ref[0] or np.any(ev[1:]>1.003*ref[1:])):
                    line.update(reason='attained active physical envelope',active_peaks=ev.tolist());continue
                rr=pay('complete_two_physical_grids_including_native_integrated_short_pairs_at_trial',lambda:measured(model))
                now=physical_peaks(rr);eval_area=pay('both_complete_endpoint_rules_after_true_time_root',lambda:areas(model))
                line.update(measured=summary(rr),areas=eval_area)
                if guards(rr) or (now[0]>1.002*ref[0] or np.any(now[1:]>1.003*ref[1:]) or np.any(now[1:]>1.009*original_peaks[1:])):
                    line['reason']='complete measured peak';continue
                bb=pay('whole_parameter_monotone_area_root_and_two_relative_spectral_bounds_on_both_finite_control_sets',
                       lambda:domain(model,trial))
                if any(not b['all_time_finite_material_covered'] for b in bb):
                    line.update(reason='whole parameter companion',root_gram_cover=[{k:v for k,v in u.items() if k!='arcs'} for u in bb]);continue
                actual_end,support,delta=pay('full_true_end_witnesses_and_outward_transfer_of_the_implicit_root',
                                           lambda:bounds_for(model,trial))
                line['endpoint']=support
                gr=pay('outward_distance_graph_on_the_true_trial_terminal_points_and_all_initial_material_cells',
                       lambda:unlabelled(actual_end,support))
                line['unlabelled_distance_graph']=gr
                support=dict(support,previous_shape_observable_lower=support['image_lower'],
                    unlabelled_distance_graph_lower=gr['lower'],image_lower=str(max(Fraction(support['image_lower']),Fraction(gr['lower']))))
                support['image_proved']=Fraction(support['image_lower'])>0
                line['endpoint']=support
                gram_step=now[0]<ref[0]-1.e-8 and all(b['upper']<=old['upper'] and b['lower']>=old['lower']
                    for b,old in zip(bb,time_cover,strict=True))
                image_step=(Fraction(support['image_lower'])>=Fraction(ends[-1]['bounds']['image_lower'])+D0/500
                    and all(b['upper']<=1.001*old['upper'] and b['lower']>=.999*old['lower'] for b,old in zip(bb,time_cover,strict=True))
                    and now[0]<=1.002*original_peaks[0])
                if not (gram_step or image_step):
                    line['reason']='no certified image gain or strict metric improvement across both time domains';continue
                if not (support['material_proved'] and support['image_proved'] and support['radius_097_suffices']):
                    line['reason']='complete endpoint bounds';continue
                current_graph=gr;graph_receipts.append(dict(tag='accepted '+str(accepted+1),report=gr))
                q=trial;op=model;chosen_gain=new_gain;rows=rr;time_cover=bb;last_root_checks=eval_area
                end_controls=actual_end;kept_chain=facets.chain
                radius=np.nextafter(float(delta),np.inf)
                active_V=V23+Box(-radius,radius)
                accepted+=1;ends.append(dict(tag='update '+str(accepted),bounds=support))
                mean_history.append(dict(tag=str(accepted),by_grid=pay('actual_signed_mean_on_rounded_endpoint_companion',lambda:signed(actual_end))))
                line['kept']=True
                io(lambda:print('R938_IMPLICIT_PULLBACK_KEPT',json.dumps(dict(working_retained=accepted,peaks=now.tolist(),gain=chosen_gain,
                        area=last_root_checks,bounds=support,companion=[{k:v for k,v in u.items() if k!='arcs'} for u in time_cover])),flush=True))
                break
            save('visit complete')
        st=save('finished')
        io(lambda:print('R938_COMMON_ORIENTATION_TETRAHEDRA_CUBIC_FINAL',json.dumps(dict(identity=c['identity'],q=digest(q),cursor=len(history),outer=digest(end_controls),
                retained=accepted,trials=trials,oriented_graph=current_graph,graph_lower=current_graph['lower'],graph_ratio=current_graph['relative_lower'],total_exclusive_ns=st['total_exclusive_ns'],gain=chosen_gain,
                endpoint=ends[-1],metrics=summary(rows),areas=last_root_checks,
                companion=[{k:v for k,v in u.items() if k!='arcs'} for u in time_cover])),flush=True))
    except BaseException as exc:
        save('error with all retained true shape controls: '+repr(exc));raise

if __name__=='__main__':main()
