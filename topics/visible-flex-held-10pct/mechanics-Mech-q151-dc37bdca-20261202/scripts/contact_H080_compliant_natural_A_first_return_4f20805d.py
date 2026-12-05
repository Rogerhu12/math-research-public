"""Follow either compliant H080 fixture from the undeformed natural shell through its first return."""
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
        require(rr['script_sha256']==digest(Path(__file__)) and pointer['request_sha256']==a.registration_sha256 and
                rr['outputs']['source_path_progress.json']['sha256']==reg['pointer_sha256'],'Different path or accepted candidate')
        paths={'source_path_progress.json'}
        for row in pointer['candidates'].values():
            paths.add('path_objects/'+row['state'])
            if row.get('entry'):paths.add('path_objects/'+row['entry'])
        for row in pointer['nodes'].values():
            for key in ('summary','detail'):paths.add('path_objects/'+row[key])
        for name in rr['outputs']:
            f=Path(name)
            if (f.parts[0]=='materials' and f.suffix=='.npz') or name.startswith(('source_step_','physical_','node_time_')) and f.suffix=='.json':
                paths.add(name)
        for name in paths:
            f=Path(name)
            require(not f.is_absolute() and '..' not in f.parts,'Invalid history member')
            dest=a.out/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(member(z,rr,name))


def execute(a,registration,reg):
    import numpy as np
    from hashlib import sha256
    from contact_F15_30deg_fine_4f20805d import DEFAULT,check,raw,save
    from contact_H080_fixed_free50_phase_parent_4f20805d import parent,install
    from contact_H080_soft_sync45_measured_phase_continue_4f20805d import source
    from contact_resume_4f20805d import freeze
    from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
    from contact_source_path_history_4f20805d import History
    end_mode=registration['end']
    check(end_mode in ('free','sync'),'Unknown polar fixture')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    chart_file=BASE/registration['chart_plan']
    check(digest(chart_file)==registration['chart_plan_sha256'],'Different H080 material and upper-pole reference')
    chart=json.loads(chart_file.read_bytes())
    for name,h in {**chart['implementations'],**registration['implementations']}.items():
        check(digest(BASE/'scripts'/name)==h,'Different source implementation '+name)
    if end_mode=='sync':
        p=source(chart,a.grid_dir/'synchronous_frame')
        chart_source=chart['source']
    else:
        p=parent(chart['parent'],chart['geometry_capture'],a.grid_dir/'free_frame')
        chart_source=chart['parent']
    native=registration['native_cycle']
    rr,z=archive(native,a.grid_dir/'compliant_native')
    with z:
        check(rr['outputs']['states.npz']['sha256']==registration['native_states_sha256'] and
              rr['outputs']['cycle.json']['sha256']==registration['native_cycle_sha256'],'Different compliant history')
        cycle=json.loads(member(z,rr,'cycle.json'))
        old=raw_arrays(z,rr,'states.npz')
        check(old['x'].shape==(145,627) and old['d'].shape==(145,2) and json.loads(old['metadata'].item())==cycle and
              np.array_equal(old['theta_deg'],[v['theta_deg'] for v in cycle['states']]),'Different original body and travel array')
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.8,16,128,12,8,'compliant',end_mode,10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==p['geometry']==reg['physical_geometry'],'Different shell, polar controls or finger stiffness')
    param.contact_radial,param.contact_angular=96,3072
    model=cycle['model_source_sha256']
    mf=json.loads(DEFAULT.read_bytes())
    check(digest(BASE/mf['frozen_model_manifest'])==mf['frozen_model_manifest_sha256'],'Different frozen model')
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    for key,h in p['geometry'].items():check(digest(a.cache/key)==h,'Different original geometry '+key)
    F=p['frame'];A,W=F['A_'+end_mode],F['W_'+end_mode]
    dof=W.shape[1]+2
    check(all(raw(F[k])==h for k,h in registration['frame_arrays'].items()) and
          dof==(635 if end_mode=='free' else 634),'Different complete physical frame')
    end=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=end:raise TimeoutError('Saved chronological field or unfinished same-control candidate')
    with tempfile.TemporaryDirectory(prefix='q151-h080-compliant-path-') as tmp:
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
        from contact_source_predict_correct_4f20805d import source_comparison
        from contact_H080_compliant_current_path_Newton_4f20805d import correct
        from contact_source_face_axes_4f20805d import peak_batch
        from contact_held_private_tile_transport_4f20805d import attach
        top,bottom=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==side))[:,None]) for side in (1,-1)]
        actual=top if end_mode=='free' else np.vstack((top,bottom[-1]))
        check(A.shape==actual.shape and W.shape==(639,639-len(actual)) and
              max(np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and
              np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W))<1e-7,'Different actual polar constraints')
        def whitening(rows):
            if end_mode=='sync' and rows.shape==top.shape:
                check(np.allclose(rows,top,rtol=1e-12,atol=1e-12),'Different unused release gauge')
                return None
            check(rows.shape==actual.shape and np.allclose(rows,actual,rtol=1e-12,atol=1e-12),'Different loaded constraints')
            return W
        from q151_ritz import L
        from contact_waist_4f20805d import SIGNS,skin
        report=dict(frame_sha256=registration['frame_arrays'],fixture=end_mode,
                    native=registration['native_states_sha256'],profile=a.profile,grids={})
        def check_bands(contact,nr,nt,foreign):
            import numpy as np
            qc,wr,u=profiles.pad_nodes(nr,nt,L)
            g=p['arrays']
            limit=min(L,np.ceil(.30*sh.grid.nr/L)*L/sh.grid.nr)
            keep=~((g['grid_dq']<0)&(g['grid_q']<limit))
            actual=[raw(b.weights) for b in contact.bands]
            expected=[raw(g['weights']*keep[:,None])]
            eq=sh._geom.jets('shoulder',np.array([0.]),np.array([np.pi/2,3*np.pi/2]),side=1)
            skin0=skin(np.asarray(eq)*(sh.scale*150/sh._geom.height),-1,sh.h)[0][0].copy()
            skin0[:,1]+=SIGNS*param.radius
            for side in (1,-1):
                for first in range(0,nt,256):
                    guard()
                    b=contact.bands[len(expected)]
                    ua=u[first:first+256]
                    check(np.array_equal(b.q,qc) and np.array_equal(b.u,ua) and np.all(b.side==side) and
                          np.all(b.sign==-side),'Different material nodes or outward normal in the soft/sync quadrature')
                    ref=np.asarray(sh._geom.jets('shoulder',qc,ua,side=side))*(sh.scale*150/sh._geom.height)
                    check(np.array_equal(ref[:3],b.ref),'Different actual native surface or tangents on this finger band')
                    expected.append(raw(np.linalg.norm(np.cross(ref[1],ref[2]),axis=-1)*wr[:,None]*(2*np.pi/nt)))
            check(len(actual)==len(expected)==len(foreign),'Different number of material bands')
            report['grids'][str(nr)]=dict(current=actual,independent=expected,
                    different_from_other_fixture=[j for j,(h,k) in enumerate(zip(actual,foreign)) if h!=k],
                    centers=contact.rest_centers.tolist(),centers_sha256=raw(contact.rest_centers),
                    direct_centers_sha256=raw(skin0),reference_geometry_fixture='H080 fixed fingers; independent direct geometry determines these compliant bands')
            save(a.out/'compliant_fingertip_quadrature.json',report)
            check(actual==expected and np.array_equal(contact.rest_centers,skin0),
                  'Current compliant weights or centers disagree with their own geometry')
            return actual
        cp=Contact(sh,96,3072,param.radius)
        masses=check_bands(cp,96,3072,reg['fine_weights'])
        sh.whitener=whitening
        try:ex=Experiment(sh,cp,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W if end_mode=='free' else None
        model_id=dict(start='canonical natural A at zero, two unloaded finger springs',native_seed_source=native['receipt_sha256'],
             chart_source=chart_source['receipt_sha256'],material_capture=chart['geometry_capture']['members']['captured_native/capture.json'],
             original_source=p['geometry'],fixture='H080-compliant-'+end_mode,A=raw(A),W=raw(W),H0=raw(F['H0']),
             source_rule='g5t512',centers=raw(cp.rest_centers),reference_weights=masses,pad=[96,3072,128.,1.],
             allowed_shell=W.shape[1],shape_dimension=639,spring_coordinates=2)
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
            declared=np.zeros(639);travel=np.zeros(2)
            for i in range(a.through_index+1):
                guard()
                if str(i) in hist.doc['nodes']:
                    read_physics(i)
                    continue
                started=monotonic();theta_deg=float(old['theta_deg'][i])
                check(abs(theta_deg-(5*i if i<=72 else 5*(144-i)))<1e-10, 'Different loaded angular traversal')
                ctrl=LoadedControl(sh,ex,cp,W,param,np.deg2rad(theta_deg),identity)
                if i==0:
                    check(not np.any(declared) and not np.any(travel),'Different natural-A initial field')
                    bind(declared);observed=ctrl.read(high,declared,travel)[2]
                    prior=(declared,travel,dict(endpoint='declared-natural-A-at-zero',theta_deg=0.,actual=observed))
                else:
                    prior=hist.restore(i-1);bind(prior[0])
                # Same-coordinate original candidates are used only when the chronological selector calls for one.
                alt=(np.r_[old['x'][i],np.zeros(12)],old['d'][i].copy(),dict(source=native['receipt_sha256'],
                     index=i,x_sha256=raw(old['x'][i]),d_sha256=raw(old['d'][i]),kind='native same-control candidate'))
                def solve(pred,fine,x,d,record,deadline):
                    bind(x);start=ctrl.read(fine,x,d);log=[]
                    def note(row):
                        event(dict(path_index=i,**row));log.append({k:row[k] for k in ('kind','iteration','elapsed_s') if k in row})
                    xx,dd,final=correct(ctrl,fine,x,d,start,record,note,deadline)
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
                if not row['stationary_on_fine_rule']:
                    save(a.out/'unresolved.json',row);return 2
                keep_shell(x);hist.node(row);loaded_seconds=monotonic()-started
                read_physics(i)
                save(a.out/('node_time_%03d.json'%i),dict(index=i,theta_deg=theta_deg,accepted_x=raw(x),accepted_d=raw(d),
                     chronological_solve_seconds_this_attempt=loaded_seconds,readback_seconds=monotonic()-started-loaded_seconds,
                     resumed_candidates=sorted(saved),selected_seed=row['selected_seed'],allowed_coordinates=dof))
            if a.through_index==144:
                final_x,final_d,accepted=hist.restore(144)
                measured=json.loads((a.out/'physical_144.json').read_bytes())
                check(accepted['endpoint']==measured['endpoint'] and accepted['actual']['x_sha256']==raw(final_x)
                      and accepted['actual']['d_sha256']==raw(final_d),'Different true return field for release')
                save(a.out/'release_parent_144.json',dict(model=identity,endpoint=accepted['endpoint'],
                     x=raw(final_x),d=raw(final_d),shell_gradient=measured['shell_gradient'],held=accepted['actual'],
                     held_control_rows=raw(A),count=len(A),allowed=dof,source='g5t512',
                     status='actual held field registered for independent waist and polar releases'))
            save(a.out/'prefix_complete.json',dict(through=a.through_index,accepted_indices=sorted(map(int,hist.doc['nodes'])),
                 origin='natural A at zero and two unloaded finger springs',actual_end=hist.restore(a.through_index)[2],
                 phase_work_scope='F15 plus twelve normalized intermediate angular directions; adjacent space, loading-angle increment and releases are separate.',
                 native_scope='Original fields supply same-control candidates through the chronological selector. The first return is registered separately for each hand release.'))
            return 0
        finally:
            high.stream.close()
            if low is not None:low.stream.close()
            save(a.out/'fixed_geometry_cache.json',{'g%dt%d'%key:stats for key,stats in fixed_samples.items()})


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
