"""Continue one signed synchronous force peak using its current Koiter and contact tangents."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_sync_budget_captured_state_4f20805d import install
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def read(q, folder, *, materialize_native=True):
    r,pack=branch_archive(q['anchor'],folder)
    origin=q['anchor']
    with pack as z:
        for k,sha in origin['members'].items():
            check(r['outputs'][k]['sha256']==sha,'Changed signed budget member '+k)
        def doc(name):return json.loads(member(z,r,name))
        pfile=origin['pointer']
        status=doc('single_force_progress.json');p=doc(pfile)
        base=pfile.rsplit('/',1)[0]+'/'
        xstate=raw_arrays(z,r,base+p['file']);x=xstate['x'];d=xstate['d']
        meta=json.loads(xstate['metadata'].item());gfile=base+'saved_g5_'+raw(x)+'.npz'
        source=raw_arrays(z,r,gfile);g=source['gradient'];contract=p['model_contract']
        gm=json.loads(source['metadata'].item())
        obs=p['observed'];own=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        target=(contract['fixture'],contract['index'],p['origin']['direction'])
        check(target==('h040-compliant-sync',23,'increasing'), 'Expected the measured outgoing 115-degree history')
        h,gap,theta,frame_file,table,nf=.4,'compliant',115.,'frames.json','files',2
        source_frame=doc(frame_file);audit=doc('frame_identity_audit.json')
        cap=doc('captured_native/capture.json')
        check(r['solver_step']=='failure' and r['script_sha256']==origin['producer_sha256']
              and r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==status['continuation_plan']==origin['producer_plan_sha256']
              and doc('failure_small.json')['error']=='TimeoutError' and status['stage']=='G5 accepted descent'
              and status['target']==q['target'] and status['active_pointer']==pfile and status['last']==obs
              and status['original_frame_sha256']==r['outputs'][frame_file]['sha256']
              and status['frame_raw_equal'] and audit['raw_owner_equal'] and cap['owner']==audit['current_owner']
              and cap['owner']['source_geometry']==r['source_fields_sha256'] and len(cap['arrays'])==84,
              'Different source chart, calculation stage or budget')
        check((p['rule'],meta['rule'],contract['gap'],contract['end'],contract['contact'])==
              ('g5t512','g5t512',gap,'sync',[48,1536,128.,1.]) and
              abs(contract['theta_deg']-theta)<1e-12 and meta['origin']==p['origin'] and meta['model_contract']==contract
              and meta['observed']==obs and obs['source_rule']=='g5t512' and
              x.shape==g.shape==(639,) and d.shape==(2,) and raw(x)==p['x_sha256']==obs['x_sha256']==gm['x']
              and raw(d)==p['d_sha256']==obs['d_sha256'] and np.array_equal(d,obs['finger_travel_mm'])
              and (np.all(d>0) if nf else not np.any(d))
              and gm['owner']==own and raw(g)==gm['g']==status['gradient_sha256']==origin['shell_gradient_sha256']
              and abs(gm['Nmm']/1000.-obs['shell_J'])<1e-12 and obs['proper_pose']
              and obs['constraint_residual']<1e-7 and obs['projected_inf']>2e-5
              and origin['members'][base+p['file']]==p['state_sha256'],'Different last measured displacement, spring or physical gradient')
        def arr(ref):
            vv=raw_arrays(z,r,ref['path'])['values']
            check(raw(vv)==ref['raw_sha256'] and list(vv.shape)==ref['shape']
                  and r['outputs'][ref['path']]['sha256']==ref['npz_sha256']
                  and ('dtype' not in ref or vv.dtype.str==ref['dtype']),'Different raw archived array '+ref['path'])
            return vv
        frame={k:arr(source_frame[table][k]) for k in ('H0','A_sync','W_sync')}
        check((frame['H0'].shape,frame['A_sync'].shape,frame['W_sync'].shape)==((639,639),(7,639),(639,632))
              and raw(frame['A_sync'])==contract['A'] and raw(frame['W_sync'])==contract['W'],
              'Different native material reference or seven controlled rows')
        values={}
        for name,ref in cap['arrays'].items():
            v=arr(ref)
            if materialize_native:
                values[name]=v
            del v
        measured=dict(registration=origin,fixture=contract['fixture'],original_stage=status['stage'],initial=status['start'],
                      last=obs,owner=own,field_sha256=p['state_sha256'],material_gradient_sha256=raw(g),raw_geometry_arrays=len(cap['arrays']),
                      frame={k:dict(shape=list(v.shape),raw_sha256=raw(v)) for k,v in frame.items()},
                      actual_theta_deg=contract['theta_deg'],remaining_stationarity=obs['projected_inf'],allowed=632+nf,
                      equilibrium_accepted=False,source_integrations=0)
    return dict(arrays=values,native=cap,frame=frame,x=x,d=d,g=g,header=gm,origin=p['origin'],contract=contract,
                observed=obs,receipt=measured,h=h,gap=gap,owner=own,geometry=r['source_fields_sha256'])



def recover(a):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different partial Newton registration')
    q=json.loads(a.resume.read_bytes())
    r,pack=branch_archive(q,a.grid_dir/'partial')
    with pack as z:
        root=json.loads(member(z,r,'sync_newton_progress.json'))
        check(r['script_sha256']==digest(__file__)==root['producer_sha256'] and
              root['plan_sha256']==a.plan_sha256 and
              r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==a.plan_sha256,
              'Different Newton continuation or physical parent')
        for k in r['outputs']:
            rel=Path(k)
            if rel.is_absolute() or '..' in rel.parts or rel.suffix not in ('.json','.npz'):continue
            if k=='sync_newton_progress.json' or rel.parts[0]=='field':
                data=member(z,r,k);file=a.out/rel;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(data)


def run(a):
    from contact_resume_4f20805d import freeze
    check(a.plan_sha256==digest(a.plan),'Different synchronous Newton inputs')
    q=json.loads(a.plan.read_bytes());a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    for n,h in q['implementations'].items():
        check(digest(BASE/'scripts'/n)==h,'Different measured implementation '+n)
    parent=read(q,a.grid_dir/'parents',materialize_native=not a.verify_only);o=parent['origin'];old=parent['observed'];q0=q['anchor']
    save(a.out/'received_actual_budget.json',parent['receipt'])
    archive0,p0=archive(q['original_cycle'],a.grid_dir/'parents')
    with p0 as z:cycle=json.loads(member(z,archive0,'cycle.json'))
    p=argparse.Namespace(**cycle['parameters']);model=cycle['model_source_sha256']
    check(archive0['source_fields_sha256']==parent['geometry'] and
          (p.h,p.end,p.gap,p.gtol,p.K,p.M,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness)==
          (parent['h'],'sync',parent['gap'],2e-5,12,8,10.,48,1536,128.,1.)
          and (parent['gap']!='fixed' or model==parent['contract']['model'])
          and cycle['states'][o['index']]['theta_deg']==o['theta_deg'],
          'Different original contacts, loaded control, coefficients, tolerance or branch')
    if a.verify_only:return 0
    cfg=json.loads(DEFAULT.read_bytes());file=BASE/cfg['frozen_model_manifest']
    check(digest(file)==cfg['frozen_model_manifest_sha256'],'Different material model registration')
    manifest=json.loads(file.read_bytes())
    check(manifest['source_fields_sha256']==parent['geometry'],'Different natural geometry')
    for k,v in parent['geometry'].items():check(digest(a.cache/k)==v,'Different natural input '+k)
    recover(a)
    status_file=a.out/'sync_newton_progress.json'
    status=json.loads(status_file.read_bytes()) if status_file.exists() else dict(
        producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,origin=q0,field=parent['receipt']['field_sha256'])
    check(status['producer_sha256']==digest(__file__) and status['plan_sha256']==a.plan_sha256 and status['origin']==q0,
          'Different solver or accepted history')
    status['stage']='received original signed field and its own native model';save(status_file,status)
    stop=time.monotonic()+60.*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('Most recent G5 iterate and its 639 shell derivatives are saved')
    with tempfile.TemporaryDirectory(prefix='q151-actual-sync-newton-') as tmp:
        before=[Path(n).stem for n in model if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_source_fixed_tile_cache_4f20805d import attach
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_held_finger_vector_4f20805d import finger_vectors
        from contact_measured_force_phase_continue_4f20805d import save_gradient
        import contact_material_family_source_field_4f20805d as solver
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'A different physical implementation was imported')
        geom=Q151Geometry.from_cache(a.cache);shell=install(a.cache,a.grid_dir/'captured',parent,geom)
        A,W=parent['frame']['A_sync'],parent['frame']['W_sync'];g=shell.grid
        top,bot=[shell.frame(((g.d<=.1*D)&(g.side==sg))[:,None]) for sg in (1,-1)]
        rows=np.vstack((top,bot[-1]));err=np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1)
        check(max(err)<2e-10,'Changed upper mean pose or lower mean yaw')
        def reuse(rows):
            if rows.shape==A.shape:
                check(max(np.linalg.norm(A-rows,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Different seven loaded rows')
                return W
            check(rows.shape==top.shape and np.array_equal(rows,top),'Different unused released row set')
            return None
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ex.W=W;ex.Wrel=None;ex.constraint_rows=A
        cp=Contact(shell,48,1536,10.)
        c=parent['contract'];theta=np.deg2rad(c['theta_deg'])
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,parent['owner'])
        if not ctrl.soft:ctrl.refine_contact_switch=True
        check(ctrl.operator_identity==old['operator_identity'],'Different physical load operator')
        cache={}
        def emit(v):
            with (a.out/'material_tangent_events.jsonl').open('a',encoding='utf8') as stream:
                stream.write(json.dumps(v,separators=(',',':'))+'\n')
        def rule(order,nt,cap,fraction):
            name='g%dt%d'%(order,nt)
            st=StreamedShell(shell,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                             a.grid_dir,0.,a.tile_rings,guard)
            if fraction:
                cache[name]=attach(st,a.grid_dir,a.kernel_cache_mib*fraction,
                    dict(owner=parent['owner'],capture=q0['members']['captured_native/capture.json'],rule=name),guard)
            return ShellRule(ShoulderMomentTangent(st,emit) if fraction else st,name)
        high=rule(5,512,32,1.)
        try:
            x,d=parent['x'],parent['d'];gm=parent['header']
            high.bind_signed(x,gm['Nmm'],parent['g'],gm['material'])
            first=ctrl.read(high,x,d);obs=first[2]
            scalars=('membrane_J','bending_J','total_potential_J','projected_inf','projected_l2',
                     'upper_drive_torque_Nm','lower_drive_torque_Nm','amplitude_ratio')
            delta={k:abs(obs[k]-old[k]) for k in scalars}
            check(high.traversals==0 and max(delta.values())<2e-8 and np.allclose(obs['finger_N'],old['finger_N'],rtol=2e-7,atol=2e-8)
                  and obs['proper_pose'] and obs['constraint_residual']<1e-7,'Incorrect source or hand replay at the actual budget endpoint')
            status.update(stage='signed G5 shell gradient bound at actual budget endpoint',source_integrals_at_replay=high.traversals,
                          actual=obs,first_raw_g=raw(parent['g']),seven_control_row_errors=err.tolist(),
                          original_observable_absolute_differences=delta)
            save(status_file,status)
            if a.replay_only:return 0
            folder=a.out/'field';folder.mkdir(exist_ok=True);ptr=folder/'progress.json'
            if ptr.exists():
                curr=json.loads(ptr.read_bytes());pf=folder/curr['file'];check(digest(pf)==curr['state_sha256'],'Different current iterate')
                with np.load(pf,allow_pickle=False) as data:cx=data['x'].copy();cd=data['d'].copy()
                bank=folder/('saved_g5_'+raw(cx)+'.npz')
                if bank.is_file():
                    with np.load(bank,allow_pickle=False) as data:cg=data['gradient'].copy();md=json.loads(data['metadata'].item())
                    check(md['x']==raw(cx)==curr['x_sha256'] and raw(cd)==curr['d_sha256'] and md['g']==raw(cg)
                          and md['owner']==parent['owner'] and curr['model_contract']==c and
                          curr['observed']['operator_identity']==ctrl.operator_identity,'Wrong current iterate or gradient')
                    high.bind_signed(cx,md['Nmm'],cg,md['material'])
            original_snapshot=solver.snapshot
            def checkpoint(dest,cx,cd,origin,identity,source,observed):
                check(dest==folder and identity==c and source==high.name and observed['operator_identity']==ctrl.operator_identity,
                      'Different accepted Newton field')
                key=raw(cx)
                if key not in high.values:
                    # Multiple unsuccessful line searches can evict the last accepted field from the in-memory cache.
                    bank=dest/('saved_g5_'+key+'.npz')
                    check(bank.is_file(),'Missing the previous accepted material derivative')
                    with np.load(bank,allow_pickle=False) as ds:
                        sg=ds['gradient'].copy();md=json.loads(ds['metadata'].item())
                    check(md['owner']==parent['owner'] and md['x']==key and md['g']==raw(sg)
                          and abs(md['Nmm']/1000.-observed['shell_J'])<1e-12,
                          'Different material derivative for this accepted field')
                    high.bind_signed(cx,md['Nmm'],sg,md['material'])
                before=high.traversals;u,sg,material=high(cx)
                check(high.traversals==before,'The accepted physical field has no cached material derivative')
                retained=save_gradient(dest,cx,u,sg,material,parent['owner'])
                result=original_snapshot(dest,cx,cd,origin,identity,source,observed)
                status.update(stage='accepted actual G5 field',last=observed,active_pointer='field/progress.json',
                              shell_gradient=raw(sg),saved_gradient_file=str(retained.relative_to(a.out)))
                save(status_file,status)
                for old_file in dest.glob('saved_g5_*.npz'):
                    if old_file!=retained:old_file.unlink()
                return result
            solver.snapshot=checkpoint
            try:term=solver.stationary_field(folder,ctrl,high,first,(x,d),o,c,guard,rule)
            finally:solver.snapshot=original_snapshot
            status.update(stage=term['stage'],final=term['final'],terminal_sha256=digest(folder/'terminal.json'),
                          source_axes=term.get('source_axes'),spectrum_head=term.get('spectrum_head'))
            save(status_file,status)
            if term['stage']!='complete':return 2
            with np.load(folder/term['endpoint'],allow_pickle=False) as ds:tx,td=ds['x'].copy(),ds['d'].copy()
            stats=cp.value(tx,theta,td,p.penalty)[4]
            status['finger_vectors']=finger_vectors(cp,tx,theta,td,p.penalty,stats,guard)
            status['effective_classification']=term['spectrum_head']['classification']
            if ctrl.soft and status['effective_classification'] in ('inconclusive_active_set_switch_at_probe','inconclusive_contact_tangent_calibration'):
                from contact_soft_same_field_finger_probes_4f20805d import refine_measured
                spec=json.loads((folder/'spectrum.json').read_bytes())
                check(spec['owner']==[raw(tx),raw(td),ctrl.operator_identity],'Different terminal spectrum')
                ref=refine_measured(spec['spectrum'],cp,tx,theta,td,p.penalty,W,p.finger_stiffness,p.hessian_step,p.gtol,guard)
                save(a.out/'same_field_two_spring_probes.json',ref);status['effective_classification']=ref['final_classification']
            save(status_file,status);return 0
        finally:
            high.stream.close()
            if cache:save(a.out/'fixed_source_cache.json',cache)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','out','grid-dir','plan'):ap.add_argument('--'+name,required=True,type=Path)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--verify-only',action='store_true');ap.add_argument('--replay-only',action='store_true')
    ap.add_argument('--minutes',type=float,default=270.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--kernel-cache-mib',type=float,default=7000.);a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('Incomplete partial archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]));raise
