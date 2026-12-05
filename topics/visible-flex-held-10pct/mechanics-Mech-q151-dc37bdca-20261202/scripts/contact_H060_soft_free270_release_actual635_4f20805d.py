"""Release each hand from the measured 0.6 mm compliant/free 270-degree fine-pad equilibrium."""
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


def restore(a,q):
    if a.resume is None:return
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    profiles.require(profiles.digest(a.resume)==a.resume_sha256,'Different release checkpoint registration')
    reg=json.loads(a.resume.read_bytes());rr,pack=branch_archive(reg,a.grid_dir/'resume')
    with pack as z:
        report=json.loads(member(z,rr,'releases.json'))
        profiles.require(rr['script_sha256']==report['producer']==profiles.digest(Path(__file__))
                and report['plan']==a.registration_sha256 and report['parent']==q['endpoint_sha256'],
                'Different independent release owner')
        for name in rr['outputs']:
            f=Path(name)
            if f.parts[:2] not in (('release_source','054-waist'),('release_source','054-polar')) or f.suffix not in ('.npz','.json'):
                continue
            profiles.require(not f.is_absolute() and '..' not in f.parts,'Invalid release checkpoint path')
            file=a.out/f;file.parent.mkdir(exist_ok=True,parents=True);file.write_bytes(member(z,rr,name))


def execute(a,q):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
    from contact_H060_captured_phase_free_parent_4f20805d import parent as geometry_parent,install,sample_check
    from contact_source_path_inputs_4f20805d import archive,member
    from contact_resume_4f20805d import freeze
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a,q)
    parent_file=BASE/q['shell_and_fixture']
    check(digest(parent_file)==q['shell_and_fixture_sha256'],'Different 270-degree phase and geometry source')
    hq=json.loads(parent_file.read_bytes())
    for k,h in {**hq['implementations'],**q['implementations']}.items():
        check(digest(BASE/'scripts'/k)==h,'Different release or material source '+k)
    data=geometry_parent(hq['parent'],a.grid_dir/'captured_parent')
    old=endpoint(q['held'],a.grid_dir/'actual_fine_held',(54,270.,'increasing',635))
    x,d,term,arrays=old['x'],old['d'],old['term'],old['gradients'];c=old['contract']
    check(term['endpoint_sha256']==q['endpoint_sha256'] and term['spectrum_head']['classification']=='resolved_positive'
          and c['A']==raw(data['frame']['A_free']) and c['W']==raw(data['frame']['W_free'])
          and c['H0']==raw(data['frame']['H0']) and c['parent']==hq['parent']
          and c['penalty']==128. and c['spring_k']==1. and (c['contact_radial'],c['contact_angular'])==(96,3072)
          and c['new_reference_weight_hashes']==q['fine_weights'] and c['old_reference_weight_hashes']==q['old_weights']
          and data['geometry']==q['physical_geometry'],'Different fine-pad source, frame, springs or held endpoint')
    receipt=dict(producer=digest(__file__),plan=a.registration_sha256,parent=term['endpoint_sha256'],held=q['held'],
                 held_operator=term['final']['operator_identity'],held_spectrum=term['spectrum_head'],releases={},
                 scope='Independent releases from the measured 270-degree held state. A chronological high-order arrival at this angle is a separate calculation.')
    def publish():save(a.out/'releases.json',receipt)
    publish()
    rr,pack=archive(hq['native_cycle'],a.grid_dir/'native')
    with pack as z:
        check(rr['outputs']['cycle.json']['sha256']==hq['native_cycle_sha256'],'Different original hand')
        cy=json.loads(member(z,rr,'cycle.json'))
    p=argparse.Namespace(**cy['parameters']);model=cy['model_source_sha256']
    check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
          (.6,16,128,12,8,'compliant','free',1.,10.,48,1536,128.,2.e-5) and rr['source_fields_sha256']==data['geometry']
          and all(digest(a.cache/k)==h for k,h in data['geometry'].items()),'Different canonical shell or original hand')
    reg=json.loads(DEFAULT.read_bytes());mf=BASE/reg['frozen_model_manifest']
    check(digest(mf)==reg['frozen_model_manifest_sha256'],'Different original shell registration')
    deadline=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=deadline:raise TimeoutError('Both immediate releases and each accepted descent are retained')
    with tempfile.TemporaryDirectory(prefix='q151-actual-soft-free270-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        root,_=freeze(Path(tmp),json.loads(mf.read_bytes()));sys.path.insert(0,str(root))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(root,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different executed mechanics')
        from contact_held_private_tile_transport_4f20805d import attach
        geom=Q151Geometry.from_cache(a.cache);fine=install(a.cache,a.grid_dir/'captured',data,geom)
        save(a.out/'captured_native_replay.json',sample_check(data,fine,hq['parent']))
        A,W=data['frame']['A_free'],data['frame']['W_free']
        top=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
        check(np.max(np.linalg.norm(A-top,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and W.shape==(639,633)
              and np.max(abs((top/np.linalg.norm(top,axis=1)[:,None])@W))<1.e-7,'Different six upper posture rows')
        def whitener(rows):
            check(rows.shape==A.shape and np.allclose(rows,top,rtol=1e-12,atol=1e-12),'Different upper posture')
            return W
        coarse=Contact(fine,48,1536,10.)
        check(raw(coarse.rest_centers)==c['centers'] and [raw(b.weights) for b in coarse.bands]==q['old_weights'],
              'Different original fingertip quadrature')
        del coarse
        cp=Contact(fine,96,3072,10.)
        check(raw(cp.rest_centers)==c['centers'] and [raw(b.weights) for b in cp.bands]==q['fine_weights'],
              'Different fine fingertip centers or band weights')
        fine.whitener=whitener
        try:ex=Experiment(fine,cp,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W;ex.source_face_grid=(48,512)
        theta=np.deg2rad(270.)
        held=LoadedControl(fine,ex,cp,W,p,theta,sha256(json.dumps(c,sort_keys=True).encode()).hexdigest())
        caches={}
        def event(row):
            with (a.out/'tangent.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        def rule(order,nt,cap,fraction):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:
                caches['g%dt%d'%(order,nt)]=attach(st,a.grid_dir,fraction*a.kernel_cache_mib,dict(frame=c['W'],order=order,nt=nt,capture=hq['parent']['members']['captured_native/capture.json']),guard)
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
            _,g,measured=held.read(high,x,d)
            hand=cp.value(x,theta,d,p.penalty)
            check(held.operator_identity==ob['operator_identity'] and held.allowed(measured) and high.traversals==0 and
                  np.allclose(g,arrays['projected_total'],rtol=1e-7,atol=2e-8) and
                  np.allclose(hand[1],arrays['contact_gradient'],rtol=1e-7,atol=2e-8) and
                  np.allclose(hand[2],arrays['contact_travel_gradient'],rtol=1e-7,atol=2e-8) and
                  np.array_equal(p.finger_stiffness*d,arrays['spring_gradient']) and
                  all(abs(measured[k]-ob[k])<2e-9 for k in ('total_potential_J','contact_J','finger_J','upper_drive_torque_Nm','lower_drive_torque_Nm')),
                  'Different held field, finger reactions or shell work preceding the two unloadings')
            parent=dict(theta_deg=270.,actual=measured,stationary_on_fine_rule=True,endpoint=term['endpoint_sha256'])
            identity=dict(held_operator=held.operator_identity,frame=c['W'],A=c['A'],H0=c['H0'],parent=parent['endpoint'],
                          geometry=data['geometry'],rule='g5t512',model=model)
            def held_parent(index):
                check(index==54,'Different measured 270-degree history')
                return x.copy(),d.copy(),parent
            history=SimpleNamespace(out=a.out,restore=held_parent)
            def probe(axis):
                return rule(*{'radial_probe':(3,512,16,0),'angular_probe':(5,256,32,0)}[axis])
            for kind,cols,rows in [('waist',W,A),('polar',W,A)]:
                ctrl=ReleaseControl(fine,ex,cp,p,theta,identity,kind,cols,rows)
                extra=ctrl.initial(d)
                en,grad,row=ctrl.read(high,x,extra)
                receipt['releases'][kind]=dict(stage='actual parent immediately after release',allowed_dimension=len(grad),
                    initial=row,initial_extra=extra.tolist(),shape_gauge_rows=len(rows),operator=ctrl.operator_identity)
            check(high.traversals==0,'Repeated the held parent shell integral')
            publish()
            for kind,dim in (('waist',633),('polar',641)):
                guard();bind()
                s=sample_parent(history,54,kind,fine,ex,cp,p,identity,low,high,probe,guard)
                entry=receipt['releases'][kind]
                entry.update(stage=s['stage'],complete=bool(s.get('complete')))
                folder=a.out/'release_source'/('054-'+kind)
                entry['progress_sha256']=digest(folder/'progress.json')
                if entry['complete']:
                    last=s['attempts'][s['chosen']]
                    for key in ('state','lowest_mode'):
                        f=Path(last[key])
                        check(f.name==last[key] and f.suffix=='.npz' and digest(folder/f)==f.stem,'Different release endpoint or mode')
                    with np.load(folder/last['state'],allow_pickle=False) as ep:
                        zz,ee=ep['x'],ep['extra']
                        check(zz.shape==(639,) and ee.shape==((0,) if kind=='waist' else (8,)) and raw(zz)==s['observed']['x_sha256'] and
                              raw(ee)==s['observed']['extra_sha256'],'Different actual released coordinates')
                    with np.load(folder/last['lowest_mode'],allow_pickle=False) as ep:
                        v=ep['mode']
                        check(v.shape==(dim,) and abs(np.linalg.norm(v)-1.)<1e-8,'Incomplete released spectrum')
                    entry.update(final=s['observed'],stationary=s['stationary'],spectrum_classification=s['spectrum_classification'],
                        lowest=last['spectrum']['smallest'],shape=s['shape'],face_peaks=s['fine_faces'],grid=s['face_grid'],
                        source_axes=s['source_axes'],endpoint=last['state'],lowest_mode=last['lowest_mode'],
                        pose_orbit=last['spectrum'].get('two_sphere_axis_orbit'))
                publish()
            return 0 if all(v['complete'] for v in receipt['releases'].values()) else 2
        finally:
            high.stream.close()
            if low is not None:low.stream.close()
            save(a.out/'sample_cache.json',caches)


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
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):parser.error('Supply both release resume arguments')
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
