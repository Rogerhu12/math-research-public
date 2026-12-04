"""Continue actual H.8 source histories in the same pose and finger controls with twelve additional material directions."""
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
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H080_sync_held_phase_archive_4f20805d import actual_fields
from contact_H080_sync_missing_phase_work_4f20805d import source_gradients
from contact_actual_family_virtual_work_4f20805d import phase_reference
from contact_material_family_source_field_4f20805d import stationary_field
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def restore(a):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different measured phase continuation')
    rec=json.loads(a.resume.read_bytes());rr,pack=branch_archive(rec,a.grid_dir/'partial')
    with pack as z:
        m=json.loads(member(z,rr,'phase_work_summary.json'))
        check(m['plan']==a.plan_sha256 and m['producer']==rr['script_sha256']==digest(__file__),'Different predecessor implementation')
        for key in rr['outputs']:
            rel=Path(key)
            if rel.is_absolute() or '..' in rel.parts:continue
            if key in ('phase_work_summary.json','frame.json','material_derivatives.npz') or (
                    rel.parts[0] in ('reference_arrays','fields') and rel.suffix in ('.npz','.json','.jsonl')):
                path=a.out/rel;path.parent.mkdir(exist_ok=True,parents=True);path.write_bytes(member(z,rr,key))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different H.8 source phase registration')
    plan=json.loads(a.plan.read_bytes())
    for k,v in plan['implementations'].items():check(digest(BASE/'scripts'/k)==v,'Different registered implementation '+k)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True);restore(a)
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
    doc=a.out/'phase_work_summary.json'
    summary=json.loads(doc.read_bytes()) if doc.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),fields={},stage='measured F15 source histories')
    check(summary['plan']==a.plan_sha256 and summary['producer']==digest(__file__),'Different physical history')
    def emit():save(doc,summary)
    emit()
    with tempfile.TemporaryDirectory(prefix='actual-H080-source-phase-') as tmp:
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
        from contact_F15_append_direct_midphases_4f20805d import build,normalized_source_probes
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from q151_ritz import D
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],'Different loaded physical implementation')
        geom=Q151Geometry.from_cache(a.cache);old=FreeShell(a.cache,16,128,12,8,.8,grid_dir=a.grid_dir)
        geometry_view=TiledGeometry(geom);old._geom=geometry_view;old._reference=F['H0'];fine=shared_shell(old)
        chart=build(old,fine,geometry_view,lambda _:guard())
        check((old.size,fine.size)==(627,639) and len(chart['appended_order'])==12,'Different retained material chart')
        ends={p['parameters']['end'] for p in parents.values()}
        frames={end:(F['A_'+end],F['W_'+end]) for end in ends}
        identity=dict(parent_matrices={k:raw(v) for k,v in F.items()},new_chart={k:raw(fine.enrichment_coeff[k]) for k in chart['appended_order']},
                      old_grid={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},plan=a.plan_sha256,geometry=geometry)
        fp=a.out/'frame.json'
        if fp.exists():
            q=json.loads(fp.read_bytes());check(q['owner']==identity,'Different registered H.8 phase chart')
            bank={}
            for k,ref in q['arrays'].items():
                f=a.out/ref['path'];check(digest(f)==ref['npz_sha256'],'Different phase frame member '+k)
                with np.load(f,allow_pickle=False) as zz:aa=zz['values'].copy()
                check(raw(aa)==ref['raw_sha256'] and list(aa.shape)==ref['shape'],'Different physical frame '+k);bank[k]=aa
            fine._reference=bank['H0'];check(np.array_equal(bank['H0'][:627,:627],F['H0']),'Old natural block changed')
            extended={e:dict(A=bank['A_'+e],W=bank['W_'+e]) for e in ends}
        else:
            checkrep=normalized_source_probes(old,fine,geometry_view);check(checkrep['passed'],'Direct phase columns differ')
            extended,refc=phase_reference(old,fine,F['H0'],frames);arr={'H0':fine.reference_stiffness()}
            for e,f in extended.items():arr.update({'A_'+e:f['A'],'W_'+e:f['W']})
            save(fp,dict(owner=identity,arrays=preserve_arrays(a.out,arr),natural_reference=refc,
                         normalized_phase_source=dict(columns=checkrep['columns'],passed=checkrep['passed'],threshold=checkrep['threshold'])))
        cp=Contact(fine,48,1536,10.);co=Contact(old,48,1536,10.)
        exs={}
        for fi,par in parents.items():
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
            exs[fi]=(ex,ext,p)
        def rule(order,nt,cap,fraction):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,a.kernel_cache_mib*fraction,4,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            grads,fresh,diagnostic=source_gradients(high.stream,fields,identity,a.out/'material_derivatives.npz',guard)
            summary['shared_source_work']=diagnostic;ready={}
            for name,source in fields.items():
                ex,ext,p=exs[source['fixture']];ob=source['observed'];o=source['origin']
                x,d=source['x'],source['d'];z=np.r_[x,np.zeros(12)];theta=np.deg2rad(o['theta_deg'])
                contract=dict(source=source['source_anchor'],source_result=plan['source_result'],source_x=raw(x),source_d=raw(d),
                              fixture=source['fixture'],index=o['index'],theta_deg=o['theta_deg'],gap=p.gap,end=p.end,contact=[48,1536,128.,1.],
                              W=raw(ext.W),A=raw(ext.constraint_rows),grid='g5t512',frame_sha256=digest(fp),producer=digest(__file__))
                cc=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
                retained=LoadedControl(old,ex,co,ex.W,p,theta,cc);true=LoadedControl(fine,ext,cp,ext.W,p,theta,cc)
                if not true.soft:true.refine_contact_switch=True
                details=fresh if ob is None else {k:ob[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                E=1000.*details['shell_J']
                g=grads[name];oldrule=ShellRule(None,'g5t512');oldrule.bind_signed(x,E,g[:627],details)
                prev=retained.read(oldrule,x,d);high.bind_signed(z,E,g,details);start=true.read(high,z,d);n=ex.W.shape[1]
                sub=np.r_[start[1][:n],start[1][-2:]] if true.soft else start[1][:n]
                obs0=prev[2]
                check(n==620 and len(prev[1])==622 and len(start[1])==634 and
                      np.allclose(sub,prev[1],rtol=2e-7,atol=2e-8) and abs(start[2]['total_potential_J']-obs0['total_potential_J'])<2e-10 and
                      np.allclose(start[2]['finger_N'],obs0['finger_N'],atol=2e-7,rtol=3e-7) and
                      abs(start[2]['drive_torque_Nm']-obs0['drive_torque_Nm'])<3e-8 and start[2]['proper_pose'] and start[2]['constraint_residual']<1e-7,
                      'The actual synchronous field changed during phase embedding '+name)
                if ob is not None:
                    check(abs(obs0['projected_inf']-ob['projected_inf'])<2e-8 and
                          abs(obs0['total_potential_J']-ob['total_potential_J'])<2e-10 and
                          np.allclose(obs0['finger_N'],ob['finger_N'],rtol=3e-7,atol=2e-7) and
                          all(abs(obs0[k]-ob[k])<3e-8 for k in ('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm')),
                          'Original G5 field or its separate upper/lower reactions changed '+name)
                else:
                    row=source['native']
                    check(np.allclose(obs0['finger_N'],[f['outward_center_force_N'] for f in row['fingers']],rtol=3e-7,atol=2e-7)
                          and abs(obs0['drive_torque_Nm']-row['drive_torque_Nm'])<3e-8,'Different original finger forces or total torque')
                # Preserve every true initial G5 jet derivative; the endpoint for any later correction has its own owner.
                saved_source=a.out/'fields'/name/'same_source';saved_source.mkdir(parents=True,exist_ok=True)
                prior_arrays=preserve_arrays(saved_source,
                                             {'x':x,'d':d,'shell_gradient':g})

                root=a.out/'fields'/name;root.mkdir(parents=True,exist_ok=True);orig=root/'source_at_same_state.json'
                save(orig,dict(origin=o,registered=source['source_anchor'],prior_status=source['original_status'],retained=prev[2],expanded=start[2],
                               source_arrays=prior_arrays,source_arrays_directory='same_source',
                               retained_dimension=len(prev[1]),expanded_dimension=len(start[1]),new_material_coordinates=start[1][n:n+12].tolist(),
                               added_physical_columns=chart['appended_order'],new_coordinates='twelve measured natural-metric combinations'))
                summary['fields'][name]=dict(same_state_sha256=digest(orig),old_ginf=prev[2]['projected_inf'],new_ginf=start[2]['projected_inf'],
                                             added_ginf=float(max(abs(start[1][n:n+12]))),prior_status=source['original_status'])
                ready[name]=(true,start,(z,d),contract)
            summary['stage']='all registered true phase derivatives measured';emit()
            def record(data):
                with (a.out/'material_matrix_events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(data)+'\n')
            high.stream=ShoulderMomentTangent(high.stream,record)
            for name in plan['targets']:
                source=fields[name];ctrl,start,seed,contract=ready[name];root=a.out/'fields'/name
                t=stationary_field(root,ctrl,high,start,seed,source['origin'],contract,guard,rule,source['prior_face'])
                summary['fields'][name].update(final=t['final'],terminal_sha256=digest(root/'terminal.json'),stage=t['stage'],spectrum=t.get('spectrum_head'))
                emit()
            summary['stage']='registered physical corrections processed';emit()
            return 0 if all(summary['fields'][name]['stage']=='complete' for name in plan['targets']) else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):ap.add_argument('--'+k,required=True,type=Path)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--minutes',type=float,default=270.);a=ap.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):ap.error('The signed continuation and its hash must be provided together')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-2400:]));raise
