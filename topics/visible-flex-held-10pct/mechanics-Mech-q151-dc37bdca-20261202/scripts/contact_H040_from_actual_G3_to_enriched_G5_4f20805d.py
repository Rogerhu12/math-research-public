"""Correct the actual saved H040 M12 or M16 iterate directly on the enriched G5 shell chart."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[variable]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H040_actual_angular_budget_phase_input_4f20805d import read_partial
from contact_F15_native_frame_replay_4f20805d import preserve_arrays
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_H040_free_K24_material_peak_chart_4f20805d import build,extended_frame
from contact_H040_free_K24_material_peak_equilibrium_4f20805d import stationary_field
from contact_held_finger_vector_4f20805d import optional_vectors


def restore(a):
    if not a.resume:return
    check(digest(a.resume)==a.resume_sha256,'Different partial archive registration')
    registration=json.loads(a.resume.read_bytes())
    rr,pack=branch_archive(registration,a.grid_dir/'partial')
    with pack as z:
        rec=json.loads(member(z,rr,'phase_work_summary.json'))
        check((rec['plan'],rec['producer'])==(a.plan_sha256,digest(__file__)) and rr['script_sha256']==rec['producer'],
              'Different checkpoint producer or numerical chart')
        for key in rr['outputs']:
            rel=Path(key)
            if rel.is_absolute() or '..' in rel.parts:continue
            take=(key in ('phase_work_summary.json','phase_frame.json','material_work.npz','same_field.json') or
                  (rel.parts[0] in ('reference_arrays','field','initial_fine') and rel.suffix in ('.npz','.json','.jsonl')))
            if take:
                dst=a.out/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(member(z,rr,key))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different actual H040 phase registration')
    plan=json.loads(a.plan.read_bytes())
    for name,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Different registered numerical implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    q=plan['partial'];parent=read_partial(q,a.grid_dir/'actual-budget')
    x,d,frame,root,prior,observed=(parent[k] for k in ('x','d','frame','physics','contract','observed'))
    n=len(x);w0=n-6;m=prior['M'];nf=2 if q['gap']=='compliant' else 0
    phys=root['parameters'];A0,W0,H0=(frame[k] for k in ('A','W','H0'))
    check(plan['coordinates']==[n,w0,nf] and (nf,m,q['theta_deg']) in ((0,12,75.),(2,16,270.)),
          'Different actual angular iterate or remaining displacement directions')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry')
    manifest=json.loads(mf.read_bytes());check(root['geometry']==manifest['source_fields_sha256'],'Different native source fields')
    for name,h in root['geometry'].items():check(digest(a.cache/name)==h,'Different natural-shell input '+name)
    stop=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('The accepted physical field and completed material work are retained')
    docfile=a.out/'phase_work_summary.json'
    doc=json.loads(docfile.read_bytes()) if docfile.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),parent=q,stage='registered finite-budget iterate and original reference')
    check(doc['plan']==a.plan_sha256 and doc['producer']==digest(__file__) and doc['parent']==q,'Different saved source branch')
    save(docfile,doc)
    with tempfile.TemporaryDirectory(prefix='q151-H040-actual-budget-phase-') as td:
        model=root['model'];before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Different active shell implementation')
        p=argparse.Namespace(**phys)
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.4,16,128,12,8,q['gap'],'free',1.,10.,48,1536,128.,2e-5),'Different original H040 finger fixture')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,prior['penalty']
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,24,m,.4,grid_dir=a.grid_dir);old._geom=tiled;old._reference=H0
        fine=shared_shell(old);chart=build(old,fine,tiled,lambda _:guard());z=np.r_[x,np.zeros(12)]
        owner=dict(original_endpoint=q['endpoint_sha256'],A=raw(A0),W=raw(W0),H0=raw(H0),grid={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},
                   coefficients={k:raw(fine.enrichment_coeff[k]) for k in chart['appended_order']},
                   material_geometry=root['geometry'],plan=a.plan_sha256,producer=digest(__file__))
        A,W,frame_sha=extended_frame(old,fine,H0,A0,W0,a.out,owner,guard)
        def original_rows(rows):
            target=A
            check(rows.shape==target.shape and max(np.linalg.norm(target-rows,axis=1)/np.linalg.norm(target,axis=1))<2e-10,
                  'Different original upper average')
            return W
        fine.whitener=original_rows
        try:ex=Experiment(fine,None,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        cp=Contact(fine,96,3072,10.);theta=np.deg2rad(q['theta_deg'])
        contract=dict(parent_contract=prior,parent_endpoint=q['endpoint_sha256'],parent_source=x.shape[0],
                      material_phase_names=chart['appended_order'],H0=raw(fine._reference),A=raw(A),W=raw(W),
                      frame_sha256=frame_sha,geometry=root['geometry'],theta_deg=q['theta_deg'],end=p.end,gap=p.gap,
                      source_rule='g5t512',contact_radial=96,contact_angular=3072,penalty=p.penalty,finger_stiffness=p.finger_stiffness,producer=digest(__file__))
        operator=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,operator);ctrl.refine_contact_switch=not ctrl.soft
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        def rule(order,nt,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            init=a.out/'initial_fine';init.mkdir(exist_ok=True)
            ip=init/'signed_source.json';cache_key=dict(contract=contract,x=raw(z),d=raw(d))
            if ip.exists():
                registered=json.loads(ip.read_bytes());rec=registered['gradient']
                pf=init/rec['path']
                check(registered['owner']==cache_key and digest(pf)==rec['npz_sha256'],'Different initial G5 owner or array')
                with np.load(pf,allow_pickle=False) as pack:gs=pack['values'].copy()
                check(raw(gs)==rec['raw_sha256'] and gs.shape==(n+12,),'Different saved initial G5 material derivative')
                high.bind_signed(z,registered['energy_N_mm'],gs,registered['details'])
            else:
                energy,gs,details=high(z)
                saved=preserve_arrays(init,dict(shell_gradient=gs))['shell_gradient']
                save(ip,dict(owner=cache_key,energy_N_mm=energy,details=details,gradient=saved))
            initial=ctrl.read(high,z,d);now=initial[2]
            _,gc,gd,moment,stats=cp.value(z,theta,d,p.penalty)
            old_projected=W0.T@(gs[:n]+gc[:n])
            check(np.allclose(initial[1][:w0],old_projected,rtol=2.e-7,atol=2.e-8) and
                  (not nf or np.allclose(initial[1][-2:],gd+p.finger_stiffness*d,rtol=2.e-7,atol=2.e-8)) and
                  np.allclose(-gd,observed['finger_N'],rtol=2.e-7,atol=2.e-8) and
                  abs(now['contact_J']-observed['contact_J'])<2.e-10 and abs(now['finger_J']-observed['finger_J'])<2.e-10 and
                  abs(now['amplitude_ratio']-observed['amplitude_ratio'])<2.e-10 and
                  abs(moment/1000.-observed['upper_drive_torque_Nm'])<2.e-8 and now['proper_pose'] and now['constraint_residual']<1.e-7,
                  'The same G3 iterate changed physical fingers, pose, position, spring travel, or reaction under phase embedding')
            sf=a.out/'same_field.json'
            if not sf.exists():
                save(sf,dict(origin=q,model=contract,previous_G3=observed,same_position_real_G5=now,
                    actual_G5_material_archive=digest(ip),retained_G5_shell_force_inf=float(max(abs(old_projected))),
                    new_phase_forces=initial[1][w0:w0+12].tolist(),spring_forces=initial[1][-2:].tolist() if nf else [],
                    per_finger_world_force=optional_vectors(cp,z,theta,d,p.penalty,stats,guard),
                    meaning='The stored G3 iterate supplies position and real spring travels. The full G5 energy and material derivative were evaluated at that position in this enlarged chart.'))
            first=json.loads(sf.read_bytes())
            check(first['origin']==q and first['model']==contract and first['actual_G5_material_archive']==digest(ip) and
                  np.allclose(first['new_phase_forces'],initial[1][w0:w0+12],rtol=2.e-7,atol=2.e-8),'Changed initial material work')
            doc.update(stage='real G5 evaluation of retained budget iterate',frame_sha256=frame_sha,initial_sha256=digest(sf),saved_G3_inf=observed['projected_inf'],
                       added_G5_force_inf=float(max(abs(initial[1][w0:w0+12]))),full_G5_inf=now['projected_inf'])
            save(docfile,doc)
            def record(event):
                with (a.out/'material_tangent_events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(event)+'\n')
            high.stream=ShoulderMomentTangent(high.stream,record)
            terminal=stationary_field(a.out/'field',ctrl,high,initial,(z,d),q,contract,guard,rule,None)
            doc.update(stage=terminal['stage'],terminal_sha256=digest(a.out/'field'/'terminal.json'),
                       final=terminal['final'],spectrum_head=terminal.get('spectrum_head'),
                       independent_source_residuals={k:dict(stationary=v['stationary'],projected_inf=v['actual']['projected_inf'])
                           for k,v in terminal.get('source_axes',{}).items()},
                       face_grid=terminal.get('face',{}).get('grid'),old_spectrum_reused=False)
            save(docfile,doc)
            return 0 if terminal['stage']=='complete' else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','plan','out'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--tile-rings',type=int,default=4);args=ap.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256) or min(args.minutes,args.tile_rings)<=0:ap.error('Invalid continuation or budget')
    try:sys.exit(run(args))
    except Exception as error:
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/'failure_small.json',dict(type=type(error).__name__,message=str(error)[:500],traceback=traceback.format_exc()[-2400:]))
        raise
