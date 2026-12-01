"""Joint space-time correction using the compact end and actual hot neighborhoods of the coherent sphere."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import prior_cover,component_supports
from r938_resolve_the_two_ordered_coherent_contacts_before_selecting_any_extreme import ResolvedLoops
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import install
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import install_jets,local_direction
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import add_physical_modes
from r938_solve_the_coherent_strong_sphere_from_the_full_image_and_material_return import digest,temporal_weights
from r938_joint_cartesian_tangent_cones_at_the_actual_extreme_times_of_the_coherent_sphere import extrema_times,step
from r938_overlapping_material_neighborhoods_and_whole_endpoints_of_the_coherent_return import choose,extend,TimeEndpoint
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import Ambient,select_pairs,evaluate_pairs,check_delta
from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import measured as cofactor_measurement
from r938_directed_material_strain_and_two_curvature_bounds_over_a_whole_space_time_neighborhood import inspect as enclose_material_region,ordered_partner

def in_archive(path,source,member='state.json'):
    with path.open('rb') as fp:
        if path.stat().st_size!=source['bytes'] or hashlib.file_digest(fp,'sha256').hexdigest()!=source['sha256']:
            raise ValueError('official source archive differs')
    with zipfile.ZipFile(path) as z:
        matches=[k for k in z.namelist() if Path(k).name==member]
        if len(matches)!=1:raise ValueError('expected exactly one '+member)
        return json.loads(z.read(matches[0]))

def coefficients(donor,source):
    control=np.concatenate((np.asarray(donor['node_coefficients'],dtype='<f8'),np.asarray(donor['temporal_bubble_coefficients'],dtype='<f8')),axis=0)
    if (donor['identity']!=source['identity'] or digest(control)!=source['coefficient_sha256'] or
        donor['coefficient_sha256']!=source['coefficient_sha256'] or donor['working_retained']!=source['working_retained'] or donor['total_exclusive_ns']!=source['exclusive_ns']):
        raise ValueError('saved physical controls or scientific account differ')
    return control

def selected_labels(*parents):
    h=set()
    for parent in parents:
        for r in parent['selected']+parent['independent']:
            for y in (r['minimum'][0],r['gram_peak'][0],r['curvature'][1],r['component'][0],
                      r['peak_gaussian_density_difference'][1],*r['balls'][1:3],*r['diameter']):
                label=tuple(y);h.add(label)
                for dx,dy in ((-.016,0.),(.016,0.),(0.,-.016),(0.,.016)):
                    i,s,u,v=label
                    if max(abs(u+dx),abs(v+dy))<1.:h.add((i,s,u+dx,v+dy))
    return h

def main():
    p=argparse.ArgumentParser()
    for name in ('request','parent','geometry','cover','transfer','out'):p.add_argument(name,type=Path)
    a=p.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(exist_ok=True,parents=True)
    cp=cfg['parent'];gp=cfg['underlying_92_geometry'];tp=cfg['spine_transfer']
    donor=in_archive(a.parent,cp);base=in_archive(a.geometry,gp);receipt=in_archive(a.transfer,tp,'summary.json')
    old=coefficients(donor,cp);native=coefficients(base,gp)
    if (donor['parent']!=gp or donor['physical_initial_whole_D_cap']!='41/50' or
            donor['physical_normal_radius']!=.082 or donor['source_time_convention']!='physical t = 1 - solver geometric parameter' or
            donor['time_nodes']!=base['time_nodes'] or donor['time_nodes']!=cfg['times'] or
            not np.array_equal(old[0,-3:],np.eye(3)) or np.any(old[0,:-3])):
        raise ValueError('the coherent orientation, target, initial generator or physical radius changed')
    times=np.array(cfg['times']);end=len(times)-1
    saved_proof=next((r for r in reversed(donor['whole_endpoint_checks'])
                      if r.get('endpoint_sha256')==digest(old[end]) and r.get('both_orientation_specific_endpoint_tests')),None)
    if donor['status']!=cp['status'] or donor['cursor']!=cp['cursor'] or donor['trials']!=cp['trials']:
        raise ValueError('saved cursor of the time-limited coherent parent differs')
    if receipt['identity']!=tp['identity'] or receipt['total_exclusive_ns']!=donor['previous_transfer_exclusive_ns']:
        raise ValueError('paid original spine-transfer identity differs')
    ef={k:{name:Fraction(value) for name,value in vals.items()} for k,vals in receipt['transfers']['spines'].items()}
    domain=prior_cover(a.cover,cfg['material_cover']);wideD=float(donor['wide_reference_whole_diameter_bound'])
    start=time.perf_counter_ns();fees={};admin=0;stack=[]
    q=None;visits=retained=trials=0;hist=[];checks=[];selected=[];independent=[];grids=[];new=[];certlog=[]
    windows=[tuple(w) for w in donor['time_bubbles']]
    def pay(tag,fn):
        tick=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            duration=time.perf_counter_ns()-tick;child=stack.pop()
            fees[tag]=fees.get(tag,0)+max(0,duration-child)
            if stack:stack[-1]+=duration
    def io(fn):
        nonlocal admin
        tick=time.perf_counter_ns()
        try:return fn()
        finally:
            duration=time.perf_counter_ns()-tick;admin+=duration
            if stack:stack[-1]+=duration
    def persist(status):
        fs={**fees,'remaining_control_and_model_setup_ns':max(0,time.perf_counter_ns()-start-admin-sum(fees.values()))}
        row=dict(identity=cfg['identity'],parent=cp,underlying_92_geometry=gp,source_time_convention=donor['source_time_convention'],
                 fixed_metric=donor['actual_fixed_metric'],physical_initial_whole_D_cap='41/50',physical_normal_radius=.082,
                 full_model='coherent polynomial-integral position on the rounded strip, recovered compact modes and additional true material spatial jets',
                 status=status,previous_exclusive_ns=donor['total_exclusive_ns'],cost_ns=fs,total_exclusive_ns=sum(fs.values()),
                 cursor=visits,working_retained=retained,trials=trials,time_nodes=times.tolist(),time_bubbles=windows,
                 original_jet_centers=base['localized_cartesian_jet_centers'],additional_physical_centers=new,
                 additional_radius=cfg['joint_radius'],reference_grids=grids,whole_endpoint_checks=certlog,
                 reports=checks,selected=selected,independent=independent,history=hist,
                 node_coefficients=None if q is None else q[:len(times)].tolist(),temporal_bubble_coefficients=None if q is None else q[len(times):].tolist(),
                 coefficient_sha256=None if q is None else digest(q),continuous_solution=False)
        def write():
            temp=a.out/'status.tmp';temp.write_text(json.dumps(row,allow_nan=False)+'\n');os.replace(temp,a.out/'state.json')
        io(write);return row
    try:
        orig=[tuple(v) for v in base['localized_cartesian_jet_centers']]
        new=pay('physical_material_neighborhoods_from_both_return_grids',lambda:choose(donor,orig,cfg['new_time_space_centers']))
        def setup():
            h=selected_labels(base,donor)|set(new)|set(orig)
            reg=[tuple(v) for v in base['registration_basis_labels']]
            loop=[tuple(v) for v in base['normal_disk_centers']]
            mobile=[tuple(v) for v in base['mobile_support_labels']]
            h.update(reg+loop+mobile)
            out=[ResolvedLoops(n,h,chart(reg)[:,0],loop,independent=i==2) for i,n in enumerate(cfg['grids'])]
            for m in out:
                install(m,mobile);install_jets(m,orig,base['jet_radius']);m.rebuild(base)
                m.compact_assembly=add_physical_modes(m,base,native[end],domain[2])
                if m.nvar!=old.shape[1]:raise ValueError('the transferred coherent spatial basis no longer matches its controls')
                meta=extend(m,new,cfg['joint_radius']);grids.append(dict(n_points=len(m.s),extra=meta,frame=m.coherent_reference))
            return out
        meshes=pay('reconstruct_true_centerline_all_six_traces_and_overlapping_hot_neighborhoods',setup)
        q=np.zeros((len(old),meshes[0].nvar,3));q[:,:old.shape[1]-3]=old[:,:-3];q[:,-3:]=old[:,-3:]
        cert=pay('initial_endpoint_material_supports',lambda:TimeEndpoint(domain,base,native[end],domain[2],ef,wideD,True))
        cert.append_patches(new,cfg['joint_radius'])
        ambient=Ambient(base,native[end],domain[2],new,cfg['joint_radius'])
        ambient.additional_labels=new
        pay('resolve_all_short_material_pairs_on_the_three_actual_nets',lambda:[m.attach_material_pairs(ambient) for m in meshes])
        degree_error=Fraction(receipt['transfers']['beta_total_upper'])
        remap={phase:[dict(r,time=r['solver_geometric_time']) for r in donor[phase]] for phase in ('selected','independent')}
        cert.global_supports.extend(component_supports(remap))
        if saved_proof is None:
            m=meshes[1];m.select(1.)
            def fresh_center():
                _,p=m.sample(np.stack((q[end],np.zeros_like(q[end]))),1.,.082)
                return p[0][:,0].mean(axis=0)
            c0=pay('new_center_for_the_changed_unflushed_endpoint_certificate',fresh_center)
            saved_proof=pay('recover_full_bounds_on_actual_saved_endpoint_without_a_matching_certificate',
                            lambda:cert.strict(q[end],c0,cfg['reversal_children']))
            stage='new bounds for saved controls'
        else:stage='true parent under the identically zero spatial extension'
        proof=dict(saved_proof,stage=stage,source_endpoint_sha256=digest(old[end]),endpoint_sha256=digest(q[end]))
        certlog.append(proof)
        def weights(t):return temporal_weights(times,windows,float(t))
        def coef(c,t):return np.einsum('i,ijk->jk',weights(t),c,optimize=True)
        def observe(m,t,c,parity=False):
            def go():
                m.select(t);z=coef(c,t);r,p=m.sample(np.stack((z,np.zeros_like(z))),1.,.082)
                row=dict(r,time=1.-t,physical_time=1.-t,solver_geometric_time=t,physical_radius=.082)
                row.pop('D0',None)
                row['merit']=(1.25*np.log1p(r['operator'])+np.log1p(r['curvature'][0])+1.25*np.log1p(r['balls'][0])+
                              .4*max(0.,-np.log(max(1.e-14,r['minimum'][1])))+
                              .15*sum(min(2.,abs(v['signed_difference'])) for v in r['labelled_gauss_polygons'] if 'signed_difference' in v))
                if parity:row['both_parities']=m.parity(p)
                return row
            return pay('actual_full_material_first_second_jets_and_two_ordered_balls',go)
        requested=sorted({r['solver_geometric_time'] for r in donor['selected']})
        held=sorted({r['solver_geometric_time'] for r in donor['independent']})
        def report(tag):
            nonlocal selected,independent
            selected=[observe(meshes[1],t,q,t==1.) for t in reversed(requested)]
            independent=[observe(meshes[2],t,q,t==1.) for t in reversed(held)]
            R=selected+independent
            physical_gates=[]
            for key,site in ((lambda r:r['operator'],lambda r:r['gram_peak'][0]),(lambda r:r['curvature'][0],lambda r:r['curvature'][1]),
                             (lambda r:r['balls'][0],lambda r:r['balls'][1]),(lambda r:-r['minimum'][1],lambda r:r['minimum'][0])):
                rr=max(R,key=key);tt=rr['solver_geometric_time'];label=site(rr)
                physical_gates.append(pay('actual_level_J_H_restrictions_to_the_full_material_tangent_plane',
                    lambda:cofactor_measurement(ambient,label,tt,coef(q,tt),.082)))
            directed=[]
            if tag=='final':
                # Include roots of both the compact endpoint and the independent interior curvature peak.
                # All prior optimization and endpoint checks can be recovered if a large cell proves undecidable.
                persist('physical search saved before the new material-space-time enclosures')
                compact=[r for r in R if r['physical_time']==0.]
                sites=[]
                for group,score,where in ((R,lambda r:r['curvature'][0],lambda r:r['curvature'][1]),
                    (compact,lambda r:r['operator'],lambda r:r['gram_peak'][0]),
                    (independent,lambda r:-r['minimum'][1],lambda r:r['minimum'][0])):
                    record=max(group,key=score)
                    site=(tuple(where(record)),float(record['solver_geometric_time']))
                    if site not in sites:sites.append(site)
                for label,t in sites:
                    for ds,dt in ((0.,0.),(2.**-18,2.**-16)):
                        try:
                            scoped=pay('actual_outward_cartesian_two_jet_and_full_intrinsic_tangent_plane_on_a_space_time_box',
                                lambda:enclose_material_region(ambient,label,t,times,windows,q,degree_error,ds,dt))
                        except ArithmeticError as exc:
                            scoped=dict(actual_material_label=list(label),solver_geometric_time=t,coordinate_padding=ds,time_padding=dt,
                                undecided=str(exc),whole_surface_or_path_verified=False)
                        directed.append(scoped)
                worst=max(R,key=lambda r:r['balls'][0]);lab1,lab2=worst['balls'][1:3];tt=worst['solver_geometric_time']
                try:
                    pair_note=pay('both_orders_both_signs_on_the_true_implicit_material_rays_through_a_time_interval',
                        lambda:ordered_partner(ambient,lab1,lab2,tt,times,windows,q,degree_error,2.**-16,4))
                except ArithmeticError as exc:
                    pair_note=dict(labels=[lab1,lab2],geometric_time=tt,undecided=str(exc),whole_surface_or_path_verified=False)
                directed.append(pair_note)
            def peak(op):return max(([float(op(r)),r['physical_time']] for r in R),key=lambda it:it[0])
            def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
            check=dict(tag=tag,cofactor_material_checks=physical_gates,directed_material_neighborhoods=directed,cursor=visits,working_retained=retained,peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                peak_ball=peak(lambda r:r['balls'][0]),compact_working=small(selected[0]),compact_independent=small(independent[0]),working=small(selected[-1]),independent=small(independent[-1]))
            checks.append(check);io(lambda:print('R938_SIMULTANEOUS_TIME_CHECK',json.dumps(check),flush=True));persist(tag)
        def center(c):
            m=meshes[1];m.select(1.);z=c[end];_,p=m.sample(np.stack((z,np.zeros_like(z))),1.,.082)
            return p[0][:,0].mean(axis=0)
        lastcenter=np.array(proof['terminal_center'])
        center_origin=pay('compact_reference_for_continuous_box_subdivision',lambda:center(q))
        def rigorous(c,budget):
            cc=lastcenter+center(c)-center_origin
            return cert.strict(c[end],cc,budget)
        report('actual coherent return with zero added physical coefficients')
        caps=np.full((1,q.shape[1]),cfg['absolute_control_norm']);caps[0,-3:]=cfg['full_turn_matrix_bound']
        loop_start=time.monotonic()
        while visits<cfg['joint_visits'] and time.monotonic()-loop_start<cfg['wall_seconds']:
            hot=(visits%3!=0)
            critical=extrema_times(selected+independent,times,hot)
            if visits<2:critical=critical[:3]
            # Joint rows and distinct observed-time guards are both full physical evaluations.
            alltimes=sorted(set(requested+held))
            guard=sorted(set([0.,1.,*critical,*[alltimes[(visits+j*7)%len(alltimes)] for j in range(5)]]))
            def assess(c):
                return [observe(m,t,c) for m in meshes[:2] for t in guard]+[observe(meshes[2],t,c) for t in critical]
            before=assess(q);bs=np.asarray([r['merit'] for r in before])
            trust=cfg['trust'][visits%len(cfg['trust'])]
            pairs=pay('pick_distinct_extreme_material_pairs_from_three_full_grids',lambda:select_pairs(meshes,q,weights,critical,.082))
            signed,matched=pay('source_level_corrected_ambient_segment_and_full_signed_XYZ_differentials',
                lambda:evaluate_pairs(ambient,q,weights,pairs,.082,8,True))
            old_signed=max((max(v['signed_costs']) for v in matched),default=0.)
            d,meta=pay('one_space_time_cone_system_metric_principal_and_both_contact_orders',
                lambda:step(meshes[:2],q,weights,critical,end,hot,.082,trust,visits,caps[0],signed))
            attempt=dict(cursor=visits,geometric_times=critical,physical_times=[1.-t for t in critical],compact_physical_end_free=hot,cone=meta,actual_trials=[])
            attempt['ordered_level_comparisons']=matched
            if visits%4==0:
                _,coarse=pay('independent_segment_order_four',lambda:evaluate_pairs(ambient,q,weights,pairs,.082,4))
                attempt['observed_change_between_integral_orders']=max((max(abs(np.array(a['signed_costs'])-b['signed_costs'])) for a,b in zip(matched,coarse,strict=True)),default=0.)
                attempt['two_step_derivative']=pay('actual_two_sided_space_time_secants_of_the_signed_gap',lambda:check_delta(ambient,q,weights,pairs,.082,d))
            hist.append(attempt)
            persist('actual direction computed before full nonlinear trial')
            for fraction in cfg['fractions']:
                scale=fraction
                trial=q+scale*d
                allowed=np.maximum(caps,np.linalg.norm(q,axis=2));length=np.linalg.norm(trial,axis=2)
                over=length>allowed
                if np.any(over):trial[over]*=(allowed[over]/length[over])[:,None]
                trial[0]=q[0]
                if not hot:trial[end]=q[end]
                clipping=float(np.linalg.norm(trial-(q+scale*d),axis=2).max())
                trials+=1
                try:
                    after=assess(trial);ss=np.asarray([r['merit'] for r in after])
                    keep=(ss.mean()<bs.mean()-1.e-8 and ss.max()<=1.004*bs.max()+1.e-9 and not any(r['coincidences'] for r in after)
                        and all(r['unresolved_normal_polygons']<=s['unresolved_normal_polygons'] for r,s in zip(after,before,strict=True)))
                    _,actual_signed=pay('recompute_the_same_ordered_physical_segment_at_the_real_trial',
                        lambda:evaluate_pairs(ambient,trial,weights,pairs,.082,8))
                    worst=max((max(v['signed_costs']) for v in actual_signed),default=0.)
                    keep=keep and worst<=max(.003,old_signed+.003)
                    ob=dict(fraction=scale,maximum_rounding_into_control_balls=clipping,mean=float(ss.mean()),peak=float(ss.max()),
                        worst_actual_level_signed_cost=worst,retained_source_and_target_comparisons=len(actual_signed),full_grid_improvement=bool(keep))
                    if keep and np.any(trial[end]!=q[end]):
                        proof=pay('revalue_the_changed_physical_initial_entire_surface_and_both_material_components',
                            lambda:rigorous(trial,cfg['reversal_children']))
                        ob['whole_initial']=proof;keep=proof['both_orientation_specific_endpoint_tests']
                        if keep:certlog.append(dict(proof,stage='retained changed compact initial',endpoint_sha256=digest(trial[end])))
                    ob['retained']=bool(keep);attempt['actual_trials'].append(ob)
                    if keep:
                        q=trial;retained+=1;persist('retained actual field before starting another visit');break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                    attempt['actual_trials'].append(dict(fraction=scale,error=repr(ex)))
            visits+=1
            if visits%3==0:report('joint visit '+str(visits))
            else:persist('attempted complete space-time update')
        final_sha=digest(q[end])
        identical=next((row for row in reversed(certlog) if row.get('endpoint_sha256')==final_sha and
                        row.get('both_orientation_specific_endpoint_tests')),None)
        if identical is None:
            proof=pay('final_outward_compact_diameter_and_two_registered_endpoints',lambda:rigorous(q,cfg['reversal_children']))
        else:
            proof=dict(identical,reused_complete_endpoint_certificate=True,identical_source_stage=identical['stage'])
        certlog.append(dict(proof,stage='final complete spatial enclosures',endpoint_sha256=final_sha))
        io(lambda:print('R938_TRUE_ENDPOINT',json.dumps(certlog[-1]),flush=True))
        report('final');rr=persist('finished')
        io(lambda:print('R938_SIMULTANEOUS_TIME_FINAL',json.dumps({k:rr[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as ex:
        persist('failed with retained actual state: '+repr(ex));raise

if __name__=='__main__':main()
