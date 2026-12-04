"""Measure the missing twelve material-phase forces along the actual fixed/free H060 chronological prefix and its independently signed 30-degree field."""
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
from contact_fixed_penalty_terminal_4f20805d import measured
from contact_actual_family_virtual_work_4f20805d import missing_shell_work
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_H060_fixed_chronological_phase_chart_4f20805d import build,extended_frame
from contact_H060_fixed_chronological_phase_parent_4f20805d import read_path
from contact_H060_fixed_chronological_phase_equilibrium_4f20805d import stationary_field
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
                  (rel.parts[0] in ('reference_arrays','field','work') and rel.suffix in ('.npz','.json','.jsonl')))
            if take:
                dst=a.out/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(member(z,rr,key))


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different chronological material-work registration')
    plan=json.loads(a.plan.read_bytes())
    parent_registration=BASE/plan['parameters_source']
    check(digest(parent_registration)==plan['parameters_source_sha256'] and
          json.loads(parent_registration.read_bytes())['anchor']==plan['anchor']==plan['history']['natural_frame_anchor'],
          'Different registered physical parent of the original fixed/free azimuthal series')
    for name,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Different registered numerical implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    q=plan['anchor'];parent=measured(q,a.grid_dir/'measured-sources')
    x,d,frame,s,root,prior=(parent[k] for k in ('x','d','frame','final','physics','contract'))
    n=len(x);phys=root['parameters'];A0,W0,H0=(frame[k] for k in ('A','W','H0'))
    fields,operator_source=read_path(plan['history'],parent,a.grid_dir/'chronological-sources')
    check(fields and plan['coordinates']==[4119,4113,0] and n==4119 and (q['index'],q['direction'])==(6,'increasing') and abs(q['theta_deg']-30.)<1e-11
          and (prior['h_mm'],prior['K'],prior['M'],prior['end'],prior['gap'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
          (.6,24,28,'free','fixed',96,3072,256.) and np.array_equal(d,np.zeros(2)) and list(parent['face_grid'])==[96,512]
          and np.allclose(W0.T@(frame['shell_gradient']+frame['contact_gradient']),frame['projected_total'],rtol=2e-7,atol=2e-8),
          'Different signed fine-pad field, source gradient, or fixed hand')
    fields['independent_out30']=dict(index=6,theta_deg=q['theta_deg'],x=x,d=d,final=s,shell_gradient=frame['shell_gradient'],
           shell_J=s['shell_J'],state=q['endpoint'],selected_seed='independent_source_anchor',
           old_operator_identity=s['operator_identity'],old_spectrum_class=q['effective_classification'],
           original_sampled_positive_chain=None,source_predecessor=None)
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry')
    manifest=json.loads(mf.read_bytes());check(root['geometry']==manifest['source_fields_sha256'],'Different native source fields')
    for name,h in root['geometry'].items():check(digest(a.cache/name)==h,'Different natural-shell input '+name)
    stop=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('The accepted physical field and completed material work are retained')
    docfile=a.out/'phase_work_summary.json'
    doc=json.loads(docfile.read_bytes()) if docfile.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),parent=q,stage='measured K24/M28 historical fields')
    check(doc['plan']==a.plan_sha256 and doc['producer']==digest(__file__) and doc['parent']==q,'Different saved source branch')
    save(docfile,doc)
    with tempfile.TemporaryDirectory(prefix='q151-H060-chronological-phase-') as td:
        model=operator_source['model_sources'];producer_model=root['model']
        check(all(producer_model.get(k)==v for k,v in model.items()),'Historical native and producer source roles disagree')
        before=[Path(k).stem for k in model if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen))
        for name,h in producer_model.items():check(digest(frozen/name)==h,'Different actual source file '+name)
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
              (.6,16,128,12,8,'fixed','free',1.,10.,48,1536,128.,2e-5),'Different original fixture')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,24,28,.6,grid_dir=a.grid_dir);old._geom=tiled;old._reference=H0
        fine=shared_shell(old);chart=build(old,fine,tiled,lambda _:guard())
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
        cp=Contact(fine,96,3072,10.)
        check(np.allclose(cp.rest_centers,operator_source['rest_centers'],rtol=0,atol=2e-10) and
              abs(cp.short_axis_skin_width_mm-operator_source['short_axis_skin_width_mm'])<2e-10,
              'Different two-finger opening or fixed sphere centers')
        common_contract=dict(parent_contract=prior,parent_endpoint=q['endpoint_sha256'],parent_source=x.shape[0],
                      material_phase_names=chart['appended_order'],H0=raw(fine._reference),A=raw(A),W=raw(W),
                      frame_sha256=frame_sha,geometry=root['geometry'],historical_physical_model=plan['history']['physical_model'],end=p.end,gap=p.gap,
                      source_rule='g5t512',contact_radial=96,contact_angular=3072,penalty=256.,producer=digest(__file__))
        def controller(name):
            f=fields[name]
            contract=dict(common_contract,history=name,index=f['index'],theta_deg=f['theta_deg'],
                          original_operator=f['old_operator_identity'],original_state=f['state'])
            operator=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
            new=LoadedControl(fine,ex,cp,W,p,np.deg2rad(f['theta_deg']),operator)
            new.refine_contact_switch=True
            return new,contract
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        def rule(order,nt,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        check(high.stream.rule==operator_source['source_rule'],'Different original G5 quadrature')
        try:
            wp=a.out/'material_work.npz'
            unique={};owner_by_x={};byname={}
            for name,f in fields.items():
                hx=raw(f['x'])
                if hx not in owner_by_x:
                    owner_by_x[hx]=name;unique[name]=f
                ref=unique[owner_by_x[hx]]
                check(raw(ref['shell_gradient'])==raw(f['shell_gradient']) and
                      abs(ref['shell_J']-f['shell_J'])<2.e-12,'Different signed material work at identical shell coefficients')
                byname[name]=owner_by_x[hx]
            work,receipt=missing_shell_work(high.stream,unique,owner,wp,guard,previous=wp if wp.exists() else None)
            doc.update(stage='measured missing shell virtual work',material_work_owner=byname,
                       material_work_sha256=digest(wp),material_check=receipt)
            save(docfile,doc)
            out=a.out/'work';out.mkdir(exist_ok=True)
            summaries={};eligible=[]
            def at(name):
                f=fields[name];key=byname[name];ctrl,contract=controller(name)
                z=np.r_[f['x'],np.zeros(12)];travel=f['d'];oldobs=f['final']
                gs=np.r_[f['shell_gradient'],work[key]['new_shell_gradient']]
                high.bind_signed(z,1000*f['shell_J'],gs,{k:oldobs[k] for k in
                   ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
                initial=ctrl.read(high,z,travel);E,g,ob=initial
                _,gc,gd,m,st=cp.value(z,ctrl.theta,travel,p.penalty)
                retained=W0.T@(f['shell_gradient']+gc[:n])
                check(np.allclose(g[:4113],retained,rtol=2e-7,atol=2e-8) and
                      abs(max(abs(retained))-oldobs['projected_inf'])<2e-8 and
                      np.allclose(-gd,oldobs['finger_N'],rtol=2e-7,atol=2e-8) and
                      abs(m/1000.-oldobs['upper_drive_torque_Nm'])<2.e-8 and oldobs['lower_drive_torque_Nm']==0. and
                      abs(ob['total_potential_J']-oldobs['total_potential_J'])<2.e-10 and
                      abs(ob['amplitude_ratio']-oldobs['amplitude_ratio'])<2.e-10 and ob['proper_pose'] and ob['constraint_residual']<1e-7,
                      'Original chronological observable, complete old residual or hand control changed at '+name)
                return ctrl,contract,z,travel,initial,st
            for name,f in fields.items():
                guard();ctrl,contract,z,travel,initial,stats=at(name)
                g=initial[1];ob=initial[2];path=out/(name+'.json')
                active=dict(state=f['state'],original_x_sha256=raw(f['x']),original_d_sha256=raw(travel),
                     old_spectrum_class=f['old_spectrum_class'],original_sampled_positive_chain=f['original_sampled_positive_chain'],
                     old_operator=f['old_operator_identity'],original=f['final'],same_physical_field=ob,
                     added_phase_forces=g[4113:].tolist(),added_force_inf=float(max(abs(g[4113:]))),
                     actual_new_residual=ob['projected_inf'],stationary=ctrl.allowed(ob),old_spectrum_reused=False,
                     index=f['index'],theta_deg=f['theta_deg'],source_predecessor=f['source_predecessor'],selected=f['selected_seed'])
                if path.exists():
                    prior_sample=json.loads(path.read_bytes())
                    check(prior_sample['original_x_sha256']==active['original_x_sha256'] and prior_sample['old_operator']==active['old_operator']
                          and np.allclose(prior_sample['added_phase_forces'],g[4113:],atol=2.e-8,rtol=2.e-7),
                          'Previously measured material-phase forces changed')
                else:
                    if f['index']==1 or name=='independent_out30':
                        active['per_finger_world_force']=optional_vectors(cp,z,ctrl.theta,travel,p.penalty,stats,guard)
                    save(path,active)
                summaries[name]=dict(path=str(path.relative_to(a.out)),sha256=digest(path),index=f['index'],old_force_inf=f['final']['projected_inf'],
                    added_force_inf=active['added_force_inf'],full=ob['projected_inf'],stationary=ctrl.allowed(ob))
                if name.startswith('chronological_') and not ctrl.allowed(ob):eligible.append(name)
                doc.update(stage='measured historical fields',samples=summaries);save(docfile,doc)
            chronological=[name for name in fields if name.startswith('chronological_')]
            selected=chronological[0]
            ctrl,contract,z,travel,initial,_=at(selected);f=fields[selected]
            origin=dict(name=selected,index=f['index'],theta_deg=f['theta_deg'],state=f['state'],source_predecessor=f['source_predecessor'],
                        history_receipt=plan['history']['receipt_sha256'],
                        original_x_sha256=raw(f['x']),original_d_sha256=raw(travel))
            doc.update(stage='chronological correction',selected=selected,
                       selection='first actual chronological node after the natural configuration; retain its coefficients if stationary',
                       chronological_nonstationary_screens=eligible,
                       independent_out30_role='separate same-control measured source, never substituted for a chronological predecessor')
            save(docfile,doc)
            def record(event):
                with (a.out/'material_tangent_events.jsonl').open('a',encoding='utf-8') as handle:handle.write(json.dumps(event)+'\\n')
            high.stream=ShoulderMomentTangent(high.stream,record)
            terminal=stationary_field(a.out/'field',ctrl,high,initial,(z,travel),origin,contract,guard,rule,None)
            doc.update(stage=terminal['stage'],terminal_sha256=digest(a.out/'field'/'terminal.json'),
                       final=terminal['final'],spectrum_head=terminal.get('spectrum_head'),
                       independent_source_residuals={k:dict(stationary=v['stationary'],projected_inf=v['actual']['projected_inf'])
                           for k,v in terminal.get('source_axes',{}).items()},face_grid=terminal.get('face',{}).get('grid'))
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
