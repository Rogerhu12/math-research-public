"""Advance the fixed, lower-free H080 hand from natural A on its 633-coordinate, penalty-256 operator."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import traceback
from types import SimpleNamespace
from time import monotonic

import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles

BASE=Path(__file__).resolve().parents[1]
digest,require,publish=profiles.digest,profiles.require,profiles.publish


def restore(a):
    if a.resume is None:return
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    require(digest(a.resume)==a.resume_sha256,'Different hand history resume registration')
    reg=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(reg,a.grid_dir/'restart')
    with pack as z:
        pointer=json.loads(member(z,rr,'source_path_progress.json'))
        require(rr['script_sha256']==digest(__file__) and pointer['request_sha256']==a.registration_sha256 and
                rr['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different path or accepted candidate')
        paths={'source_path_progress.json'}
        for row in pointer['candidates'].values():
            paths.add('path_objects/'+row['state'])
            if row.get('entry'):paths.add('path_objects/'+row['entry'])
        for row in pointer['nodes'].values():
            for key in ('summary','detail'):paths.add('path_objects/'+row[key])
        for name in rr['outputs']:
            f=Path(name)
            if (f.parts[0]=='materials' and f.suffix=='.npz') or name.startswith(('source_step_','physical_')) and f.suffix=='.json':
                paths.add(name)
        for name in paths:
            f=Path(name)
            require(not f.is_absolute() and '..' not in f.parts,'Invalid history member')
            dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))


def execute(a,registration,reg):
    import numpy as np
    from hashlib import sha256
    from contact_F15_30deg_fine_4f20805d import DEFAULT,check,raw,save
    from contact_H080_fixed_free50_phase_parent_4f20805d import parent,install,sample_check
    from contact_resume_4f20805d import freeze
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    from contact_source_path_history_4f20805d import History
    qpath=BASE/registration['shell_and_fixture']
    check(digest(qpath)==registration['shell_and_fixture_sha256'],'Different physical chart registration')
    q=json.loads(qpath.read_bytes())
    for key,h in {**q['implementations'],**registration['implementations']}.items():
        check(digest(BASE/'scripts'/key)==h,'Different operator '+key)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    have=lambda path,h:check(digest(path)==h,'Different registered file '+str(path))
    p=parent(q['parent'],q['geometry_capture'],a.grid_dir/'parent')
    reference=registration['reference_field']
    rr,pack=archive(reference,a.grid_dir/'independent50')
    with pack as z:
        for name,h in reference['members'].items():
            check(rr['outputs'][name]['sha256']==h,'Different 50 degree reference '+name)
        sm=json.loads(member(z,rr,'penalty_summary.json'));term=json.loads(member(z,rr,'field/terminal.json'))
        ptr=json.loads(member(z,rr,'field/progress.json'));spec=json.loads(member(z,rr,'field/spectrum.json'))
        fields=raw_arrays(z,rr,'field/'+term['endpoint']);xo,do=fields['x'],fields['d']
        md=json.loads(fields['metadata'].item());ref=term['final'];op=ptr['model_contract']
        check(rr['job']==reference['job'] and rr['script_sha256']==reference['producer'] and sm['stage']==term['stage']=='complete' and
              sm['final']==ref==ptr['observed']==md['observed'] and op==sm['contract']==md['model_contract'] and
              term['origin']==ptr['origin']==md['origin'] and (term['origin']['index'],term['origin']['theta_deg'])==(10,50.) and
              raw(xo)==ref['x_sha256'] and raw(do)==ref['d_sha256'] and not np.any(do) and
              (xo.shape,do.shape)==((639,),(2,)) and term['endpoint_sha256']==ptr['state_sha256']==reference['members']['field/'+term['endpoint']] and
              spec['owner']==[raw(xo),raw(do),term['operator']] and len(spec['spectrum']['sorted_eigenvalues'])==633 and
              term['operator']==ref['operator_identity'] and ref['projected_inf']<=2e-5,'Different independent 50 degree field')
        RE={}
        for key,v in term['gradient_arrays'].items():
            item='field/'+v['path'];val=raw_arrays(z,rr,item)['values']
            check(v['npz_sha256']==reference['members'][item] and raw(val)==v['raw_sha256'],'Different reference derivative '+key)
            RE[key]=val
    rr,z=archive(q['native_cycle'],a.grid_dir/'native')
    with z:
        check(rr['outputs']['states.npz']['sha256']==registration['native_states_sha256'] and
              rr['outputs']['cycle.json']['sha256']==q['native_cycle_sha256'],'Different original history or alternate candidates')
        cycle=json.loads(member(z,rr,'cycle.json'))
        old=raw_arrays(z,rr,'states.npz')
        check(old['x'].shape==(145,627) and old['d'].shape==(145,2) and json.loads(old['metadata'].item())==cycle and
              np.array_equal(old['theta_deg'],[v['theta_deg'] for v in cycle['states']]),'Different physical native coordinates')
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.8,16,128,12,8,'fixed','free',10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==p['geometry']==q['source_geometry']==reg['physical_geometry'] and
          (cycle['states'][10]['direction'],cycle['states'][10]['theta_deg'])==('increasing',50.) and
          q['original_pad']==[48,1536] and q['target_pad']==[96,3072],'Different physical hand or shell operator')
    param.contact_radial,param.contact_angular,param.penalty=96,3072,256.
    model=cycle['model_source_sha256']
    mf=json.loads(DEFAULT.read_bytes())
    have(BASE/mf['frozen_model_manifest'],mf['frozen_model_manifest_sha256'])
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    for k,h in p['geometry'].items():have(a.cache/k,h)
    F=p['frame'];A,W=F['A_free'],F['W_free']
    end=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=end:raise TimeoutError('Saved chronological field or unfinished same-control candidate')
    with tempfile.TemporaryDirectory(prefix='q151-h080-natural-fixed-free-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_held_finger_vector_4f20805d import finger_vectors
        from q151_ritz import D
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory geometry or shell physics implementation')
        geom=Q151Geometry.from_cache(a.cache);sh=install(a.cache,a.grid_dir/'captured-native',p,geom)
        from contact_held_source_event_continuation_4f20805d import advance,registered_stability_events
        from contact_source_predict_correct_4f20805d import relax,source_comparison
        from contact_source_face_axes_4f20805d import peak_batch
        from contact_held_private_tile_transport_4f20805d import attach
        save(a.out/'captured_native_replay.json',sample_check(p,sh,q['parent']))
        actual=sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==1))[:,None])
        check(A.shape==(6,639) and W.shape==(639,633) and
              max(np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1e-7,'Different six upper controls')
        cp=Contact(sh,96,3072,param.radius)
        masses=[raw(b.weights) for b in cp.bands]
        check(masses==reg['fine_weights'] and raw(cp.rest_centers)==op['centers'] and masses==op['new_reference_weight_hashes'],
              'Different moving fingertip weights or two physical centers')
        def whitening(rows):
            check(rows.shape==A.shape and np.allclose(rows,actual,rtol=1e-12,atol=1e-12),'Different free fixture')
            return W
        sh.whitener=whitening
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        check(raw(A)==op['A'] and raw(W)==op['W'] and raw(F['H0'])==op['H0'] and op['penalty']==256.,'Different reference frame or penalty')
        near=ShellRule(None,'g5t512');near.bind_signed(xo,1000*ref['shell_J'],RE['shell_gradient'],{k:ref[k] for k in
                 ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
        separate=LoadedControl(sh,ex,cp,W,param,np.deg2rad(50.),sha256(json.dumps(op,sort_keys=True).encode()).hexdigest())
        _,g50,f50=separate.read(near,xo,do)
        ec,gc,gd,tau,st=cp.value(xo,separate.theta,do,param.penalty)
        close=lambda u,v:np.allclose(u,v,rtol=2e-7,atol=2e-8)
        check(near.traversals==0 and separate.allowed(f50) and separate.operator_identity==term['operator'] and
              all(close(v,RE[k]) for k,v in [('contact_gradient',gc),('contact_travel_gradient',gd),('projected_total',g50),('fixed_gap_travel',do)]) and
              all(close(f50[k],ref[k]) for k in ('projected_inf','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N')) and
              [f['active_nodes'] for f in st['fingers']]==[f['active_nodes'] for f in term['hand']['fingers']],
              'Current operator failed the independent 50 degree source replay')
        save(a.out/'independent_50_reference.json',dict(source=reference['receipt_sha256'],endpoint=term['endpoint_sha256'],actual=f50,
             shell_traversals=near.traversals,role='Independent control comparison at index 10'))
        model_id=dict(start='natural A',independent_reference=reference['receipt_sha256'],chart_source=q['parent']['receipt_sha256'],native_seed_source=q['native_cycle']['receipt_sha256'],
             original_source=rr['source_fields_sha256'],fixture='H080-fixed-free',A=raw(A),W=raw(W),H0=raw(F['H0']),
             source_rule='g5t512',centers=raw(cp.rest_centers),reference_weights=masses,pad=[96,3072,256.,1.],
             shape_dimension=639,allowed_shell=633,spring_coordinates=0,source_only_material_cache=True)
        identity=sha256(json.dumps(model_id,sort_keys=True).encode()).hexdigest()
        hist=History(a.out,model_id,a.registration_sha256)
        known={}
        material=a.out/'materials';material.mkdir(exist_ok=True)
        def event(row):
            with (a.out/'current_trials.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        fixed_samples={}
        def rule(order,nt,cap,frac):
            st=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if frac:fixed_samples[(order,nt)]=attach(st,a.grid_dir,frac*a.kernel_cache_mib,dict(model=identity,order=order,nt=nt),guard)
            return ShellRule(ShoulderMomentTangent(st,event),'g%dt%d'%(order,nt))
        high=rule(5,512,32,.8);low=None
        try:
            low=rule(3,256,16,.2)
            def bind(x):
                path=material/('saved_g5_'+raw(x)+'.npz')
                if not path.exists():return
                with np.load(path,allow_pickle=False) as f:gg=f['gradient'].copy();md=json.loads(f['metadata'].item())
                check(md['owner']==identity and md['x']==raw(x) and md['g']==raw(gg) and gg.shape==(639,),
                      'Different saved physical shell derivative')
                high.bind_signed(x,md['Nmm'],gg,md['material'])
            def keep_shell(x):
                u,gg,parts=high(x)
                ptr=save_gradient(material,x,u,gg,parts,identity)
                return dict(file=str(ptr.relative_to(a.out)),npz_sha256=digest(ptr),raw_sha256=raw(gg))
            def read_physics(i):
                if i%4 and str(i) not in registration['event_indices'] and i!=a.through_index:return
                x,d,row=hist.restore(i)
                dest=a.out/('physical_%03d.json'%i)
                if dest.exists():
                    prior=json.loads(dest.read_bytes());check(prior['endpoint']==row['endpoint'] and prior['model']==identity,
                          'Different same-state face/source read');return
                guard();bind(x)
                theta=np.deg2rad(row['theta_deg']);ctrl=LoadedControl(sh,ex,cp,W,param,theta,identity)
                current=ctrl.read(high,x,d)
                require(ctrl.allowed(current[2]) and ctrl.operator_identity==row['operator_identity'],'Different stored path field')
                stats=cp.value(x,theta,d,param.penalty)[4]
                axes={}
                if i>0:
                    for order,nt,cap in ((3,512,16),(5,256,32)):
                        alt=rule(order,nt,cap,0.)
                        try:
                            read=ctrl.read(alt,x,d)[2]
                            axes[alt.name]=dict(stationary=ctrl.allowed(read),projected_inf=read['projected_inf'],
                                                quantities=source_comparison(read,current[2]))
                        finally:alt.stream.close()
                measured=peak_batch(sh,[('path',i,stats,x,d)],48,512,guard)[0]
                forces=finger_vectors(cp,x,theta,d,param.penalty,stats,guard)
                save(dest,dict(index=i,theta=row['theta_deg'],model=identity,endpoint=row['endpoint'],source_axes=axes,
                               shell_gradient=keep_shell(x),face=measured,shape=ex.iso.evaluate(x,theta,stats),hand=forces,
                               actual=current[2],spectrum=row.get('selected_spectrum_classification')))
                if i==10:
                    save(a.out/'chronological_vs_independent_50.json',dict(index=10,path_endpoint=row['endpoint'],
                         independent_endpoint=term['endpoint_sha256'],path_x=raw(x),independent_x=raw(xo),fixed_d=raw(d),
                         coefficient_difference_inf=float(np.max(abs(x-xo))),both_fields_bit_identical=raw(x)==raw(xo) and raw(d)==raw(do),
                         scalar_comparison=source_comparison(current[2],ref),reference=ref,actual=current[2]))
            declared=np.zeros(639);travel=np.zeros(2)
            for i in range(a.through_index+1):
                guard()
                if str(i) in hist.doc['nodes']:
                    read_physics(i)
                    continue
                node_started=monotonic();theta_deg=float(old['theta_deg'][i])
                check(abs(theta_deg-(5*i if i<=72 else 5*(144-i)))<1e-10, 'Different loaded angular traversal')
                ctrl=LoadedControl(sh,ex,cp,W,param,np.deg2rad(theta_deg),identity)
                if i==0:
                    check(not np.any(declared) and not np.any(travel),'Changed natural-A start')
                    bind(declared);observed=ctrl.read(high,declared,travel)[2]
                    prior=(declared,travel,dict(endpoint='declared-natural-A-at-zero',theta_deg=0.,actual=observed))
                else:
                    prior=hist.restore(i-1);bind(prior[0])
                # Same-coordinate original candidates are used only when the chronological selector calls for one.
                alt=(np.r_[old['x'][i],np.zeros(12)],old['d'][i].copy(),dict(source=q['native_cycle']['receipt_sha256'],
                     index=i,x_sha256=raw(old['x'][i]),d_sha256=raw(old['d'][i]),kind='native same-control candidate'))
                def solve(pred,fine,x,d,record,deadline):
                    bind(x);start=ctrl.read(fine,x,d);log=[]
                    xx,dd,final=relax(ctrl,fine,fine,x,d,start,record,deadline,log)
                    mixed=ctrl.read(pred,xx,dd)[2]
                    return xx,dd,dict(initial_fine=start[2],final_fine=final[2],optimizations=log,
                        mixed_same_final_field=dict(stationary=ctrl.allowed(mixed),physics=source_comparison(mixed,final[2])))
                ctrl.solve_candidate=solve
                def record(idx,name,sx,sd,x,d,ob):
                    if ob['source_rule']=='g5t512':keep_shell(x)
                    hist.record(idx,name,sx,sd,x,d,ob)
                    live={v['x_sha256'] for v in hist.doc['candidates'].values()}
                    for old_file in material.glob('saved_g5_*.npz'):
                        if old_file.stem.removeprefix('saved_g5_') not in live:old_file.unlink()
                saved=hist.candidates(i)
                for cx,cd,entry in saved.values():bind(cx)
                x,d,row=advance(ctrl,low,high,prior,alt,theta_deg,i,[],known,record,guard,restored=saved,finish=hist.finish,
                      stability_events=registered_stability_events(registration['event_indices']),gradient_trials=8)
                event(dict(node=i,accepted_source=bool(row['stationary_on_fine_rule']),wall_elapsed_s=monotonic()-node_started))
                if not row['stationary_on_fine_rule']:
                    save(a.out/'unresolved.json',row);return 2
                keep_shell(x);hist.node(row);read_physics(i)
            save(a.out/'prefix_complete.json',dict(through=a.through_index,accepted_indices=sorted(map(int,hist.doc['nodes'])),
                 origin='natural A with both finger travels fixed zero',actual_end=hist.restore(a.through_index)[2],
                 phase_work_scope='F15 plus twelve normalized intermediate angular directions; adjacent space, loading-angle increment and releases are separate.',
                 independent_50_reference=reference['receipt_sha256'],release_candidates=[i for i in [0,72,144] if i<=a.through_index],
                 scope='The 50-degree reference is compared only after its chronological step has been accepted.'))
            return 0
        finally:
            high.stream.close()
            if low is not None:low.stream.close()
            save(a.out/'fixed_geometry_cache.json',{'g%dt%d'%k:v for k,v in fixed_samples.items()})


def main(a):
    require(digest(a.registration)==a.registration_sha256,'Different physical history registration')
    reg=json.loads(a.registration.read_bytes())
    base=BASE/reg['pad_profile']
    require(digest(base)==reg['pad_profile_sha256'] and digest(Path(profiles.__file__))==
            reg['implementations'][Path(profiles.__file__).name],'Different actual fingertip runtime')
    profile=json.loads(base.read_bytes())
    if a.stage=='probe':return profiles.probe(a,profile)
    if a.stage=='execute':return execute(a,reg,profile)
    for name,overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                           ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                           ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):env[key]='1'
        argv=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        rc=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if rc not in (0,3):return rc
        if rc==0:return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No matching originally measured fingertip weights')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('registration','cache','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=7500.)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select');parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Provide the resume path and SHA together')
    try:sys.exit(main(a))
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True)
        publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-5200:]))
        raise
