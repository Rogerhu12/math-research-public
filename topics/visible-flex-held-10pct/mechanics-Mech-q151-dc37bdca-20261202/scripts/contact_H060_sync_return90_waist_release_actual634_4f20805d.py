"""Open both waist pads from the actual H060 synchronous return-90 equilibrium while retaining both polar yaw controls."""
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


from contact_H060_soft_sync_return90_fine_pads_and_halfturn_4f20805d import endpoint


def restore(a,q):
    if a.resume is None:return
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    profiles.require(profiles.digest(Path(a.resume))==a.resume_sha256,'Different release checkpoint registration')
    reg=json.loads(a.resume.read_bytes());rr,pack=branch_archive(reg,a.grid_dir/'resume')
    with pack as z:
        report=json.loads(member(z,rr,'releases.json'))
        profiles.require(rr['script_sha256']==report['producer']==profiles.digest(Path(__file__))
                and report['plan']==a.registration_sha256 and report['parent']==q['endpoint_sha256'],
                'Different independent release owner')
        for name in rr['outputs']:
            f=Path(name)
            if f.parts[:2] != ('release_source','126-waist') or f.suffix not in ('.npz','.json'):
                continue
            profiles.require(not f.is_absolute() and '..' not in f.parts,'Invalid release checkpoint path')
            file=a.out/f;file.parent.mkdir(exist_ok=True,parents=True);file.write_bytes(member(z,rr,name))


def execute(a,q):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
    import contact_sync_budget_captured_state_4f20805d as captured
    from contact_source_path_inputs_4f20805d import archive,member
    from contact_resume_4f20805d import freeze
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a,q)
    for k,h in q['implementations'].items():
        check(digest(BASE/'scripts'/k)==h,'Different released-hand operator '+k)
    pairpath=BASE/q['pair_registration']
    check(digest(pairpath)==q['pair_registration_sha256'],'Different source of the actual two-fixture comparison')
    pair=json.loads(pairpath.read_bytes())
    capturepath=BASE/pair['synchronous_solver_registration']
    check(digest(capturepath)==pair['synchronous_solver_registration_sha256'],'Different synchronous material source')
    capturereg=json.loads(capturepath.read_bytes())
    data=captured.read(capturereg,a.grid_dir/'own_sync_84')
    old=endpoint(q['held'],a.grid_dir/'actual_sync_fine',(126,90.,'decreasing',634))
    x,d,term,arrays=old['x'],old['d'],old['term'],old['gradients']
    c=old['contract'];A,W=data['frame']['A_sync'],data['frame']['W_sync']
    check(A.shape==(7,639) and W.shape==(639,632) and c['A']==raw(A) and c['W']==raw(W)
          and c['H0']==raw(data['frame']['H0']) and c['source']=='g5t512' and c['gap']=='compliant' and c['end']=='sync'
          and c['pad']==[96,3072] and c['spring_k']==1. and c['penalty']==128. and c['index']==126
          and c['theta_deg']==90. and c['material_source']==pair['physical_geometry']==data['geometry']
          and c['sync_parent']==pair['sync_coarse'] and c['sync_material_capture']==pair['synchronous_material_capture_sha256']
          ==capturereg['anchor']['members']['captured_native/capture.json'] and c['weights']==q['fine_weights']
          and c['centers']==pair['centers_sha256'] and term['endpoint_sha256']==q['endpoint_sha256']
          and term['spectrum_head']['classification']=='resolved_positive','Different held field or fine-pad owner')
    initial_g=np.r_[W.T@(arrays['shell_gradient']+arrays['contact_gradient']),
                    arrays['contact_travel_gradient']+arrays['spring_gradient']]
    check(np.allclose(initial_g,arrays['projected_total'],rtol=1.e-7,atol=2.e-8)
          and np.array_equal(d,arrays['spring_gradient']) and
          abs(float(np.max(abs(initial_g)))-term['final']['projected_inf'])<2.e-8 and
          np.allclose(-arrays['contact_travel_gradient'],term['final']['finger_N'],rtol=1.e-9,atol=2.e-9),
          'Different complete held shell or finger force at release')
    receipt=dict(producer=digest(__file__),plan=a.registration_sha256,parent=term['endpoint_sha256'],held=q['held'],
                 held_operator=term['final']['operator_identity'],held_spectrum=term['spectrum_head'],releases={},
                 held_source=term['final'],held_gradient_replay_inf=float(np.max(abs(initial_g-arrays['projected_total']))),
                 scope='Waist release from the measured fine-pad return-90 synchronous state with seven polar constraints retained.')
    def publish():save(a.out/'releases.json',receipt)
    publish()
    rr,pack=archive(pair['sync_native'],a.grid_dir/'native')
    with pack as z:
        check(rr['outputs']['cycle.json']['sha256']==pair['sync_native_cycle_sha256'],'Different original synchronous fixture')
        cy=json.loads(member(z,rr,'cycle.json'))
    p=argparse.Namespace(**cy['parameters']);model=cy['model_source_sha256']
    check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.penalty,p.gtol)==
          (.6,16,128,12,8,'compliant','sync',1.,10.,128.,2.e-5) and
          (cy['states'][126]['direction'],cy['states'][126]['theta_deg'])==('decreasing',90.) and
          rr['source_fields_sha256']==data['geometry'] and all(digest(a.cache/k)==h for k,h in data['geometry'].items()),
          'Different original shell or constraints')
    reg=json.loads(DEFAULT.read_bytes());mf=BASE/reg['frozen_model_manifest']
    check(digest(mf)==reg['frozen_model_manifest_sha256'],'Different original shell registration')
    deadline=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=deadline:raise TimeoutError('The actual released gradient and each accepted descent are retained')
    with tempfile.TemporaryDirectory(prefix='q151-sync90-release-waist-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        root,_=freeze(Path(tmp),json.loads(mf.read_bytes()));sys.path.insert(0,str(root))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(root,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different executed mechanics')
        from contact_held_private_tile_transport_4f20805d import attach
        geom=Q151Geometry.from_cache(a.cache)
        fine=captured.install(a.cache,a.grid_dir/'sync_native',data,geom)
        top,lower=[fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==side))[:,None]) for side in (1,-1)]
        actual_rows=np.vstack((top,lower[-1]))
        check(np.max(np.linalg.norm(actual_rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
              np.max(abs((actual_rows/np.linalg.norm(actual_rows,axis=1)[:,None])@W))<1.e-7,'Different seven polar rows')
        def whitener(rows):
            if rows.shape==A.shape:
                check(np.allclose(rows,actual_rows,rtol=1.e-12,atol=1.e-12),'Different actual seven controls')
                return W
            check(rows.shape==top.shape and np.array_equal(rows,top),'Different upper six rows')
            return None
        fine.whitener=whitener
        try:ex=Experiment(fine,None,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None;ex.source_face_grid=(48,512)
        theta=np.deg2rad(90.)
        cp=None  # The released waist has no contact, no finger travel and no spring energy.
        caches={}
        def event(row):
            with (a.out/'tangent.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        def rule(order,nt,cap,fraction):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:
                caches['g%dt%d'%(order,nt)]=attach(st,a.grid_dir,fraction*a.kernel_cache_mib,dict(frame=c['W'],order=order,nt=nt,capture=c['sync_material_capture']),guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,.68)
        low=None
        try:
            high.stream=ShoulderMomentTangent(high.stream,event)
            low=rule(3,256,16,.32)
            low.stream=ShoulderMomentTangent(low.stream,event)
            from contact_source_releases_measured_4f20805d import sample_parent
            from contact_source_release_measured_control_4f20805d import ReleaseControl
            ob=term['final']
            parts={k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            def bind():high.bind_signed(x,1000*ob['shell_J'],arrays['shell_gradient'],parts)
            bind()
            check(ob['proper_pose'] and ob['constraint_residual']<1.e-7 and ob['projected_inf']<=p.gtol,
                  'Unaccepted held parent')
            parent=dict(theta_deg=90.,actual=ob,stationary_on_fine_rule=True,endpoint=term['endpoint_sha256'])
            identity=dict(held_operator=ob['operator_identity'],frame=c['W'],A=c['A'],H0=c['H0'],parent=parent['endpoint'],
                          geometry=data['geometry'],rule='g5t512',model=model)
            def held_parent(index):
                check(index==126,'Different measured chronological parent')
                return x.copy(),d.copy(),parent
            history=SimpleNamespace(out=a.out,restore=held_parent)
            def probe(axis):
                return rule(*{'radial_probe':(3,512,16,0),'angular_probe':(5,256,32,0)}[axis])
            ctrl=ReleaseControl(fine,ex,cp,p,theta,identity,'waist',W,A)
            extra=ctrl.initial(d)
            en,grad,row=ctrl.read(high,x,extra)
            receipt['releases']['waist']=dict(stage='actual parent immediately after release',allowed_dimension=len(grad),
                initial=row,initial_extra=extra.tolist(),upper_gauge_rows=6,lower_yaw_rows=1,operator=ctrl.operator_identity)
            check(len(grad)==632 and extra.shape==(0,) and row['contact_J']==0. and row['finger_J']==0. and
                  np.allclose(grad,W.T@arrays['shell_gradient'],rtol=1.e-12,atol=1.e-10) and high.traversals==0,
                  'Different immediate seven-row unloading gradient or nonzero finger force')
            publish()
            guard();bind()
            s=sample_parent(history,126,'waist',fine,ex,cp,p,identity,low,high,probe,guard)
            entry=receipt['releases']['waist']
            entry.update(stage=s['stage'],complete=bool(s.get('complete')))
            folder=a.out/'release_source'/'126-waist'
            entry['progress_sha256']=digest(folder/'progress.json')
            if entry['complete']:
                last=s['attempts'][s['chosen']]
                for key in ('state','lowest_mode'):
                    f=Path(last[key])
                    check(f.name==last[key] and f.suffix=='.npz' and digest(folder/f)==f.stem,'Different release endpoint or mode')
                with np.load(folder/last['state'],allow_pickle=False) as ep:
                    zz,ee=ep['x'],ep['extra']
                    check(zz.shape==(639,) and ee.shape==(0,) and raw(zz)==s['observed']['x_sha256'] and
                          raw(ee)==s['observed']['extra_sha256'],'Different actual released coordinates')
                with np.load(folder/last['lowest_mode'],allow_pickle=False) as ep:
                    v=ep['mode']
                    check(v.shape==(632,) and abs(np.linalg.norm(v)-1.)<1e-8,'Incomplete released spectrum')
                entry.update(final=s['observed'],stationary=s['stationary'],spectrum_classification=s['spectrum_classification'],
                    lowest=last['spectrum']['smallest'],shape=s['shape'],face_peaks=s['fine_faces'],grid=s['face_grid'],
                    source_axes=s['source_axes'],endpoint=last['state'],lowest_mode=last['lowest_mode'],
                    retained_lower_yaw=True)
            publish()
            return 0 if entry['complete'] else 2
        finally:
            high.stream.close()
            if low is not None:low.stream.close()
            save(a.out/'sample_cache.json',caches)


def run(a):
    profiles.require(profiles.digest(a.registration)==a.registration_sha256,'Different registered release')
    registration=json.loads(a.registration.read_bytes())
    if a.execute:
        return execute(a,registration)
    environment=os.environ.copy()
    environment['OPENBLAS_CORETYPE']='Zen'
    environment['NPY_DISABLE_CPU_FEATURES']=profiles.DISABLE_AVX512
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
        environment[name]='1'
    return subprocess.run([sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--execute'],env=environment).returncode


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--resume-sha256')
    parser.add_argument('--execute',action='store_true')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Supply both resume arguments')
    try:
        raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        profiles.publish(a.out/'failure.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4400:]))
        raise
