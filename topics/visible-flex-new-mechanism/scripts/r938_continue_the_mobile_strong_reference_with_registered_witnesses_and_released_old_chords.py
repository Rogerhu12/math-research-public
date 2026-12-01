"""Fit the complete rounded material sphere from its own initial Cartesian metric."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
import time
import numpy as np
from r938_registered_material_support_and_two_unlocked_polar_chords_of_the_strong_surface import RegisteredStrong,support_centers,endpoint_recovery
from r938_joint_registered_material_weights_and_full_cap_chord_recovery import step,root_rotation_columns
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
    seed=None;seed_rows=[];center_labels=[]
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
        state=dict(identity=cfg['identity'],parent=oldcfg,transferred_coefficient_fraction=seed,previous_physical_seed=donor['transferred_coefficient_fraction'],original_scientific_fees_ns=donor['cost_ns'],registration_basis_labels=center_labels,physical_seed_comparisons=seed_rows,status=status,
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
        centers,center_labels=pay('select_true_weighted_material_support_of_both_parities_on_two_grids',lambda:support_centers(donor))
        hot.update(center_labels)
        meshes=pay('construct_material_charts_first_form_and_supported_controls',lambda:[
            RegisteredStrong(size,hot,centers,independent=(i==2)) for i,size in enumerate(cfg['grids'])])
        n0=meshes[0].previous_fixed
        if previous.shape!=(len(ts),n0+3,3):raise ValueError('incompatible complete long-turn coefficient array')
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
            administrative(lambda:print('R938_REGISTERED_FREE_CHORDS_CHECK',json.dumps(summary),flush=True));save(tag)
        def registration_derivative_measurement():
            mesh=meshes[0];mesh.select(1.);c=q[-1].copy()
            r,packet=mesh.sample(Q(c),1.,tau)
            record=mesh.registered_endpoint;derivs=[j.copy() for _,_,j in mesh.registration_jets]
            d=np.zeros_like(c)
            d[n0:-3]=np.linspace(-.2,.23,3*(len(c)-n0-3)).reshape(-1,3)
            P=packet[8];off=mesh.b[:,0]@d
            from r938_two_rigid_parities_for_the_labelled_material_amplitude import kabsch
            out=[]
            for part,J in zip(record['components'],derivs,strict=True):
                ids=part['support'];w=np.array(part['weights']);w/=w.sum()
                def fixed_weight_value(h):
                    _,_,res=kabsch(mesh.f[ids,0],(P+h*off)[ids],w,part['parity'])
                    return float(np.sqrt(np.einsum('i,ij,ij->',w,res,res)))
                out.append(dict(parity=part['parity'],analytic=float(np.sum(d*J)),
                    fixed_weight_central_differences=[(fixed_weight_value(h)-fixed_weight_value(-h))/(2*h)
                                                      for h in (1.e-5,3.e-6)]))
            return out
        seed_rows.append(dict(two_registered_material_directions=pay(
            'two_step_sizes_on_both_true_fixed_weight_procrustes_differentials',registration_derivative_measurement)))
        def rotation_derivative_measurement():
            m=meshes[0];m.select(1.);c=q[-1].copy();row,packet=m.sample(Q(c),1.,tau)
            original=list(m.corner_data);Y=packet[0]
            d=np.zeros_like(c)
            d[n0:-3]=np.linspace(-.67,.76,3*(len(d)-n0-3)).reshape(-1,3)
            analytic=[]
            for root,ids,rotation,sv,vt,inv,ny,X,dp,U0,dt in original:
                J=root_rotation_columns(m.b[root],Y[root,1:3],ny,inv,rotation,sv,vt)
                analytic.append(np.einsum('jkxy,jk->xy',J,d,optimize=True))
            out=[]
            for h in (1.e-5,3.e-6):
                plus=m.sample(Q(c+h*d),1.,tau)[0]['four_corner_frame_comparisons']
                minus=m.sample(Q(c-h*d),1.,tau)[0]['four_corner_frame_comparisons']
                derivative=(np.array([v['root_rotation'] for v in plus])-np.array([v['root_rotation'] for v in minus]))/(2*h)
                out.append(dict(h=h,four_max_errors=np.max(abs(derivative-analytic),axis=(1,2)).tolist()))
            return out
        seed_rows.append(dict(parent=seed,four_rotation_finite_differences=pay(
            'two_step_sizes_on_all_actual_anchor_polar_rotation_derivatives',rotation_derivative_measurement)))
        report('restored 71 four-corner updates with zero initial amplitudes of the new marked-support profiles')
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
                if influence<.05:focus=t;influence=1.
                for m in meshes[:2]:pay('complete_meridian_root_and_six_spatial_traces',lambda:m.select(focus))
                entry=dict(sweep=sweep,node=node,time=t,focused_time=focus,initial=A.tolist(),attempts=[])
                history.append(entry)
                trust=cfg['trust'][sweep%len(cfg['trust'])];lam=cfg['regularization'][sweep%len(cfg['regularization'])]
                try:
                    dz,meta=pay('whole_cartesian_metric_curvature_and_ball_direction',
                              lambda:step(meshes[:2],Q(blend(ts,q,focus)),[1.],tau,lam,trust*influence,cfg['hot']))
                    entry['linear_direction']=meta
                    directions=[('full shell and four independently moving anchored polar cap fields',dz[0]/influence)]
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
                                    and all(r['registered_trial_lower']>=cfg['terminal_registered_lower'] for r in after if r['time']==1.))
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
        report('final')
        out=save('whole strip fitting horizon finished')
        print('R938_REGISTERED_FREE_CHORDS_FINAL',json.dumps({k:out[k] for k in ('identity','coefficient_sha256','cursor','working_retained','trials','cost_ns','total_exclusive_ns','continuous_solution')}),flush=True)
    except Exception as exc:
        save('stopped on recorded numerical or implementation exception')
        (a.out/'failure.txt').write_text(repr(exc)+'\n');raise

if __name__=='__main__':main()
