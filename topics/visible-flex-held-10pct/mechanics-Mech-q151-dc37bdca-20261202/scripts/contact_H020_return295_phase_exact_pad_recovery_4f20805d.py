"""Measure twelve new material-phase virtual works at the actual 0.2-mm compliant/free returning-295 field."""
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
from contact_measured_fine_pad_terminal_4f20805d import measured_fine_pad as measured
from contact_H020_true_phase_finepad_terminal_4f20805d import measured_parent as measured_outgoing
from contact_actual_family_virtual_work_4f20805d import missing_shell_work
from contact_source_path_inputs_4f20805d import member
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
from contact_F15_append_direct_midphases_4f20805d import build
from contact_H020_return295_phase_frame_4f20805d import measured_frame
from contact_H020_return295_frozen_pad_weights_4f20805d import registered_contact
from contact_H020_return295_phase_equilibrium_4f20805d import stationary_field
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
        names=set(z.namelist());skipped=[]
        for key in rr['outputs']:
            rel=Path(key)
            if rel.is_absolute() or '..' in rel.parts:continue
            take=(key in ('phase_work_summary.json','phase_frame.json','material_work.npz','same_field.json') or
                  (rel.parts[0] in ('reference_arrays','field') and rel.suffix in ('.npz','.json','.jsonl')))
            if take:
                if key not in names and key=='field/fine_trials.jsonl':
                    skipped.append(key)
                    continue
                dst=a.out/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(member(z,rr,key))
        if skipped:
            save(a.out/'absent_diagnostic_logs.json',dict(partial_archive=registration,mirror_only=skipped))


def prior_frame(q):
    table=BASE/q['receipt_path'];check(digest(table)==q['receipt_sha256'],'Different original #124 producer receipt')
    rr=json.loads(table.read_bytes());prefix=table.parent/'output'
    check(rr['solver_step']==q['solver_step']=='failure' and rr['run_id']==str(q['run']) and rr['case']==q['case'] and
          rr['source_sha']==q['source_sha'] and rr['script_sha256']==q['original_producer_sha256'] and
          rr['job']['args'][rr['job']['args'].index('--plan-sha256')+1]==q['original_plan_sha256'],
          'Incorrect original retained-field failure')
    for name,key in [('phase_frame.json','frame_sha256'),('failure_small.json','failure_sha256'),('phase_work_summary.json','phase_summary_sha256')]:
        check(digest(prefix/name)==q[key]==rr['outputs'][name]['sha256'],'Different physical failure or previously tested matrix '+name)
    bad=json.loads((prefix/'failure_small.json').read_bytes());fr=json.loads((prefix/'phase_frame.json').read_bytes())
    check(bad['message']=='A waist integration weight differs' and 'current_contact_guard' in bad['traceback'] and
          len(fr['natural_action_checks'])==q['existing_frame_passed_natural_checks']==14 and
          max(v['relative_l2'] for v in fr['natural_action_checks'])<2e-8 and
          fr['owner']['plan']==q['original_plan_sha256'] and fr['old_allowed_kept']==825 and fr['additional_directions']==12,
          'Original stopping stage or reference evidence differs')
    return prefix/'phase_frame.json',fr


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different compliant/free phase registration')
    plan=json.loads(a.plan.read_bytes())
    check(digest(a.pad_recovery)==a.pad_recovery_sha256,'Different physical pad recovery registration')
    recovery=json.loads(a.pad_recovery.read_bytes())
    check(recovery['original_plan_sha256']==a.plan_sha256 and digest(registered_contact.__code__.co_filename)==recovery['implemented_exact_mass_replay_sha256'],
          'Different original hand control or fixed quadrature recovery code')
    first_frame,previous_frame=prior_frame(recovery)
    parent_registration=BASE/plan['parameters_source']
    check(digest(parent_registration)==plan['parameters_source_sha256'] and
          json.loads(parent_registration.read_bytes())['anchor']==plan['anchor'],
          'Different registered physical parent of the original compliant/free azimuthal series')
    for name,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Different registered numerical implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    q=plan['anchor'];parent=measured(q,a.grid_dir/'measured-sources')
    outgoing_path=BASE/plan['outgoing_reference']['path']
    check(digest(outgoing_path)==plan['outgoing_reference']['sha256'],'Different outgoing physical reference')
    donor=measured_outgoing(json.loads(outgoing_path.read_bytes()),a.grid_dir/'measured-sources')
    check(donor['root']['geometry']==parent['physics']['geometry'] and donor['old_plan']['space']=='K16_M8_direct_midpoints'
          and donor['summary']['parent']['index']==59 and donor['spectrum']['dimension']==839,'Wrong outgoing comparison state')
    x,d,frame,s,root,prior=(parent[k] for k in ('x','d','frame','final','physics','contract'))
    n=len(x);phys=root['parameters'];A0,W0,H0=(frame[k] for k in ('A','W','H0'));registered_face=parent['signed_read']
    w0=W0.shape[1]
    old_total=np.r_[W0.T@(frame['shell_gradient']+frame['contact_gradient']),frame['contact_travel_gradient']+frame['spring_gradient']]
    check(plan['coordinates']==[831,825,2] and n==831 and w0==825 and (q['index'],q['direction'],q['theta_deg'])==(85,'decreasing',295.)
          and (prior['h_mm'],prior['K'],prior['M'],prior['end'],prior['gap'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
          (.2,16,8,'free','compliant',96,3072,128.) and np.array_equal(d,s['finger_travel_mm']) and list(registered_face['grid'])==[48,512]
          and np.allclose(old_total,frame['projected_total'],rtol=2e-7,atol=2e-8),
          'Different signed fine-pad field, shell gradient or two real spring coordinates')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry')
    manifest=json.loads(mf.read_bytes());check(root['geometry']==manifest['source_fields_sha256'],'Different native source fields')
    for name,h in root['geometry'].items():check(digest(a.cache/name)==h,'Different natural-shell input '+name)
    stop=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('The accepted physical field and completed material work are retained')
    docfile=a.out/'phase_work_summary.json'
    doc=json.loads(docfile.read_bytes()) if docfile.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),parent=q,stage='measured returning K16/M8 endpoint')
    check(doc['plan']==a.plan_sha256 and doc['producer']==digest(__file__) and doc['parent']==q,'Different saved source branch')
    doc['prior_failure']=recovery
    save(docfile,doc)
    with tempfile.TemporaryDirectory(prefix='q151-H020-soft-return295-') as td:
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
              (.2,16,128,12,8,'compliant','free',1.,10.,48,1536,128.,2e-5),'Different original elastic-finger fixture')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,128.
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,16,8,.2,grid_dir=a.grid_dir);old._geom=tiled;old._reference=H0
        fine=shared_shell(old);chart=build(old,fine,tiled,lambda _:guard());z=np.r_[x,np.zeros(12)]
        owner=dict(original_endpoint=q['endpoint_sha256'],A=raw(A0),W=raw(W0),H0=raw(H0),grid={k:raw(getattr(old.grid,k)) for k in ('q','u','side','w','y0')},
                   coefficients={k:raw(fine.enrichment_coeff[k]) for k in chart['appended_order']},
                   material_geometry=root['geometry'],plan=a.plan_sha256,producer=digest(__file__))
        reference_owner=dict(owner,producer=recovery['original_producer_sha256'],donor_A=raw(donor['frame']['A']),
                             donor_H0=raw(donor['frame']['H0']),donor_W=raw(donor['frame']['W']))
        same_reference=previous_frame['owner']==reference_owner
        if same_reference:
            owner['producer']=recovery['original_producer_sha256']
            if not (a.out/'phase_frame.json').exists():shutil.copyfile(first_frame,a.out/'phase_frame.json')
        A,W,frame_sha=measured_frame(old,fine,H0,A0,W0,donor,a.out,owner,guard)
        doc['frame_replay']=dict(same_signed_frame=same_reference,original_sha256=recovery['frame_sha256'],actual_sha256=frame_sha)
        save(docfile,doc)
        def original_rows(rows):
            target=A
            check(rows.shape==target.shape and max(np.linalg.norm(target-rows,axis=1)/np.linalg.norm(target,axis=1))<2e-10,
                  'Different original upper average')
            return W
        fine.whitener=original_rows
        try:ex=Experiment(fine,None,p)
        finally:del fine.whitener
        ex.constraint_rows=A;ex.W=W;ex.Wrel=W
        cp,outer=registered_contact(Contact,old,fine,geom,plan,x,d,s,frame,a.out,a.cache,a.grid_dir/'exact-retained-pad',guard)
        theta=np.deg2rad(q['theta_deg'])
        contract=dict(parent_contract=prior,parent_endpoint=q['endpoint_sha256'],parent_source=x.shape[0],
                      material_phase_names=chart['appended_order'],H0=raw(fine._reference),A=raw(A),W=raw(W),
                      frame_sha256=frame_sha,geometry=root['geometry'],theta_deg=q['theta_deg'],end=p.end,gap=p.gap,
                      source_rule='g5t512',contact_radial=96,contact_angular=3072,penalty=128.,finger_stiffness=p.finger_stiffness,producer=digest(__file__))
        operator=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,operator)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        def rule(order,nt,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            wp=a.out/'material_work.npz';work,workcheck=missing_shell_work(high.stream,{'return_i85':dict(x=x,shell_gradient=frame['shell_gradient'],shell_J=s['shell_J'])},
                    owner,wp,guard,previous=wp if wp.exists() else None)
            gs=np.r_[frame['shell_gradient'],work['return_i85']['new_shell_gradient']]
            high.bind_signed(z,1000*s['shell_J'],gs,{k:s[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            first=ctrl.read(high,z,d)
            _,gc,gd,moment,stats=cp.value(z,theta,d,p.penalty)
            torque=dict(drive_torque_Nm=moment/1000.,lower_drive_torque_Nm=0.,upper_drive_torque_Nm=moment/1000.)
            check(np.allclose(gc[:n],frame['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,frame['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(np.r_[first[1][:w0],first[1][-2:]],frame['projected_total'],rtol=2e-7,atol=2e-8) and all(abs(torque[k]-s[k])<2e-8 for k in torque)
                  and abs(first[2]['total_potential_J']-s['total_potential_J'])<2e-10 and abs(first[2]['amplitude_ratio']-s['amplitude_ratio'])<2e-10
                  and first[2]['proper_pose'] and first[2]['constraint_residual']<1e-7,'Embedding changed forces, energies or physical controls')
            sf=a.out/'same_field.json'
            if not sf.exists():
                save(sf,dict(origin=q,model=contract,original=s,augmented=first[2],new_allowed_work=first[1][w0:w0+12].tolist(),
                             new_material_labels=chart['appended_order'],retained_torques_Nm=torque,source_work=workcheck,retained_spring_forces=first[1][-2:].tolist(),original_spectrum=parent['original_spectrum'],original_classification=parent['effective_classification'],
                             per_finger_world_force=optional_vectors(cp,z,theta,d,p.penalty,stats,guard),
                             scope='The twelve new natural-metric coordinate forces are evaluated at the unchanged historical displacement.'))
            before=json.loads(sf.read_bytes())
            check(before['origin']==q and before['model']==contract and np.allclose(before['new_allowed_work'],first[1][w0:w0+12],rtol=2e-7,atol=2e-8),
                  'Different previously read same-state phase forces')
            doc.update(stage='measured new phase directions',frame_sha256=frame_sha,initial_sha256=digest(sf),parent_source_inf=s['projected_inf'],
                       added_work_inf=float(max(abs(first[1][w0:w0+12]))),full_source_inf=first[2]['projected_inf'])
            save(docfile,doc)
            def record(event):
                with (a.out/'material_tangent_events.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(event)+'\n')
            high.stream=ShoulderMomentTangent(high.stream,record)
            face=dict(grid=[48,512],envelope=registered_face['fine_envelope'],
                      coordinates=registered_face['peak_coordinates'],**registered_face['face_sampling'])
            terminal=stationary_field(a.out/'field',ctrl,high,first,(z,d),q,contract,guard,rule,face)
            doc.update(stage=terminal['stage'],terminal_sha256=digest(a.out/'field'/'terminal.json'),
                       final=terminal['final'],spectrum_head=terminal.get('spectrum_head'),
                       independent_source_residuals={k:dict(stationary=v['stationary'],projected_inf=v['actual']['projected_inf'])
                           for k,v in terminal.get('source_axes',{}).items()},
                       face_grid=terminal.get('face',{}).get('grid'),old_spectrum_reused=False)
            if outer is not None:doc['outer_band_guard']=outer.record()
            if terminal['stage']=='complete':
                from contact_F15_ritz_source_correct_4f20805d import compare_values
                def face_difference(a,b):
                    check(a.keys()==b.keys(),'The two fine-grid physical readouts have different quantities')
                    return {k:dict(first=a[k],second=v,absolute=abs(a[k]-v),
                                   relative_to_second=abs(a[k]-v)/abs(v) if v else None) for k,v in b.items()}
                pth=a.out/'field'/terminal['endpoint']
                check(digest(pth)==terminal['endpoint_sha256'],'Different returning phase endpoint')
                with np.load(pth,allow_pickle=False) as fp:tx,td=fp['x'],fp['d']
                doc['comparison_same_control']=dict(outgoing=plan['outgoing_reference'],increasing_index=59,decreasing_index=85,
                  outgoing_x=raw(donor['x']),incoming_x=raw(tx),outgoing_d=raw(donor['d']),incoming_d=raw(td),
                  coefficient_l2=float(np.linalg.norm(tx-donor['x'])),finger_travel_difference_mm=(td-donor['d']).tolist(),
                  quantities=compare_values(donor['final'],terminal['final']),
                  both_at_48_by_512=face_difference(donor['surface'],terminal['face']['envelope']),
                  source_independent_outgoing=donor['summary']['source_axes'],outgoing_spectrum=donor['spectrum'],
                  role='Two distinct same-angle histories on the same physical phase space; scalar proximity alone does not identify a common path.')
                doc['return_phase_space_faces']=face_difference(face['envelope'],terminal['face']['envelope'])
            save(docfile,doc)
            return 0 if terminal['stage']=='complete' else 2
        finally:high.stream.close()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','plan','out'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--pad-recovery',type=Path,required=True);ap.add_argument('--pad-recovery-sha256',required=True)
    ap.add_argument('--kernel-cache-mib',type=float,default=7500.);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--tile-rings',type=int,default=4);args=ap.parse_args()
    if bool(args.resume)!=bool(args.resume_sha256) or min(args.minutes,args.tile_rings)<=0:ap.error('Invalid continuation or budget')
    try:sys.exit(run(args))
    except Exception as error:
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/'failure_small.json',dict(type=type(error).__name__,message=str(error)[:500],traceback=traceback.format_exc()[-2400:]))
        raise
