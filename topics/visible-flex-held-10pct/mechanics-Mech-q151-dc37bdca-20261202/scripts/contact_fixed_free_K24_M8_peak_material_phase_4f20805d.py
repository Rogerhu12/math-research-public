"""Measure twelve new material-phase virtual works at the actual registered fixed/free K24/M8 force-peak field."""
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
from contact_F15_append_direct_midphases_4f20805d import build
from contact_fixed_free_K24_M8_peak_phase_stationary_4f20805d import stationary_field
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
                  (rel.parts[0] in ('reference_arrays','field') and rel.suffix in ('.npz','.json','.jsonl')))
            if take:
                dst=a.out/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(member(z,rr,key))


def extended_frame(old,fine,H0,A0,W0,folder,owner,guard):
    from contact_actual_family_virtual_work_4f20805d import phase_reference
    from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes,representation
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from q151_ritz import D
    n=old.size
    check(n==1239 and fine.size==1251 and A0.shape==(6,1239) and W0.shape==(1239,1233) and H0.shape==(1239,1239),
          'Different K24/M8 fine-pad natural shell frame')
    physical=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
    check(physical.shape==(6,1251) and max(np.linalg.norm(physical[:,:n]-A0,axis=1)/np.linalg.norm(A0,axis=1))<2e-10,
          'Different measured upper polar mean pose')
    A=np.column_stack((A0,physical[:,n:]));fp=folder/'phase_frame.json'
    if fp.exists():
        q=json.loads(fp.read_bytes())
        check(q['owner']==owner and raw(A)==q['A'],'Different signed phase chart')
        def read(key,shape):
            ref=q['arrays'][key];path=folder/ref['path'];check(digest(path)==ref['npz_sha256'],'Different stored phase block '+key)
            with np.load(path,allow_pickle=False) as z:v=z['values'].copy()
            check(v.shape==shape and raw(v)==ref['raw_sha256'],'Different phase block coefficients '+key)
            return v
        last=read('natural_border',(1251,12));newW=read('phase_allowed',(1251,12))
        H=np.empty((1251,1251));H[:n,:n]=H0;H[:,n:]=last;H[n:,:n]=last[:n].T
        W=np.column_stack((np.vstack((W0,np.zeros((12,1233)))),newW))
        check(q['H0']==raw(H) and q['W']==raw(W),'Different reconstructed measured reference')
        fine._reference=H
    else:
        guard();native=representation(old,fine,fine._geom);checked=normalized_source_probes(old,fine,fine._geom)
        check(native['all_normalized_native_columns_pass'] and checked['passed'],'Different normalized material columns')
        framed,work=phase_reference(old,fine,H0,{'free':(A0,W0)});W=framed['free']['W'];H=fine.reference_stiffness()
        check(np.array_equal(H[:n,:n],H0),'Different original finite Koiter operator')
        q=dict(owner=owner,A=raw(A),W=raw(W),H0=raw(H),natural_work=work,source_columns=checked['columns'],
               normalized_native_relative=native['normalized_native_column_relative'],
               arrays=preserve_arrays(folder,dict(natural_border=H[:,n:],phase_allowed=W[:,1233:])))
        save(fp,q)
    check(np.array_equal(W[:n,:1233],W0) and not np.any(W[n:,:1233]) and np.linalg.matrix_rank(W[n:,1233:])==12
          and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'The six-row constrained chart lost previous directions')
    return A,W,digest(fp)


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different fixed/free phase registration')
    plan=json.loads(a.plan.read_bytes())
    parent_registration=BASE/plan['parameters_source']
    check(digest(parent_registration)==plan['parameters_source_sha256'] and
          json.loads(parent_registration.read_bytes())['anchor']==plan['anchor'],
          'Different registered physical parent of the original fixed/free azimuthal series')
    for name,h in plan['implementations'].items():
        check(digest(BASE/'scripts'/name)==h,'Different registered numerical implementation '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a)
    q=plan['anchor'];parent=measured(q,a.grid_dir/'measured-sources')
    x,d,frame,s,root,prior=(parent[k] for k in ('x','d','frame','final','physics','contract'))
    key=(q['h_mm'],q['index'],q['direction'],q['theta_deg'])
    check(key in ((.2,18,'increasing',90.),(.4,15,'increasing',75.)),'Unregistered fixed/free historical force peak')
    n=len(x);phys=root['parameters'];A0,W0,H0=(frame[k] for k in ('A','W','H0'));registered_face=parent['signed_read']
    check(plan['coordinates']==[1239,1233,0] and n==1239
          and (prior['h_mm'],prior['K'],prior['M'],prior['end'],prior['gap'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
          (q['h_mm'],24,8,'free','fixed',96,3072,256.) and np.array_equal(d,np.zeros(2)) and list(parent['face_grid'])==[48,512]
          and np.allclose(W0.T@(frame['shell_gradient']+frame['contact_gradient']),frame['projected_total'],rtol=2e-7,atol=2e-8),
          'Different signed fine-pad field, source gradient, or fixed hand')
    cfg=json.loads(DEFAULT.read_bytes());mf=BASE/cfg['frozen_model_manifest']
    check(digest(mf)==cfg['frozen_model_manifest_sha256'],'Different reference geometry')
    manifest=json.loads(mf.read_bytes());check(root['geometry']==manifest['source_fields_sha256'],'Different native source fields')
    for name,h in root['geometry'].items():check(digest(a.cache/name)==h,'Different natural-shell input '+name)
    stop=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=stop:raise TimeoutError('The accepted physical field and completed material work are retained')
    docfile=a.out/'phase_work_summary.json'
    doc=json.loads(docfile.read_bytes()) if docfile.exists() else dict(plan=a.plan_sha256,producer=digest(__file__),parent=q,stage='measured K24/M8 endpoint')
    check(doc['plan']==a.plan_sha256 and doc['producer']==digest(__file__) and doc['parent']==q,'Different saved source branch')
    save(docfile,doc)
    with tempfile.TemporaryDirectory(prefix='q151-fixed-free-material-peak-') as td:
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
              (q['h_mm'],16,128,12,8,'fixed','free',1.,10.,48,1536,128.,2e-5),'Different original fixture')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
        geom=Q151Geometry.from_cache(a.cache);tiled=TiledGeometry(geom)
        old=FreeShell(a.cache,16,128,24,8,p.h,grid_dir=a.grid_dir);old._geom=tiled;old._reference=H0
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
                      source_rule='g5t512',contact_radial=96,contact_angular=3072,penalty=256.,producer=digest(__file__))
        operator=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,operator);ctrl.refine_contact_switch=True
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-768.))
        def rule(order,nt,cap,share):
            st=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            wp=a.out/'material_work.npz';work,workcheck=missing_shell_work(high.stream,{'registered_peak':dict(x=x,shell_gradient=frame['shell_gradient'],shell_J=s['shell_J'])},
                    owner,wp,guard,previous=wp if wp.exists() else None)
            gs=np.r_[frame['shell_gradient'],work['registered_peak']['new_shell_gradient']]
            high.bind_signed(z,1000*s['shell_J'],gs,{k:s[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')})
            first=ctrl.read(high,z,d)
            _,gc,gd,moment,stats=cp.value(z,theta,d,p.penalty)
            torque=dict(drive_torque_Nm=moment/1000.,lower_drive_torque_Nm=0.,upper_drive_torque_Nm=moment/1000.)
            check(np.allclose(gc[:n],frame['contact_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(gd,frame['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
                  np.allclose(first[1][:1233],frame['projected_total'],rtol=2e-7,atol=2e-8) and all(abs(torque[k]-s[k])<2e-8 for k in torque)
                  and abs(first[2]['total_potential_J']-s['total_potential_J'])<2e-10 and abs(first[2]['amplitude_ratio']-s['amplitude_ratio'])<2e-10
                  and first[2]['proper_pose'] and first[2]['constraint_residual']<1e-7,'Embedding changed forces, energies or physical controls')
            sf=a.out/'same_field.json'
            if not sf.exists():
                save(sf,dict(origin=q,model=contract,original=s,augmented=first[2],new_allowed_work=first[1][1233:].tolist(),
                             new_material_labels=chart['appended_order'],retained_torques_Nm=torque,source_work=workcheck,
                             per_finger_world_force=optional_vectors(cp,z,theta,d,p.penalty,stats,guard),
                             scope='The twelve new natural-metric coordinate forces are evaluated at the unchanged historical displacement.'))
            before=json.loads(sf.read_bytes())
            check(before['origin']==q and before['model']==contract and np.allclose(before['new_allowed_work'],first[1][1233:],rtol=2e-7,atol=2e-8),
                  'Different previously read same-state phase forces')
            doc.update(stage='measured new phase directions',frame_sha256=frame_sha,initial_sha256=digest(sf),parent_source_inf=s['projected_inf'],
                       added_work_inf=float(max(abs(first[1][1233:]))),full_source_inf=first[2]['projected_inf'])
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
