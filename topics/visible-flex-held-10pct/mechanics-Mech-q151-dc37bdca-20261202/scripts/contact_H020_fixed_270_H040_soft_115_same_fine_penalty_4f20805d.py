"""Double only the fingertip penalty at one registered synchronous equilibrium, retaining its own controls and springs."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from time import monotonic
import traceback
from types import SimpleNamespace
import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles


def measured(reg, folder):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import check, raw
    from contact_source_path_inputs_4f20805d import archive, member, raw_arrays
    src=reg['parent']
    soft=reg['fixture']=='H040-compliant-sync'
    idx,dr,angle,total=(23,'increasing',115.,634) if soft else (54,'increasing',270.,632)
    run,pack=archive(src,folder)
    with pack as z:
        check(run['script_sha256']==src['script_sha256'] and run['job']['args']==src['args'] and
              all(run['outputs'][k]['sha256']==h for k,h in reg['members'].items()),'Different measured parent')
        sm,t,ptr,sp=[json.loads(member(z,run,k)) for k in ('fingertip_summary.json','field/terminal.json',
                                                           'field/progress.json','field/spectrum.json')]
        state=raw_arrays(z,run,'field/'+t['endpoint'])
        x,d=state['x'],state['d'];md=json.loads(state['metadata'].item())
        check(t['stage']==sm['stage']=='complete' and t['final']==ptr['observed']==md['observed']
              and md['model_contract']==ptr['model_contract']==sm['new_contract'] and t['origin']==md['origin']==ptr['origin']
              and (t['origin']['index'],t['origin']['direction'])==(idx,dr) and abs(t['origin']['theta_deg']-angle)<1e-10
              and t['endpoint_sha256']==ptr['state_sha256']==reg['members']['field/'+t['endpoint']]
              and (x.shape,d.shape)==((639,),(2,)) and (np.all(d>0) if soft else not np.any(d))
              and raw(x)==reg['terminal_x']==t['final']['x_sha256'] and raw(d)==reg['terminal_d']==t['final']['d_sha256']
              and t['spectrum_sha256']==reg['members']['field/spectrum.json'] and sp['owner']==[raw(x),raw(d),t['operator']]
              and len(sp['spectrum']['sorted_eigenvalues'])==sp['spectrum']['dimension']==t['full_allowed']==total and
              all(sp['spectrum'][k]==v for k,v in t['spectrum_head'].items())
              and set(t['source_axes'])=={'g3t512','g5t256'} and all(v['stationary'] for v in t['source_axes'].values())
              and sm['twice_penalty_same_field']==reg['doubled_probe'],'Different terminal control, spectrum or source')
        values={}
        for key,rec in t['gradient_arrays'].items():
            path='field/'+rec['path']; arr=raw_arrays(z,run,path)['values']
            check(rec['npz_sha256']==reg['members'][path] and raw(arr)==rec['raw_sha256'],'Different terminal quantity '+key)
            values[key]=arr
        finger_key='spring_gradient' if soft else 'fixed_gap_travel'
        check(set(values)=={'shell_gradient','contact_gradient','contact_travel_gradient',finger_key,'projected_total'}
              and values['shell_gradient'].shape==values['contact_gradient'].shape==(639,) and
              values['projected_total'].shape==(total,) and np.array_equal(values[finger_key],d)
              and raw(values['shell_gradient'])==reg['shell_gradient'],'Missing actual derivative')
    return sm,t,x,d,values


def execute(a,reg):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
    check(reg['fixture'] in ('H020-fixed-sync','H040-compliant-sync'),'Unregistered fixture')
    soft=reg['fixture']=='H040-compliant-sync'
    if soft:
        from contact_H040_soft_sync_out115_actual634_finer_pads_4f20805d import parent,install,differences
    else:
        from contact_H020_fixed_sync_out270_actual632_finer_pads_4f20805d import parent,install,differences
    from contact_source_path_inputs_4f20805d import archive,member
    from contact_resume_4f20805d import freeze
    check(digest(BASE/reg['frame_plan'])==reg['frame_plan_sha256'] and reg['penalty_N_per_mm3']==[128,256],
          'Different frame plan or penalty')
    q=json.loads((BASE/reg['frame_plan']).read_bytes())
    for key,h in q['implementations'].items():check(digest(BASE/'scripts'/key)==h,'Different implementation '+key)
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    sm,t,x,d,deriv=measured(reg,a.grid_dir/'actual_fine_pad')
    p=parent(q,a.grid_dir/'frame_owner')
    rr,z=archive(q['native_cycle'],a.grid_dir/'native')
    with z:
        check(rr['outputs']['cycle.json']['sha256']==q['native_cycle_sha256'],'Different native cycle')
        cycle=json.loads(member(z,rr,'cycle.json'))
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.4 if soft else .2,16,128,12,8,'compliant' if soft else 'fixed','sync',10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==p['geometry']==q['source_geometry']==reg['physical_geometry'] and
          all(digest(a.cache/k)==h for k,h in p['geometry'].items()),'Different native controls or physical source')
    model=cycle['model_source_sha256'];mf=json.loads(DEFAULT.read_bytes())
    check(digest(BASE/mf['frozen_model_manifest'])==mf['frozen_model_manifest_sha256'],'Different frozen model')
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    F=p['frame'];A,W=F['A_sync'],F['W_sync'];origin=t['origin'];theta=np.deg2rad(origin['theta_deg'])
    check({k:raw(v) for k,v in F.items()}==sm['frame_sha256']==reg['geometry_checks'] and
          A.shape==(7,639) and W.shape==(639,632),'Different shell and seven controls')
    old=t['final'];oldc=sm['new_contract'];stop=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=stop:raise TimeoutError('Accepted penalty field and gradient saved')
    with tempfile.TemporaryDirectory(prefix='q151-actual-sync-penalty-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_material_family_source_field_4f20805d import stationary_field
        import contact_material_family_source_field_4f20805d as field_solver
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_held_finger_vector_4f20805d import finger_vectors
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        from contact_held_private_tile_transport_4f20805d import attach
        from q151_ritz import D
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory geometry or shell physics implementation')
        geom=Q151Geometry.from_cache(a.cache);sh=install(a.cache,a.grid_dir/'captured-native',p,geom)
        top,bot=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==sg))[:,None]) for sg in (1,-1)]
        actual=np.vstack((top,bot[-1]))
        err=np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1)
        check(len(p['arrays'])==84 and raw(sh._reference)==sm['original_native_reference'] and max(err)<2.e-10
              and np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1.e-7,'Changed native source or seven controls')
        save(a.out/'captured_native_replay.json',dict(capture=p['material_source'],arrays=len(p['arrays']),
             row_error=err.tolist(),H0=raw(F['H0']),W=raw(W),x=raw(x),d=raw(d)))
        from contact_original_synchronous_pad_quadrature_4f20805d import original_pads
        cp=original_pads(a,reg,Contact,sh,param.radius)

        check(raw(cp.rest_centers)==oldc['centers'] and [raw(b.weights) for b in cp.bands]==reg['fine_weights']==oldc['new_reference_weight_hashes']
              and reg['old_weights']==oldc['old_reference_weight_hashes'] and oldc['penalty']==128.,
              'Different moving pads')
        def measured_W(rows):
            if rows.shape==A.shape:
                check(np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Changed synchronous controls')
                return W
            check(rows.shape==top.shape and np.array_equal(rows,top),'Different released polar rows')
            return None
        sh.whitener=measured_W
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None
        def event(item):
            with (a.out/'penalty_events.jsonl').open('a',encoding='utf8') as fp:
                fp.write(json.dumps(item,separators=(',',':'),allow_nan=False)+'\n')
        cache={}
        def rule(order,nt,cap,fraction):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:cache['fixed_samples']=attach(stream,a.grid_dir,a.kernel_cache_mib,
                        dict(parent=raw(x),basis=raw(W),source=reg['physical_geometry'],order=order,nt=nt),guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.); original_snapshot=field_solver.snapshot
        try:
            high.stream=ShoulderMomentTangent(high.stream,event)
            keys=('shell_J','membrane_J','bending_J','min_area_ratio','quadrature_strain_extrema')
            high.bind_signed(x,1000*old['shell_J'],deriv['shell_gradient'],{k:old[k] for k in keys})
            owner=lambda c:sha256(json.dumps(c,sort_keys=True).encode()).hexdigest()
            oldctrl=LoadedControl(sh,ex,cp,W,param,theta,owner(oldc))
            oldv=oldctrl.read(high,x,d);ec,gc,gd,tor,st=cp.value(x,theta,d,128.)
            close=lambda u,v:bool(np.allclose(u,v,rtol=2e-7,atol=2e-8))
            check(oldctrl.operator_identity==old['operator_identity']==t['operator'] and
                  all(close(u,deriv[k]) for k,u in [('contact_gradient',gc),('contact_travel_gradient',gd),
                        ('spring_gradient' if soft else 'fixed_gap_travel',d),('projected_total',oldv[1])]) and oldctrl.allowed(oldv[2]) and
                  close(ec/1000.,old['contact_J']) and close(tor/1000.,old['drive_torque_Nm'])
                  and all(close(oldv[2][k],old[k]) for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm'))
                  and close(-gd,old['finger_N']) and close([v['active_area_mm2'] for v in st['fingers']],old['finger_area_mm2']),
                  'Fine-pad equilibrium did not replay')
            target=argparse.Namespace(**vars(param));target.penalty=256.
            contract=dict(oldc,penalty=256.,actual_fine_parent=reg['parent'],old_operator=t['operator'])
            ctrl=LoadedControl(sh,ex,cp,W,target,theta,owner(contract))
            if not soft:ctrl.refine_contact_switch=True
            start=ctrl.read(high,x,d);probe=reg['doubled_probe']
            expected=W.T@(deriv['shell_gradient']+2*deriv['contact_gradient'])
            if soft:expected=np.r_[expected,2*deriv['contact_travel_gradient']+deriv['spring_gradient']]
            check(high.traversals==0 and close(start[2]['projected_inf'],probe['projected_inf']) and
                  close(start[1],expected) and
                  close(start[2]['finger_N'],probe['opening_forces_N']) and close(start[2]['contact_J'],probe['contact_J'])
                  and close(start[2]['upper_drive_torque_Nm'],probe['upper_torque_Nm'])
                  and close(start[2]['lower_drive_torque_Nm'],probe['lower_torque_Nm'])
                  and close(start[2]['drive_torque_Nm'],probe['total_torque_Nm']),
                  'Different full same-field doubled-penalty derivative')
            report=dict(stage='same-field penalty replay',registration=a.registration_sha256,parent=reg['parent'],
                        rule='g5t512',finger_grid=[96,3072],face_grid=t['face']['grid'],original=old,initial=start[2],
                        old_spectrum=t['spectrum_head'],old_vectors=sm['final_vectors'],contract=contract,
                        expected_projected_raw=probe['complete_projected_sha256'],actual_projected_raw=raw(start[1]),
                        same_field_traversals=high.traversals)
            publish=lambda:save(a.out/'penalty_summary.json',report)
            publish();folder=a.out/'field'
            def checkpoint(folder,cx,cd,origin,model,rule_name,obs):
                check(raw(cx) in high.values and ctrl.operator_identity==obs['operator_identity'],'Missing current material derivative')
                en,g,m=high.values[raw(cx)];latest=save_gradient(folder,cx,en,g,m,owner(contract))
                ptr=original_snapshot(folder,cx,cd,origin,model,rule_name,obs)
                report.update(stage='accepted G5 field',current=obs,endpoint=ptr['state_sha256'],shell_gradient=raw(g));publish()
                for f in folder.glob('saved_g5_*.npz'):
                    if f!=latest:f.unlink()
                return ptr
            field_solver.snapshot=checkpoint
            result=stationary_field(folder,ctrl,high,start,(x,d),origin,contract,guard,rule,t['face'])
            report.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(folder/'terminal.json'),
                          adjacent=compare_values(old,result['final']),source_axes=result.get('source_axes',{}))
            publish()
            if result['stage']!='complete':return 2
            with np.load(folder/result['endpoint'],allow_pickle=False) as ar:xx,dd=ar['x'].copy(),ar['d'].copy()
            check(raw(xx)==result['final']['x_sha256'] and raw(dd)==result['final']['d_sha256'] and
                  (np.array_equal(dd,result['final']['finger_travel_mm']) if soft else not np.any(dd)),
                  'Different completed field')
            stats=cp.value(xx,theta,dd,target.penalty)[-1]
            report.update(vectors=finger_vectors(cp,xx,theta,dd,target.penalty,stats,guard),spectrum_head=result['spectrum_head'],
                          face=result['face'],adjacent_faces=differences(t['face']['envelope'],result['face']['envelope']),
                          independent_spring_coordinates=2 if soft else 0)
            report['finger_comparison']=[differences({k:before[k] for k in ('active_area_mm2','peak_overlap_mm',
                    'pressure_normal_force_N','outward_center_force_N','center_travel_mm','inward_from_fitted_family_mm')},
                    {k:after[k] for k in ('active_area_mm2','peak_overlap_mm','pressure_normal_force_N','outward_center_force_N',
                    'center_travel_mm','inward_from_fitted_family_mm')}) for before,after in zip(t['hand']['fingers'],result['hand']['fingers'])]
            report['end_torque_comparison']=differences({k:old[k] for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')},
                    {k:result['final'][k] for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')})
            publish();return 0
        finally:
            field_solver.snapshot=original_snapshot
            if cache:save(a.out/'fixed_geometry_cache.json',cache)
            high.stream.close()


def run(a):
    profiles.require(profiles.digest(a.registration)==a.registration_sha256, 'Different physical recovery registration')
    reg=json.loads(a.registration.read_bytes())
    from contact_original_synchronous_pad_quadrature_4f20805d import validate_registration
    validate_registration(reg)
    witness=reg['reference_profile_at_original_material_grid']
    witness_path=profiles.BASE/witness['path']
    profiles.require(profiles.digest(witness_path)==witness['sha256'],'Different two-band source measurement')
    reading=json.loads(witness_path.read_bytes())
    profiles.require(reading['source']==reg['physical_geometry'] and len(reading['bands'])==2 and
                     [v['grid'] for v in reading['bands']]==[[48,1536],[96,3072]] and
                     [v['actual'] for v in reading['bands']]==[reg['old_weights'][1],reg['fine_weights'][1]],
                     'Registered interior weights differ from their measured originals')
    if a.weight_source is not None:
        profiles.require(a.weight_source_sha256 and profiles.digest(a.weight_source)==a.weight_source_sha256,
                         'Changed archived band source')
    elif reg['fixture']=='H020-fixed-sync' and reg.get('weight_archive_required',False):
        raise ValueError('Restore the registered 38-array quadrature archive for this fixture')
    if a.stage=='probe':
        return profiles.probe(a,reg)
    if a.stage=='execute':
        return execute(a,reg)
    probes=[]
    if a.weight_source is not None:
        child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile','registered_arrays','--stage','execute']
        return subprocess.run(child).returncode
    profiles_to_try=[('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                     ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                     ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]
    for profile, overrides in profiles_to_try:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(overrides)
        for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
            env[k]='1'
        argv=[sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], '--profile', profile]
        probe_status=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if probe_status not in (0,3):
            raise RuntimeError('Source-weight probe failed for '+profile+' with exit '+str(probe_status))
        probes.append(dict(profile=profile,screen_passed=probe_status==0))
        profiles.publish(a.out/'numeric_profile_selection.json',dict(attempts=probes,
                criterion='The interior-band profile screening precedes the comparison of all 25 fine-pad weights and both centers used by the operator.'))
        if probe_status==0:
            return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No tested numeric runtime reproduced the two original interior-band SHA values')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--weight-source',type=Path)
    parser.add_argument('--weight-source-sha256')
    a=parser.parse_args()
    if bool(a.weight_source)!=bool(a.weight_source_sha256):parser.error('Incomplete archived quadrature registration')
    try:
        profiles.require(profiles.digest(a.registration)==a.registration_sha256,'Different fixed-finger registration')
        signed=json.loads(a.registration.read_bytes())
        profiles.require(profiles.digest(Path(profiles.__file__))==signed['numeric_profile_sha256'],
                         'Different numerical dispatch probe')
        raise SystemExit(run(a))
    except Exception as exc:
        profiles.publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                         profile=a.profile,traceback=traceback.format_exc()[-4400:]))
        raise
