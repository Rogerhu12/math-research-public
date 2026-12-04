"""Resume one measured H060 force history in its authentic phase chart and control."""
import argparse
from copy import copy
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_H060_source_progress_phase_parents_4f20805d import actual_fields
from contact_H060_mixed_phase_virtual_work_4f20805d import source_gradients
from contact_actual_family_virtual_work_4f20805d import phase_reference
from contact_material_family_source_field_4f20805d import stationary_field
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


from contact_measured_force_phase_continue_4f20805d import save_gradient
from contact_H060_measured_phase_gradient_polish_4f20805d import correct
from contact_H060_spring_phase_frame_replay_4f20805d import comparable,physical_checks,bind_stationary_readback,classify,observe,capture


def recover(reg,folder,name,grid,plan_sha=None,local=False):
    rr,pack=branch_archive(reg,grid)
    target='fields/'+name+'/'
    with pack as zip_file:
        def copy_one(key):
            rel=Path(key)
            check(not rel.is_absolute() and '..' not in rel.parts,'Unsafe source member')
            path=folder/rel;path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(member(zip_file,rr,key))
        if plan_sha is None:
            doc=json.loads(member(zip_file,rr,'phase_work_summary.json'))
            check(doc['producer']==rr['script_sha256']==reg['producer_sha256'] and doc['plan']==reg['original_plan_sha256'] and
                  rr['outputs']['phase_work_summary.json']['sha256']==reg['summary_sha256'] and
                  rr['outputs']['frame.json']['sha256']==reg['frame_sha256'] and
                  rr['outputs']['material_derivatives.npz']['sha256']==reg['bank_sha256'] and
                  doc['fields'][name]['same_state_sha256']==rr['outputs'][target+'source_at_same_state.json']['sha256']==reg['same_state_sha256'],
                  'Different measured H060 source history or phase frame')
            fp=json.loads(member(zip_file,rr,'frame.json'))
            for key in ['frame.json','material_derivatives.npz',target+'source_at_same_state.json']+[v['path'] for v in fp['arrays'].values()]:copy_one(key)
            key=target+'progress.json'
            check((key in rr['outputs'])==bool(reg.get('pointer_sha256')),'Different prior endpoint availability')
            if key in rr['outputs']:
                ptr=json.loads(member(zip_file,rr,key))
                check(rr['outputs'][key]['sha256']==reg['pointer_sha256'] and
                      rr['outputs'][target+ptr['file']]['sha256']==ptr['state_sha256']==reg['endpoint_sha256'],
                      'Different prior physical endpoint')
            if reg.get('restored_terminal_sha256'):
                check(rr['outputs'][target+'terminal.json']['sha256']==reg['restored_terminal_sha256'],'Changed original completed source stage')
            if not local:
                for key in rr['outputs']:
                    if key.startswith(target) and Path(key).suffix in ('.npz','.json'):copy_one(key)
            return doc
        doc=json.loads(member(zip_file,rr,'single_force_progress.json'))
        check(doc['continuation_plan']==plan_sha and doc['target']==name and rr['script_sha256']==digest(__file__) and
              rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==plan_sha,'Different single-history continuation')
        for key in rr['outputs']:
            if key=='single_force_progress.json' or (key.startswith(target) and Path(key).suffix in ('.json','.npz')):copy_one(key)


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different source continuation')
    job=json.loads(a.plan.read_bytes());q=job['actual_source'];target=job['target']
    op=BASE/job['original_plan'];check(digest(op)==q['original_plan_sha256'],'Different original phase request')
    plan=json.loads(op.read_bytes())
    for k,v in {**plan['implementations'],**job['implementations']}.items():check(digest(BASE/'scripts'/k)==v,'Different registered implementation '+k)
    check(target in ('h060-compliant-free-54','h060-compliant-sync-126') and target in plan['targets'],'Different original force candidate')
    prev_plan=BASE/job['original_continuation_plan']
    check(digest(prev_plan)==job['original_continuation_plan_sha256'],'Different original per-history request')
    prev=json.loads(prev_plan.read_bytes())
    check(prev['actual_source']==q and prev['target']==target and prev['role']==job['role'],'Changed physical parent or target type')
    registration=job['failed_attempt'];rp=BASE/registration['receipt_path']
    check(digest(rp)==registration['receipt_sha256'],'Different strict source-replay attempt')
    rr=json.loads(rp.read_bytes());err=rp.parent/'output'/'failure_small.json'
    check(rr['source_sha']==registration['source_sha'] and rr['case']==registration['case'] and rr['solver_step']=='failure' and
          rr['script_sha256']==registration['producer_sha256'] and digest(err)==rr['outputs']['failure_small.json']['sha256']==registration['failure_sha256'] and
          json.loads(err.read_bytes())['message']==registration['failure_message'],'Different signed source replay failure')
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    report=a.out/'single_force_progress.json';local=report.is_file()
    if local:
        head=json.loads(report.read_bytes())
        check(head['origin']==q and head['target']==target and head['continuation_plan']==a.plan_sha256,'Different local history')
    old_summary=recover(q,a.out,target,a.grid_dir/'source-registration',local=local)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different continued archive registration')
        recover(json.loads(a.resume.read_bytes()),a.out,target,a.grid_dir/'partial',a.plan_sha256)
    restored_status=json.loads(report.read_bytes()) if report.is_file() else {}
    status=dict(continuation_plan=a.plan_sha256,target=target,origin=q,stage='previous H060 source frame restored')
    if restored_status.get('active_pointer'):status['active_pointer']=restored_status['active_pointer']
    def publish():save(report,status)
    publish()
    parents,fields,F=actual_fields(plan,a.grid_dir/'parents')
    first=next(iter(parents.values()));model,geometry=first['model'],first['geometry']
    check(all((p['model'],p['geometry'])==(model,geometry) for p in parents.values()),'Different shell models')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry registration')
    manifest=json.loads(mf.read_bytes());check(geometry==manifest['source_fields_sha256'],'Different source geometry')
    for k,h in geometry.items():check(digest(a.cache/k)==h,'Different physical material input '+k)
    stop=time.monotonic()+60.*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('Source field and material-work checkpoints are retained')
    with tempfile.TemporaryDirectory(prefix='actual-H060-source-phase-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
        from contact_F15_append_direct_midphases_4f20805d import build
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from q151_ritz import D
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],'Different loaded physical implementation')
        geom=Q151Geometry.from_cache(a.cache);old=FreeShell(a.cache,16,128,12,8,.6,grid_dir=a.grid_dir)
        geometry_view=TiledGeometry(geom);old._geom=geometry_view;old._reference=F['H0'];fine=shared_shell(old)
        chart=build(old,fine,geometry_view,lambda _:guard())
        check((old.size,fine.size)==(627,639) and len(chart['appended_order'])==12,'Different retained material chart')
        ends={p['parameters']['end'] for p in parents.values()}
        frames={end:(F['A_'+end],F['W_'+end]) for end in ends}
        identity=dict(parent_matrices={k:raw(v) for k,v in F.items()},new_chart={k:raw(fine.enrichment_coeff[k]) for k in chart['appended_order']},
                      old_grid={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},plan=q['original_plan_sha256'],geometry=geometry)
        fp=a.out/'frame.json'
        check(fp.is_file(),'The measured phase frame must already exist')
        frame=json.loads(fp.read_bytes())
        audit=classify(comparable(frame['owner']),comparable(identity),a.out,registration)
        migrating=not audit['raw_owner_equal']
        check(frame['normalized_phase_source']['passed'],'Different independently measured direct phase columns')
        bank={}
        for k,ref in frame['arrays'].items():
            path=a.out/ref['path'];check(digest(path)==ref['npz_sha256'],'Different phase frame member '+k)
            with np.load(path,allow_pickle=False) as zz:aa=zz['values'].copy()
            check(raw(aa)==ref['raw_sha256'] and list(aa.shape)==ref['shape'],'Different physical frame '+k);bank[k]=aa
        fine._reference=bank['H0'];check(np.array_equal(bank['H0'][:627,:627],F['H0']),'Old natural block changed')
        extended={e:dict(A=bank['A_'+e],W=bank['W_'+e]) for e in ends}
        cp=Contact(fine,48,1536,10.);co=Contact(old,48,1536,10.)
        par=parents[fields[target]['fixture']]
        p=argparse.Namespace(**par['parameters']);e=p.end
        def original_w(A):
            key='free' if len(A)==6 else 'sync';rows,W=F['A_'+key],F['W_'+key]
            check(A.shape==rows.shape and max(np.linalg.norm(A-rows,axis=1)/np.linalg.norm(rows,axis=1))<2e-10,'Different original controlled pose')
            return W
        old.whitener=original_w
        try:ex=Experiment(old,co,p)
        finally:del old.whitener
        ex.constraint_rows,ex.W=frames[e]
        ext=copy(ex);ext.shell=fine;ext.contact=cp;ext.iso=Isometry(fine);ext.constraint_rows=extended[e]['A'];ext.W=extended[e]['W']
        ext.Wrel=ext.W if e=='free' else None
        top,bottom=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sg))[:,None]) for sg in (1,-1))
        real=top if e=='free' else np.vstack((top,bottom[-1]));A=ext.constraint_rows;n=ex.W.shape[1]
        check(max(np.linalg.norm(real-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10 and np.array_equal(ext.W[:627,:n],ex.W)
              and not ext.W[627:,:n].any() and max(abs((A/np.linalg.norm(A,axis=1)[:,None])@ext.W).ravel())<1e-7,
              'Different measured admitted shell tangent')
        if migrating:physical_checks(old,fine,geometry_view,bank['H0'],ext.constraint_rows,ext.W,guard,a.out)
        audit['capture_sha256']=capture(fine,comparable(identity),a.out,guard)
        save(a.out/'frame_identity_audit.json',audit)
        def rule(order,nt,cap,fraction):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,a.kernel_cache_mib*fraction,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            grads,diagnostic=source_gradients(high.stream,fields,frame['owner'],a.out/'material_derivatives.npz',guard)
            check(diagnostic['computed_tiles']==0,'The original shared H060 source derivatives must come from disk')
            name=target;source=fields[name]
            ob=source['observed'];o=source['origin'];fixture=source['fixture']
            expected={'h060-fixed-sync-60':('sync','fixed',60),'h060-compliant-free-54':('free','compliant',54),'h060-compliant-sync-126':('sync','compliant',126)}
            check((p.end,p.gap,o['index'])==expected[target],'Wrong fixture or loading history')
            x,d=source['x'],source['d'];start_x=np.r_[x,np.zeros(12)];start_d=d;theta=np.deg2rad(o['theta_deg'])
            contract=dict(source=source['source_anchor'],source_result=plan['source_result'],source_x=raw(x),source_d=raw(d),
                          fixture=source['fixture'],index=o['index'],theta_deg=o['theta_deg'],gap=p.gap,end=p.end,contact=[48,1536,128.,1.],
                          W=raw(ext.W),A=raw(ext.constraint_rows),grid='g5t512',frame_sha256=digest(fp),producer=q['producer_sha256'])
            old_contract=contract.copy();old_id=sha256(json.dumps(old_contract,sort_keys=True).encode()).hexdigest()
            if migrating:
                contract={**old_contract,'original_contract_sha256':old_id,'current_native_chart':identity,'frame_recovery_implementation':digest(__file__)}
            cc=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            retained=LoadedControl(old,ex,co,ex.W,p,theta,cc);true=LoadedControl(fine,ext,cp,ext.W,p,theta,cc)
            if not true.soft:true.refine_contact_switch=True
            E=1000.*ob['shell_J'];details={k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            signed_g=grads[name]
            if migrating:E,g,details=high(start_x)
            else:
                g=signed_g;high.bind_signed(start_x,E,g,details)
            oldrule=ShellRule(None,'g5t512');oldrule.bind_signed(x,E,g[:627],details)
            prev=retained.read(oldrule,x,d);start=true.read(high,start_x,d);n=ex.W.shape[1]
            sub=np.r_[start[1][:n],start[1][-2:]] if true.soft else start[1][:n]
            check(np.allclose(sub,prev[1],rtol=2e-7,atol=2e-8) and abs(prev[2]['projected_inf']-ob['projected_inf'])<2e-8
                  and abs(start[2]['total_potential_J']-ob['total_potential_J'])<2e-10 and np.allclose(start[2]['finger_N'],ob['finger_N'],atol=2e-7,rtol=3e-7)
                  and abs(start[2]['drive_torque_Nm']-ob['drive_torque_Nm'])<3e-8 and start[2]['proper_pose'] and start[2]['constraint_residual']<1e-7,
                  'The actual H.6 state changed during phase embedding '+name)
            ctrl=true;orig_folder=a.out/'fields'/target;seed=start
            folder=orig_folder/('current_'+cc);folder.mkdir(exist_ok=True)
            previous=json.loads((orig_folder/'source_at_same_state.json').read_bytes());original=previous['expanded']
            if migrating:observe(original,start[2],a.out,'source_field_replay',(signed_g,g,ext.W))
            else:observe(original,start[2],a.out,'source_field_replay')
            check(previous['origin']==o and previous['registered']==source['source_anchor'] and (migrating or ctrl.operator_identity==original['operator_identity']) and
                  raw(start_x)==original['x_sha256'] and raw(start_d)==original['d_sha256'] and
                  np.allclose(start[1][n:n+12],previous['new_material_coordinates'],rtol=2e-7,atol=2e-8) and
                  abs(start[2]['projected_inf']-old_summary['fields'][target]['new_ginf'])<2e-8 and
                  all(abs(start[2][k]-original[k])<2e-8 for k in ('projected_inf','projected_l2','total_potential_J',
                  'upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')),'Different source at the measured input state')
            identity=cc
            def emit(v):
                with (folder/'gradient_trials.jsonl').open('a',encoding='utf8') as file:file.write(json.dumps(v,separators=(',',':'))+'\n')
            high.stream=ShoulderMomentTangent(high.stream,emit)
            ptrfile=folder/'progress.json';source_pointer=orig_folder/'progress.json'
            previous_pointer=source_pointer
            if restored_status.get('active_pointer'):
                rel=Path(restored_status['active_pointer'])
                check(not rel.is_absolute() and '..' not in rel.parts and rel.parts[:2]==('fields',target),'Unsafe resumed actual pointer')
                previous_pointer=a.out/rel
                check(previous_pointer.is_file(),'Actual resumed pointer missing')
            read_pointer=ptrfile if ptrfile.exists() else previous_pointer
            old_pointer=read_pointer==source_pointer
            previous_migration=not old_pointer and read_pointer!=ptrfile
            x,d=start_x,start_d;current=seed
            if read_pointer.is_file():
                ptr=json.loads(read_pointer.read_bytes());file=read_pointer.parent/ptr['file']
                expected_contract=old_contract if old_pointer else contract
                if previous_migration:
                    expected_contract=ptr['model_contract']
                    if expected_contract!=old_contract:
                        check(expected_contract.get('original_contract_sha256')==old_id and expected_contract['frame_recovery_implementation']==digest(__file__) and
                              {k:v for k,v in expected_contract.items() if k in old_contract and k!='phase_source'}==
                              {k:v for k,v in old_contract.items() if k!='phase_source'},'Changed resumed source lineage')
                    status['previous_numerical_contract']=sha256(json.dumps(expected_contract,sort_keys=True).encode()).hexdigest()
                check(digest(file)==ptr['state_sha256'] and ptr['model_contract']==expected_contract and ptr['origin']==o and
                      ptr['rule']=='g5t512','Different original or resumed G5 pointer')
                if old_pointer:check(ptr['state_sha256']==q['endpoint_sha256'] and digest(read_pointer)==q['pointer_sha256'],'Changed historical endpoint')
                with np.load(file,allow_pickle=False) as packed:
                    x=packed['x'].copy();d=packed['d'].copy();head=json.loads(packed['metadata'].item())
                check(head['origin']==o and head['model_contract']==expected_contract and head['observed']==ptr['observed'] and
                      raw(x)==ptr['x_sha256']==head['x_sha256'] and raw(d)==ptr['d_sha256']==head['d_sha256'] and
                      x.shape==(639,) and d.shape==(2,) and np.isfinite(d).all(),'Different historical or continued shape')
                bank=folder/('saved_g5_'+raw(x)+'.npz')
                if bank.is_file():
                    with np.load(bank,allow_pickle=False) as buff:gg=buff['gradient'].copy();meta=json.loads(buff['metadata'].item())
                    check(meta['owner']==identity and meta['x']==raw(x) and raw(gg)==meta['g'] and gg.shape==x.shape,'Different actual saved G5 gradient')
                    high.bind_signed(x,meta['Nmm'],gg,meta['material'])
                if old_pointer and q.get('restored_terminal_sha256') and not migrating:
                    prior_terminal=json.loads((orig_folder/'terminal.json').read_bytes());rec=prior_terminal['gradient_arrays']['shell_gradient'];path=orig_folder/rec['path']
                    check(digest(path)==rec['npz_sha256'] and prior_terminal['endpoint_sha256']==ptr['state_sha256'],'Different stationary terminal source')
                    with np.load(path,allow_pickle=False) as bb:sg=bb['values'].copy()
                    check(raw(sg)==rec['raw_sha256'] and sg.shape==x.shape,'Different stationary G5 derivative')
                    ob=prior_terminal['final'];high.bind_signed(x,1000.*ob['shell_J'],sg,{k:ob[k] for k in
                         ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
                current=ctrl.read(high,x,d);was=ptr['observed']
                if expected_contract==contract:check(was['operator_identity']==ctrl.operator_identity,'Different exact continuation operator')
                previous_gradient=None
                if previous_migration:
                    original_g=read_pointer.parent/('saved_g5_'+raw(x)+'.npz')
                    check(original_g.exists(),'The previous measured accepted gradient is missing')
                    with np.load(original_g,allow_pickle=False) as buff:sg=buff['gradient'].copy();meta=json.loads(buff['metadata'].item())
                    check(raw(sg)==meta['g'] and meta['x']==raw(x) and meta['owner']==status['previous_numerical_contract'],
                          'Different previously accepted material gradient or owner')
                    previous_gradient=(sg,high(x)[1],ext.W)
                observe(was,current[2],a.out,'accepted_field_replay',previous_gradient)
                if old_pointer or previous_migration:
                    snapshot(folder,x,d,o,contract,'g5t512',current[2])
                    save(a.out/'numeric_migration.json',dict(original_contract=expected_contract,current_contract=contract,
                         original_pointer_sha256=digest(read_pointer),original_endpoint=ptr['state_sha256'],current_pointer_sha256=digest(ptrfile),
                         original_and_current_x_sha256=raw(x),original_and_current_d_sha256=raw(d),
                         source_check_sha256=digest(a.out/'source_field_replay.json'),
                         endpoint_check_sha256=digest(a.out/'accepted_field_replay.json'),
                         natural_and_control_check_sha256=digest(a.out/'physical_frame_audit.json') if migrating else None,
                         scope='Original and successor checks are both registered; byte differences are listed in frame_identity_audit.json.'))
            elif q.get('pointer_sha256') or restored_status.get('active_pointer'):
                raise ValueError('A signed prior continuation pointer must be present')
            else:snapshot(folder,x,d,o,contract,'g5t512',current[2])
            if job['role']=='complete_saved_stationary_readback' and not (folder/'terminal.json').is_file():
                bind_stationary_readback(folder,orig_folder,ctrl,high,start,x,d,current,o,contract,q)
            energy,physical_gradient,material=high(x)
            save_gradient(folder,x,energy,physical_gradient,material,identity)
            status.update(stage='replayed actual candidate',active_pointer=str(ptrfile.relative_to(a.out)),frame_raw_equal=not migrating,source_geometry_tiles_repeated=diagnostic['computed_tiles'],
                original_frame_sha256=q['frame_sha256'],start=current[2],first_replay_traversals=high.traversals);publish()
            def keep(z,fingers,ob):
                u,sg,material=high(z);path=save_gradient(folder,z,u,sg,material,identity)
                snapshot(folder,z,fingers,o,contract,'g5t512',ob)
                for prior in folder.glob('saved_g5_*.npz'):
                    if prior!=path:prior.unlink()
                status.update(stage='G5 accepted descent',last=ob,gradient_sha256=raw(sg));publish()
            check(ptrfile.is_file(),'The accepted physical continuation must already be checkpointed')
            if job['role']=='complete_saved_stationary_readback':
                check(ctrl.allowed(current[2]) and (folder/'terminal.json').is_file(),
                      'The original independently signed field must already be stationary')
            if not ctrl.allowed(current[2]):
                x,d,current=correct(ctrl,high,x,d,current,keep,emit,guard)
            result=stationary_field(folder,ctrl,high,seed,(start_x,start_d),o,contract,guard,rule,source['prior_face'])
            status.update(stage=result['stage'],final=result['final'],terminal_sha256=digest(folder/'terminal.json'),
                          spectrum=result.get('spectrum_head'),source_axes={k:dict(stationary=v['stationary'],g=v['actual']['projected_inf'])
                              for k,v in result.get('source_axes',{}).items()});publish()
            return 0 if result['stage']=='complete' else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--tile-rings',type=int,default=4)
    a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Incomplete continued archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-2200:]));raise
