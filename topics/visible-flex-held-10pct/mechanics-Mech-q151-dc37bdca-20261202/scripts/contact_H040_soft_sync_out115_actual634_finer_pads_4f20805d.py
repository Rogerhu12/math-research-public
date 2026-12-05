"""Change only fingertip quadrature at the actual H040 direct-phase two-spring synchronous outgoing 115-degree field."""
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

for name in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_sync_budget_captured_state_4f20805d import install
from contact_H040_softsync115_G5_current_tangent_recovery_4f20805d import read as original_frame

from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def restore(reg,plan_sha,out,grid):
    run,pack=branch_archive(reg,grid)
    with pack as z:
        root=json.loads(member(z,run,'fingertip_summary.json'))
        check(run['script_sha256']==digest(__file__) and root['plan_sha256']==plan_sha and
              run['job']['args'][run['job']['args'].index('--plan-sha256')+1]==plan_sha,
              'Different finer-pad continuation')
        for key in run['outputs']:
            path=Path(key)
            check(not path.is_absolute() and '..' not in path.parts,'Unsafe output member')
            if key=='fingertip_summary.json' or (key.startswith('field/') and path.suffix in ('.npz','.json')):
                dest=out/path
                dest.parent.mkdir(exist_ok=True,parents=True)
                dest.write_bytes(member(z,run,key))


def differences(a,b):
    out={}
    for k,y in b.items():
        x=a[k];delta=abs(x-y);rel=delta/abs(y) if y else None
        out[k]=dict(coarse=x,fine=y,absolute=delta,relative_to_fine=rel,within_two_percent=rel<=.02 if rel is not None else None)
    return out


def parent(plan,folder):
    source=plan['parent']
    original=BASE/plan['frame_plan']
    check(digest(original)==plan['frame_plan_sha256'],'Different physical frame registration')
    base=json.loads(original.read_bytes())
    inherited=original_frame(base,folder,materialize_native=True)
    rr,pack=archive(source,folder)
    with pack as z:
        for k,h in source['members'].items():check(rr['outputs'][k]['sha256']==h,'Different actual source member '+k)
        term,ptr,sp=[json.loads(member(z,rr,'field/'+name+'.json')) for name in ('terminal','progress','spectrum')]
        xstate=raw_arrays(z,rr,'field/'+ptr['file']);x,d=xstate['x'],xstate['d'];md=json.loads(xstate['metadata'].item())
        final=term['final'];c=ptr['model_contract'];o=term['origin']
        check(rr['script_sha256']==source['producer_sha256'] and rr['source_fields_sha256']==inherited['geometry'] and
              rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==plan['frame_plan_sha256'] and
              inherited['contract']==c==md['model_contract'] and o==inherited['origin']==ptr['origin']==md['origin'] and
              (c['fixture'],o['index'],o['direction'])==('h040-compliant-sync',23,'increasing') and abs(o['theta_deg']-115.)<1e-10 and
              c['contact']==[48,1536,128.,1.] and term['stage']=='complete' and term['full_allowed']==634 and
              final['proper_pose'] and final['projected_inf']<2e-5 and final==md['observed']==ptr['observed'] and
              final['source_rule']==ptr['rule']==md['rule']=='g5t512' and x.shape==(639,) and d.shape==(2,) and np.all(d>0) and np.array_equal(d,final['finger_travel_mm']) and
              raw(x)==ptr['x_sha256']==final['x_sha256'] and raw(d)==ptr['d_sha256']==final['d_sha256'] and
              ptr['state_sha256']==term['endpoint_sha256']==source['members']['field/'+ptr['file']] and term['endpoint']==ptr['file'] and
              term['spectrum_sha256']==source['members']['field/spectrum.json'] and sp['owner']==[raw(x),raw(d),final['operator_identity']] and
              all(sp['spectrum'][key]==val for key,val in term['spectrum_head'].items()) and
              len(sp['spectrum']['sorted_eigenvalues'])==634 and term['spectrum_head']['classification']=='resolved_positive' and
              set(term['source_axes'])=={'g3t512','g5t256'} and all(ax['stationary'] for ax in term['source_axes'].values()),
              'Different compliant synchronous phase equilibrium or measured spectrum')
        G={}
        for key,shape in [('shell_gradient',(639,)),('contact_gradient',(639,)),('contact_travel_gradient',(2,)),
                          ('projected_total',(634,)),('spring_gradient',(2,))]:
            ref=term['gradient_arrays'][key];k='field/'+ref['path'];v=raw_arrays(z,rr,k)['values']
            check(v.shape==shape and ref['npz_sha256']==source['members'][k] and raw(v)==ref['raw_sha256'],'Different derivative '+key)
            G[key]=v
        check(np.array_equal(G['spring_gradient'],d) and
              np.allclose(np.r_[inherited['frame']['W_sync'].T@(G['shell_gradient']+G['contact_gradient']),G['contact_travel_gradient']+d],G['projected_total'],atol=2e-8,rtol=2e-7),
              'Different original seven-row projection')
    return dict(inherited,x=x,d=d,gradients=G,term=term,material_source=dict(
                registration=plan['frame_plan_sha256'],capture=base['anchor']['members']['captured_native/capture.json']))

def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different fine-finger plan')
    q=json.loads(a.plan.read_bytes())
    have=lambda path,h:check(digest(path)==h,'Different registered file '+str(path))
    for key,h in q['implementations'].items():have(BASE/'scripts'/key,h)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    if a.resume:
        have(a.resume,a.resume_sha256);restore(json.loads(a.resume.read_bytes()),a.plan_sha256,a.out,a.grid_dir/'partial')
    report=a.out/'fingertip_summary.json'
    if report.exists():check(json.loads(report.read_bytes())['plan_sha256']==a.plan_sha256,'Different local run')
    p=parent(q,a.grid_dir/'parent')
    rr,z=archive(q['native_cycle'],a.grid_dir/'native')
    with z:
        check(rr['outputs']['cycle.json']['sha256']==q['native_cycle_sha256'],'Different original H040 synchronous cycle')
        cycle=json.loads(member(z,rr,'cycle.json'))
    param=argparse.Namespace(**cycle['parameters'])
    check((param.h,param.nr,param.nt,param.K,param.M,param.gap,param.end,param.radius,param.finger_stiffness,
           param.contact_radial,param.contact_angular,param.penalty,param.gtol,param.hessian_step)==
          (.4,16,128,12,8,'compliant','sync',10.,1.,48,1536,128.,2e-5,2e-5) and
          rr['source_fields_sha256']==p['geometry']==q['source_geometry'] and
          cycle['states'][23]['direction']=='increasing' and abs(cycle['states'][23]['theta_deg']-115.)<1.e-10 and
          q['original_pad']==[48,1536] and q['target_pad']==[96,3072],'Different physical hand or shell operator')
    model=cycle['model_source_sha256']
    mf=json.loads(DEFAULT.read_bytes())
    have(BASE/mf['frozen_model_manifest'],mf['frozen_model_manifest_sha256'])
    manifest=json.loads((BASE/mf['frozen_model_manifest']).read_bytes())
    for k,h in p['geometry'].items():have(a.cache/k,h)
    origin=p['term']['origin'];x0,d0=p['x'],p['d'];g0=p['gradients'];old=p['term']['final']
    F=p['frame'];A,W=F['A_sync'],F['W_sync'];theta=np.deg2rad(origin['theta_deg'])
    report_data=dict(plan_sha256=a.plan_sha256,producer_sha256=digest(__file__),parent=q['parent'],stage='verified capture',
                     original_pad=q['original_pad'],target_pad=q['target_pad'],theta_deg=origin['theta_deg'],
                     shell_coordinates=len(x0),shell_allowed=W.shape[1],independent_spring_travels=2,complete_allowed=W.shape[1]+2,
                     former_spectrum=p['term']['spectrum_head'],former_face=p['term']['face'],old=old,
                     frame_sha256={k:raw(v) for k,v in F.items()},capture_files=len(p['arrays']))
    def publish():save(report,report_data)
    publish()
    stop=monotonic()+60*a.minutes
    def guard():
        if monotonic()>=stop:raise TimeoutError('Finer pad work budget; accepted fields and gradients are saved')
    with tempfile.TemporaryDirectory(prefix='q151-h040-out115-finer-pad-') as tmp:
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
        from q151_ritz import D
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different in-memory geometry or shell physics implementation')
        geom=Q151Geometry.from_cache(a.cache);sh=install(a.cache,a.grid_dir/'captured-native',p,geom)
        native_check=dict(capture=p['material_source'],arrays=len(p['arrays']),field=raw(x0),A=raw(A),W=raw(W),H0=raw(F['H0']))
        save(a.out/'captured_native_replay.json',native_check)
        report_data['native_replay_sha256']=digest(a.out/'captured_native_replay.json')
        report_data['original_native_reference']=raw(sh._reference)
        if a.check_native_only:
            publish()
            return 0
        top,bot=[sh.frame(((sh.grid.d<=.1*D)&(sh.grid.side==sg))[:,None]) for sg in (1,-1)]
        actual=np.vstack((top,bot[-1]))
        rowerr=np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1)
        report_data['applied_pose_rows_relative']=rowerr.tolist()
        check(max(rowerr)<2e-10 and max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W).ravel())<1e-7,
              'Different actual upper mean-pose controls')
        co=Contact(sh,*q['original_pad'],param.radius)
        def measured_W(rows):
            if rows.shape==A.shape:
                check(np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Changed seven controls')
                return W
            check(rows.shape==top.shape and np.array_equal(rows,top),'Different unused released rows')
            return None
        sh.whitener=measured_W
        try:ex=Experiment(sh,co,param)
        finally:del sh.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=None
        def event(item):
            with (a.out/'fingertip_trials.jsonl').open('a',encoding='utf8') as fp:
                fp.write(json.dumps(item,separators=(',',':'),allow_nan=False)+'\n')
        from contact_held_private_tile_transport_4f20805d import attach
        caches={}
        def rule(order,nt,cap,fraction):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,
                                  0.,a.tile_rings,guard)
            if fraction:
                caches[f'g{order}t{nt}']=attach(stream,a.grid_dir,a.kernel_cache_mib*fraction,
                             dict(frame=raw(W),source=q['parent']['source_sha'],capture=p['material_source'],order=order,nt=nt),guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            high.stream=ShoulderMomentTangent(high.stream,event)
            material_keys=('shell_J','membrane_J','bending_J','min_area_ratio','quadrature_strain_extrema')
            high.bind_signed(x0,1000*old['shell_J'],g0['shell_gradient'],{k:old[k] for k in material_keys})
            old_id=sha256(json.dumps(p['contract'],sort_keys=True).encode()).hexdigest()
            ctl=LoadedControl(sh,ex,co,W,param,theta,old_id)
            was=ctl.read(high,x0,d0)
            ec,gc,gd,torque,stats=co.value(x0,theta,d0,param.penalty)
            reference_checks={}
            for key,current in [('contact_gradient',gc),('contact_travel_gradient',gd),('spring_gradient',param.finger_stiffness*d0),('projected_total',was[1])]:
                ref=g0[key]
                reference_checks[key]=dict(actual=raw(current),source=raw(ref),max_absolute=float(np.max(abs(current-ref))),
                                           matches=bool(np.allclose(current,ref,atol=2e-8,rtol=2e-7)))
            check(all(v['matches'] for v in reference_checks.values()) and ctl.operator_identity==old['operator_identity'] and
                  abs(ec/1000-old['contact_J'])<2e-11 and abs(torque/1000-old['drive_torque_Nm'])<3e-8 and
                  all(abs(was[2][k]-old[k])<3e-8 for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio','projected_inf')) and
                  [v['active_nodes'] for v in stats['fingers']]==[v['active_nodes'] for v in p['term']['hand']['fingers']] and
                  np.allclose(was[2]['finger_N'],old['finger_N'],atol=2e-8,rtol=2e-7) and
                  np.allclose(was[2]['finger_area_mm2'],old['finger_area_mm2'],atol=2e-8,rtol=2e-7),
                  'Different original contact, activity, opening forces or registered source gradient')
            report_data.update(original_contact_replay=reference_checks,old_vectors=finger_vectors(co,x0,theta,d0,param.penalty,stats,guard))
            ref_mass=[raw(b.weights) for b in co.bands]
            old_centers=co.rest_centers.copy()
            ex.contact=None
            del ctl,co
            cp=Contact(sh,*q['target_pad'],param.radius)
            check(np.array_equal(cp.rest_centers,old_centers) and len(cp.bands)==25 and len(ref_mass)==13,
                  'Different two physical centers or material band partition')
            ex.contact=cp
            contract=dict(parent=q['parent'],original_operator=old['operator_identity'],source_rule='g5t512',
                          capture=p['material_source'],A=raw(A),W=raw(W),H0=raw(F['H0']),
                          contact_radial=96,contact_angular=3072,centers=raw(cp.rest_centers),old_reference_weight_hashes=ref_mass,
                          new_reference_weight_hashes=[raw(b.weights) for b in cp.bands],penalty=param.penalty,spring_k=param.finger_stiffness)
            new_id=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            ctrl=LoadedControl(sh,ex,cp,W,param,theta,new_id)
            start=ctrl.read(high,x0,d0)
            check(high.traversals==0 and len(start[1])==634 and ctrl.operator_identity!=old['operator_identity'],
                  'Unexpected initial shell integration or different displacement space')
            folder=a.out/'field';folder.mkdir(exist_ok=True)
            report_data.update(stage='actual finer-pad same-field reading',new_contract=contract,first=start[2],
                initial_shell_traversals=high.traversals,actual_gradient_sha256=raw(start[1]))
            publish()
            if a.read_initial_only:return 0
            ptr=folder/'progress.json';x=x0.copy();d=d0.copy();current=start
            if ptr.exists():
                rec=json.loads(ptr.read_bytes());file=folder/rec['file']
                check(rec['model_contract']==contract and rec['origin']==origin and digest(file)==rec['state_sha256'],'Different fine-pad checkpoint')
                with np.load(file,allow_pickle=False) as ar:x,d=ar['x'].copy(),ar['d'].copy()
                check(raw(x)==rec['x_sha256'] and raw(d)==rec['d_sha256'],'Changed saved physical field')
                signed=folder/('saved_g5_'+raw(x)+'.npz')
                if signed.exists():
                    with np.load(signed,allow_pickle=False) as ar:gs=ar['gradient'].copy();m=json.loads(ar['metadata'].item())
                    check(m['owner']==new_id and m['x']==raw(x) and m['g']==raw(gs),'Changed saved shell gradient')
                    high.bind_signed(x,m['Nmm'],gs,m['material'])
                current=ctrl.read(high,x,d)
            original_snapshot=solver.snapshot
            def keep(dest,cx,cd,who,owner,source,obs):
                check(dest==folder and owner==contract and who==origin and source==high.name and
                      obs['operator_identity']==ctrl.operator_identity,'Different accepted source')
                key=raw(cx)
                if key not in high.values:
                    bank=dest/('saved_g5_'+key+'.npz')
                    check(bank.is_file(),'Missing last accepted gradient')
                    with np.load(bank,allow_pickle=False) as ar:
                        gg=ar['gradient'].copy();md=json.loads(ar['metadata'].item())
                    check(md['owner']==new_id and md['x']==key and md['g']==raw(gg),'Changed saved derivative')
                    high.bind_signed(cx,md['Nmm'],gg,md['material'])
                old_passes=high.traversals
                en,gg,m=high(cx)
                check(high.traversals==old_passes,'Uncached accepted physical derivative')
                file=save_gradient(dest,cx,en,gg,m,new_id)
                result=original_snapshot(dest,cx,cd,who,owner,source,obs)
                report_data.update(stage='accepted actual G5 field',current=obs,accepted_gradient_sha256=raw(gg))
                publish()
                for oldfile in dest.glob('saved_g5_*.npz'):
                    if oldfile!=file:oldfile.unlink()
                return result
            solver.snapshot=keep
            try:result=solver.stationary_field(folder,ctrl,high,start,(x0,d0),origin,contract,guard,rule,p['term']['face'])
            finally:solver.snapshot=original_snapshot
            report_data.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(folder/'terminal.json'),
                               old_to_new=compare_values(old,result['final']),source_axes=result.get('source_axes',{}),
                               spectrum_head=result.get('spectrum_head'))
            def actuator_values(ob):
                return dict(finger_springs_J=ob['finger_J'],upper_drive_torque_Nm=ob['upper_drive_torque_Nm'],
                    lower_drive_torque_Nm=ob['lower_drive_torque_Nm'],plus_travel_mm=ob['finger_travel_mm'][0],
                    minus_travel_mm=ob['finger_travel_mm'][1])
            report_data['old_to_new'].update(differences(actuator_values(old),actuator_values(result['final'])))
            publish()
            if result['stage']!='complete':return 2
            with np.load(folder/result['endpoint'],allow_pickle=False) as end:xx,dd=end['x'].copy(),end['d'].copy()
            check(raw(xx)==result['final']['x_sha256'] and raw(dd)==result['final']['d_sha256'],'Different completed endpoint')
            st=cp.value(xx,theta,dd,param.penalty)[-1]
            if result['spectrum_head']['classification']=='inconclusive_active_set_switch_at_probe':
                from contact_soft_same_field_finger_probes_4f20805d import refine_measured
                previous=json.loads((folder/'spectrum.json').read_bytes())
                report_data['same_field_activity']=refine_measured(previous['spectrum'],ctrl.cp,xx,ctrl.theta,dd,param.penalty,W,
                    ctrl.stiffness,param.hessian_step,param.gtol,guard)
            report_data.update(final_vectors=finger_vectors(cp,xx,theta,dd,param.penalty,st,guard),
                 matched_face=differences(p['term']['face']['envelope'],result['face']['envelope']),
                 final_face_sampling=result['face'],old_shell_and_spring_potential_J={k:old[k] for k in ('membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J')},
                 new_shell_and_spring_potential_J={k:result['final'][k] for k in ('membrane_J','bending_J','shell_J','finger_J','contact_J','total_potential_J')})
            # Test the next penalty on the same terminal shell gradient and same two physical displacements.
            twice=argparse.Namespace(**vars(param))
            twice.penalty=2*param.penalty
            ctl_twice=LoadedControl(sh,ex,cp,W,twice,theta,new_id)
            _,g2,ob2=ctl_twice.read(high,xx,dd)
            report_data['twice_penalty_same_field']=dict(x=raw(xx),d=raw(dd),penalty=twice.penalty,
                projected_inf=ob2['projected_inf'],complete_projected_sha256=raw(g2),
                opening_forces_N=ob2['finger_N'],contact_J=ob2['contact_J'],total_torque_Nm=ob2['drive_torque_Nm'],
                upper_torque_Nm=ob2['upper_drive_torque_Nm'],lower_torque_Nm=ob2['lower_drive_torque_Nm'])
            publish();return 0
        finally:
            high.stream.close()
            save(a.out/'material_sample_cache.json',caches)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--read-initial-only',action='store_true');parser.add_argument('--check-native-only',action='store_true')
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--kernel-cache-mib',type=float,default=7500.)
    parser.add_argument('--minutes',type=float,default=270.);args=parser.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256):parser.error('Supply the resume registration and its SHA together')
    try:sys.exit(run(args))
    except Exception as e:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_small.json',dict(error=type(e).__name__,message=str(e),traceback=traceback.format_exc()[-3500:]))
        raise
