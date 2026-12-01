"""Continue the returned cubic path with simultaneous full-shape and polyhedral mixed-volume steps."""
from r938_signed_mean_curvature_moments_on_fixed_material_sphere_functions import FixedMaterialMoments
from r938_certified_terminal_hull_depth_and_joint_cartesian_motion_of_its_inner_support_fan import TerminalDepth,proposed_centers,depth_direction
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


from r938_whole_image_circumradii_from_oriented_integer_normal_triangles import min_sphere_support,bounded_image,support_budget
from r938_actual_terminal_affine_motion_and_spherical_support_cuts_on_the_cubic_helix import affine_radius_upper
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import material_label,packed,cartesian
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import dot,unit_directions

from r938_certified_inner_hull_volumes_and_complete_target_mixed_supports_of_the_real_helical_endpoints import certificate as mixed_certificate,template_sum,root3_lower
from r938_joint_mixed_volume_and_schlafli_endpoint_rows_in_the_cubic_cartesian_helical_motion import mixed_shape_direction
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
    for x in ('request','parent','endpoint','out'):p.add_argument(x,type=Path)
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
    previous=donor['current_observations'];half=len(previous)//2
    seed=dict(measured=[previous[:half],previous[half:]])
    anchor,endpoints=receive(a.endpoint,c['nonlinear_endpoint_parent'],'node_coefficients')
    nodes=np.asarray(donor['nodes']);pose=donor['registered_pose']
    if list(nodes)!=donor['physical_clock']['physical_knots'] or tuple(anchor['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different physical clock')
    numerical=time.perf_counter_ns();admin=0;fees={};stack=[];history=[];reports=[];ends=[];exact=[];rows=[];hulls=[]
    q=None;centers=[];trials=accepted=0;circum=None;width_info=None;source_info=None;source_outer=initial_slab;mixed_record=None;mean_history=[];depth_fan=None;active_V=None;unpaired=Fraction(0);best_space=None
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
                received_outer_radius=donor['new_radius'],whole_mixed_supports=mixed_record,signed_mean_curvature_history=mean_history,
                terminal_depth_material_fan=None if depth_fan is None else depth_fan.marked_fan(),
                current_terminal_polytope=(None if active_V is None else dict(coefficient_sha256=digest(q),lower=active_V.lo.tolist(),upper=active_V.hi.tolist())),
                received_final_radius=donor['received_final_radius'],received_bounds=bounds,initial_circumradius=source_info,
                received_terminal_polytope=circum,whole_initial_section_supports=source_outer,width_distributions=width_info,best_physical_report=best_space,
                nodes=nodes.tolist(),physical_clock=donor['physical_clock'],original_controls=old.tolist(),original_sha256=digest(old),
                new_centers=centers,new_radius=c['new_radius'],new_controls=None if q is None else q.tolist(),
                new_sha256=None if q is None else digest(q),current_observations=rows,whole_time_gram=hulls,
                reports=reports,history=history,material_endpoint_comparisons=ends,
                exact_binary_marked_curvature_and_spheres=exact,radius=tau,working_retained=accepted,trials=trials,cursor=len(history),
                total_exclusive_ns=sum(fee.values()),cost_ns=fee,continuous_solution=False)
            f=a.out/'state.tmp';f.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(f,a.out/'state.json')
            return state
        return io(write)
    try:
        centers=list(pay('choose_current_tangent_and_contact_labels_from_both_true_nets',lambda:choose(seed,c['fresh_centers'])))
        old_centers=donor['original_centers'];end=endpoints[len(REFERENCE_TIMES)-1]
        hot=set(map(tuple,old_centers))|set(centers)|set(map(tuple,bounds['material_pair']))|set(map(tuple,donor['new_centers']))|set(map(tuple,donor['received_adjacent_centers']))|set(map(tuple,donor['received_affine_centers']))|set(map(tuple,donor['received_final_centers']))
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
                if i==0:
                    terminal_points=layer14.end[:,0]+layer14.B[:,0]@last[-1]
                    extra=proposed_centers(m,terminal_points,c['inner_fan_order'],c['inner_fan_candidates'],c['inner_fan_sites'])
                    for site in extra:
                        if site not in centers:centers.append(site)
                    hot.update(extra)
                newest=AffineControls(layer14,last,centers,c['new_radius'],tau)
                shells.append(newest)
            return shells
        shells=pay('restore_the_official_enclosing_ball_return_and_add_current_material_disks',setup)
        nc=shells[0].B.shape[2];q=np.zeros((len(old),nc,3))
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
            io(lambda:print('R938_CUBIC_MIXED_CHECK',json.dumps(reports[-1]),flush=True))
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
        depth_fan=pay('find_free_terminal_surface_witness_and_outward_point_jets_over_every_cone',lambda:TerminalDepth(
            shells[-1],proof,q[-1],c['inner_fan_order'],c['inner_fan_candidates'],c['initial_depth_upper']))
        def sources():
            mesh=shells[0].mesh;P=mesh.f[:,0]
            rays=unit_directions(8)[0]
            ids=set(np.argmax(P@rays.T,axis=0).tolist())|set(np.argmin(P@rays.T,axis=0).tolist())
            labels=sorted({tuple(mesh.label(i)) for i in ids}|set(map(tuple,bounds['material_pair'])))
            pts=[packed(proof.values(material_label(l))[0]) for l in labels]
            boxes=Box(np.stack([v.lo for v in pts]),np.stack([v.hi for v in pts]))
            return boxes,labels,min_sphere_support(boxes,labels)
        points,labels,source_info=pay('four_actual_material_points_and_a_verified_variance_lower_radius',sources)
        def recover_whole():
            N=np.asarray(slab['normals'],dtype=np.int64)
            anchor_point=.5*(points[0].lo+points[0].hi)
            initial,_=bounded_image(N,np.asarray(initial_slab['support_upper']),anchor_point)
            inherited,_=bounded_image(N,np.asarray(slab['support_upper']),anchor_point)
            H=np.asarray(slab['support_upper']) if not np.any(last[-1]) else support_budget(inherited,N,last[-1],points[0],proof.d0,initial)
            V,report=bounded_image(N,H,anchor_point)
            report.update(normals=N.tolist(),support_upper=H.tolist(),enclosing_material_rectangles=0,
                          inherited_whole_supports=len(H),previous_sha256=donor['new_sha256'])
            return N,H,V,report,initial
        N,H,base_V,circum,initial_outer=pay('recover_whole_initial_and_terminal_hulls_from_stored_supports_and_the_accepted_changes',recover_whole)
        mixed_record,template=pay('exact_source_inner_hull_volume_and_two_complete_target_mixed_supports',
                                   lambda:mixed_certificate(points,base_V))
        def measure(V):
            sup,area=template_sum(template,V)
            volume=Fraction(mixed_record['source_volume_lower'])
            threshold=3*root3_lower(volume*template['volume']**2)
            gap=max(Fraction(0),(threshold-sup)/area)
            return dict(upper=str(sup),area=str(area),threshold=str(threshold),gap_lower=str(gap))
        mixed_base=pay('initial_mixed_sum_for_the_chosen_template',lambda:measure(base_V))
        src_R=Fraction(source_info['lower_radius']);active_V=base_V;active_z=np.array(circum['center'])
        unpaired=max(Fraction(mixed_record['lower']),Fraction(0),src_R-Fraction(circum['upper_radius']),Fraction(bounds['image_lower']))
        io(lambda:print('R938_ACTUAL_CIRCUMRADII_AND_WIDTHS',json.dumps(dict(source=source_info,terminal_radius=circum['upper_radius'],
            covered_rectangles=circum['enclosing_material_rectangles'],target_vertices=circum['vertices'],
            mixed=mixed_record,image_lower=str(unpaired))),flush=True))
        save('whole terminal supports and mixed-volume comparison')
        def pairlist(rr):
            labels={tuple(map(tuple,bounds['material_pair']))}
            if ends:labels.add(tuple(map(tuple,ends[-1]['bounds']['material_pair'])))
            for row in rr:
                if row['geometric_time']==1.:
                    for prop in ('chord_record','shortening_record'):labels.add(tuple(map(tuple,row[prop]['labels'])))
            return sorted(labels)
        def certified(x,rs):
            def calculate():
                z=proof.certificate(x[-1],pairlist(rs))
                depth=depth_fan.report(x[-1]);z['convex_depth']=depth
                # Subtract the displacement of one common reference point first.
                # The remaining uniform displacement is bounded by the diameter
                # of the added field, the same term used in the full diameter transfer.
                movement=Fraction(z['terminal_diameter_upper'])-proof.d1
                best=max(Fraction(z['image_lower']),unpaired-movement,Fraction(depth['unpaired_image_lower']))
                z.update(translation_free_motion_upper=str(movement),image_lower=str(best),image_proved=best>0)
                return z
            return pay('outward_material_chord_and_unpaired_image_transfer_for_the_actual_changed_endpoint',calculate)
        initial=certified(q,rows)
        if not initial['material_proved'] or not initial['radius_097_suffices']:
            raise ValueError('the measured physical return lost its original certified inequalities')
        initial['current_circumradius']=dict(upper=circum['upper_radius'],center=circum['center'])
        initial['mixed_support']=mixed_base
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
            use_depth=visit%4==0
            use_affine=visit%4 in (1,3)
            K=None
            if use_depth:
                prop,meta=pay('joint_terminal_source_and_all_moving_inner_fan_supports_with_physical_rows',
                    lambda:depth_direction(q,planes,physical,peaks,depth_fan,c['depth_trust'][visit//4%len(c['depth_trust'])],
                                           1+(visit//4)%2,c['inner_fan_weights'][visit//4%len(c['inner_fan_weights'])]))
                record0['cuts'].append(meta);d=z if prop is None else prop
            elif use_affine:
                current_means=pay('actual_mean_curvature_variation_of_terminal_cartesian_coefficients',
                                  lambda:mean_read(q,True))
                record0['mean_integral_differentials']=[r for r,_ in current_means]
                proposal,K,meta=pay('nine_actual_terminal_matrix_columns_with_full_shape_rows_and_separated_mixed_supports',
                    lambda:mixed_shape_direction(q,planes,physical,peaks,active_V,template,c['affine_trust'][visit%len(c['affine_trust'])],
                                                 1+visit%2,c['volume_weights'][visit%len(c['volume_weights'])],
                                                 [r[0] for _,r in current_means],c['mean_weight'],
                                                 [v for _,r in current_means for v in r[1]],c['moment_weight']))
                record0['cuts'].append(meta)
                d=z if proposal is None else proposal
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
            if not np.any(d):
                save('no nonzero direction');continue
            for f in c['fractions']:
                change=f*d;trial=q+change;trials+=1
                if np.any(trial[0]):raise ArithmeticError('the initial metric moved')
                limits=pay('compare_actual_quadratic_gram_bounds_on_both_complete_finite_grids_for_this_finite_step',
                           lambda:[ar.read(q,change,False)[0] for ar in gram])
                actual=max(max(v['actual_upper']-1.,1.-v['actual_lower']) for v in limits)
                cone=max(v['error'] for v in limits)
                line=dict(fraction=f,predicted_enclosure_error=cone,measured_bernstein_error=actual)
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
                if use_affine:
                    outer,center,fit=pay('outward_affine_target_and_rounding_of_the_stored_terminal_controls',
                        lambda:affine_radius_upper(active_V,f*K,q[-1],trial[-1],proof.d0,proof.d1))
                else:
                    def fresh():
                        now=support_budget(base_V,N,trial[-1],points[0],proof.d0,initial_outer)
                        out,h=bounded_image(N,now,shells[0].end[:,0].mean(axis=0))
                        return out,np.asarray(h['center']),dict(upper=h['upper_radius'],center=h['center'])
                    outer,center,fit=pay('fresh_whole_support_radius_after_independent_spatial_deformation',fresh)
                bound=max(Fraction(0),src_R-Fraction(fit['upper']))
                trial_mixed=pay('enclose_the_actual_mixed_support_after_all_stored_coefficient_rounding',lambda:measure(outer))
                result['mixed_support']=trial_mixed
                gap=max(bound,Fraction(trial_mixed['gap_lower']),Fraction(result['image_lower']))
                result.update(current_circumradius=fit,circumradius_gap=str(bound),image_lower=str(gap),image_proved=gap>0)
                line['endpoints']=result
                if not (result['radius_097_suffices'] and result['material_proved']):
                    line['reason']='diameter or labelled amplitude';continue
                closer=(use_affine and Fraction(trial_mixed['upper'])+Fraction(trial_mixed['area']) * Fraction(1,1000000)
                        <Fraction(oldproof['mixed_support']['upper']))
                mtrial=pay('signed_curvature_integrals_on_the_two_actual_changed_terminal_surfaces',lambda:mean_read(trial))
                mean_now=[r for r,_ in mtrial];line['signed_mean_ends']=mean_now
                previous_mean=mean_history[-1]['by_grid']
                mean_ratio=lambda rr:max(abs(r['change'])/o.floor for r,o in zip(rr,mean_objects,strict=True))
                mean_improved=(use_affine and mean_ratio(mean_now)<mean_ratio(previous_mean)-.005
                               and present<reference+1.e-4 and obs['values'][0]<=b0['values'][0]+2.e-6
                               and np.all(new[1:3]<=peaks[1:3]+2.e-6))
                depth_gain=(use_depth and Fraction(result['convex_depth']['terminal_depth_lower'])
                            >Fraction(oldproof['convex_depth']['terminal_depth_lower'])+Fraction(1,100000)
                            and present<reference+.015 and obs['values'][0]<=b0['values'][0]+.002)
                line['verified_inner_depth_increased_within_physical_limits']=bool(depth_gain)
                if not improved and not closer and not mean_improved and not depth_gain:
                    line['reason']='no sufficient physical, mixed-volume, signed-curvature or certified depth improvement';continue
                if (not oldproof['material_proved'] and
                    Fraction(result['registered_material_lower'])<Fraction(oldproof['registered_material_lower'])):
                    line['reason']='weaker measured endpoint chord before the target';continue
                if min(r['registered_trial_lower_millionths'] for r in trialrows if r['geometric_time']==1.)<c['minimum_binary_material']:
                    line['reason']='terminal finite material trial';continue
                q=trial;rows=trialrows;accepted+=1;active_V=outer;active_z=center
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
        io(lambda:print('R938_CUBIC_MIXED_FINAL',json.dumps({k:final[k] for k in ('identity','new_sha256','cursor','trials',
            'working_retained','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('error with original inputs and every retained shape: '+repr(exc));raise

if __name__=='__main__':main()
