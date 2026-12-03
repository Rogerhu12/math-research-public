"""Re-equilibrate an authenticated 1.25-degree F15 branch at 30 degrees on separate shell integration rules."""
import argparse
import gzip
import hashlib
from io import BytesIO
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
from zipfile import ZipFile

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.optimize import minimize

BASE=Path(__file__).resolve().parents[1]
DEFAULT=BASE/'parameters/contact_F15_30deg_fine_4f20805d.json'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def raw(x):
    return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()


def save(path,obj):
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(obj,allow_nan=False,indent=2)+'\n')
    tmp.replace(path)


def input_state(a,plan):
    receipt=BASE/plan['receipt_path']
    check(digest(receipt)==plan['receipt_sha256'],'The official returned run receipt differs')
    run=json.loads(receipt.read_bytes())
    check(str(run['run_id'])==str(plan['run_id']) and run['source_sha']==plan['source_sha'] and run['case']==plan['case'],
          'Wrong source workflow')
    if a.archive is None:
        root=a.grid_dir/'F15-parent-input';root.mkdir(exist_ok=True)
        a.archive=root/(str(plan['artifact_id'])+'.zip')
        if not a.archive.is_file():
            subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(root),str(plan['artifact_id'])],check=True)
    check(a.archive.stat().st_size==plan['zip_bytes'] and digest(a.archive)==plan['zip_sha256'],'Wrong original ZIP')
    parent=plan['parents'][a.direction];folder=parent['folder']+'/'
    with ZipFile(a.archive) as archive:
        def member(k):
            b=archive.read(k);m=run['outputs'][k]
            check(len(b)==m['bytes'] and hashlib.sha256(b).hexdigest()==m['sha256'],'Wrong returned member '+k)
            return b
        summary=json.loads(member('angle_path_run.json'))
        check(run['outputs']['angle_path_run.json']['sha256']==plan['angle_summary_sha256'] and
              summary['producer_commit']==plan['producer_commit'] and summary['physical_points_solved']==24,
              'Original angle source differs')
        cycle=json.loads(member(folder+'cycle.json'))
        readback=json.loads(gzip.decompress(member(folder+'readback.json.gz')))
        payload=member(folder+'states.npz')
    i=parent['index']
    with np.load(BytesIO(payload),allow_pickle=False) as data:
        check({k+'.npy':raw(data[k]) for k in data.files}==run['outputs'][folder+'states.npz']['npy_raw_payload_sha256'] and
              json.loads(data['metadata'].item())==cycle and data['x'].shape==(9,627),'State archive payload identity differs')
        x=data['x'][i].copy();d=data['d'][i].copy()
    row=cycle['states'][i]
    rec,=[r for r in readback['records'] if r['index']==i and r['group']=='loaded']
    check(raw(x)==row['x_sha256']==rec['coefficient_raw_sha256']==parent['source_x_sha256'] and
          raw(d)==row['d_sha256']==parent['source_d_sha256'] and d.shape==(2,) and np.all(d==0) and
          abs(row['theta_deg']-30)<1.e-8 and cycle['source_direction']==a.direction and
          cycle['angular_step_deg']==1.25 and readback['cycle_sha256']==run['outputs'][folder+'cycle.json']['sha256'] and
          readback['state_archive_sha256']==run['outputs'][folder+'states.npz']['sha256'] and
          rec['passes_discrete_2pct'] is parent['already_independent_field_gate'],'Physical parent or readback differs')
    identity=dict(run=run['run_id'],case=plan['case'],direction=a.direction,index=i,x_sha256=raw(x),d_sha256=raw(d),
           receipt_sha256=plan['receipt_sha256'],zip_sha256=plan['zip_sha256'],member_hashes={
               k:run['outputs'][folder+k]['sha256'] for k in ('cycle.json','states.npz','readback.json.gz')})
    return x,d,row,rec,cycle,summary,identity


def snapshot(out,x,d,origin,contract,rule,observed):
    meta=dict(origin=origin,model_contract=contract,rule=rule,observed=observed,x_sha256=raw(x),d_sha256=raw(d))
    sub=out/'states';sub.mkdir(exist_ok=True)
    pointer=out/'progress.json'
    last=json.loads(pointer.read_bytes()) if pointer.is_file() else {}
    if last:
        check(last['origin']==origin and last['model_contract']==contract,'Nonmatching earlier output')
    with tempfile.NamedTemporaryFile(dir=sub,delete=False) as f:
        tmp=Path(f.name)
        np.savez_compressed(f,x=x,d=d,metadata=json.dumps(meta,allow_nan=False,sort_keys=True))
        f.flush();os.fsync(f.fileno())
    sha=digest(tmp);target=sub/(sha+'.npz');tmp.replace(target)
    update=dict(meta,state_sha256=sha,file=str(target.relative_to(out)),previous=last.get('state_sha256'))
    save(pointer,update)
    older=last.get('previous')
    if isinstance(older,str) and len(older)==64 and all(c in '0123456789abcdef' for c in older) and older not in (sha,last.get('state_sha256')):
        stale=sub/(older+'.npz')
        if stale.is_file() and digest(stale)==older:
            stale.unlink()
    return update


def failures(rec):
    sources={k:v for k,v in rec['comparison'].items()}
    for label,values in rec['regional_comparison'].items():
        sources.update({label+'/'+k:v for k,v in values.items()})
    global_fine={}
    for k in rec['comparison']:
        l,r=(rec['coarse'][k],rec['fine'][k]) if k.endswith('_J') else (rec['coarse']['extrema'][k]['strain'],rec['fine']['extrema'][k]['strain'])
        global_fine[k]=dict(coarse=l,fine=r,abs_difference=abs(r-l),relative_to_fine=abs(r-l)/abs(r) if r else None)
    region_fine={}
    for label,field in rec['coarse']['regional_strains'].items():
        for k,l in field.items():
            r=rec['fine']['regional_strains'][label][k]
            region_fine[label+'/'+k]=dict(coarse=l,fine=r,abs_difference=abs(r-l),relative_to_fine=abs(r-l)/abs(r) if r else None)
    return dict(raw_original_pass=all(v['passes'] for v in sources.values()),
                raw_original_failed={k:v for k,v in sources.items() if not v['passes']},
                strict_global=global_fine,strict_regional=region_fine)


def publish(out,result):
    save(out/'result.json',result)
    def field(obs):
        if obs is None:
            return None
        return {k:obs[k] for k in ('x_sha256','projected_inf','constraint_residual','proper_pose','total_potential_J',
             'membrane_J','bending_J','drive_torque_Nm','finger_N','C_over_C0','amplitude_ratio','quadrature_strain_extrema')}
    def gate(g):
        bad=g['raw_original_failed']
        ordered=sorted(bad,key=lambda k:bad[k].get('relative_difference') or 0.,reverse=True)
        return dict(original_pass=g['raw_original_pass'],failed_items=len(bad),worst_original_items={k:bad[k] for k in ordered[:8]},
                    strict_global=g['strict_global'])
    status=dict(schema='q151-F15-held-30-fine-headlines-v1',stage=result['stage'],original=result['original'],
                detailed_result_sha256=digest(out/'result.json'),physical_equilibrium_attempts=result['physical_equilibrium_attempts'],
                original_independent_readback=gate(result['source_readback']),rules={})
    if 'original_parent_contact_tangent' in result:
        t=result['original_parent_contact_tangent']
        q=t['independent_original_gradient']
        status['original_contact_calibration']=dict(energy=q['original_potential_abs_difference_Nmm'],
            gradient_l2=q['original_gradient_l2_difference'],counts=q['original_active_counts'],
            probes_consistent=q['all_probed_HVPs_consistent'],probed_active_sets_unchanged=q['all_probed_active_sets_unchanged'],
            max_halfstep_hvp_error=max(v['tests'][1]['centered_error_l2'] for v in q['probes']),
            boundary_nodes=t['assembly']['nodes_within_contact_boundary_band'])
    for k,entry in result['rules'].items():
        r=status['rules'][k]=dict(initial=field(entry.get('initial')),final=field(entry.get('final')),
            stationary_and_proper=entry.get('stationary_and_proper'),endpoint=entry.get('rule_endpoint_npz'),
            newton_updates=len(entry.get('newton_updates',[])),lbfgs_exits=entry.get('lbfgs_exits',[]))
        if 'full_spectrum' in entry:
            spec=entry['full_spectrum']
            r['spectrum']={v:spec[v] for v in ('classification','dimension','active_side_lowest','tolerance','projected_inf')}
        if 'physical_adjacent_changes' in entry:
            r['adjacent_physical_fields']=entry['physical_adjacent_changes']
    if 'source_final_same_field' in result:
        status['source_final_same_field']={k:result['source_final_same_field'][k] for k in ('x_sha256','axis_changes')}
    if 'changed_field_independent' in result:
        status['final_field_readback']={k:gate(v) for k,v in result['changed_field_independent'].items()}
    if 'angular_parent' in result:
        status['angular_parent']=result['angular_parent']
    if 'targeted_angular_readback' in result:
        target=result['targeted_angular_readback']
        status['targeted_angular_readback']=dict(
            **{k:target[k] for k in ('reused_48x256','strict_global_2pct','equator_exterior_max','fine_extrema')},
            **gate(target['measured']))
    save(out/'summary.json',status)


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)=='81ebef66da369966586e0a75e03f3655ea6cf83afa3e396470091b6392615ef3','Signed F15 parent plan differs')
    plan=json.loads(a.plan.read_bytes())
    model_file=BASE/plan['frozen_model_manifest']
    check(digest(model_file)==plan['frozen_model_manifest_sha256'],'Original native model manifest differs')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    x,d,parent,rec,cycle,summary,origin=input_state(a,plan)
    rules=a.rules.split(',')
    check(len(rules)==len(set(rules)) and all(r in plan['rules'] for r in rules),'Unknown or duplicated shell rule')
    result=dict(schema='q151-F15-held-30-fine-v1',original=origin,parameters_sha256=digest(a.plan),driver_sha256=digest(__file__),
                source_readback=failures(rec),stage='signed_parent',physical_equilibrium_attempts=0,rules={})
    publish(a.out,result)
    with tempfile.TemporaryDirectory(prefix='q151-F15-frozen-') as folder:
        frozen,upstream=freeze(Path(folder),json.loads(model_file.read_bytes()))
        check(upstream==summary['upstream_sha256'],'Wrong upstream geometry')
        for k,v in summary['geometry_inputs'].items():
            check(digest(a.cache/k)==v,'Wrong original source field '+k)
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import L
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import assemble_loaded,validate_loaded,full_loaded_spectrum,single_band_calibration
        from contact_readback_4f20805d import audit_level,compare,regions
        for k,v in cycle['model_source_sha256'].items():
            check(digest(frozen/k)==v,'Wrong coordinate-producing source '+k)
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Wrong original held fixture')
        sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
        ex=Experiment(sh,cp,p);W=ex.W;A=ex.constraint_rows
        check(W.shape==(627,621) and np.linalg.matrix_rank(W)==621,'Unexpected full original allowed tangent')
        scaled=A/np.linalg.norm(A,axis=1)[:,None]
        theta=np.deg2rad(parent['theta_deg'])
        geom=Q151Geometry.from_cache(a.cache);sh._geom=geom
        contract=dict(frozen_model=summary['producer_files'],geometry=summary['geometry_inputs'],parameters=cycle['parameters'],
                      coordinates=627,allowed=621,A_sha256=raw(A),waist_qmax_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),theta_deg=parent['theta_deg'],
                      implementations={k:digest(BASE/'scripts'/k) for k in ('contact_parent_stream_rule_4f20805d.py',
                                  'contact_loaded_tangent_4f20805d.py','koiter_block_tangent_kernel_4f20805d.py')})
        result['model_contract']=contract
        deadline=time.monotonic()+a.minutes*60
        def guard():
            if time.monotonic()>=deadline:
                raise TimeoutError('Parent or most recent accepted state is preserved')
        def obj(shell,z):
            guard()
            u,g,info=shell.evaluate(z)
            uc,cg,gd,m,stats=cp.value(z,theta,d,p.penalty)
            scaled_g=W.T@(g+cg)
            C,S=sh.natural_observables+sh.observables@z
            info.update(total_potential_J=(u+uc)/1000,contact_J=uc/1000,drive_torque_Nm=m/1000,
                finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in stats['fingers']],
                C_over_C0=float(C/sh.natural_C),projected_S_mm=float(S),amplitude_ratio=float(np.hypot(C,S)/abs(sh.natural_C)),
                projected_inf=float(np.max(abs(scaled_g))),projected_l2=float(np.linalg.norm(scaled_g)),
                constraint_residual=float(np.max(abs(scaled@z))),**ex.pose_branch(z,False),x_sha256=raw(z))
            return u+uc,scaled_g,info
        prior_detail=None
        if a.authenticated_angular:
            from contact_F15_source_angular_4f20805d import authenticated
            signed,prior_detail,meta,z,incoming_d=authenticated(a)
            check(meta['origin']==origin and meta['model_contract']==contract and np.array_equal(incoming_d,d)
                  and np.isfinite(W).all(),'G5 parent and reconstructed native constraints differ')
            result.update(angular_parent=dict(source=signed,prior_x_sha256=meta['x_sha256'],
                          calibration_origin='authenticated original 30-degree receipt',W_raw_sha256=raw(W),
                          prior_W_raw_sha256=prior_detail['actual_W_sha256'],
                          prior_G5t256_spectrum=prior_detail['rules']['g5t256']['full_spectrum']['classification']),
                          stage='continued_signed_G5t256',actual_W_sha256=raw(W))
            check(raw(W)==prior_detail['actual_W_sha256'],'The allowed-coordinate basis differs from the G5 parent')
            calibrated=prior_detail['analytic_contact_usable_for_warm_correction']
            material=None
            publish(a.out,result)
        else:
            ue,ge=sh.energy_gradient(x);uc,gc,gd,mt,stats=cp.value(x,theta,d,p.penalty)
            ref=dict(total_potential_J=float((ue+uc)/1000),drive_torque_Nm=float(mt/1000),
                grad_inf_scaled=float(max(abs(W.T@(ge+gc)))),constraint_residual=float(max(abs(scaled@x))),
                finger_N=(-gd).tolist())
            check(np.isclose(ref['total_potential_J'],parent['total_potential_J'],rtol=2.e-7,atol=2.e-10) and
                np.isclose(ref['drive_torque_Nm'],parent['drive_torque_Nm'],rtol=2.e-7,atol=2.e-10) and
                np.allclose(-gd,[f['outward_center_force_N'] for f in parent['fingers']],rtol=2.e-7,atol=2.e-8) and
                ref['grad_inf_scaled']<=p.gtol and ref['constraint_residual']<1.e-7 and ex.pose_branch(x,False)['proper_pose'],
                'Original native physical replay failed')
            result.update(original_replay=ref,stage='native_replay_passed',actual_W_sha256=raw(W))
            publish(a.out,result)
            result['single_band_calibration']=single_band_calibration()
            contact_H,contact_g,material,assembly=assemble_loaded(cp,x,theta,d,p.penalty,W,guard=guard)
            calibration=validate_loaded(cp,x,theta,d,p.penalty,W,contact_H,contact_g,material,assembly,p.hessian_step,guard=guard)
            result['original_parent_contact_tangent']=dict(assembly=assembly,independent_original_gradient=calibration)
            calibrated=calibration['all_probed_HVPs_consistent'] and calibration['all_probed_active_sets_unchanged']
            result['analytic_contact_usable_for_warm_correction']=calibrated
            publish(a.out,result)
            z=x.copy()
        if a.from_artifact_id is not None:
            area=a.grid_dir/'F15-prior';area.mkdir(exist_ok=True)
            prior_zip=area/(str(a.from_artifact_id)+'.zip')
            if not prior_zip.is_file():
                subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                '--out',str(area),str(a.from_artifact_id)],check=True)
            check(digest(prior_zip)==a.from_zip_sha,'Continuation ZIP differs')
            with ZipFile(prior_zip) as zf:
                names=[k for k in ('completed/'+a.from_sha+'.npz','states/'+a.from_sha+'.npz') if k in zf.namelist()]
                check(names,'The exact predecessor field is absent')
                payload=zf.read(names[0])
            check(hashlib.sha256(payload).hexdigest()==a.from_sha,'Continuation NPZ differs')
            a.from_state=area/(a.from_sha+'.npz');a.from_state.write_bytes(payload)
        if a.from_state:
            check(digest(a.from_state)==a.from_sha,'Wrong continued physical field')
            with np.load(a.from_state,allow_pickle=False) as prior:
                meta=json.loads(prior['metadata'].item())
                check(meta['origin']==origin and meta['model_contract']==contract and meta['x_sha256']==raw(prior['x']) and
                      meta['d_sha256']==raw(prior['d'])==raw(d),'Prior F15 continuation geometry, controls, or coordinates differ')
                z=prior['x'].copy()
        check(z.shape==(627,) and np.isfinite(z).all() and max(abs(scaled@z))<1.e-7 and ex.pose_branch(z,False)['proper_pose'],
              'Continued state violates the native upper-patch constraint')
        previous=meta['observed'] if a.authenticated_angular else None
        def stationary(obs):
            return obs['projected_inf']<=p.gtol and obs['proper_pose'] and obs['constraint_residual']<1.e-7
        for rule_id in rules:
            guard()
            cfg=plan['rules'][rule_id]
            shell=StreamedShell(sh,SimpleNamespace(geometry=geom),None,cfg['kind'],cfg['angular'],cfg['radial'],cfg['cap'],
                cfg['order'],a.grid_dir,a.kernel_cache_mib,a.tile_rings,guard)
            entry=result['rules'][rule_id]=dict(quadrature=shell.rule,starting_x_sha256=raw(z))
            try:
                entry['cartesian_block_checks']=shell.check_actual_field(z)
                potential,g,obs=obj(shell,z)
                entry['initial']=obs
                publish(a.out,result)
                if not stationary(obs):
                    result['physical_equilibrium_attempts']+=1
                for count in range(a.newton_steps):
                    if stationary(obs) or not calibrated:
                        break
                    # Build both nonlinear parts at this iterate, then verify the line search with the original nonlinear energy.
                    hc,cg,active,stats=assemble_loaded(cp,z,theta,d,p.penalty,W,guard=guard)
                    _,original_cg,_,_,_=cp.value(z,theta,d,p.penalty)
                    error=np.linalg.norm(cg-W.T@original_cg)
                    if error>1.e-8+1.e-7*np.linalg.norm(W.T@original_cg):
                        entry['newton_exit']='original contact gradient differs'
                        break
                    if active!=material:
                        tested=validate_loaded(cp,z,theta,d,p.penalty,W,hc,cg,active,stats,p.hessian_step,guard=guard)
                        entry.setdefault('changed_activity_calibrations',[]).append(tested)
                        if not tested['all_probed_HVPs_consistent'] or not tested['all_probed_active_sets_unchanged']:
                            entry['newton_exit']='active-side tangent unresolved; use actual-gradient L-BFGS'
                            break
                        material=active
                    hs,shell_check=shell.tangent(z,W)
                    total=hs+hc;values,vectors=np.linalg.eigh((total+total.T)/2)
                    floor=max(1.e-7,1.e-8*max(abs(values)))
                    search=-(vectors@((vectors.T@g)/np.maximum(values,floor)))
                    slope=float(g@search);base_energy=potential
                    if not np.isfinite(search).all() or slope>=0:
                        entry['newton_exit']='non-descent proposal'
                        break
                    success=False
                    for k in range(18):
                        factor=2.**(-k)
                        candidate=z+W@(factor*search)
                        if max(abs(scaled@candidate))>=1.e-7 or not ex.pose_branch(candidate,False)['proper_pose']:
                            continue
                        try:
                            trial,trial_g,trial_obs=obj(shell,candidate)
                        except ValueError as err:
                            if str(err)!='Degenerate or nonfinite fine-rule field':
                                raise
                            continue
                        if trial<=base_energy+1.e-4*factor*slope:
                            z,potential,g,obs=candidate,trial,trial_g,trial_obs
                            entry['accepted_checkpoint']=snapshot(a.out,z,d,origin,contract,rule_id,obs)
                            success=True
                            break
                    entry.setdefault('newton_updates',[]).append(dict(accepted=success,step_multiplier=factor,
                        smallest_current_curvature=float(values[0]),search_denominator_floor=floor,shell_HVP_check=shell_check,
                        contact_original_gradient_error=float(error),current_contact_assembly=stats))
                    publish(a.out,result)
                    if not success:
                        break
                for restart in range(p.restarts+1):
                    if stationary(obs):
                        break
                    base=z.copy();last={}
                    def fg(v):
                        y=base+W@v
                        u,grad,record=obj(shell,y)
                        last.update(v=v.copy(),x=y,record=record)
                        return u,grad
                    def callback(v):
                        if 'v' not in last or not np.array_equal(last['v'],v):
                            fg(v)
                        entry['accepted_checkpoint']=snapshot(a.out,last['x'],d,origin,contract,rule_id,last['record'])
                    ans=minimize(fg,np.zeros(W.shape[1]),method='L-BFGS-B',jac=True,callback=callback,
                        options=dict(maxiter=p.maxiter,maxcor=24,maxls=40,gtol=p.gtol/4,ftol=2.e-15))
                    z=base+W@ans.x
                    potential,g,obs=obj(shell,z)
                    entry.setdefault('lbfgs_exits',[]).append(dict(iterations=int(ans.nit),message=str(ans.message)))
                    entry['accepted_checkpoint']=snapshot(a.out,z,d,origin,contract,rule_id,obs)
                entry.update(final=obs,stationary_and_proper=bool(stationary(obs)))
                entry['accepted_checkpoint']=snapshot(a.out,z,d,origin,contract,rule_id,obs)
                durable=a.out/'completed';durable.mkdir(exist_ok=True)
                ident=entry['accepted_checkpoint']['state_sha256']
                durable_file=durable/(ident+'.npz')
                if not durable_file.is_file():
                    shutil.copyfile(a.out/entry['accepted_checkpoint']['file'],durable_file)
                check(digest(durable_file)==ident,'Preserved rule endpoint is corrupt')
                entry['rule_endpoint_npz']=str(durable_file.relative_to(a.out))
                if previous is not None:
                    def observables(record):
                        keys=('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm',
                              'C_over_C0','projected_S_mm','amplitude_ratio')
                        values={k:record[k] for k in keys}
                        values.update({'node_'+k:v for k,v in record['quadrature_strain_extrema'].items()})
                        for k in ('finger_N','finger_area_mm2'):
                            values.update({k+'_'+str(i):v for i,v in enumerate(record[k])})
                        return values
                    left=observables(previous);right=observables(obs)
                    entry['physical_adjacent_changes']={k:dict(previous=v,current=right[k],absolute=abs(v-right[k]),
                      relative_to_current=abs(v-right[k])/abs(right[k]) if right[k] else None) for k,v in left.items()}
                previous=obs
                publish(a.out,result)
                if not stationary(obs):
                    result['stage']='incomplete_stationarity';publish(a.out,result)
                    return
                if a.source_final_check!='none' and rule_id==rules[-1]:
                    targets=['g5t256','g5t512'] if a.source_final_check=='angular' else ['g3t256','g5t256']
                    if a.source_final_check=='both':
                        targets.append('g5t512')
                    final_axes=result['source_final_same_field']={'x_sha256':raw(z),'rules':{},'axis_changes':{}}
                    for key in targets:
                        guard()
                        cached=result['rules'].get(key,{}).get('final')
                        if (a.authenticated_angular and key=='g5t256' and meta['x_sha256']==raw(z)):
                            final_axes['rules'][key]=dict(observed=meta['observed'],source='authenticated #23 same-field G5t256')
                        elif cached is not None and cached['x_sha256']==raw(z):
                            final_axes['rules'][key]=dict(observed=cached,source='same signed endpoint on this rule')
                        else:
                            cfg=plan['rules'][key]
                            other=StreamedShell(sh,SimpleNamespace(geometry=geom),None,cfg['kind'],cfg['angular'],cfg['radial'],cfg['cap'],
                                                cfg['order'],a.grid_dir,0,a.tile_rings,guard)
                            try:
                                calibration=None if key in result['rules'] else other.check_actual_field(z)
                                _,_,one=obj(other,z)
                                final_axes['rules'][key]=dict(observed=one,source='independent same-field evaluation',
                                                      cartesian_block_checks=calibration,evaluation_seconds=other.total_seconds)
                            finally:
                                other.close()
                        publish(a.out,result)
                    for lo,hi in zip(targets,targets[1:]):
                        lc=final_axes['rules'][lo]['observed'];hc=final_axes['rules'][hi]['observed']
                        def measurements(o):
                            v={k:o[k] for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm')}
                            return v|o['quadrature_strain_extrema']
                        l=measurements(lc);r=measurements(hc)
                        final_axes['axis_changes'][lo+'-'+hi]=dict(values={k:dict(coarse=v,fine=r[k],absolute=abs(v-r[k]),
                            relative_to_fine=abs(v-r[k])/abs(r[k]) if r[k] else None) for k,v in l.items()},
                            coarse_full_projected_inf=lc['projected_inf'],fine_full_projected_inf=hc['projected_inf'],
                            fine_stationary=bool(stationary(hc)))
                    publish(a.out,result)
                if a.spectrum and rule_id==rules[-1]:
                    hs,pr=shell.tangent(z,W)
                    entry['full_spectrum']=full_loaded_spectrum(hs,lambda y:shell.energy_gradient(y)[1],cp,z,theta,d,
                                      p.penalty,W,p.hessian_step,p.gtol,True,guard=guard)
                    entry['max_material_probe_relative']=pr
                    publish(a.out,result)
            finally:
                entry.update(elapsed_shell_seconds=shell.total_seconds,complete_shell_evaluations=shell.calls,
                             cached_bytes=shell.bytes,cache_hits=shell.hits)
                publish(a.out,result);shell.close()
        if a.authenticated_angular:
            from contact_F15_source_angular_4f20805d import target_read
            result['targeted_angular_readback']=target_read(sh,cp,z,theta,d,p,prior_detail,raw(z)==meta['x_sha256'],guard)
        elif raw(z)!=origin['x_sha256']:
            _,_,_,_,stats=cp.value(z,theta,d,p.penalty)
            rows=[('loaded',0,dict(fingers=stats['fingers']),z,d)]
            # Reuse the original frozen boundary/contact neighborhood searches. Only the field has changed.
            checked=[]
            for nr,nt,mult in ((24,128,2),(48,128,2),(48,256,2)):
                guard()
                info,fields=audit_level(sh,rows,nr,nt,4,False,2,mult)
                checked.append(fields[0])
            result['changed_field_independent']=dict(
                radial=failures(dict(coarse=checked[0],fine=checked[1],comparison=compare(checked[0],checked[1]),
                                     regional_comparison=regions(checked[0],checked[1]))),
                angular=failures(dict(coarse=checked[1],fine=checked[2],comparison=compare(checked[1],checked[2]),
                                     regional_comparison=regions(checked[1],checked[2]))))
        else:
            result['unchanged_field_uses_original_readback']=True
        result['stage']='complete';publish(a.out,result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--direction',choices=('increasing','decreasing'),required=True)
    p.add_argument('--plan',type=Path,default=DEFAULT);p.add_argument('--archive',type=Path)
    source=p.add_mutually_exclusive_group()
    source.add_argument('--from-state',type=Path);source.add_argument('--from-artifact-id',type=int)
    p.add_argument('--from-sha');p.add_argument('--from-zip-sha')
    p.add_argument('--rules',default='u24t128,u48t128,u48t256');p.add_argument('--spectrum',action='store_true')
    p.add_argument('--source-final-check',choices=('none','radial','angular','both'),default='none')
    p.add_argument('--authenticated-angular',action='store_true')
    p.add_argument('--newton-steps',type=int,default=2);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--tile-rings',type=int,default=2);p.add_argument('--kernel-cache-mib',type=float,default=3000.)
    a=p.parse_args()
    if (bool(a.from_state or a.from_artifact_id)!=bool(a.from_sha) or bool(a.from_artifact_id)!=bool(a.from_zip_sha) or
        any(v is not None and (len(v)!=64 or any(c not in '0123456789abcdef' for c in v)) for v in (a.from_sha,a.from_zip_sha)) or
        a.from_artifact_id is not None and a.from_artifact_id<=0 or min(a.minutes,a.tile_rings)<=0 or min(a.newton_steps,a.kernel_cache_mib)<0):
        p.error('Invalid continuation identity, count or budget')
    if a.authenticated_angular and (a.rules!='g5t512' or a.source_final_check!='angular' or a.spectrum or a.from_sha):
        p.error('The G5 angular continuation requires the exact two-parent plan and only the missing angular rule')
    if not np.isfinite([a.minutes,a.kernel_cache_mib]).all():
        p.error('Nonfinite time/cache budget')
    try:
        run(a)
    except TimeoutError as err:
        save(a.out/'incomplete.json',dict(message=str(err),stage='time_budget'))
        return 2
    return 0


if __name__=='__main__':
    sys.exit(main())
