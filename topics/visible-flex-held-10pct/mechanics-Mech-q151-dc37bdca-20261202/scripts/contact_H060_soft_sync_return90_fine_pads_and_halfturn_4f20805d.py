"""Refine the two moving pads on the actual 0.6 mm synchronous return at 90 degrees."""
import argparse
import copy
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


def endpoint(reg, directory, expected):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import check,raw
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    rr,z=archive(reg,directory)
    with z:
        check(rr['script_sha256']==reg['producer_sha256'] and all(rr['outputs'][k]['sha256']==h for k,h in reg['members'].items()),
              'Different accepted source registration')
        term,ptr,sp=[json.loads(member(z,rr,k)) for k in ('field/terminal.json','field/progress.json','field/spectrum.json')]
        st=raw_arrays(z,rr,'field/'+term['endpoint']);x,d=st['x'],st['d'];md=json.loads(st['metadata'].item())
        origin=term['origin'];final=term['final'];contract=ptr['model_contract']
        check(term['stage']=='complete' and term['full_allowed']==expected[3]==sp['spectrum']['dimension'] and
              (origin['index'],origin['theta_deg'],origin['direction'])==expected[:3] and
              origin==ptr['origin']==md['origin'] and final==ptr['observed']==md['observed'] and
              contract==md['model_contract'] and term['endpoint']==ptr['file'] and
              term['endpoint_sha256']==ptr['state_sha256']==rr['outputs']['field/'+ptr['file']]['sha256'] and
              term['spectrum_sha256']==reg['members']['field/spectrum.json'] and
              sp['owner']==[raw(x),raw(d),final['operator_identity']] and len(sp['spectrum']['sorted_eigenvalues'])==expected[3]
              and x.shape==(639,) and d.shape==(2,) and raw(x)==final['x_sha256'] and raw(d)==final['d_sha256']
              and np.array_equal(d,final['finger_travel_mm']) and set(term['source_axes'])=={'g3t512','g5t256'}
              and all(v['stationary'] for v in term['source_axes'].values()),'Different measured fixture or state')
        G={}
        for k,spec in term['gradient_arrays'].items():
            path='field/'+spec['path'];val=raw_arrays(z,rr,path)['values'];G[k]=val
            check(reg['members'][path]==spec['npz_sha256'] and raw(val)==spec['raw_sha256'],'Different physical gradient '+k)
        check(set(G)=={'shell_gradient','contact_gradient','contact_travel_gradient','spring_gradient','projected_total'}
              and np.array_equal(G['spring_gradient'],d),'Different two independent springs')
        return dict(x=x,d=d,gradients=G,term=term,contract=contract)


def execute(a,reg):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
    from contact_H060_captured_phase_free_parent_4f20805d import parent,install,sample_check
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    from contact_resume_4f20805d import freeze
    check(digest(BASE/reg['shared_geometry_plan'])==reg['shared_geometry_plan_sha256'],'Different original sample source')
    q=json.loads((BASE/reg['shared_geometry_plan']).read_bytes())
    for key,h in q['implementations'].items():check(digest(BASE/'scripts'/key)==h,'Different physical operator '+key)
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    sc=endpoint(reg['sync_coarse'],a.grid_dir/'coarse_sync',(126,90.,'decreasing',634))
    ff=endpoint(reg['free_fine'],a.grid_dir/'fine_free',(54,270.,'increasing',635))
    cd=a.grid_dir/'coarse_free'
    fc=parent(reg['free_coarse'],cd)
    rr,z=archive(reg['free_coarse'],cd)
    with z:
        frame=json.loads(member(z,rr,'frame.json'));F=fc['frame'].copy()
        for k in ('A_sync','W_sync'):
            ref=frame['arrays'][k]; arr=raw_arrays(z,rr,ref['path'])['values']
            check(raw(arr)==ref['raw_sha256'] and reg['free_coarse']['members']['frame.json']==sc['contract']['frame_sha256'] and
                  rr['outputs'][ref['path']]['sha256']==ref['npz_sha256'],'Different captured sync frame')
            F[k]=arr
    Af,Wf,As,Ws=[F[k] for k in ('A_free','W_free','A_sync','W_sync')]
    check(raw(As)==sc['contract']['A'] and raw(Ws)==sc['contract']['W'] and raw(Af)==ff['contract']['A']
          and raw(Wf)==ff['contract']['W'] and raw(F['H0'])==ff['contract']['H0'] and
          (Af.shape,Wf.shape,As.shape,Ws.shape)==((6,639),(639,633),(7,639),(639,632)) and
          q['parent']==reg['free_coarse'] and sc['contract']['fixture']=='h060-compliant-sync' and
          sc['contract']['contact']==[48,1536,128.,1.],'Different physical frames')
    rr,z=archive(reg['sync_native'],a.grid_dir/'native_sync')
    with z:
        check(rr['outputs']['cycle.json']['sha256']==reg['sync_native_cycle_sha256'],'Different original synchronous hand history')
        cycle=json.loads(member(z,rr,'cycle.json'))
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.6,16,128,12,8,'compliant','sync',10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==fc['geometry']==q['source_geometry']==reg['physical_geometry'] and
          all(digest(a.cache/k)==h for k,h in fc['geometry'].items()) and
          (cycle['states'][126]['direction'],cycle['states'][126]['theta_deg'])==('decreasing',90.),'Different original controls')
    model=cycle['model_source_sha256'];mf=json.loads(DEFAULT.read_bytes())
    check(digest(BASE/mf['frozen_model_manifest'])==mf['frozen_model_manifest_sha256'],'Different frozen model')
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    start_time=monotonic();times={}
    def guard():
        if monotonic()-start_time>=60*a.minutes:raise TimeoutError('Verified synchronous return field retained at budget')
    with tempfile.TemporaryDirectory(prefix='q151-h060-two-fixtures-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        import contact_material_family_source_field_4f20805d as solver
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_held_finger_vector_4f20805d import finger_vectors
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        from contact_source_fixed_tile_cache_4f20805d import attach
        from contact_loaded_tangent_4f20805d import visit,signature
        from contact_H060_soft_free_270_phase_finer_fingers_4f20805d import differences
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory physics module')
        geom=Q151Geometry.from_cache(a.cache); sh=install(a.cache,a.grid_dir/'captured_native',fc,geom)
        nc=sample_check(fc,sh,reg['free_coarse']);save(a.out/'native_replay.json',nc)
        def close(u,v):return bool(np.allclose(u,v,rtol=2e-7,atol=2e-8))
        cp=Contact(sh,48,1536,param.radius)
        check([raw(b.weights) for b in cp.bands]==reg['old_weights'] and raw(cp.rest_centers)==reg['centers_sha256'],
              'Different original coarse contact rule')
        def retained_W(A):
            X,W=(As,Ws) if len(A)==7 else (Af,Wf)
            check(A.shape==X.shape and max(np.linalg.norm(A-X,axis=1)/np.linalg.norm(X,axis=1))<2e-10 and
                  np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Different physical control rows')
            return W
        sh.whitener=retained_W
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=As;ex.W=Ws;ex.Wrel=Wf
        exf=copy.copy(ex);exf.constraint_rows=Af;exf.W=Wf
        pf=argparse.Namespace(**vars(param));pf.end='free';exf.args=pf
        def owner(c):return sha256(json.dumps(c,sort_keys=True).encode()).hexdigest()
        ths,thf=np.deg2rad(90.),np.deg2rad(270.)
        def event(row):
            with (a.out/'phase_events.jsonl').open('a',encoding='utf8') as out:out.write(json.dumps(row)+'\n')
        def rule(order,nt,cap,fraction):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:
                times['cache']=attach(stream,a.grid_dir,a.kernel_cache_mib,
                    dict(frame=raw(Ws),source=reg['physical_geometry'],order=order,nt=nt),guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.);snapshot=solver.snapshot
        try:
            high.stream=ShoulderMomentTangent(high.stream,event)
            from contact_waist_4f20805d import SIGNS,rotate_z
            def bind(state):
                x=state['x'];old=state['term']['final'];g=state['gradients']['shell_gradient']
                high.bind_signed(x,1000*old['shell_J'],g,{k:old[k] for k in
                        ('shell_J','membrane_J','bending_J','min_area_ratio','quadrature_strain_extrema')})
            for state in (sc,fc,ff):bind(state)
            def replay(state,ctl,contact):
                x,d=state['x'],state['d'];g=state['gradients'];old=state['term']['final']
                v=ctl.read(high,x,d);ec,gc,gd,tor,stats=contact.value(x,ctl.theta,d,param.penalty)
                check(ctl.operator_identity==old['operator_identity'] and ctl.allowed(v[2]) and
                      close(gc,g['contact_gradient']) and close(gd,g['contact_travel_gradient']) and close(v[1],g['projected_total'])
                      and close([f['active_area_mm2'] for f in stats['fingers']],old['finger_area_mm2'])
                      and all(close(v[2][k],old[k]) for k in ('shell_J','contact_J','finger_J','total_potential_J','finger_N',
                              'upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')),'Different accepted source at '+str(ctl.theta))
                return v
            def geometric_relation(sa,sb):
                delta=sh.jets(sa['x'])-sh.jets(sb['x']);w=sh.weights/sh.area
                return dict(body_six_jet_rms=np.sqrt(np.einsum('ru,jruc,jruc->j',w,delta,delta)).tolist(),
                            body_maximum_per_jet=np.max(np.linalg.norm(delta,axis=-1),axis=(1,2)).tolist(),
                            native_material_grid=list(w.shape),source_x=raw(sa['x']),target_x=raw(sb['x']),
                            source_d=raw(sa['d']),target_d=raw(sb['d']),swapped_travel_difference_mm=(sa['d'][::-1]-sb['d']).tolist(),
                            target_seven_normalized_rows=(As@sa['x']/np.linalg.norm(As,axis=1)).tolist(),
                            source_field_in_target_pose=ex.pose_branch(sa['x'],True),target_pose=ex.pose_branch(sb['x'],True))
            def half_turn(contact,x,d):
                ds=d[::-1].copy()
                cf=contact.rest_centers.copy();cs=cf.copy()
                cf[:,1]+=SIGNS*d;cs[:,1]+=SIGNS*ds
                cf_body=rotate_z(cf,-thf);cs_body=rotate_z(cs,-ths)
                uf,gf,df,mf,stf=contact.value(x,thf,d,param.penalty)
                us,gs,ds_g,ms,sts=contact.value(x,ths,ds,param.penalty)
                act_f=visit(contact,x,thf,d,param.penalty,0.,None,guard=guard)[0]
                act_s=visit(contact,x,ths,ds,param.penalty,0.,None,guard=guard)[0]
                swap={(1-key[0],*key[1:]) for key in act_f}
                h=dict(body_centers_max_abs_mm=float(np.max(abs(cf_body[::-1]-cs_body))),
                       world_center_halfturn_max_abs_mm=float(np.max(abs(rotate_z(cf,np.pi)[::-1]-cs))),
                       contact_energy_difference_Nmm=float(us-uf),contact_torque_difference_Nmm=float(ms-mf),
                       shell_contact_gradient_inf=float(np.max(abs(gs-gf))),two_finger_derivative_difference_N=(ds_g-df[::-1]).tolist(),
                       source_active_sha256=signature(act_f),target_active_sha256=signature(act_s),swapped_active_sha256=signature(swap),
                       active_counts=[len(act_f),len(act_s)],symmetric_difference=len(swap^act_s))
                h['same_state_contact_map_verified']=bool(close(cf_body[::-1],cs_body) and close(uf,us)
                       and close(gf,gs) and close(df[::-1],ds_g) and close(mf,ms) and swap==act_s)
                return h
            old_sync=LoadedControl(sh,ex,cp,Ws,param,ths,owner(sc['contract']))
            old_free=LoadedControl(sh,exf,cp,Wf,pf,thf,owner(fc['contract']))
            replay(sc,old_sync,cp);replay(fc,old_free,cp)
            relation=geometric_relation(fc,sc)
            report=dict(stage='two independently attained coarse equilibria',registration=a.registration_sha256,
                        sync_parent=reg['sync_coarse'],free_fine_parent=reg['free_fine'],free_coarse_parent=reg['free_coarse'],
                        frame_sha256=sc['contract']['frame_sha256'],native_geometry_capture=nc['native_capture'],
                        source_order='g5t512',native_relation=relation,coarse_half_turn_at_free=half_turn(cp,fc['x'],fc['d']),
                        original_sync=sc['term']['final'],original_sync_spectrum=sc['term']['spectrum_head'],
                        original_free=fc['term']['final'],original_free_spectrum=fc['term']['spectrum_head'],
                        seven_control_rows_raw=raw(As),free_control_rows_raw=raw(Af),
                        fine_grid=[96,3072],coarse_grid=[48,1536],fine_face_grid=[48,512])
            publish=lambda:save(a.out/'sync_fine_pad_summary.json',report)
            publish();ex.contact=None;exf.contact=None;del old_sync,old_free,cp
            cp=Contact(sh,96,3072,param.radius);ex.contact=cp;exf.contact=cp
            check(raw(cp.rest_centers)==reg['centers_sha256']==ff['contract']['centers'] and
                  [raw(b.weights) for b in cp.bands]==reg['fine_weights']==ff['contract']['new_reference_weight_hashes'],
                  'Different full fine-pad quadrature')
            real_free=LoadedControl(sh,exf,cp,Wf,pf,thf,owner(ff['contract']))
            replay(ff,real_free,cp)
            origin=sc['term']['origin'];contract=dict(sync_parent=reg['sync_coarse'],old_operator=sc['term']['operator'],
                    reference_frame=sc['contract']['frame_sha256'],A=raw(As),W=raw(Ws),H0=raw(F['H0']),
                    material_source=reg['physical_geometry'],source='g5t512',gap='compliant',end='sync',index=126,theta_deg=90.,
                    spring_k=1.,penalty=128.,centers=raw(cp.rest_centers),weights=reg['fine_weights'],pad=[96,3072])
            ctrl=LoadedControl(sh,ex,cp,Ws,param,ths,owner(contract))
            xs,ds=sc['x'],sc['d'];xf,df=ff['x'],ff['d'][::-1].copy()
            v0=ctrl.read(high,xs,ds);vf=ctrl.read(high,xf,df)
            mapping=half_turn(cp,xf,ff['d'])
            check(high.traversals==0 and len(v0[1])==634 and ctrl.soft and param.end=='sync','Unexpected first source evaluation')
            report.update(stage='actual sync parent on the finer fingertips',initial=v0[2],initial_full_gradient=raw(v0[1]),
                    fine_free=ff['term']['final'],fine_free_spectrum=ff['term']['spectrum_head'],fine_half_turn_same_x=mapping,
                    mapped_free_at_sync=vf[2],fine_free_vs_original_sync_geometry=geometric_relation(ff,sc),
                    shell_traversals_before_correction=high.traversals,contract=contract)
            publish()
            folder=a.out/'field';folder.mkdir(exist_ok=True)
            def checkpoint(dest,cx,cd,o,c,r,obs):
                check(ctrl.operator_identity==obs['operator_identity'] and raw(cx) in high.values,'Different accepted synchronous source')
                en,g,m=high.values[raw(cx)];latest=save_gradient(dest,cx,en,g,m,owner(contract))
                ptr=snapshot(dest,cx,cd,o,c,r,obs)
                report.update(stage='accepted synchronous G5 field',current=obs,endpoint=ptr['state_sha256'],shell_gradient=raw(g));publish()
                for f in dest.glob('saved_g5_*.npz'):
                    if f!=latest:f.unlink()
                return ptr
            solver.snapshot=checkpoint
            # The other fixture is an independent trial direction. Follow the actual return endpoint.
            dx=xf-xs;dd=df-ds
            residual=float(np.max(abs(As@dx/np.linalg.norm(As,axis=1))))
            use_candidate=(not ctrl.allowed(v0[2]) and mapping['same_state_contact_map_verified'] and ctrl.allowed(vf[2])
                           and residual<=64*np.finfo(float).eps*max(1.,np.linalg.norm(xs),np.linalg.norm(xf)))
            report['affine_increment_row_residual']=residual;report['candidate_path']=[]
            if use_candidate:
                prevx,prevd,prev=xs,ds,v0
                # Every increment starts at the actual preceding field. Retain a partially descending path as an iterate.
                for f in (.25,.5,.75,1.):
                    trialx,triald=(xf,df) if f==1. else (xs+f*dx,ds+f*dd)
                    cc=cp.value(prevx,ths,prevd,param.penalty)
                    slope=float((high(prevx)[1]+cc[1])@(trialx-prevx)+(cc[2]+prevd)@(triald-prevd))
                    trial=ctrl.read(high,trialx,triald)
                    ok=bool(slope<0 and trial[0]<=prev[0]+1e-4*slope and trial[2]['proper_pose']
                            and trial[2]['constraint_residual']<1e-7 and np.isfinite(trial[1]).all())
                    report['candidate_path'].append(dict(fraction=f,energy_J=trial[0]/1000.,directional_derivative_Nmm=slope,
                         residual=trial[2]['projected_inf'],accepted=ok))
                    publish()
                    if not ok:break
                    checkpoint(folder,trialx,triald,origin,contract,high.name,trial[2])
                    prevx,prevd,prev=trialx,triald,trial
            term=solver.stationary_field(folder,ctrl,high,v0,(xs,ds),origin,contract,guard,rule,sc['term']['face'])
            report.update(stage=term['stage'],final=term['final'],adjacent=compare_values(sc['term']['final'],term['final']),
                          source_axes=term.get('source_axes',{}),terminal_sha256=digest(folder/'terminal.json'))
            publish()
            if term['stage']!='complete':return 2
            with np.load(folder/term['endpoint'],allow_pickle=False) as ar:x,d=ar['x'].copy(),ar['d'].copy()
            check(raw(x)==term['final']['x_sha256'] and raw(d)==term['final']['d_sha256'],'Different completed return state')
            stats=cp.value(x,ths,d,param.penalty)[-1]
            report.update(final_vs_fine_free=geometric_relation(ff,dict(x=x,d=d)),world_vectors=finger_vectors(cp,x,ths,d,128.,stats,guard),
                          face=term['face'],spectrum_head=term['spectrum_head'],adjacent_faces=differences(sc['term']['face']['envelope'],
                          term['face']['envelope']),scope='Independent return at 90 degrees with synchronous lower yaw. The half-turn test concerns the same field and swapped fingers; the source and target retain distinct chronological origins.')
            publish();return 0
        finally:
            solver.snapshot=snapshot
            if times:save(a.out/'fixed_geometry_cache.json',times)
            high.stream.close()


def run(a):
    profiles.require(profiles.digest(a.registration)==a.registration_sha256, 'Different physical recovery registration')
    reg=json.loads(a.registration.read_bytes())
    if a.stage=='probe':
        return profiles.probe(a,reg)
    if a.stage=='execute':
        return execute(a,reg)
    probes=[]
    for profile, overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                               ('native',{}), ('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                               ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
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
                criterion='First interior band on each grid is a prefilter. All 38 signed bands and both centers are verified during physical construction.'))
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
    a=parser.parse_args()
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
