"""Continue the measured 0.4 mm fixed/synchronous 105-degree return field after explicit native chart verification."""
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
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_measured_native_phase_groups_4f20805d import actual_native
from contact_material_family_source_field_4f20805d import stationary_field
from contact_selected_phase_gradient_polish_4f20805d import correct
from contact_measured_phase_frame_equivalence_4f20805d import classify,physical_checks,observe,capture


def restore(q,folder,target,grid,own=None,preserve_local=False):
    r,pack=branch_archive(q,grid)
    with pack as z:
        def copy_one(name):
            relative=Path(name)
            check(not relative.is_absolute() and '..' not in relative.parts,'Unsafe member')
            path=folder/relative;path.parent.mkdir(exist_ok=True,parents=True);path.write_bytes(member(z,r,name))
        if own is None:
            s=json.loads(member(z,r,'phase_source_summary.json'))
            check(r['script_sha256']==q['producer_sha256']==s['producer_sha256'] and s['plan_sha256']==q['original_plan_sha256'] and
                  r['outputs']['phase_source_summary.json']['sha256']==q['summary_sha256'] and
                  r['outputs']['frames.json']['sha256']==q['frames_sha256'] and r['outputs']['source_material_tiles.npz']['sha256']==q['tiles_sha256']
                  and s['fields'][target]['initial_sha256']==r['outputs']['fields/'+target+'/initial.json']['sha256'],
                  'Different original measured fields or frame')
            fr=json.loads(member(z,r,'frames.json'))
            for key in ['frames.json','source_material_tiles.npz','fields/'+target+'/initial.json']+[v['path'] for v in fr['files'].values()]:
                copy_one(key)
            prefix='fields/'+target+'/'
            exists=prefix+'progress.json' in r['outputs']
            check(exists==bool(q.get('pointer_sha256')),'Different original progress status')
            if exists:
                ptr=json.loads(member(z,r,prefix+'progress.json'));state=prefix+ptr['file']
                check(r['outputs'][prefix+'progress.json']['sha256']==q['pointer_sha256'] and
                      r['outputs'][state]['sha256']==ptr['state_sha256']==q['endpoint_sha256'],'Different last source iterate')
                if not preserve_local:
                    copy_one(prefix+'progress.json');copy_one(state)
            return s
        summary=json.loads(member(z,r,'single_force_progress.json'))
        check(r['script_sha256']==digest(__file__) and r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==own and
              summary['continuation_plan']==own and summary['target']==target,'Different single-field producer')
        for key in r['outputs']:
            path=Path(key)
            if ((key=='single_force_progress.json' or (key.startswith('fields/'+target+'/') and path.suffix in ('.json','.npz')))
                    and '..' not in path.parts and not path.is_absolute()):copy_one(key)


def save_gradient(folder,x,u,g,parts,contract):
    target=folder/('saved_g5_'+raw(x)+'.npz')
    meta=dict(owner=contract,x=raw(x),numeric_shape=list(g.shape),g=raw(g),Nmm=float(u),material=parts)
    if not target.exists():
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as stream:
            tmp=Path(stream.name);np.savez_compressed(stream,gradient=g,metadata=json.dumps(meta,sort_keys=True))
            stream.flush();os.fsync(stream.fileno())
        tmp.replace(target)
    return target


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different continuation input')
    job=json.loads(a.plan.read_bytes());q=job['actual_source'];target=job['target']
    op=BASE/job['original_plan'];check(digest(op)==q['original_plan_sha256'],'Different parent parameters')
    plan=json.loads(op.read_bytes())
    for name,hc in {**plan['implementations'],**job['implementations']}.items():
        check(digest(BASE/'scripts'/name)==hc,'Different registered method '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    registration=job['failed_attempt'];receipt=BASE/registration['receipt_path']
    check(digest(receipt)==registration['receipt_sha256'],'Different previously published strict frame failure')
    rr=json.loads(receipt.read_bytes());ff=receipt.parent/'output'/'failure_small.json'
    check(rr['source_sha']==registration['source_sha'] and rr['case']==registration['case'] and
          rr['solver_step']=='failure' and rr['script_sha256']==registration['producer_sha256'] and
          digest(ff)==rr['outputs']['failure_small.json']['sha256']==registration['failure_sha256'] and
          json.loads(ff.read_bytes())['message']=='Different phase source frame' and
          rr['outputs']['frames.json']['sha256']==q['frames_sha256'] and
          rr['outputs']['fields/'+target+'/progress.json']['sha256']==q['pointer_sha256'],
          'Different failed frame comparison, original frame or retained true field')
    prior=a.out/'single_force_progress.json'
    preserve=prior.is_file()
    if preserve:
        known=json.loads(prior.read_bytes())
        check(known['continuation_plan']==a.plan_sha256 and known['target']==target and known['origin']==q,'Different local continuation')
    old_summary=restore(q,a.out,target,a.grid_dir/'source-registration',preserve_local=preserve)
    if a.resume:
        check(digest(a.resume)==a.resume_sha256,'Different continued archive registration')
        restore(json.loads(a.resume.read_bytes()),a.out,target,a.grid_dir/'continued-registration',a.plan_sha256)
    restored_status=json.loads(prior.read_bytes()) if prior.is_file() else {}
    parents,seen,donor=actual_native(plan,a.grid_dir/'sources')
    selected=seen[target];fixture=selected['fixture'];p0=parents[fixture]['parameters']
    check((plan['thickness_mm'],fixture,selected['origin']['index'],p0['end'],p0['gap']) in
          ((.4,'h040-fixed-sync',123,'sync','fixed'),),'Unexpected physical source or selection')
    first=next(iter(parents.values()));h=plan['thickness_mm']
    check(all((v['geometry'],v['model'])==(first['geometry'],first['model']) for v in parents.values()),'Different model families')
    defaults=json.loads(DEFAULT.read_bytes());mp=BASE/defaults['frozen_model_manifest']
    check(digest(mp)==defaults['frozen_model_manifest_sha256'],'Wrong frozen definition')
    manifest=json.loads(mp.read_bytes());check(manifest['source_fields_sha256']==first['geometry'],'Wrong geometry')
    for name,want in first['geometry'].items():check(digest(a.cache/name)==want,'Different geometry '+name)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('The actual accepted single-field state and available G5 gradient remain saved')
    status=dict(continuation_plan=a.plan_sha256,target=target,origin=q,stage='original source restored')
    if restored_status.get('active_pointer'):status['active_pointer']=restored_status['active_pointer']
    def publish():save(a.out/'single_force_progress.json',status)
    publish()
    with tempfile.TemporaryDirectory(prefix='held-real-phase-source-') as td:
        before=[Path(k).stem for k in first['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_F15_append_direct_midphases_4f20805d import build,normalized_source_probes
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_multiple_source_tiles_4f20805d import evaluate_many
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(frozen,first['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Loaded mechanics differs from the archived native fixture')
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,12,8,h,grid_dir=a.grid_dir);old._geom=tiled;old._reference=donor['H0']
        fine=shared_shell(old);basis=build(old,fine,tiled,lambda _:guard())
        check((basis['old_size'],basis['fine_size'])==(627,639) and len(basis['appended_order'])==12,'Wrong physical chart')
        phase=dict(retained=basis['old_chart_order'],added=basis['appended_order'],
                    native_coefficients={k:raw(fine.enrichment_coeff[k]) for k in basis['appended_order']})
        same_grid=dict(coordinates={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},phase=phase,
                       source_geometry=first['geometry'],native_donor=raw(donor['H0']),plan=q['original_plan_sha256'])
        frame_file=a.out/'frames.json';ends={v['parameters']['end'] for v in parents.values()}
        frame0={};frame1={}
        def load_arrays(refs):
            out={}
            for k,r in refs.items():
                path=a.out/r['path'];check(digest(path)==r['npz_sha256'],'Changed frame member '+k)
                with np.load(path,allow_pickle=False) as z:arr=z['values'].copy()
                check(raw(arr)==r['raw_sha256'] and list(arr.shape)==r['shape'],'Changed frame values '+k);out[k]=arr
            return out
        for end in sorted(ends):
            top,bot=(old.frame(((old.grid.d<=.1*D)&(old.grid.side==sg))[:,None]) for sg in (1,-1))
            check(max(np.linalg.norm(top-donor['A'],axis=1)/np.linalg.norm(donor['A'],axis=1))<2e-10,'Wrong retained upper control')
            A=donor['A'] if end=='free' else np.vstack((top,bot[-1]));frame0[end]=(A,None)
        check(frame_file.is_file(),'Saved natural boundary frame missing')
        saved=json.loads(frame_file.read_bytes())
        audit=classify(saved['owner'],same_grid,a.out,registration)
        migrating=not audit['raw_owner_equal']
        bank=load_arrays(saved['files']);fine._reference=bank['H0']
        check(np.array_equal(fine._reference[:627,:627],donor['H0']),'Wrong embedded natural source')
        for end in ends:
            a0,w0,a1,w1=(bank[k+'_'+end] for k in ('old_A','old_W','A','W'));n=627-len(a0)
            fa,fb=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sg))[:,None]) for sg in (1,-1))
            actual=fa if end=='free' else np.vstack((fa,fb[-1]))
            check(max(np.linalg.norm(a0-frame0[end][0],axis=1)/np.linalg.norm(a0,axis=1))<2e-10 and
                  max(np.linalg.norm(a1-actual,axis=1)/np.linalg.norm(a1,axis=1))<2e-10 and
                  np.array_equal(w1[:627,:n],w0) and not np.any(w1[627:,:n]) and
                  np.max(abs((a1/np.linalg.norm(a1,axis=1)[:,None])@w1))<1e-7,'Different restored material control')
            frame0[end]=(a0,w0);frame1[end]=dict(A=a1,W=w1)
        check(saved['source_check']['passed'] and saved['owner']['phase']==old_summary['phase_source'],'Different signed source material directions')
        if migrating:physical_checks(old,fine,tiled,bank['H0'],frame1['sync']['A'],frame1['sync']['W'],guard,a.out)
        audit['capture_sha256']=capture(fine,same_grid,a.out,guard)
        save(a.out/'frame_identity_audit.json',audit)
        cp=Contact(fine,48,1536,10.);original_contact=Contact(old,48,1536,10.)
        exs={};im={};params={}
        for fixture in (selected['fixture'],):
            fp=parents[fixture]
            p=argparse.Namespace(**fp['parameters']);end=p.end;A0,W0=frame0[end]
            def whiten(rows):
                if len(rows)==len(A0):want,value=A0,W0
                else:want,value=donor['A'],donor['W']
                check(max(np.linalg.norm(rows-want,axis=1)/np.linalg.norm(want,axis=1))<2e-10,'Changed physical pose')
                return value
            old.whitener=whiten
            try:base=Experiment(old,original_contact,p)
            finally:del old.whitener
            base.constraint_rows=A0;base.W=W0;ex=copy(base);ex.shell=fine;ex.W=frame1[end]['W'];ex.constraint_rows=frame1[end]['A']
            ex.Wrel=ex.W if end=='free' else None;ex.iso=Isometry(fine)
            exs[fixture]=ex;im[fixture]=base;params[fixture]=p
        def rule(o,n,cap,f):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',n,None,cap,o,a.grid_dir,a.kernel_cache_mib*f,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(o,n))
        high=rule(5,512,32,1.);tile=a.out/'source_material_tiles.npz'
        try:
            with np.load(tile,allow_pickle=False) as packed:tm=json.loads(packed['metadata'].item())
            check(tm['done']==len(high.stream.schedule) and tm['identity']['names']==list(seen),'Incomplete previous shared source calculation')
            z0={k:np.r_[r['x'],np.zeros(12)] for k,r in seen.items()}
            src,times=evaluate_many(high.stream,z0,saved['owner'],restore=tile)
            check(times['new_geometry_tiles']==0,'A completed source integration was unexpectedly repeated')
            ex=exs[fixture];co=im[fixture];p=params[fixture];o=selected['origin'];theta=np.deg2rad(o['theta_deg'])
            contract=dict(geometry=first['geometry'],model=first['model'],h_mm=h,fixture=fixture,gap=p.gap,end=p.end,
                   index=o['index'],theta_deg=o['theta_deg'],direction=o['direction'],source_x=raw(selected['x']),source_d=raw(selected['d']),
                   source='g5t512',original=parents[fixture]['registration'],contact=[48,1536,128.,1.],native_W=raw(co.W),
                   W=raw(ex.W),A=raw(ex.constraint_rows),phase_source=saved['owner']['phase'],producer=q['producer_sha256'])
            old_contract=contract.copy();old_id=sha256(json.dumps(old_contract,sort_keys=True).encode()).hexdigest()
            if migrating:
                contract={**old_contract,'phase_source':phase,'original_contract_sha256':old_id,
                          'current_native_chart':same_grid,'frame_recovery_implementation':digest(__file__)}
            identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            ctrl=LoadedControl(fine,ex,cp,ex.W,p,theta,identity)
            ctrl.refine_contact_switch=True
            orig_folder=a.out/'fields'/target
            folder=orig_folder/('current_'+identity)
            folder.mkdir(exist_ok=True)
            start_x=z0[target];start_d=selected['d'];old_E,old_g,old_parts=src[target]
            previous=json.loads((orig_folder/'initial.json').read_bytes());original=previous['source_enriched']
            check(previous['native_original']==o and original['x_sha256']==raw(start_x) and original['d_sha256']==raw(start_d),
                  'Different registered starting field')
            if migrating:
                E,g,parts=high(start_x)
                seed=ctrl.read(high,start_x,start_d)
                work=np.asarray(previous['added_orthogonalized_coordinates']);new_work=seed[1][co.W.shape[1]:co.W.shape[1]+12]
                delta=float(np.max(abs(work-new_work)))
                save(a.out/'twelve_material_works.json',dict(original=work.tolist(),current=new_work.tolist(),max_absolute=delta))
                check(np.allclose(work,new_work,rtol=2e-7,atol=2e-8),'The twelve combined shell and contact phase derivatives differ')
                observe(original,seed[2],a.out,'source_field_replay',(old_g,g,ex.W))
            else:
                high.bind_signed(start_x,old_E,old_g,old_parts);seed=ctrl.read(high,start_x,start_d)
                check(ctrl.operator_identity==original['operator_identity'],'Different exact-source operator')
                observe(original,seed[2],a.out,'source_field_replay')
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
            check(read_pointer.is_file(),'Missing actual G5 return iterate')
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
                  x.shape==(639,) and np.array_equal(d,np.zeros(2)),'Different historical or continued shape')
            bank=folder/('saved_g5_'+raw(x)+'.npz')
            if bank.is_file():
                with np.load(bank,allow_pickle=False) as buff:gg=buff['gradient'].copy();meta=json.loads(buff['metadata'].item())
                check(meta['owner']==identity and meta['x']==raw(x) and raw(gg)==meta['g'] and gg.shape==x.shape,'Different actual saved G5 gradient')
                high.bind_signed(x,meta['Nmm'],gg,meta['material'])
            current=ctrl.read(high,x,d);was=ptr['observed']
            if expected_contract==contract:check(was['operator_identity']==ctrl.operator_identity,'Different exact continuation operator')
            previous_gradient=None
            if previous_migration:
                original_g=read_pointer.parent/('saved_g5_'+raw(x)+'.npz')
                check(original_g.exists(),'The previous measured accepted gradient is missing')
                with np.load(original_g,allow_pickle=False) as buff:sg=buff['gradient'].copy();meta=json.loads(buff['metadata'].item())
                check(raw(sg)==meta['g'] and meta['x']==raw(x) and meta['owner']==status['previous_numerical_contract'],
                      'Different previously accepted material gradient or owner')
                previous_gradient=(sg,high(x)[1],ex.W)
            observe(was,current[2],a.out,'accepted_field_replay',previous_gradient)
            if old_pointer or previous_migration:
                snapshot(folder,x,d,o,contract,'g5t512',current[2])
                save(a.out/'numeric_migration.json',dict(original_contract=expected_contract,current_contract=contract,
                     original_pointer_sha256=digest(read_pointer),original_endpoint=ptr['state_sha256'],current_pointer_sha256=digest(ptrfile),
                     original_and_current_x_sha256=raw(x),original_and_current_d_sha256=raw(d),
                     source_check_sha256=digest(a.out/'source_field_replay.json'),
                     endpoint_check_sha256=digest(a.out/'accepted_field_replay.json'),
                     natural_and_control_check_sha256=digest(a.out/'physical_frame_audit.json') if migrating else None,
                     scope='Original coordinates and controls are replayed in the authenticated signed admitted frame. The measured chart differs in recorded floating-point fields.'))
            energy,physical_gradient,material=high(x)
            save_gradient(folder,x,energy,physical_gradient,material,identity)
            status.update(stage='replayed actual candidate',active_pointer=str(ptrfile.relative_to(a.out)),frame_raw_equal=not migrating,capture_sha256=audit['capture_sha256'],source_geometry_tiles_repeated=times['new_geometry_tiles'],
                original_frame_sha256=q['frames_sha256'],start=current[2],first_replay_traversals=high.traversals);publish()
            def keep(z,fingers,ob):
                u,sg,material=high(z);path=save_gradient(folder,z,u,sg,material,identity)
                snapshot(folder,z,fingers,o,contract,'g5t512',ob)
                for prior in folder.glob('saved_g5_*.npz'):
                    if prior!=path:prior.unlink()
                status.update(stage='G5 accepted descent',last=ob,gradient_sha256=raw(sg));publish()
            if not ptrfile.exists():snapshot(folder,x,d,o,contract,'g5t512',current[2])
            if not ctrl.allowed(current[2]):
                x,d,current=correct(ctrl,high,x,d,current,keep,emit,guard)
            result=stationary_field(folder,ctrl,high,seed,(start_x,start_d),o,contract,guard,rule)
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
