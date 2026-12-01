"""Fit the complete helical sphere on the fixed first form of its own actual initial field."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
import numpy as np
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,select_pose,pair_field,bracket,interval_time,REFERENCE_TIMES,physical_time_for
from r938_all_fraction_metric_minors_and_ordered_short_chords_of_the_moving_keyframes import cell_read,physical_jets,directed_marks
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install,jet_step
from r938_time_cell_shape_derivatives_of_the_helical_normal_curvature_and_ordered_ball_polynomials import prepare,reassess
from r938_joint_physical_keyframes_of_the_fitted_helical_surface import step,polar_frame_field

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('donor',type=Path);ap.add_argument('endpoint_donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    cp=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('unexpected helical archive')
    with zipfile.ZipFile(a.donor) as archive:
        names=[n for n in archive.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('expected one helical state')
        donor=json.loads(archive.read(names[0]))
    prev=np.asarray(donor['node_coefficients'],dtype=float)
    if (hashlib.sha256(prev.tobytes()).hexdigest()!=cp['q'] or donor['coefficient_sha256']!=cp['q']
        or donor['identity']!=cp['identity'] or donor['original_time_nodes']!=cfg['times']
        or donor['physical_clock']['physical_knots']!=donor['time_nodes']
        or donor['total_exclusive_ns']!=cp['exclusive_ns'] or donor['working_retained']!=cp['accepted']):raise ValueError('unexpected helical state or first form')
    ancestor=cfg['nonlinear_endpoint_parent'];raw=a.endpoint_donor.read_bytes()
    if len(raw)!=ancestor['bytes'] or hashlib.sha256(raw).hexdigest()!=ancestor['sha256']:raise ValueError('wrong 138-change nonlinear endpoint archive')
    with zipfile.ZipFile(a.endpoint_donor) as z:
        entries=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(entries)!=1:raise ValueError('expected a unique nonlinear state')
        original=json.loads(z.read(entries[0]))
    orig=np.asarray(original['node_coefficients'],dtype=float)
    if (hashlib.sha256(orig.tobytes()).hexdigest()!=ancestor['q'] or original['coefficient_sha256']!=ancestor['q']
        or original['identity']!=ancestor['identity'] or original['time_nodes']!=cfg['times']
        or donor['nonlinear_endpoint_parent']!=ancestor or donor['predecessor_scientific_donor']!=cfg['local_jet_constructor_parent']):raise ValueError('wrong nonlinear endpoint lineage')
    if donor['physical_clock']['local_bernstein_controls']!=[0,0,0,1,1,1]:raise ValueError('unrecognized physical-time clock')
    numerical_start=time.perf_counter_ns()
    administrative_ns=0
    pose=None;insertions=[];intervals=[];proof_rows=[];fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0
    ts=np.asarray(donor['time_nodes'],dtype=float);jet_labels=[];tau=cfg['radius'];seed=donor['phase_seed'];seed_observations=[];angle_phases=tuple(donor['angle_phases'])
    def pay(k,fun):
        start=time.perf_counter_ns()
        try:return fun()
        finally:fees[k]=fees.get(k,0)+time.perf_counter_ns()-start
    def administrative(action):
        nonlocal administrative_ns
        tick=time.perf_counter_ns()
        try:return action()
        finally:administrative_ns+=time.perf_counter_ns()-tick
    def account_controls():
        name='remaining_in_memory_numerical_control'
        elapsed=time.perf_counter_ns()-numerical_start-administrative_ns
        fees[name]=max(0,elapsed-sum(v for k,v in fees.items() if k!=name))
    def save(status):
        account_controls()
        return administrative(lambda:checkpoint(status))
    def checkpoint(status):
        state=dict(identity=cfg['identity'],kind='complete helical end positions joined by Cartesian motions and independent spatial keyframes',angle_phases=angle_phases,status=status,
            predecessor_scientific_donor=cp,nonlinear_endpoint_parent=ancestor,localized_cartesian_jet_centers=jet_labels,jet_support_radius=cfg['jet_support_radius'],material='fixed circular capsule and centered turn, sigma=2^-30',
            initial_torsion_to_curvature=12/5,phase_seed=seed,seed_observations=seed_observations,initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='actual nonlinear endpoint six jets followed by proper rigid position alignment, physical Cartesian interpolation and independent Cartesian keyframe deformations',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            temporal_basis='piecewise full Cartesian positions with a common physical quintic clock on every current geometric cell; the first two time derivatives vanish at every knot',observation_time_coordinate='geometric parameter',physical_clock={'function':'geometric_time(nodes,physical_time)','physical_knots':ts.tolist(),'geometric_knots':ts.tolist(),'local_bernstein_controls':[0,0,0,1,1,1]},original_time_nodes=list(REFERENCE_TIMES),insertions=insertions,registered_pose=pose,all_fraction_working_intervals=intervals,exact_binary_selected_marks=proof_rows,working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        def hotspots():
            seen=set()
            for r in donor['selected']+donor['independent']:
                for x in [r['gram_peak'][0],r['component'][0],r['minimum'][0],r['curvature'][1],*r['balls'][1:3],
                          *[z[1] for z in r['relative_axial_mixed_and_circular_rows']],
                          r['geodesic_tangential_acceleration'][2],*r['integrated_distinct_material_chords']['short_peak'][1:3]]:
                    key=tuple(x);seen.add(key)
                    for a,b in ((.009,0.),(-.009,0.),(0.,.009),(0.,-.009)):
                        if abs(key[2]+a)<1 and abs(key[3]+b)<1:seen.add((key[0],key[1],key[2]+a,key[3]+b))
            return seen
        hot=pay('read_genuine_labelled_extrema',hotspots)
        jet_labels=[tuple(x) for x in donor['localized_cartesian_jet_centers']]
        if not jet_labels or len(jet_labels)>cfg['jet_centers'] or len(set(jet_labels))!=len(jet_labels):
            raise ValueError('invalid saved spatial jet centers')
        hot.update(jet_labels)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            CartesianPath(size,'helix',hot,independent=(i==2)) for i,size in enumerate(cfg['grids'])])
        if not set(REFERENCE_TIMES)<=set(ts) or not np.all(np.diff(ts)>0):raise ValueError('changed geometric time nodes')
        oldn=meshes[0].nvar
        if prev.shape!=(len(ts),oldn+6*len(jet_labels),3) or np.any(prev[:,-6:]) or np.any(prev[0]):
            raise ValueError('invalid actual Cartesian keyframes or moved original material')
        if orig.shape!=(2*len(REFERENCE_TIMES)-1,oldn,3):raise ValueError('invalid nonlinear donor controls')
        endpoint=orig[len(REFERENCE_TIMES)-1].copy()
        for mesh in meshes:
            source=pay('reconstruct_the_actual_complete_nonlinear_endpoint_and_its_spatial_derivatives',
                lambda:mesh.receive_endpoint(endpoint,seed,angle_phases,tau))
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.parent_n,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.reference_discrepancy,
                endpoint_read_on_current_labels=source,four_observed_labels=[mesh.label(i) for i in mesh.ids]))
        def observe(mesh,t,c,parity=False):
            t=float(t)
            pay('complete_meridian_root_and_six_spatial_traces',lambda:mesh.select(t))
            row,packet=pay('both_gram_eigenvalues_curvatures_diameter_all_ordered_balls',
                            lambda:mesh.sample(Q(pair_field(ts,c,t)),1.,tau))
            row=dict(row,geometric_time=t,physical_time=physical_time_for(ts,t))
            if parity:
                val=pay('two_rigid_registration_parities',lambda:mesh.parity(packet))
                row['binary_material_lower_millionths']=val['binary_lower_millionths'];row['both_parities']=val
            return row
        def report(tag):
            nonlocal chosen,held
            chosen=[observe(meshes[1],t,q,t==1.) for t in ts]
            held_times=sorted(set(cfg['independent_times'])|{interval_time(v,w,.5) for v,w in zip(ts[:-1],ts[1:])})
            held=[observe(meshes[2],t,q,t==1.) for t in held_times]
            rows=chosen+held
            peak=lambda fun:max(((fun(r),r['time']) for r in rows),key=lambda x:x[0])
            account_controls()
            summary=dict(tag=tag,accepted=accepted,cursor=cursor,working=small(chosen[-1]),independent=small(held[-1]),
                    peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                    peak_ball=peak(lambda r:r['balls'][0]),exclusive_ns=sum(fees.values()))
            checks.append(summary)
            administrative(lambda:print('R938_HELICAL_TIME_CELL_SHAPE_CHECK',json.dumps(summary),flush=True));save(tag)
        pose=donor['registered_pose'];r=np.array(pose['rotation']);v=np.array(pose['translation'])
        if r.shape!=(3,3) or v.shape!=(3,) or np.linalg.det(r)<=0 or np.max(abs(r.T@r-np.eye(3)))>1e-10:
            raise ValueError('invalid actual proper endpoint pose')
        for m,g in zip(meshes,grids,strict=True):
            pay('restore_the_single_retained_proper_pose_and_true_short_chords',lambda:m.set_path(endpoint,r,v,ts))
            data=pay('construct_the_same_supported_jet_fields_on_all_labels_and_contact_segments',
                     lambda:install(m,jet_labels,cfg['jet_support_radius']))
            g['new_jet_fields']=data;g['spatial_columns_after_transfer']=3*m.parent_n
        if prev.shape[1]!=meshes[0].nvar or any(g['new_jet_fields']['radius']!=cfg['jet_support_radius'] for g in donor['reference_grids']):
            raise ValueError('saved number or radius of actual spatial patches changed')
        q=prev.copy()
        report('complete returned contact keyframes and every original local field restored')
        def time_bounds(mesh,c,i,depth):
            a=physical_jets(mesh,ts[i],c[i]);b=physical_jets(mesh,ts[i+1],c[i+1])
            return cell_read(mesh,a,b,depth)
        def refine():
            nonlocal ts,q
            def choose_cell():
                scored=[]
                for k in range(len(ts)-1):
                    a=physical_jets(meshes[1],ts[k],q[k])
                    b=physical_jets(meshes[1],ts[k+1],q[k+1])
                    gap=meshes[1].W@(b[:,1:3]-a[:,1:3])
                    variation=float(np.linalg.norm(gap,axis=(1,2)).max())
                    cover=cell_read(meshes[1],a,b,3)
                    score=variation/(.25+max(0.,cover['all_fraction_lower_gram']))
                    scored.append((score,k,cover,variation))
                return max(scored,key=lambda row:row[0])
            score,k,cover,variation=choose_cell()
            v=float(np.clip(cover['suggested_fraction'],.30,.70))
            tm=interval_time(ts[k],ts[k+1],v)
            w=bracket(ts,tm)[1]
            qm=(1.-w)*q[k]+w*q[k+1]
            left,right=ts[k:k+2]
            samples=[interval_time(left,right,r) for r in (.19,.53,.79)]
            old=[physical_jets(meshes[0],t,pair_field(ts,q,t)) for t in samples]
            ts=np.insert(ts,k+1,tm);q=np.insert(q,k+1,qm[None],axis=0)
            for mesh in meshes:mesh.nodes=ts.copy()
            discrepancies=[np.max(abs(physical_jets(meshes[0],t,pair_field(ts,q,t))-y),axis=(0,2))
                           for t,y in zip(samples,old,strict=True)]
            insertions.append(dict(parent_interval=[float(left),float(right)],geometric_time=tm,physical_knot_after_insertion=tm,
                affine_weight=w,prior_weighted_jet_gap=variation,priority=score,old_bound=cover,
                measured_transfer_of_six_jets=np.max(discrepancies,axis=0).tolist()))
        started=time.monotonic()
        for sweep in range(cfg['sweeps']):
            all_cells=list(range(1,len(ts)))
            if sweep%2==0:
                order=sorted(all_cells,key=lambda k:(min(abs((ts[k-1]+ts[k])/2-v) for v in cfg['hot_times']),-k))
            else:order=all_cells[::-1]
            for node in order:
                if time.monotonic()-started>cfg['wall_seconds']:break
                lo,hi=ts[node-1:node+1]
                phases=sorted(set(float(lo+(hi-lo)*v) for v in (.25,.5,.75,1.))
                              |({float(lo)} if node>1 else set())
                              |{v for v in cfg['hot_times'] if lo<=v<=hi})
                bounds=pay('all_fraction_tangent_area_projection_on_the_active_interval',lambda:time_bounds(meshes[1],q,node-1,4))
                dangerous=interval_time(lo,hi,bounds['suggested_fraction'])
                phases=sorted(set(phases+[dangerous]))
                touched=list(range(max(0,node-2),min(len(ts)-1,node+1)))
                tests=set(phases)
                for cell in touched:
                    aa,bb=ts[cell:cell+2]
                    tests.update((float(aa),float(bb),float((aa+bb)/2)))
                    tests.update(v for v in cfg['independent_times'] if aa<=v<=bb)
                tests=sorted(tests)
                def read(c):return [observe(m,p,c) for m in meshes[:2] for p in tests]
                def cost(rows):
                    val=np.array([r['merit'] for r in rows])
                    return float(.42*val.max()+.43*val.mean()+.40*max(r['operator'] for r in rows)
                                 +.35*max(max(r['curvature'][0],r['balls'][0]) for r in rows))
                before=read(q);A=np.array([r['merit'] for r in before]);old=cost(before)
                entry=dict(sweep=sweep,cell=node,fitted_phases=phases,old_interval_bound=bounds,tested_phases=tests,original_score=old,attempts=[])
                history.append(entry)
                trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    options=['coupled first and second forms']
                    middle=node if node<len(ts)-1 else node-1
                    if middle>0 and sweep%3!=2:
                        options.insert(0,'spatial reconstruction of the polar frames')
                    options.insert(0,'independent material two-jets on actual contact and collapse disks')
                    options.insert(0,'whole-time-cell curvature, ordered-ball and directional-strain coefficients')
                    entry['directions']=[];selected_direction=False
                    for kind in options:
                        try:
                            polynomial_context=None
                            if kind=='whole-time-cell curvature, ordered-ball and directional-strain coefficients':
                                dz,meta,polynomial_context=pay('both_meshes_adjacent_time_cells_analytic_polynomial_rows_and_endpoint_shortening',
                                    lambda:prepare(meshes[:2],q,ts,node,tau,trust,lam,sweep))
                            elif kind=='independent material two-jets on actual contact and collapse disks':
                                dz,meta=pay('local_isometric_frames_bounded_Gauss_pairs_and_signed_ordered_contact_slopes',
                                    lambda:jet_step(meshes[:2],q,ts,node,tau,trust,lam,sweep))
                            elif kind=='spatial reconstruction of the polar frames':
                                dz,meta=pay('fit_both_physical_tangent_and_covariant_hessian_fields_of_the_rotated_frames',
                                    lambda:polar_frame_field(meshes[:2],q,ts,middle,tau,trust,lam))
                            else:
                                dz,meta=pay('joint_time_frenet_gram_signed_spheres_and_two_mobile_caps',
                                    lambda:step(meshes[:2],q,phases,tau,lam,trust,cfg['hot'],ts,node,sweep,cfg['time_spatial_width']))
                        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                            entry['directions'].append(dict(kind=kind,error=repr(exc)))
                            continue
                        entry['directions'].append(dict(kind=kind,measurements=meta))
                        for f in cfg['fractions']:
                            trial=q+f*dz
                            norm=np.linalg.norm(trial[:,:-6],axis=2)
                            cap=np.maximum(cfg['absolute_control_norm'],np.linalg.norm(q[:,:-6],axis=2))
                            trial[:,:-6]/=np.maximum(1.,norm/cap)[:,:,None]
                            if np.any(trial[:,-6:]):raise ValueError('inactive angular slots changed')
                            trials+=1
                            try:
                                after=read(trial);B=np.array([r['merit'] for r in after])
                                value=cost(after)
                                stats=(pay('reevaluate_every_mark_and_coefficient_on_the_actual_clipped_step',
                                           lambda:reassess(polynomial_context,q,trial)) if polynomial_context is not None else None)
                                improved=(value<old-1.e-8 if stats is None else
                                          value+.12*stats['trial']<old+.12*stats['previous']-1.e-8 and value<=old+.008)
                                keep=(improved and B.max()<=1.02*A.max()+1.e-9
                                      and not any(r['coincidences'] for r in after)
                                      and all(r['time']<1. or r['registered_trial_lower_millionths']>=cfg['required_material_lower_millionths'] for r in after))
                                entry['attempts'].append(dict(kind=kind,f=f,score=value,whole_cell_polynomial_trial=stats,peak_metric=max(r['operator'] for r in after),peak_ball=max(r['balls'][0] for r in after),endpoint_material=[r.get('registered_trial_lower_millionths') for r in after if r['time']==1.],endpoint_contractions=[r.get('greatest_contraction_millionths') for r in after if r['time']==1.],mean=float(B.mean()),worst=float(B.max()),retained=bool(keep)))
                                if keep:q=trial;accepted+=1;selected_direction=True;break
                            except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                                entry['attempts'].append(dict(kind=kind,f=f,error=repr(exc)))
                        if selected_direction:break
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:entry['direction_error']=repr(exc)
                cursor+=1
                save('coupled full helical shape on the retained and intermediate geometric parameters')
            if sweep+1 in cfg['refinement_sweeps'] and len(ts)<cfg['maximum_time_nodes'] and time.monotonic()-started<cfg['wall_seconds']:
                pay('insert_an_independent_time_field_and_retain_the_entire_previous_path',refine)
                save('new independent spatial keyframe inserted on the same geometric path with the physical clock flattened at the new knot')
            if sweep%2==1:report('sweep '+str(sweep+1))
            if time.monotonic()-started>cfg['wall_seconds']:break
        report('final')
        for label,mesh,rows in (('working',meshes[1],chosen),('independent',meshes[2],held)):
            for i in range(len(ts)-1):
                def interval_output():
                    a=physical_jets(mesh,ts[i],q[i]);b=physical_jets(mesh,ts[i+1],q[i+1])
                    item=cell_read(mesh,a,b,5)
                    item.update(net=label,time_cell=[float(ts[i]),float(ts[i+1])])
                    live=[r for r in rows if ts[i]<=r['time']<=ts[i+1]]
                    if not live:return item,[]
                    chosen_rows=[max(live,key=lambda r:r['curvature'][0]),max(live,key=lambda r:r['balls'][0])]
                    marks=directed_marks(mesh,i,a,b,q[i],q[i+1],chosen_rows,tau,cfg['binary_subdivision_depth'])
                    for record in marks:
                        record.update(net=label,time_cell=item['time_cell'])
                    return item,marks
                cover,cert=pay('time_cell_gram_control_and_exact_binary_curvature_and_two_ordered_chords',interval_output)
                intervals.append(cover);proof_rows.extend(cert)
                save('retained geometry with completed interval tables')
        administrative(lambda:print('R938_KEYFRAME_GRAM_INTERVALS',json.dumps(intervals),flush=True))
        out=save('whole helical sphere fitting horizon finished')
        print('R938_HELICAL_TIME_CELL_SHAPE_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
