"""Resume the measured 45-degree pre-release state of the H080 compliant synchronous hand."""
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
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_H080_fixed_free50_phase_parent_4f20805d import install
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def source(q,work):
    reg=q['source'];rr,pack=branch_archive(reg,work/'held')
    with pack as z:
        def doc(k):return json.loads(member(z,rr,k))
        def arr(ref,prefix=''):
            k=prefix+ref['path'];v=raw_arrays(z,rr,k)['values']
            check(rr['outputs'][k]['sha256']==ref['npz_sha256'] and raw(v)==ref['raw_sha256'] and list(v.shape)==ref['shape'],
                  'Different signed array '+k)
            return v
        for k,h in reg['members'].items():check(rr['outputs'][k]['sha256']==h,'Wrong original member '+k)
        prefix='fields/source-45/';summary=doc('phase_work_summary.json');fr=doc('frame.json')
        same=doc(prefix+'source_at_same_state.json');p=doc(prefix+'progress.json')
        end=raw_arrays(z,rr,prefix+p['file']);x,d=end['x'],end['d'];md=json.loads(end['metadata'].item());obs=p['observed']
        term18=doc('fields/native-18/terminal.json')
        check(rr['script_sha256']==reg['producer_sha256']==summary['producer'] and summary['plan']==reg['plan_sha256'] and
              summary['fields']['source-45']['same_state_sha256']==rr['outputs'][prefix+'source_at_same_state.json']['sha256'] and
              term18['stage']==summary['fields']['native-18']['stage']=='complete' and
              summary['fields']['native-18']['terminal_sha256']==rr['outputs']['fields/native-18/terminal.json']['sha256'] and
              set(summary['fields'])=={'native-9','native-18','native-54','native-86','native-94','native-126','source-45'},
              'Wrong set of preceding held measurements')
        ctrl=p['model_contract'];origin=p['origin']
        check((ctrl['fixture'],ctrl['index'],ctrl['theta_deg'],ctrl['gap'],ctrl['end'],ctrl['contact'])==
              ('h080-compliant-sync',9,45,'compliant','sync',[48,1536,128,1]) and ctrl['grid']=='g5t512' and
              ctrl['source']==same['registered'] and origin==md['origin']==same['origin'] and
              origin['prior_held_endpoint']==ctrl['source']['endpoint']==ctrl['source_result']['endpoint_sha256'] and
              p['state_sha256']==reg['state_sha256']==rr['outputs'][prefix+p['file']]['sha256'] and
              raw(x)==reg['x_sha256']==p['x_sha256']==md['x_sha256'] and
              raw(d)==reg['d_sha256']==p['d_sha256']==md['d_sha256'] and x.shape==(639,) and d.shape==(2,) and
              np.array_equal(d,obs['finger_travel_mm']) and md['model_contract']==ctrl and md['observed']==obs and
              md['rule']==p['rule']=='g5t512','Different accepted pre-release field')
        initial={k:arr(ref,prefix+same['source_arrays_directory']+'/') for k,ref in same['source_arrays'].items()}
        z0=np.r_[initial['x'],np.zeros(12)];d0=initial['d'];g0=initial['shell_gradient']
        a0=same['expanded']
        check(same['origin']['x_sha256']==ctrl['source_x']==raw(initial['x']) and
              same['origin']['d_sha256']==ctrl['source_d']==raw(d0) and raw(z0)==a0['x_sha256'] and
              g0.shape==(639,) and raw(g0[:627])==ctrl['source']['material_gradient'] and
              same['retained_dimension']==622 and same['expanded_dimension']==634 and
              (a0['operator_identity'],a0['source_rule'])==(obs['operator_identity'],'g5t512') and
              obs['total_potential_J']<=a0['total_potential_J'] and raw(x)!=raw(z0),
              'Different measured release precursor, displacement embedding or G5 gradient')
        frame={k:arr(v) for k,v in fr['arrays'].items()};A,W,H=frame['A_sync'],frame['W_sync'],frame['H0']
        check(A.shape==(7,639) and W.shape==(639,632) and H.shape==(639,639) and
              raw(A)==ctrl['A'] and raw(W)==ctrl['W'] and fr['normalized_phase_source']['passed'] and
              raw(H)==fr['natural_reference']['extended_H0_sha256'] and
              ctrl['frame_sha256']==rr['outputs']['frame.json']['sha256'],'Different held synchronous frame')
        source_pointer=member(z,rr,prefix+'progress.json')
        source_npz=member(z,rr,prefix+p['file'])
        constituents=[(k,s['old_ginf'],s['added_ginf'],s['new_ginf']) for k,s in summary['fields'].items()]
    cap=q['geometry_capture'];cr,cz=archive(cap,work/'material')
    with cz:
        k='captured_native/capture.json'
        check(cr['outputs'][k]['sha256']==cap['members'][k],'Different archived material chart')
        native=json.loads(member(cz,cr,k));owner=native['owner']
        check(owner['coordinates']==fr['owner']['old_grid'] and owner['phase']['native_coefficients']==fr['owner']['new_chart'] and
              owner['source_geometry']==fr['owner']['geometry']==cr['source_fields_sha256']==rr['source_fields_sha256'],
              'Different natural shape or normalized angular columns')
        matr={}
        for key,ref in native['arrays'].items():
            vals=raw_arrays(cz,cr,ref['path'])['values']
            check(raw(vals)==ref['raw_sha256'] and list(vals.shape)==ref['shape'] and
                  cr['outputs'][ref['path']]['sha256']==ref['npz_sha256'],'Different captured field array '+key)
            matr[key]=vals
    return dict(frame=frame,x=x,d=d,contract=ctrl,pointer=p,initial=same,z0=z0,d0=d0,g0=g0,term18=term18,
                constituents=constituents,source_pointer=source_pointer,source_npz=source_npz,geometry=rr['source_fields_sha256'],native=native,arrays=matr)


def restore(reg,folder,work,plan_sha):
    rr,pack=branch_archive(reg,work)
    with pack as z:
        status=json.loads(member(z,rr,'pre_release_progress.json'))
        check(status['plan_sha256']==plan_sha and rr['script_sha256']==digest(__file__),'Different pre-release continuation')
        for key in rr['outputs']:
            path=Path(key)
            if (not path.is_absolute() and '..' not in path.parts and path.parts[0]=='field' and path.suffix in ('.npz','.json')):
                dst=folder/path;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(member(z,rr,key))


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_source_fixed_tile_cache_4f20805d import attach
    check(digest(a.plan)==a.plan_sha256,'Different pre-release registration')
    q=json.loads(a.plan.read_bytes())
    for k,h in q['implementations'].items():check(digest(BASE/'scripts'/k)==h,'Different method '+k)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different restart plan')
        restore(json.loads(a.resume.read_bytes()),a.out,a.grid_dir/'restart',a.plan_sha256)
    data=source(q,a.grid_dir/'source');ptr=data['pointer'];obs=ptr['observed']
    c=data['contract'];origin=ptr['origin'];folder=a.out/'field';folder.mkdir(exist_ok=True)
    if not (folder/'progress.json').exists():
        dest=folder/ptr['file'];dest.parent.mkdir(exist_ok=True);dest.write_bytes(data['source_npz'])
        (folder/'progress.json').write_bytes(data['source_pointer'])
    completed=data['term18']
    report=dict(plan_sha256=a.plan_sha256,producer=digest(__file__),source=q['source'],original_field=obs,
                previous_state=ptr['state_sha256'],original_seven_material_work=data['constituents'],
                already_completed_90_degrees=dict(endpoint_sha256=completed['endpoint_sha256'],final=completed['final'],
                spectrum=completed['spectrum_head'],source_axes=completed['source_axes'],face=completed['face'],fingers=completed['hand']['fingers']),stage='signed pre-release field restored')
    out=a.out/'pre_release_progress.json'
    def publish():save(out,report)
    publish()
    if a.verify_only:return 0
    rr,pack=archive(q['native'],a.grid_dir/'native')
    with pack as z:
        check(rr['outputs']['cycle.json']['sha256']==q['native_cycle_sha256'],'Different original hand')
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
        if monotonic()>=deadline:raise TimeoutError('Saved accepted held state and its actual shell gradient')
    with tempfile.TemporaryDirectory(prefix='q151-actual-soft-sync45-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        root,_=freeze(Path(tmp),json.loads(mf.read_bytes()));sys.path.insert(0,str(root))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_held_finger_vector_4f20805d import finger_vectors
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        from contact_H060_measured_phase_gradient_polish_4f20805d import correct
        import contact_material_family_source_field_4f20805d as terminal
        check(loaded_sources(root,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different executed mechanics')
        geom=Q151Geometry.from_cache(a.cache);fine=install(a.cache,a.grid_dir/'captured',data,geom)
        A,W=data['frame']['A_sync'],data['frame']['W_sync']
        top,bottom=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==side))[:,None]) for side in (1,-1))
        physical=np.vstack((top,bottom[-1]))
        check(np.max(np.linalg.norm(A-physical,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
              np.max(abs((physical/np.linalg.norm(physical,axis=1)[:,None])@W))<1.e-7,'Different seven pose controls')
        def whitener(rows):
            if rows.shape==(6,639):
                check(np.allclose(rows,top,rtol=1.e-12,atol=1.e-12),'Different unloaded upper frame');return None
            check(rows.shape==A.shape and np.allclose(rows,physical,rtol=1.e-12,atol=1.e-12),'Different loaded frame')
            return W
        cp=Contact(fine,48,1536,10.);fine.whitener=whitener
        try:ex=Experiment(fine,cp,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None
        theta=np.deg2rad(45.);control=LoadedControl(fine,ex,cp,W,p,theta,sha256(json.dumps(c,sort_keys=True).encode()).hexdigest())
        check(control.soft and control.operator_identity==obs['operator_identity'],'Different state-dependent actuators')
        def event(data):
            with (a.out/'trials.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(data,allow_nan=False)+'\n')
        def rule(order,nt,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if share>0:report['fixed_sample_cache']=attach(st,a.grid_dir,share*a.kernel_cache_mib,dict(frame=c['frame_sha256'],order=order,nt=nt),guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.);high.stream=ShoulderMomentTangent(high.stream,event)
        try:
            initial=data['initial']['expanded'];z0,d0=data['z0'],data['d0']
            keys=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
            high.bind_signed(z0,1000.*initial['shell_J'],data['g0'],{k:initial[k] for k in keys})
            start=control.read(high,z0,d0)
            def check_read(v,was):
                check(np.allclose(v['finger_N'],was['finger_N'],rtol=3e-7,atol=2e-7) and v['proper_pose'] and
                      v['constraint_residual']<1e-7 and abs(v['projected_inf']-was['projected_inf'])<2e-8 and
                      abs(v['projected_l2']-was['projected_l2'])<2e-8 and
                      all(abs(v[k]-was[k])<2e-10 for k in ('total_potential_J','shell_J','contact_J','finger_J')) and
                      all(abs(v[k]-was[k])<3e-8 for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')),
                      'Different actual source, two movements, or controlled moments')
            check_read(start[2],initial);check(high.traversals==0,'Repeated measured phase work')
            local=folder/'progress.json'
            if local.exists():
                lp=json.loads(local.read_bytes())
                check(lp['model_contract']==c and lp['origin']==origin and digest(folder/lp['file'])==lp['state_sha256'],'Different local accepted state')
                with np.load(folder/lp['file'],allow_pickle=False) as ep:x,d=ep['x'].copy(),ep['d'].copy()
                check(raw(x)==lp['x_sha256'] and raw(d)==lp['d_sha256'],'Different resumed displacement')
                observed=lp['observed']
            else:x,d,observed=data['x'],data['d'],obs
            source_before=high.traversals
            gfile=folder/('saved_g5_'+raw(x)+'.npz')
            if gfile.exists():
                with np.load(gfile,allow_pickle=False) as a0:g=a0['gradient'].copy();md=json.loads(a0['metadata'].item())
                check(g.shape==x.shape and raw(g)==md['g'] and md['owner']==control.operator_identity and md['x']==raw(x),
                      'Saved derivative does not belong to current candidate')
                high.bind_signed(x,md['Nmm'],g,md['material'])
            current=control.read(high,x,d);check_read(current[2],observed)
            report['original_source_traversals']=0;report['latest_G5_traversals']=high.traversals-source_before;publish()
            def keep(xx,dd,ob):
                en,gg,parts=high(xx);file=save_gradient(folder,xx,en,gg,parts,control.operator_identity)
                snap=snapshot(folder,xx,dd,origin,c,'g5t512',ob)
                report.update(stage='accepted pre-release G5 field',last=ob,last_state_sha256=snap['state_sha256']);publish()
                for prior in folder.glob('saved_g5_*.npz'):
                    if prior!=file:prior.unlink()
            if not gfile.exists():
                e,g,m=high(x);save_gradient(folder,x,e,g,m,control.operator_identity)
            if not control.allowed(current[2]):
                x,d,current=correct(control,high,x,d,current,keep,event,guard)
            original_snapshot=terminal.snapshot
            def keep_terminal(dest,xx,dd,prior_origin,prior_contract,label,ob):
                check(dest==folder and prior_origin==origin and prior_contract==c and label=='g5t512','Different terminal owner')
                keep(xx,dd,ob)
                return json.loads((folder/'progress.json').read_bytes())
            terminal.snapshot=keep_terminal
            try:t=terminal.stationary_field(folder,control,high,start,(z0,d0),origin,c,guard,rule,None)
            finally:terminal.snapshot=original_snapshot
            report.update(stage=t['stage'],final=t['final'],terminal_sha256=digest(folder/'terminal.json'),
                          source_axes=t.get('source_axes'),spectrum=t.get('spectrum_head'))
            if t['stage']=='complete':
                with np.load(folder/t['endpoint'],allow_pickle=False) as ep:xx,dd=ep['x'].copy(),ep['d'].copy()
                st=cp.value(xx,theta,dd,p.penalty)[-1]
                report['actual_finger_vectors']=finger_vectors(cp,xx,theta,dd,p.penalty,st,guard)
            publish();return 0 if t['stage']=='complete' else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','plan','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--verify-only',action='store_true')
    args=ap.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256):ap.error('Supply the registered resume JSON and SHA together')
    try:sys.exit(run(args))
    except Exception as exc:
        args.out.mkdir(exist_ok=True,parents=True);save(args.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-5000:]))
        raise
