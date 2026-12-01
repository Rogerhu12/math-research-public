"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_mobile_material_supports_and_rotation_cell_directions_on_the_complete_strong_sphere import mobile_support,install,all_labels,step as rotation_step
from r938_registered_material_support_and_two_unlocked_polar_chords_of_the_strong_surface import endpoint_recovery
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import NormalLoops,disk_centers,chart,wrap
from r938_material_disk_curvature_transport_and_full_registered_spatial_corrections import step
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path)
    ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    oldcfg=cfg['parent'];raw=a.donor.read_bytes()
    if len(raw)!=oldcfg['bytes'] or hashlib.sha256(raw).hexdigest()!=oldcfg['sha256']:
        raise ValueError('wrong official long-turn sphere archive')
    with zipfile.ZipFile(a.donor) as zz:
        names=[n for n in zz.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('missing unique direct sphere state')
        donor=json.loads(zz.read(names[0]))
    previous=np.asarray(donor['node_coefficients'],dtype=float)
    if (donor['identity']!=oldcfg['identity'] or donor['coefficient_sha256']!=oldcfg['coefficient_sha256']
        or hashlib.sha256(previous.tobytes()).hexdigest()!=oldcfg['coefficient_sha256']
        or donor['total_exclusive_ns']!=oldcfg['exclusive_ns'] or donor['working_retained']!=oldcfg['working_retained']
        or donor['time_nodes']!=cfg['times']):raise ValueError('wrong retained field, clock or original costs')
    numerical_start=time.perf_counter_ns()
    administrative_ns=0
    seed=None;seed_rows=[];center_labels=[];loop_labels=[];mobile_labels=[];rotation_checks=[]
    fees={};history=[];chosen=[];held=[];grids=[];q=None;checks=[];cursor=accepted=trials=0
    ts=np.asarray(cfg['times'],dtype=float);tau=cfg['radius']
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
        name='remaining_in_memory_selection_blend_proposals_and_numerical_control'
        elapsed=time.perf_counter_ns()-numerical_start-administrative_ns
        measured=sum(v for k,v in fees.items() if k!=name)
        fees[name]=max(0,elapsed-measured)
    def save(status):
        account_controls()
        return administrative(lambda:checkpoint(status))
    def checkpoint(status):
        state=dict(identity=cfg['identity'],parent=oldcfg,transferred_coefficient_fraction=seed,previous_physical_seed=donor['transferred_coefficient_fraction'],original_scientific_fees_ns=donor['cost_ns'],registration_basis_labels=center_labels,normal_disk_centers=loop_labels,mobile_support_labels=mobile_labels,rotation_checks=rotation_checks,physical_seed_comparisons=seed_rows,status=status,
            weak_or_scale_four_donor=False,material='fixed rounded cubed-sphere radial graph, sigma=2^-30',
            initial_strength=.03,initial_metric='first form of the actual common time-zero Cartesian field',
            finite_expression='degree-40 velocity and its piecewise polynomial primitive; endpoint-matched finite meridian speed',
            radius=tau,reference_grids=grids,time_nodes=ts.tolist(),node_coefficients=None if q is None else q.tolist(),
            coefficient_sha256=None if q is None else hashlib.sha256(q.tobytes()).hexdigest(),
            history=history,summaries=checks,selected=chosen,independent=held,cursor=cursor,
            working_retained=accepted,trials=trials,cost_ns=fees,total_exclusive_ns=sum(fees.values()),continuous_solution=False)
        path=a.out/'state.tmp';path.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        return state
    def Q(x):return np.stack((x,np.zeros_like(x)))
    def small(r):return {k:v for k,v in r.items() if k!='both_parities'}
    try:
        def previous_labels():
            out=set()
            for row in donor['selected']+donor['independent']:
                for pair in (row['minimum'][0],row['gram_peak'][0],row['curvature'][1],row['component'][0],row['peak_gaussian_density_difference'][1],*row['balls'][1:3],*row['diameter']):
                    p=tuple(pair);out.add(p)
                    for dx,dy in ((.009,0.),(-.009,0.),(0.,.009),(0.,-.009)):
                        if abs(p[2]+dx)<1 and abs(p[3]+dy)<1:out.add((p[0],p[1],p[2]+dx,p[3]+dy))
            return out
        hot=pay('reconstruct_real_previous_material_labels',previous_labels)
        center_labels=[tuple(label) for label in donor['registration_basis_labels']]
        centers=pay('recover_the_previous_registration_basis_without_changing_its_columns',lambda:chart(center_labels)[:,0])
        loop_labels=[tuple(p) for p in donor['normal_disk_centers']]
        hot.update(center_labels)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            NormalLoops(size,hot,centers,loop_labels,independent=(i==2)) for i,size in enumerate(cfg['grids'])])
        n0=meshes[0].nvar-3
        if previous.shape!=(len(ts),n0+3,3):raise ValueError('incompatible complete signed-loop coefficient array')
        mobile_labels,source=pay('choose_new_material_supports_for_actual_different_rotations',
            lambda:mobile_support(meshes[1],previous[-1],tau,cfg['terminal_registered_lower']))
        seed_rows.append(dict(new_material_centers=mobile_labels,source_remote_pools=source))
        pay('construct_new_displacement_fields_and_all_meridian_derivatives',lambda:[install(m,mobile_labels) for m in meshes])
        q=np.zeros((len(ts),meshes[0].nvar,3));q[:,:n0]=previous[:,:-3];q[:,-3:]=previous[:,-3:]
        seed=donor['transferred_coefficient_fraction']
        for mesh in meshes:
            grids.append(dict(material_points=len(mesh.s),spatial_columns=3*mesh.nvar,
                finite_initial_diameter=mesh.D0,initial_jet_discrepancy=mesh.reference_discrepancy,
                four_observed_labels=[mesh.label(i) for i in mesh.ids]))
        def observe(mesh,t,c,parity=False):
            t=float(t)
            pay('complete_meridian_root_and_six_spatial_traces',lambda:mesh.select(t))
            row,packet=pay('both_gram_eigenvalues_curvatures_diameter_all_ordered_balls',
                            lambda:mesh.sample(Q(blend(ts,c,t)),1.,tau))
            row=dict(row)
            if parity:
                val=pay('two_rigid_registration_parities',lambda:mesh.parity(packet))
                row['binary_material_lower_millionths']=val['binary_lower_millionths'];row['both_parities']=val
            return row
        def report(tag):
            nonlocal chosen,held
            chosen=[observe(meshes[1],t,q,t==1.) for t in ts]
            held=[observe(meshes[2],t,q,t==1.) for t in cfg['independent_times']]
            rows=chosen+held
            peak=lambda fun:max(((fun(r),r['time']) for r in rows),key=lambda x:x[0])
            account_controls()
            summary=dict(tag=tag,accepted=accepted,cursor=cursor,working=small(chosen[-1]),independent=small(held[-1]),
                    peak_metric=peak(lambda r:r['operator']),peak_curvature=peak(lambda r:r['curvature'][0]),
                    peak_ball=peak(lambda r:r['balls'][0]),exclusive_ns=sum(fees.values()))
            checks.append(summary)
            administrative(lambda:print('R938_ROTATION_CELL_STRONG_CHECK',json.dumps(summary),flush=True));save(tag)
        def registration_report(stage):
            for title,m in (('working',meshes[1]),('independent',meshes[2])):
                measured=pay('exact_per_rotation_cell_lower_and_explicit_upper_on_all_labels',
                    lambda:all_labels(m,q[-1],tau,cfg['terminal_registered_lower'],cfg['rotation_report_budget']))
                rotation_checks.append(dict(stage=stage,mesh=title,**measured))
                administrative(lambda:print('R938_REGISTERED_ROTATION_COVER',stage,title,measured['threshold'],
                    measured['all_rotations_excluded'],measured['finite_upper_below_threshold'],
                    [(p['parity'],p['visited'],p['accepted_cells'],p['remaining_cells']) for p in measured['parts']],flush=True))
        registration_report('restored')
        report('restored complete 33-change state including all signed-disk columns and zero new mobile coefficients')
        started=time.monotonic()
        for sweep in range(cfg['sweeps']):
            order=list(range(1,len(ts)))[::-1]
            if sweep%2:order=order[1::2]+order[::2]
            for node in order:
                if time.monotonic()-started>cfg['wall_seconds']:break
                t=float(ts[node]);phases=sorted(set((t,(t+ts[node-1])/2,(t+ts[min(node+1,len(ts)-1)])/2)))
                def read(c):return [observe(m,p,c) for m in meshes[:2] for p in phases]
                before=read(q);A=np.array([r['merit'] for r in before])
                focus=phases[int(np.argmax(A.reshape(2,-1).max(axis=0)))] if sweep%2 else t
                weightrow=np.zeros(len(ts));weightrow[node]=1.
                influence=float(blend(ts,weightrow,focus))
                if influence<.05 or t==1.:focus=t;influence=1.
                for m in meshes[:2]:pay('complete_meridian_root_and_six_spatial_traces',lambda:m.select(focus))
                entry=dict(sweep=sweep,node=node,time=t,focused_time=focus,initial=A.tolist(),attempts=[])
                history.append(entry)
                trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    dz,meta=pay('whole_cartesian_metric_curvature_and_ball_direction',
                              lambda:step(meshes[:2],Q(blend(ts,q,focus)),[1.],tau,lam,trust*influence,cfg['hot']))
                    entry['linear_direction']=meta
                    directions=[('full shell and four independently moving anchored polar cap fields',dz[0]/influence)]
                    if t==1.:
                        update,supports=pay('couple_whole_shape_with_mobile_two_parity_rotation_cell_gradients',
                            lambda:rotation_step(meshes[1],q[node],tau,dz[0],trust,cfg['terminal_registered_lower']))
                        entry['two_separate_mobile_pools']=supports
                        if update is not None:directions.insert(0,('mobile rotation-cell witnesses and full registered sphere',update))
                    # A physical whole-meridian recovery direction is available even if a single spectral row is flat.
                    def meridian_proposal():
                        guides=[]
                        for m in meshes[:2]:
                            rr,_=m.sample(Q(blend(ts,q,focus)),1.,tau)
                            lengths=np.asarray(rr['sampled_tip_to_tip_paths'])
                            ix=np.where(lengths<.99*m.cap_chord)[0]
                            if len(ix):
                                guides.extend([(max(0.,m.cap_chord-lengths[h]),m.path_jac[h]) for h in ix])
                        if guides:
                            proposal=sum(w*g for w,g in guides)
                            scale=np.max(np.linalg.norm(proposal,axis=1))
                            if scale>0:return trust*proposal/scale
                    separate=pay('additional_whole_polar_path_recovery_direction',meridian_proposal)
                    if separate is not None:directions.append(('increase short complete polar paths',separate))
                    recovery=pay('coupled_old_chord_extension_and_both_registration_components',
                        lambda:endpoint_recovery(meshes[1],Q(blend(ts,q,focus)),tau,trust))
                    if recovery is not None:directions.append(('two released chords and all registered labels',recovery/influence))
                    changed=False
                    for name,direction in directions:
                        for f in cfg['fractions']:
                            trial=q.copy();trial[node]+=f*direction
                            n=np.linalg.norm(trial[node],axis=1)
                            limits=np.full_like(n,cfg['absolute_control_norm']);limits[-3:]=cfg['full_turn_matrix_bound']
                            trial[node]/=np.maximum(1.,n/np.maximum(limits,np.linalg.norm(q[node],axis=1)))[:,None]
                            trials+=1
                            try:
                                after=read(trial);B=np.array([r['merit'] for r in after])
                                keep=(B.mean()<A.mean()-1.e-8 and B.max()<=1.01*A.max()+1.e-9
                                    and not any(r['coincidences'] for r in after)
                                    and all(r['unresolved_normal_polygons']<=old['unresolved_normal_polygons'] for r,old in zip(after,before,strict=True))
                                    )
                                if keep and t==1.:
                                    alternatives=[]
                                    for m,r in zip(meshes[:2],(v for v in after if v['time']==1.),strict=True):
                                        if r['registered_trial_lower']>=cfg['terminal_registered_lower']:continue
                                        alternative=pay('actual_trial_exact_registration_with_free_rotation_cell_weights',
                                            lambda:all_labels(m,trial[-1],tau,cfg['terminal_registered_lower'],cfg['rotation_trial_budget']))
                                        alternatives.append(alternative)
                                        if not alternative['all_rotations_excluded']:keep=False;break
                                    if alternatives:entry.setdefault('terminal_trial_covers',[]).append(dict(direction=name,f=f,meshes=alternatives))
                                entry['attempts'].append(dict(direction=name,f=f,mean=float(B.mean()),worst=float(B.max()),retained=bool(keep)))
                                if keep:q=trial;accepted+=1;changed=True;break
                            except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:
                                entry['attempts'].append(dict(direction=name,f=f,error=repr(exc)))
                        if changed:break
                except (ValueError,np.linalg.LinAlgError,ArithmeticError) as exc:entry['direction_error']=repr(exc)
                cursor+=1
                if cursor%3==0:save('actual nodewise physical changes')
            if sweep%3==2:report('sweep '+str(sweep+1))
            if time.monotonic()-started>cfg['wall_seconds']:break
        registration_report('final')
        report('final')
        out=save('whole strip fitting horizon finished')
        print('R938_ROTATION_CELL_STRONG_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
