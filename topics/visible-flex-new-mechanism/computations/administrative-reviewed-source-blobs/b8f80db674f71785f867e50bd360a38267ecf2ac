"""Continue the twenty-three returned physical changes with oriented facets, area and free space-time controls."""
from r938_actual_inner_facet_chains_at_moving_material_points_of_the_cubic_helix import Facets
from r938_joint_cartesian_facet_depth_and_chord_fixed_endpoint_area_of_the_cubic_helix import ChordArea,choose_direction
from r938_signed_mean_curvature_moments_on_fixed_material_sphere_functions import FixedMaterialMoments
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
    for x in ('request','parent','endpoint','achieved','out'):p.add_argument(x,type=Path)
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
    previous=attained['current_observations'];half=len(previous)//2
    seed=dict(measured=[previous[:half],previous[half:]])
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['nodes']);pose=donor['registered_pose']
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different physical clock')
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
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
            state=dict(identity=c['identity'],status=status,parent=c['parent'],nonlinear_endpoint_parent=c['nonlinear_endpoint_parent'],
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
                current_terminal_polytope=(None if active_V is None else dict(coefficient_sha256=digest(q),lower=active_V.lo.tolist(),upper=active_V.hi.tolist())),
                received_final_radius=donor['received_final_radius'],received_bounds=bounds,initial_circumradius=attained['initial_circumradius'],
                received_terminal_polytope=attained['received_terminal_polytope'],whole_initial_section_supports=source_outer,best_physical_report=best_space,
                nodes=nodes.tolist(),physical_clock=donor['physical_clock'],original_controls=old.tolist(),original_sha256=digest(old),
                received_twenty_three=c['achieved'],received_23_controls=q23.tolist(),received_23_sha256=digest(q23),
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
        centers=list(map(tuple,attained['new_centers']))
        for label in pay('new_positions_at_observed_twenty_three_update_extrema',lambda:choose(seed,c['fresh_centers'])):
            label=tuple(label)
            if label not in centers:centers.append(label)
        old_src=tuple(attained['terminal_depth_material_fan']['source'])
        if old_src not in centers:centers.append(old_src)
        old_centers=donor['original_centers'];end=endpoints[len(REFERENCE_TIMES)-1]
        hot=set(map(tuple,old_centers))|set(centers)|set(map(tuple,bounds['material_pair']))|set(map(tuple,donor['new_centers']))|set(map(tuple,donor['received_adjacent_centers']))|set(map(tuple,donor['received_affine_centers']))|set(map(tuple,donor['received_final_centers']))
        hot.update(map(tuple,current_receipt['material_pair']))
        hot.update(map(tuple,attained['terminal_depth_material_fan']['partner_labels']))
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
        if q23.shape[0]!=len(old) or q23.shape[1]>nc:raise ValueError('wrong retained cubic chart')
        q=np.pad(q23,((0,0),(0,nc-q23.shape[1]),(0,0)));initial23=q.copy()
        source_outer=attained['whole_initial_section_supports']
        V23=Box(np.asarray(received_vertices['lower']),np.asarray(received_vertices['upper']))
        active_V=V23
        mean_objects=pay('actual_initial_signed_mean_curvature_and_areas_on_both_closed_face_rules',
                         lambda:[EndCurvature(shell,rule,len(nodes)-1,tau,c['desired_operator_error'])
                                 for shell,rule in zip(shells,quadratures,strict=True)])
        moment_objects=pay('fixed_material_tests_and_reference_signed_curvature_on_both_sphere_cubatures',
                            lambda:[FixedMaterialMoments(s,r) for s,r in zip(shells,quadratures,strict=True)])
        def mean_read(table,diff=False):
            result=[]
            for total,marked in zip(mean_objects,moment_objects,strict=True):
                info,tan=total.read(table[-1],diff);measure,dr=marked.read(table[-1],diff)
                info['fixed_material_signed_mean_curvature_moments']=measure
                result.append((info,(tan,dr)))
            return result
        mean_start=pay('signed_integrals_on_both_original_complete_cubatures',lambda:mean_read(q))
        mean_history.append(dict(tag='starting',by_grid=[r for r,_ in mean_start]))
        gram=pay('construct_all_time_whitened_controls_for_the_new_true_position_basis',
            lambda:[ArcGram(s.mesh,nodes,s.original,s.B,c['depth']) for s in shells])
        times=sorted(set(observation_times(nodes,seed))|set(c['additional_geometric_times']))
        def observed(x,at,diff=False):
            values=[];grad=[]
            for s in shells:
                for t in at:
                    r,g=s.observe(t,x,diff);values.append(r);grad.extend(g)
            return values,grad
        def record(tag):
            reports.append(dict(stage=tag,working_retained=accepted,sampled=summary(rows),
                whole_box=[{k:v for k,v in z.items()} for z in hulls],upper_time_error=max(z['error'] for z in hulls)))
            io(lambda:print('R938_CUBIC_FACET_AREA_CHECK',json.dumps(reports[-1]),flush=True))
            save(tag)
        rows,_=pay('two_complete_grids_at_all_received_and_new_times',lambda:observed(q,times))
        hulls=pay('true_bernstein_bounds_on_the_expanded_material_grid',
                 lambda:[ar.read(q,np.zeros_like(q),False)[0] for ar in gram])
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
        material_area=ChordArea(shells[0],mean_objects)
        def changes_from_received(C):
            origin=initial23[-1]
            def size(i,j):
                return sum((abs(Fraction(float(a))-Fraction(float(b))) for a,b in
                    zip(C[i:j].flat,origin[i:j].flat,strict=True)),Fraction(0))
            return proof.d0*size(0,3)+(proof.d0+proof.d1)*size(3,6)+2*size(7,None)
        def pairlist(rr):
            labels={tuple(map(tuple,bounds['material_pair'])),tuple(map(tuple,current_receipt['material_pair']))}
            if ends:labels.add(tuple(map(tuple,ends[-1]['bounds']['material_pair'])))
            for row in rr:
                if row['geometric_time']==1.:
                    for prop in ('chord_record','shortening_record'):labels.add(tuple(map(tuple,row[prop]['labels'])))
            return sorted(labels)
        def certified(x,rs):
            def calculate():
                z=proof.certificate(x[-1],pairlist(rs))
                depth,_=facets.read(x[-1]);z['facet_chain']=depth
                motion=changes_from_received(x[-1])
                old_depth=Fraction(current_receipt['convex_depth']['terminal_depth_lower'])
                inherited_depth=max(Fraction(0),old_depth-2*motion)
                best_depth=max(inherited_depth,Fraction(depth['terminal_depth_lower']))
                image=max(Fraction(z['image_lower']),Fraction(current_receipt['image_lower'])-motion,
                          (best_depth-Fraction(c['initial_depth_upper']))/2)
                z.update(convex_depth=dict(terminal_depth_lower=str(best_depth),initial_depth_upper=c['initial_depth_upper']),
                         prior_fan_after_displacement=str(inherited_depth),translation_free_motion_upper=str(motion),
                         image_lower=str(image),image_proved=image>0)
                return z
            return pay('outward_material_chord_and_unpaired_image_transfer_for_the_actual_changed_endpoint',calculate)
        initial=certified(q,rows);kept_chain=facets.chain
        if not initial['material_proved'] or not initial['radius_097_suffices']:
            raise ValueError('the measured physical return lost its original certified inequalities')
        ends.append(dict(tag='restored',bounds=initial))
        record('new whole endpoint supports and starting finite extrema')
        starting=summary(rows)['values']
        def relative_max(values):
            # The stored fourth observable is minus the least Gram eigenvalue.
            if values[3]>=0:return float('inf')
            return max(float(np.max(np.array(values[:3])/np.array(starting[:3]))),starting[3]/values[3])
        best_space=dict(tag='starting',values=starting,coefficient_sha256=digest(q))
        clock=time.monotonic()
        for visit in range(c['visits']):
            if time.monotonic()-clock>c['search_seconds']:break
            b0=summary(rows);z=np.zeros_like(q)
            base_score=max(v['error'] for v in hulls)
            base_upper=max(v['actual_upper'] for v in hulls)-1.
            base_lower=min(v['actual_lower'] for v in hulls)
            peaks=np.maximum(1.e-6,[base_upper,b0['values'][1],b0['values'][2],1.-base_lower])
            active={0.,1.,*b0['geometric_times']}
            for key in (lambda r:r['curvature'][0],lambda r:r['balls'][0]):
                active.update(r['geometric_time'] for r in sorted(rows,key=key,reverse=True)[:6])
            _,physical=pay('differentiate_both_signed_curvatures_and_integrated_or_direct_ordered_contacts',
                           lambda:observed(q,sorted(active),True))
            chosen=[ends[-1]['bounds']['material_pair']]
            for sh in shells:append_pair_rows(physical,sh,q[-1],chosen,float(3*proof.d0/10),peaks[2])
            record0=dict(visit=visit,geometric_times=sorted(active),cuts=[],trials=[]);history.append(record0)
            def separate(d):
                bounds=[];planes=[]
                for ar in gram:
                    checks,all_rows=ar.read(q,d,True);bounds.append(checks)
                    # Take the largest coefficient violations on each edge, and also the global maximum.
                    groups={}
                    for value,e,sign,J in all_rows:
                        bucket=groups.setdefault((e,sign),[])
                        if len(bucket)<c['per_edge']:bucket.append((value,e,sign,J,d[3*e:3*e+4].copy()))
                    for group in groups.values():planes.extend(group)
                return bounds,planes
            b,planes=pay('both_curved_quadratic_supports_on_every_material_and_entire_time_cell',lambda:separate(z))
            use_depth=visit%3!=2
            use_area=visit%3==1
            use_affine=False
            K=None
            if use_depth:
                prop,meta=pay('free_cartesian_surface_points_physical_rows_and_both_full_area_gradients',
                    lambda:choose_direction(q,planes,physical,peaks,facets,mean_objects,
                        c['depth_trust'][visit%len(c['depth_trust'])],1+visit%3,
                        c['depth_weights'][visit%len(c['depth_weights'])],c['area_weights'][visit%len(c['area_weights'])]))
                record0['cuts'].append(meta);d=z if prop is None else prop
                if use_area:
                    pair=chosen[0];which=(visit//3)%2;arcs=1+(visit//3)%2
                    s0,area_meta=pay('actual_chord_both_moving_marks_and_transverse_area_root',
                                     lambda:material_area.correction(q,pair,which,arcs))
                    tangent=pay('differentiate_the_moving_axis_origin_both_endpoint_positions_and_implicit_root_by_centered_difference',
                                lambda:material_area.differential(q,d,pair,which,arcs))
                    record0['area_input']=dict(proposal=area_meta,combined_tangent_max=float(abs(tangent).max()),
                                              free_spatial_max=float(abs(d).max()),root_correction_max=float(abs(s0).max()))
            else:
                d=z.copy()
                for k in range(c['separations']):
                    value,meta=pay('solve_the_joint_cubic_control_supporting_planes_with_independent_end_and_interior_controls',
                        lambda:gradient_step(q,planes,physical,peaks,d,c['trust'][visit%len(c['trust'])],1.06))
                    record0['cuts'].append(meta)
                    if value is None:break
                    d=value
                    b,added=pay('evaluate_real_finite_step_quadratic_supports_and_add_active_eigenvector_planes',lambda:separate(d))
                    meta['full_curve_majorant']=[v['error'] for v in b]
                    planes.extend(added)
                    if max(x['error'] for x in b)<=base_score+1.e-7:break
            if not np.any(d) and not use_area:
                save('no nonzero direction');continue
            for f in c['fractions']:
                trial=q+f*d;area_step=None
                if use_area:
                    correction,area_step=pay('finite_chord_area_correction_recomputed_on_the_changed_full_shape',
                                             lambda:material_area.correction(trial,pair,which,arcs))
                    # The undamped root solves the indicated finite cubature.
                    # Damping scales its actual affine matrix and translation together.
                    damp=f*c['root_fraction'];trial=trial+damp*correction
                    area_step['applied_fraction']=damp
                change=trial-q;trials+=1
                if np.any(trial[0]):raise ArithmeticError('the initial metric moved')
                limits=pay('compare_actual_quadratic_gram_bounds_on_both_complete_finite_grids_for_this_finite_step',
                           lambda:[ar.read(q,change,False)[0] for ar in gram])
                actual=max(max(v['actual_upper']-1.,1.-v['actual_lower']) for v in limits)
                cone=max(v['error'] for v in limits)
                line=dict(fraction=f,area_step=area_step,predicted_enclosure_error=cone,measured_bernstein_error=actual)
                record0['trials'].append(line)
                guard=.003 if use_affine or use_depth else 2.e-6
                lower_guard=.008 if use_affine or use_depth else 1.e-4
                if cone>base_score+guard or min(v['lower'] for v in limits)<base_lower-lower_guard:
                    line['reason']='whole time quadratic support';continue
                trialrows,_=pay('complete_trial_positions_both_spectra_two_signed_curvatures_and_all_ordered_balls',
                                lambda:observed(trial,times))
                obs=summary(trialrows);line['peaks']=obs
                new=np.array([max(v['actual_upper'] for v in limits)-1.,obs['values'][1],obs['values'][2],1.-min(v['actual_lower'] for v in limits)])
                objective=np.array([1.,.42,.52,.38]);present=sum(objective*new/peaks)
                reference=sum(objective*np.array([base_upper,b0['values'][1],b0['values'][2],1.-base_lower])/peaks)
                if (obs['coincidences'] or np.any(np.asarray(obs['values'][:3])>1.012*np.asarray(starting[:3]))
                    or obs['values'][3]>.988*starting[3]):
                    line['reason']='initial full physical envelope';continue
                improved=present<reference-1.e-6 and obs['values'][0]<=b0['values'][0]+2.e-6 and np.all(new[1:3]<=peaks[1:3]+2.e-6)
                if not improved and not (use_affine or use_depth):
                    line['reason']='actual space-time extrema';continue
                result=certified(trial,trialrows);oldproof=ends[-1]['bounds']
                # The same terminal support proof remains valid up to a common translation.
                radius=float(np.nextafter(float(Fraction(result['translation_free_motion_upper'])),np.inf))
                outer=V23+Box(-radius,radius)
                line['endpoints']=result
                if not (result['radius_097_suffices'] and result['material_proved']):
                    line['reason']='diameter or labelled amplitude';continue
                mtrial=pay('signed_curvature_integrals_on_the_two_actual_changed_terminal_surfaces',lambda:mean_read(trial))
                mean_now=[r for r,_ in mtrial];line['signed_mean_ends']=mean_now
                previous_mean=mean_history[-1]['by_grid']
                def max_area_defect(records):
                    return max(abs(r['terminal_area']/r['reference_area']-1.) for r in records)
                prior_area=max_area_defect(previous_mean);trial_area=max_area_defect(mean_now)
                balanced=(present<reference+.009 and obs['values'][0]<=b0['values'][0]+.0015)
                area_gain=use_depth and balanced and trial_area<prior_area-.0003
                depth_gain=(use_depth and balanced and Fraction(result['convex_depth']['terminal_depth_lower'])
                            >Fraction(oldproof['convex_depth']['terminal_depth_lower'])+Fraction(1,100000))
                line.update(max_relative_cubature_area_defect=trial_area,actual_area_gain=bool(area_gain),
                            actual_depth_gain=bool(depth_gain))
                if not improved and not area_gain and not depth_gain:
                    line['reason']='actual geometry, area and depth comparisons';continue
                if (not oldproof['material_proved'] and
                    Fraction(result['registered_material_lower'])<Fraction(oldproof['registered_material_lower'])):
                    line['reason']='weaker measured endpoint chord before the target';continue
                if min(r['registered_trial_lower_millionths'] for r in trialrows if r['geometric_time']==1.)<c['minimum_binary_material']:
                    line['reason']='terminal finite material trial';continue
                q=trial;rows=trialrows;accepted+=1;active_V=outer;kept_chain=facets.chain
                mean_history.append(dict(tag=str(accepted),by_grid=mean_now))
                if relative_max(obs['values'])<relative_max(best_space['values']):
                    best_space=dict(tag=str(accepted),values=obs['values'],coefficient_sha256=digest(q),controls=q.tolist())
                hulls=[dict(v,finite_step_inner_lower=v['lower'],finite_step_inner_upper=v['upper'],
                    lower=v['actual_lower'],upper=v['actual_upper'],error=max(v['actual_upper']-1.,1.-v['actual_lower'])) for v in limits]
                ends.append(dict(tag='update '+str(accepted),bounds=result));line['kept']=True;record('retained');break
            save('visit complete')
        for sh in shells:
            base=sh.original.copy();base[:,sh.old_n:sh.old_n+nc]=q
            # Select marks only from this actual net, including its specific nearest partners.
            rr,_=pay('final_material_net_actual_samples_for_exact_mark_selection',
                     lambda:[list(v) for v in zip(*(sh.observe(t,q) for t in times),strict=True)])
            val=pay('exact_binary_time_and_projective_direction_polynomials_for_marked_curvature_and_ordered_balls',
                    lambda:marks(sh.mesh,nodes,base,rr,Fraction(str(tau)),c['signed_depth']))
            exact.append(val);save('exact marked time cells')
        io(lambda:print('R938_SIGNED_MEAN_CURVATURE_ENDPOINTS',json.dumps(dict(first=mean_history[0],last=mean_history[-1])),flush=True))
        io(lambda:print('R938_CUBIC_UNPAIRED_BOUND',json.dumps(ends[-1]),flush=True))
        final=save('finished')
        io(lambda:print('R938_CUBIC_FACET_AREA_FINAL',json.dumps({k:final[k] for k in ('identity','new_sha256','cursor','trials',
            'working_retained','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('error with original inputs and every retained shape: '+repr(exc));raise

if __name__=='__main__':main()
