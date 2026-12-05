"""Release each hand independently from the actual H080 synchronous 45-degree, 634-coordinate held parent."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
from time import monotonic
import traceback
from types import SimpleNamespace

for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from scipy.linalg import null_space
from contact_H080_soft_sync45_measured_phase_continue_4f20805d import source
from contact_H080_fixed_free50_phase_parent_4f20805d import install
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def receive(q, data, work):
    p=q['held']
    rr,pack=branch_archive(p,work)
    with pack as z:
        for name,h in p['members'].items():
            check(rr['outputs'][name]['sha256']==h,'Different held member '+name)
        def doc(name):
            return json.loads(member(z,rr,name))
        s=doc('pre_release_progress.json')
        t=doc('field/terminal.json')
        ptr=doc('field/progress.json')
        obs=ptr['observed']
        state=raw_arrays(z,rr,'field/'+ptr['file'])
        x,d=state['x'],state['d']
        md=json.loads(state['metadata'].item())
        check(rr['script_sha256']==p['producer_sha256']==s['producer'] and
              rr['source_fields_sha256']==data['geometry'] and s['plan_sha256']==p['plan_sha256'] and
              t['stage']=='complete' and s['terminal_sha256']==p['members']['field/terminal.json'] and
              s['last_state_sha256']==t['endpoint_sha256']==ptr['state_sha256']==p['members']['field/'+ptr['file']] and
              ptr['model_contract']==data['contract']==md['model_contract'] and ptr['origin']==t['origin']==md['origin'] and
              obs==t['final']==s['final']==md['observed'] and raw(x)==ptr['x_sha256']==obs['x_sha256'] and
              raw(d)==ptr['d_sha256']==obs['d_sha256'] and x.shape==(639,) and d.shape==(2,) and
              all(t['source_axes'][k]['stationary'] for k in ('g3t512','g5t256')) and
              t['full_allowed']==634 and t['spectrum_sha256']==p['members']['field/spectrum.json'],
              'Different phase-enlarged held endpoint, coordinates or terminal source rules')
        gs={}
        for k,ref in t['gradient_arrays'].items():
            path='field/'+ref['path']
            val=raw_arrays(z,rr,path)['values']
            check(p['members'][path]==ref['npz_sha256'] and raw(val)==ref['raw_sha256'] and list(val.shape)==ref['shape'],
                  'Different terminal gradient '+k)
            gs[k]=val
        return x,d,t,gs


def restart(a,q):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different release restart plan')
    reg=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(reg,a.grid_dir/'previous')
    with pack as z:
        old=json.loads(member(z,rr,'releases.json'))
        check(rr['script_sha256']==digest(__file__)==old['producer'] and old['plan']==a.plan_sha256 and
              old['parent']==q['held']['endpoint_sha256'],'Different release restart owner')
        for name in rr['outputs']:
            path=Path(name)
            if (name=='polar_direction.npz' or (len(path.parts)>=3 and path.parts[:2] in
                 (('release_source','009-waist'),('release_source','009-polar')) and path.suffix in ('.npz','.json'))):
                check(not path.is_absolute() and '..' not in path.parts,'Invalid release checkpoint path')
                target=a.out/path;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(member(z,rr,name))


def polar_frame(folder,A,W,H):
    path=folder/'polar_direction.npz'
    if path.exists():
        with np.load(path,allow_pickle=False) as f:
            y=f['column'].copy()
            check((raw(A),raw(W),raw(H),raw(y))==tuple(f[k].item() for k in ('A','W','H','Y')),
                  'Different released-frame parent')
    else:
        # Keep the complete held tangent and append the single shape direction allowed by removing lower yaw.
        rows=A[:6]/np.linalg.norm(A[:6],axis=1)[:,None]
        freed=null_space(np.vstack((rows,W.T@H)))
        check(freed.shape==(639,1),'Removing lower yaw did not add exactly one shape coordinate')
        y=freed[:,0].copy()
        metric=y@(H@y)
        check(np.isfinite(metric) and metric>0 and abs(A[-1]@y)>0,'Unresolved freed lower yaw')
        y*=np.sign(A[-1]@y)/np.sqrt(metric)
        np.savez_compressed(path,column=y,A=raw(A),W=raw(W),H=raw(H),Y=raw(y))
    check(np.max(abs((A[:6]/np.linalg.norm(A[:6],axis=1)[:,None])@y))<1e-7 and
          np.max(abs(W.T@(H@y)))<1e-7 and abs(y@(H@y)-1.)<1e-7 and A[-1]@y>0,
          'The released shape frame does not preserve the six body gauges and the original metric')
    return np.column_stack((W,y))


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_source_fixed_tile_cache_4f20805d import attach
    check(digest(a.plan)==a.plan_sha256,'Different actual release registration')
    q=json.loads(a.plan.read_bytes())
    parent=BASE/q['frame_plan']
    check(digest(parent)==q['frame_plan_sha256'],'Different measured phase chart')
    hq=json.loads(parent.read_bytes())
    for k,h in {**hq['implementations'],**q['implementations']}.items():
        check(digest(BASE/'scripts'/k)==h,'Different measured method '+k)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    restart(a,q)
    data=source(hq,a.grid_dir/'source')
    x,d,term,arrays=receive(q,data,a.grid_dir/'held')
    receipt=dict(producer=digest(__file__),plan=a.plan_sha256,parent=term['endpoint_sha256'],
                 held_operator=term['final']['operator_identity'],held_spectrum=term['spectrum_head'],
                 original_chart=hq['source']['producer_sha256'],releases={},
                 scope='Two independent unloadings from this corrected 45-degree field. Its chronological connection to natural A and its held stability classification remain separately recorded.')
    def publish():save(a.out/'releases.json',receipt)
    publish()
    rr,pack=archive(hq['native'],a.grid_dir/'native')
    with pack as z:
        check(rr['outputs']['cycle.json']['sha256']==hq['native_cycle_sha256'],'Different original hand')
        cy=json.loads(member(z,rr,'cycle.json'))
    p=argparse.Namespace(**cy['parameters']);model=cy['model_source_sha256']
    check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
          (.8,16,128,12,8,'compliant','sync',1.,10.,48,1536,128.,2.e-5) and rr['source_fields_sha256']==data['geometry'],
          'Different material and physical hand')
    for k,h in data['geometry'].items():check(digest(a.cache/k)==h,'Different geometry '+k)
    reg=json.loads(DEFAULT.read_bytes());mf=BASE/reg['frozen_model_manifest']
    check(digest(mf)==reg['frozen_model_manifest_sha256'],'Different original shell registration')
    deadline=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=deadline:raise TimeoutError('Release continuation budget; accepted field and branch progress are retained')
    with tempfile.TemporaryDirectory(prefix='q151-actual-soft-sync45-') as tmp:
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
        geom=Q151Geometry.from_cache(a.cache);fine=install(a.cache,a.grid_dir/'captured',data,geom)
        A,W=data['frame']['A_sync'],data['frame']['W_sync']
        top,bottom=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==side))[:,None]) for side in (1,-1))
        physical=np.vstack((top,bottom[-1]))
        check(np.max(np.linalg.norm(A-physical,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
              np.max(abs((physical/np.linalg.norm(physical,axis=1)[:,None])@W))<1.e-7,'Different seven pose controls')
        R=polar_frame(a.out,A,W,data['frame']['H0'])
        def whitener(rows):
            if rows.shape==top.shape:
                check(np.allclose(rows,top,rtol=1e-12,atol=1e-12),'Different upper pose rows')
                return R
            check(rows.shape==A.shape and np.allclose(rows,physical,rtol=1e-12,atol=1e-12),'Different held rows')
            return W
        cp=Contact(fine,48,1536,10.)
        fine.whitener=whitener
        try:ex=Experiment(fine,cp,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=R
        ex.source_face_grid=(48,512)
        c=data['contract'];theta=np.deg2rad(45.)
        held=LoadedControl(fine,ex,cp,W,p,theta,sha256(json.dumps(c,sort_keys=True).encode()).hexdigest())
        def event(row):
            with (a.out/'tangent.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row,allow_nan=False)+'\n')
        def rule(order,nt,cap,fraction):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if fraction:
                attach(st,a.grid_dir,fraction*a.kernel_cache_mib,dict(frame=c['frame_sha256'],order=order,nt=nt),guard)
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
            parent=dict(theta_deg=45.,actual=measured,stationary_on_fine_rule=True,endpoint=term['endpoint_sha256'])
            identity=dict(held_operator=held.operator_identity,frame=c['frame_sha256'],parent=parent['endpoint'],
                          geometry=data['geometry'],rule='g5t512',model=model)
            def restore(index):
                check(index==9,'Different 45-degree history')
                return x.copy(),d.copy(),parent
            history=SimpleNamespace(out=a.out,restore=restore)
            def probe(axis):
                return rule(*{'radial_probe':(3,512,16,0),'angular_probe':(5,256,32,0)}[axis])
            for kind,cols,rows in [('waist',W,A),('polar',R,A[:6])]:
                ctrl=ReleaseControl(fine,ex,cp,p,theta,identity,kind,cols,rows)
                extra=ctrl.initial(d)
                en,grad,row=ctrl.read(high,x,extra)
                receipt['releases'][kind]=dict(stage='actual parent immediately after release',allowed_dimension=len(grad),
                    initial=row,initial_extra=extra.tolist(),shape_gauge_rows=len(rows),operator=ctrl.operator_identity)
            check(high.traversals==0,'Repeated the held parent shell integral')
            publish()
            for kind,dim in (('waist',632),('polar',641)):
                guard();bind()
                s=sample_parent(history,9,kind,fine,ex,cp,p,identity,low,high,probe,guard)
                entry=receipt['releases'][kind]
                entry.update(stage=s['stage'],complete=bool(s.get('complete')))
                folder=a.out/'release_source'/('009-'+kind)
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


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','plan','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.)
    args=ap.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256):ap.error('Supply the registered resume JSON and SHA together')
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True);save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-5000:]))
        raise
