"""Relax the measured post-slip field and both free poles in an enlarged, signed shape space."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_source_path_history_4f20805d import encoded,put


def signed_inputs(q,folder):
    plan=BASE/q['original_scan_plan']
    check(digest(plan)==q['original_scan_plan_sha256'],'Different original signed phase-offset request')
    source=json.loads(plan.read_bytes())
    run,pack=archive(source['anchor'],folder/'release')
    with pack as z:
        held=json.loads(member(z,run,'ritz_summary.json'))
        reg=json.loads(member(z,run,source['progress_member']))
        field=raw_arrays(z,run,source['state_member'])
        for key,h in source['signed_outputs'].items():
            check(run['outputs'][key]['sha256']==h,'Different measured parent '+key)
        check(run['outputs']['ritz_summary.json']['sha256']==q['held_ritz_sha256'] and reg['complete'] and
              reg['stationary'] and reg['origin']['parent_index']==144 and reg['origin']['release']=='polar'
              and reg['origin']['theta_deg']==0 and reg['attempts'][reg['chosen']]['state']==Path(source['state_member']).name,
              'Different nominal or released endpoint')
        parent,old_tail=field['x'],field['extra']
        check(raw(parent)==reg['observed']['x_sha256'] and raw(old_tail)==reg['observed']['extra_sha256']
              and parent.shape==(831,) and old_tail.shape==(6,),'Wrong original released shape or pose')
        owner=held['terminal_arrays']
        files=owner['files']
        def matrix(key):
            info=files[key]
            check(run['outputs'][info['path']]['sha256']==info['npz_sha256'],'Wrong original matrix member '+key)
            val=raw_arrays(z,run,info['path'])['values']
            check(raw(val)==info['raw_sha256'] and list(val.shape)==info['shape'],'Different matrix values '+key)
            return val
        A=matrix('A')
        W=np.vstack([matrix('W_rows_'+str(i)) for i in range(0,831,256)])
        H=np.vstack([matrix('H0_rows_'+str(i)) for i in range(0,831,256)])
        ident=held['target_frame_identity']
        check([raw(m) for m in [A,W,H]]==[ident[k+'_sha256'] for k in ['A','W','H0']]
              and ident==q['original_frame'],'Different released shape coordinates')
        held_state=raw_arrays(z,run,held['endpoint'])
        meta=json.loads(held_state['metadata'].item())
        frozen=meta['model_contract']
        check(frozen['K']==16 and frozen['M']==8 and frozen['h_mm']==.2 and frozen['penalty']==128
              and frozen['gap']=='fixed' and frozen['end']=='free' and frozen['contact_radial']==48
              and frozen['contact_angular']==1536 and raw(held_state['x'])==reg['origin']['loaded_x']
              and raw(held_state['d'])==reg['origin']['loaded_fingers'],'Different reference physical control')
    scan_run,scan_pack=archive(q['seed_archive'],folder/'seed')
    with scan_pack as z:
        seed=json.loads(member(z,scan_run,'downhill_phase_seed.json'))
        check(scan_run['outputs']['downhill_phase_seed.json']['sha256']==q['seed_sha256'] and
              scan_run['script_sha256']==q['seed_archive']['producer_sha256'] and seed['old_release']==source['anchor']
              and seed['plan_sha256']==q['original_scan_plan_sha256'] and seed['stage']=='complete one-dimensional trial seed'
              and seed['original_x_sha256']==raw(parent) and seed['original_free_pose_sha256']==raw(old_tail)
              and seed['candidate_minus_zero_J']<0 and seed['candidate']['step']<0
              and all(v['chosen_minus_zero_J']<0 for v in seed['direct_rules'].values())
              and sha256(member(z,scan_run,'all_512_material_shifts.csv')).hexdigest()==seed['complete_phase_curve']['sha256'],
              'Unavailable or different measured release descent')
    return source,run,reg,parent,old_tail,A,W,H,seed


def checkpoint(out,z,e,obs,contract):
    meta=dict(contract=contract,x_sha256=raw(z),extra_sha256=raw(e),observed=obs)
    data=BytesIO();np.savez_compressed(data,x=z,extra=e,metadata=json.dumps(meta,sort_keys=True))
    body=data.getvalue();h=sha256(body).hexdigest();name='states/'+h+'.npz'
    if not (out/name).exists():put(out/name,body)
    check(digest(out/name)==h,'Wrong actual progress object')
    ptr=dict(**meta,path=name,sha256=h)
    put(out/'progress.json',encoded(ptr))
    return ptr


def continuation(a,contract,out):
    if a.resume is not None:
        rec=json.loads(a.resume.read_bytes())
        check(digest(a.resume)==a.resume_sha256,'Different earlier published progress identity')
        receipt=BASE/rec['receipt_path'];check(digest(receipt)==rec['receipt_sha256'],'Different earlier run receipt')
        rr=json.loads(receipt.read_bytes())
        check(rr['run_id']==str(rec['run']) and rr['source_sha']==rec['source_sha'] and rr['case']==rec['case']
              and rr['script_sha256']==digest(__file__),'Different earlier secant producer')
        folder=a.grid_dir/'prior-secants';folder.mkdir(exist_ok=True)
        zp=folder/(str(rec['artifact_id'])+'.zip')
        if not zp.exists():
            subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(folder),str(rec['artifact_id'])],check=True)
        check(zp.stat().st_size==rec['zip_bytes'] and digest(zp)==rec['zip_sha256'],'Different saved secant run')
        with ZipFile(zp) as z:
            ptr=json.loads(member(z,rr,'progress.json'))
            check(rr['outputs']['progress.json']['sha256']==rec['progress_sha256']
                  and ptr['sha256']==rec['state_sha256'] and ptr['path']=='states/'+ptr['sha256']+'.npz'
                  and ptr['contract']==contract,'Different earlier real iterate')
            body=member(z,rr,ptr['path'])
            check(sha256(body).hexdigest()==ptr['sha256'],'Earlier state hash mismatch')
            put(out/ptr['path'],body);put(out/'progress.json',encoded(ptr))
            for key in ('post_slip_readouts.json','corrected_material_phase_work.json','natural_direction.json','current_released_spectrum.json','current_released_mode.npz'):
                if key in rr['outputs']:put(out/key,member(z,rr,key))
    if not (out/'progress.json').exists():return None
    ptr=json.loads((out/'progress.json').read_bytes())
    check(ptr['contract']==contract and ptr['path']=='states/'+ptr['sha256']+'.npz' and
          digest(out/ptr['path'])==ptr['sha256'],'Invalid saved released-field pointer')
    with np.load(out/ptr['path'],allow_pickle=False) as f:
        z,e=f['x'].copy(),f['extra'].copy();meta=json.loads(f['metadata'].item())
    check(z.shape==(832,) and e.shape==(6,) and meta=={k:ptr[k] for k in ['contract','x_sha256','extra_sha256','observed']}
          and raw(z)==ptr['x_sha256'] and raw(e)==ptr['extra_sha256'],'Incorrect saved expanded displacement or world pose')
    return z,e,ptr


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different post-slip relaxation request')
    q=json.loads(a.plan.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Actual post-slip iterate is saved on each accepted G5 update')
    source,old_run,reg,parent,old_tail,A0,W0,H0,seed=signed_inputs(q,a.grid_dir)
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Original Q151 model manifest changed')
    decl=json.loads(manifest.read_bytes())
    check(decl['source_fields_sha256']==old_run['source_fields_sha256'],'Geometry input identity differs')
    for key,h in decl['source_fields_sha256'].items():check(digest(a.cache/key)==h,'Wrong geometry '+key)
    res=dict(stage='signed material-shift seed and released parent',plan_sha256=a.plan_sha256,
             producer_sha256=digest(__file__),measured_original=reg['observed'],scan_summary=q['seed_sha256'],
             phase_scan_candidate=seed['candidate'],first_downhill_scan_change_J=seed['candidate_minus_zero_J'],
             original_pose_sha256=raw(old_tail),start_world_points_alignment_error_mm=seed['seed']['world_positions_max_difference_mm'])
    def flush():put(out/'post_slip_summary.json',encoded(res))
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-free-material-relax-') as work:
        previous=[Path(n).stem for n in source['model_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(work),decl);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_released_material_secant_4f20805d import secant_shell,preserve_frame,enable_released_newton
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,relax,source_comparison
        from contact_source_release_measured_control_4f20805d import ReleaseControl
        from contact_released_material_phase_4f20805d import measure
        from contact_released_natural_direction_4f20805d import path_read
        from contact_source_face_axes_4f20805d import peak_batch
        from contact_grouped_material_tangent_4f20805d import GroupedMaterialTangent
        check(digest(secant_shell.__code__.co_filename)==q['basis_sha256'] and digest(path_read.__code__.co_filename)==q['natural_predictor_sha256'] and
              loaded_sources(frozen,source['model_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),previous)['actual_files_match_signed'],
              'Different actual basis implementation or imported frozen model')
        geom=Q151Geometry.from_cache(a.cache)
        old=FreeShell(a.cache,16,128,16,8,.2,grid_dir=a.grid_dir);old._geom=geom
        sh,field_report=secant_shell(old,parent,seed,guard)
        z0=np.r_[parent,1.];e0=np.asarray(seed['seed']['free_world_pose_tail'])
        A,W,frame=preserve_frame(sh,A0,W0,H0,z0)
        def signed_whitener(rows):
            check(np.allclose(rows,A,rtol=2.e-12,atol=2.e-12),'Unexpected constrained polar end after fixture release')
            return W
        sh.whitener=signed_whitener
        p=SimpleNamespace(h=.2,end='free',gap='fixed',penalty=128.,finger_stiffness=1.,gtol=2.e-5,
                          hessian_step=q['hessian_step'],restarts=q['restarts'],maxiter=q['maxiter'])
        cp=Contact(sh,48,1536,10.)
        check(np.allclose(cp.rest_centers,seed['fixed_world_sphere_centers_mm'],atol=1.e-9,rtol=0),
              'The actual fixed world finger wells changed')
        ex=Experiment(sh,cp,p)
        contract=dict(source=q['seed_sha256'],plan=a.plan_sha256,producer=digest(__file__),added_field=q['basis_sha256'],
                      origin_x=raw(parent),released_pose=raw(old_tail),old_A=raw(A0),old_W=raw(W0),
                      native_material_shift_steps=seed['candidate']['step'],old_coordinates=825,new_allowed_shapes=826,free_world_pose=6)
        ctrl=ReleaseControl(sh,ex,cp,p,0.,contract,'polar',W,A);enable_released_newton(ctrl)
        res['coordinate_arrays']=preserve_arrays(out,{'new_normalized_column':W[:,-1], 'new_gauge_column':A[:,-1]})
        current_parent=continuation(a,contract,out)
        z,e=(z0,e0) if current_parent is None else current_parent[:2]
        res.update(stage='native displacement and source quadrature',field=field_report,frame=frame,
                   source_equilibrium_in_all_shape_and_pose_coordinates=832,recovered_state_sha256=None if current_parent is None else current_parent[2]['sha256'])
        flush()
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(order,nt,cap,part):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,budget*part,4,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(5,512,32,.75)
        try:
            mixed=rule(3,256,16,.25)
            try:
                matrix_events=[]
                def recorder(event):
                    matrix_events.append(event)
                    put(out/'current_matrix_checks.json',encoded(matrix_events))
                mixed.stream=GroupedMaterialTangent(mixed.stream,recorder)
                high.stream=GroupedMaterialTangent(high.stream,recorder)
                actual=ctrl.read(high,z0,e0)
                ar=actual[2];expected=seed['candidate']
                for name,prev in [('total_potential_J','total_J'),('contact_J','contact_J'),
                                  ('bending_J','bending_J'),('membrane_J','membrane_J')]:
                    check(np.isclose(ar[name],expected[prev],rtol=3.e-7,atol=2.e-11),'Signed phase seed energy mismatch '+name)
                check(np.allclose(ar['finger_N'],[f['center_reaction_N'] for f in seed['candidate_fingers']],rtol=3.e-7,atol=1.e-8)
                      and [f['active_nodes'] for f in ar['fingers']]==expected['active_nodes'] and ar['proper_pose']
                      and ar['constraint_residual']<1.e-7,'Signed fixed-hand contact or free seed pose changed')
                res.update(stage='full shape and world-pose relaxation',seed_observed=ar,primary='g5t512')
                current=actual if current_parent is None else ctrl.read(high,z,e)
                if current_parent is not None:
                    prev=current_parent[2]['observed']
                    check(np.isclose(prev['total_potential_J'],current[2]['total_potential_J'],rtol=3.e-7,atol=2.e-11)
                          and abs(prev['projected_inf']-current[2]['projected_inf'])<1.e-7+1.e-5*abs(prev['projected_inf']),
                          'Earlier G5 iterate does not replay')
                def keep(x,extra,obs):
                    check(obs['source_rule']=='g5t512' and obs['proper_pose'] and obs['constraint_residual']<1.e-7
                          and obs['total_potential_J']<=ar['total_potential_J']+1.e-13,
                          'Correction left the admissible descending G5 branch')
                    ptr=checkpoint(out,x,extra,obs,contract)
                    res['last']=dict(state=ptr['path'],x=raw(x),extra=raw(extra),potential_J=obs['total_potential_J'],
                                     projected_inf=obs['projected_inf'],source=obs['source_rule'])
                    flush()
                keep(z,e,current[2])
                seed_trial_owner=dict(contract=contract,x=raw(z0),extra=raw(e0))
                if raw(z)==raw(z0) and raw(e)==raw(e0) and not (out/'natural_direction.json').exists():
                    moved,trace=path_read(ctrl,high,z,e,current,guard)
                    trace['owner']=seed_trial_owner
                    put(out/'natural_direction.json',encoded(trace))
                    res['natural_direction']=dict(sha256=digest(out/'natural_direction.json'),admitted=trace['admitted'])
                    if moved is not None:
                        z,e,current=moved
                        keep(z,e,current[2])
                    flush()
                elif (out/'natural_direction.json').is_file():
                    trace=json.loads((out/'natural_direction.json').read_bytes())
                    check(trace['owner']==seed_trial_owner,'Different initial released field owns the saved path')
                    res['natural_direction']=dict(sha256=digest(out/'natural_direction.json'),admitted=trace['admitted'])
                    if trace['admitted'] and raw(z)==raw(z0) and raw(e)==raw(e0):
                        z=np.zeros_like(z0);e=np.zeros_like(e0);current=ctrl.read(high,z,e)
                        check(raw(z)==trace['endpoint_x_sha256'] and raw(e)==trace['endpoint_pose_sha256'],'Different saved terminal of the measured path')
                        keep(z,e,current[2])
                events=[]
                z,e,current=relax(ctrl,high,mixed,z,e,current,keep,guard,events)
                ob=current[2];keep(z,e,ob)
                res.update(stage='current G5 result',actual=ob,stationary=ctrl.allowed(ob),iterations=events,
                           seed_to_current_J=ob['total_potential_J']-ar['total_potential_J'])
                flush()
                if not ctrl.allowed(ob):return 2
                side_file=out/'post_slip_readouts.json'
                phase_file=out/'corrected_material_phase_work.json'
                state_owner=dict(contract=contract,x=raw(z),extra=raw(e))
                if side_file.is_file():
                    side=json.loads(side_file.read_bytes())
                    check(side['owner']==state_owner and phase_file.is_file() and digest(phase_file)==side['measured']['phase_work_sha256'],
                          'Different post-slip state owns the saved independent readouts')
                    res.update(side['measured'])
                else:
                    res['shape']=ex.iso.evaluate(z,0.,{'fingers':[dict(f) for f in ob['fingers']]})
                    y=sh.jets(z)[0];delta=y-sh.grid.y0[0]
                    res['registered_native_RMS_from_natural_mm']=float(np.sqrt(np.sum(sh.weights*np.sum(delta**2,axis=-1))/sh.area))
                    for level,nt,cap,key in [(3,512,16,'radial'),(5,256,32,'angular')]:
                        other=rule(level,nt,cap,0.)
                        try:small=ctrl.read(other,z,e)[2]
                        finally:other.stream.close()
                        res.setdefault('independent_source',{})[key]=dict(rule=small['source_rule'],projected_inf=small['projected_inf'],
                                             stationary=ctrl.allowed(small),values=source_comparison(small,ob))
                        flush()
                    face=peak_batch(sh,[('release',144,{'fingers':ob['fingers']},z,np.zeros(2))],48,512,guard)[0]
                    res.update(face=face['fine_envelope'],face_grid=face['grid'],face_sampling=face['face_sampling'],peaks=face['peak_coordinates'])
                    flush()
                    res['peak_scope']='Principal strains and material chart coordinates. World pressure-peak distances are not reported by these face reads.'
                    phase=measure(sh,cp,geom,a.grid_dir,z,e,{'source':reg['origin'],'observed':ob},guard,
                                  high_rule=high,label='K16 plus measured post-slip displacement')
                    put(out/'corrected_material_phase_work.json',encoded(phase))
                    res.update(stage='complete measured post-slip field',current_phase_work=phase['derivative_resolution'],
                               phase_work_sha256=digest(out/'corrected_material_phase_work.json'),
                               scope='Stationarity in the signed 826 shape and six free-world coordinates. The final material-slide work tests an additional physical curve at its own state.')
                    flush()
                    keys=('shape','registered_native_RMS_from_natural_mm','independent_source','face','face_grid','face_sampling','peaks','peak_scope',
                          'current_phase_work','phase_work_sha256','scope')
                    put(side_file,encoded(dict(owner=state_owner,measured={k:res[k] for k in keys})))
                res['stage']='completed source, physical peaks and material work'
                res['material_and_faces_sha256']=digest(side_file);flush()
                slope=res['current_phase_work']['potential_J']
                if slope['candidate_sign_resolved_at_sampled_rule_and_subtraction_precision']:
                    res['local_stability']=dict(scope='The admissible signed material shift at this actual field decreases energy.',decreasing_side=slope['decreasing_side'])
                else:
                    spectrum_file=out/'current_released_spectrum.json';mode_file=out/'current_released_mode.npz'
                    if spectrum_file.is_file():
                        spec=json.loads(spectrum_file.read_bytes())
                        check(spec['owner']==state_owner and mode_file.is_file() and digest(mode_file)==spec['mode_npz_sha256'],
                              'Different actual field owns the released spectrum')
                    else:
                        res['stage']='832 stationary field available; resolving its current released tangent';flush()
                        spec,mode=ctrl.spectrum(high,z,e,guard)
                        check(spec['dimension']==len(spec['complete_eigenvalues'])==len(mode)==832,
                              'Incomplete current free-pose and shape spectrum')
                        buf=BytesIO();np.savez_compressed(buf,mode=mode)
                        put(mode_file,buf.getvalue())
                        spec.update(owner=state_owner,mode_npz_sha256=digest(mode_file),mode_raw_sha256=raw(mode))
                        put(spectrum_file,encoded(spec))
                    res['local_stability']={k:spec[k] for k in ('dimension','classification','smallest','tolerance','two_sphere_axis_orbit')}
                    res['current_spectrum_sha256']=digest(spectrum_file)
                res['stage']='complete measured post-slip field';flush()
            finally:mixed.stream.close()
        finally:high.stream.close()
    return 0


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--kernel-cache-mib',type=float,default=6500.)
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Supply both the prior registration and its SHA256')
    try:raise SystemExit(run(a))
    except Exception as e:
        a.out.mkdir(exist_ok=True,parents=True)
        put(a.out/'failure_small.json',encoded(dict(type=type(e).__name__,error=str(e),trace=traceback.format_exc()[-5000:])))
        raise
