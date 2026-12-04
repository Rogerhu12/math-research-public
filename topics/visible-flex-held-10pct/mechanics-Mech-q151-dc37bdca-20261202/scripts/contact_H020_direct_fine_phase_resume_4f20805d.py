"""Continue the signed F7.5 i59 G3 iterate on G5; all accepted trial energies and gradients use G5."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member
from contact_source_path_measured_space_4f20805d import endpoint
from contact_F15_append_direct_midphases_4f20805d import build,representation,complete_allowed,same_material_contact,normalized_source_probes
from contact_common_phase_carrier_fields_4f20805d import fixed_angle_samples,shared_shell,TiledGeometry


def signed_parent(plan,root):
    original=plan['original'];run,pack=archive(original,root)
    with pack as z:cycle=json.loads(member(z,run,'cycle.json'))
    return endpoint(plan['anchor'],cycle,dict(source=original),root)


def partial_zip(record,folder):
    folder.mkdir(exist_ok=True,parents=True)
    path=folder/(str(record['artifact_id'])+'.zip')
    if not path.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(record['artifact_id'])],check=True)
    check(path.stat().st_size==record['zip_bytes'] and digest(path)==record['zip_sha256'],
          'Different signed numerical checkpoint archive')
    return path


def verified_partial(record,folder):
    path=partial_zip(record,folder)
    fn=BASE/record['receipt_path']
    check(digest(fn)==record['receipt_sha256'],'Different actual partial run receipt')
    run=json.loads(fn.read_bytes())
    check(run['run_id']==str(record['run']) and run['source_sha']==record['source_sha']
          and run['case']==record['case'] and run['script_sha256']==record['producer_sha256'],
          'Different actual partial producer')
    with ZipFile(path) as pack:
        summary=json.loads(member(pack,run,'ritz_summary.json'))
        ptr=json.loads(member(pack,run,'progress.json'))
        check(run['outputs']['ritz_summary.json']['sha256']==record['partial_summary_sha256']
              and run['outputs']['progress.json']['sha256']==record['progress_sha256']
              and ptr['state_sha256']==record['state_sha256'] and ptr['x_sha256']==record['x_sha256']
              and ptr['d_sha256']==record['d_sha256'] and summary['last_field']['state_sha256']==ptr['state_sha256'],
              'Different actual partial coefficients')
        check(ptr['file']=='states/'+ptr['state_sha256']+'.npz','Unexpected placement of actual partial state')
        payload=member(pack,run,ptr['file'])
        check(sha256(payload).hexdigest()==ptr['state_sha256'],'Wrong archived state')
        with np.load(BytesIO(payload),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy();meta=json.loads(f['metadata'].item())
        check(x.shape==(843,) and d.shape==(2,) and raw(x)==meta['x_sha256']==ptr['x_sha256']
              and raw(d)==meta['d_sha256']==ptr['d_sha256'] and meta['origin']==ptr['origin']
              and meta['model_contract']==ptr['model_contract'] and meta['rule']==ptr['rule'],
              'Physical state, operator or rule disagrees with its receipt')
    return run,summary,ptr,x,d,path


def run(a):
    from contact_material_marker_disk_4f20805d import marker_disk
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different signed phase-enrichment request')
    work=json.loads(a.plan.read_bytes());seed=work['g3_partial']
    from contact_phase_fine_trust_4f20805d import correct
    from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
    from contact_grouped_material_tangent_4f20805d import checked_action
    for item,expected in [(BASE/work['original_phase_plan'],work['original_phase_plan_sha256']),
                          (BASE/work['original_phase_script'],seed['producer_sha256']),
                          (BASE/work['first_reception'],work['first_reception_sha256']),
                          (Path(correct.__code__.co_filename),work['fine_solver_sha256']),
                          (Path(ShoulderMomentTangent.tangent.__code__.co_filename),work['material_moments_sha256']),
                          (Path(checked_action.__code__.co_filename),work['group_action_sha256'])]:
        check(digest(item)==expected,'Different registered phase producer or correction algorithm')
    plan=json.loads((BASE/work['original_phase_plan']).read_bytes());q=plan['anchor']
    donor,prior,ptr,source_x,source_d,origin_zip=verified_partial(seed,a.grid_dir/'actual-ritz-partial')
    check(donor['solver_step']=='failure' and ptr['rule']=='g3t256' and prior['parent']==q
          and prior['plan_sha256']==work['original_phase_plan_sha256'] and prior['normalization']['passed']
          and prior['embedded_actual']['new12_projected_inf']>2.e-5,'Expected registered incomplete G3 parent')
    owner=dict(G3=seed)
    if a.continuation:
        check(digest(a.continuation)==a.continuation_sha256,'Different later G5 checkpoint registration')
        later=json.loads(a.continuation.read_bytes())
        check(later['producer_sha256']==digest(__file__),'Unrelated later G5 producer')
        _,latest,nextptr,source_x,source_d,_=verified_partial(later,a.grid_dir/'actual-continuation')
        check(latest['plan_sha256']==a.plan_sha256 and nextptr['rule']=='g5t512'
              and nextptr['model_contract']==ptr['model_contract'] and nextptr['origin']==q,
              'Different later G5 state or physical model')
        owner['G5']=later;ptr=nextptr
    for fn,k in [(endpoint,'loader_sha256'),(fixed_angle_samples,'fixed_angle_worker_sha256'),
                 (build,'direct_append_sha256'),(marker_disk,'marker_disk_sha256')]:
        check(digest(fn.__code__.co_filename)==plan[k],'Different source algorithm '+k)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    signed=signed_parent(plan,a.grid_dir/'signed-phase-parent')
    x,d,old=signed['x'],signed['d'],signed['final'];frame=signed['frame'];phys=signed['physics']
    W0,A0,H0=(frame[k] for k in ('W','A','H0'))
    check(signed['control']['K']==16 and signed['control']['M']==8 and W0.shape==(831,825)
          and abs(q['theta_deg']-295.)<1.e-10 and q['index'] in (59,85) and q['kind']=='registered-radial-peak'
          and np.array_equal(d,old['finger_travel_mm']),'Wrong actual thin K16 endpoint')
    cfg=json.loads(DEFAULT.read_bytes());fm=BASE/cfg['frozen_model_manifest']
    check(digest(fm)==cfg['frozen_model_manifest_sha256'],'Different frozen shell model')
    frozen_spec=json.loads(fm.read_bytes());check(frozen_spec['source_fields_sha256']==phys['geometry'],'Different material definition')
    for k,v in phys['geometry'].items():check(digest(a.cache/k)==v,'Different shell geometry '+k)
    receipt=dict(schema='q151-direct-F7p5-two-spring-signed-G5-correction-v1',actual_restart=owner,stage='signed parent',
                 producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,parent=q,old=old,old_spectrum=signed['original_spectrum'],
                 original_allowed=827,target_allowed=839,timing_seconds={})
    def flush():
        full=a.out/'phase_result.json';save(full,receipt)
        excluded={'source_modules','function_consistency','trace','spectrum','physical_transfer','zero_extension_fingers'}
        head={k:v for k,v in receipt.items() if k not in excluded}
        head['detailed_sha256']=digest(full);save(a.out/'ritz_summary.json',head)
    end=time.monotonic()+a.minutes*60.
    def guard():
        if time.monotonic()>=end:raise TimeoutError('Signed physical coefficient checkpoints retained')
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-thin-direct-phase-') as td:
        before=[Path(k).stem for k in phys['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),frozen_spec);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        from contact_loaded_ritz_frame_4f20805d import target_frame
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed,pose_inclusion
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_held_grid_from_terminal_4f20805d import finger_quantities,difference
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        check(digest(target_frame.__code__.co_filename)==plan['target_frame_helper_sha256'],'Different frame replay')
        receipt['source_modules']=loaded_sources(frozen,phys['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)
        check(receipt['source_modules']['actual_files_match_signed'],'Different actually imported shell model')
        p=argparse.Namespace(**phys['parameters'])
        check((p.h,p.K,p.M,p.nr,p.nt,p.gap,p.end,p.penalty,p.radius,p.finger_stiffness,p.gtol,p.contact_radial,p.contact_angular)==
              (.2,12,8,16,128,'compliant','free',128.,10.,1.,2.e-5,48,1536),'Unexpected native fixture')
        theta=np.deg2rad(q['theta_deg']);geom=Q151Geometry.from_cache(a.cache);small=TiledGeometry(geom)
        orig=FreeShell(a.cache,p.nr,p.nt,16,8,p.h,grid_dir=a.grid_dir);orig._geom=small;orig._reference=H0
        ex0=Experiment(orig,None,p)
        da=float(np.max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1)))
        check(da<2.e-10 and raw(W0)==q['registered_control']['W_sha256'],'Different signed F15 constraints')
        ex0.W=ex0.Wrel=W0;ex0.constraint_rows=A0
        fine=shared_shell(orig)
        def progress(value):
            guard();receipt['last_design_progress']=value;flush()
        start=time.monotonic()
        receipt['basis']=build(orig,fine,small,progress)
        check(receipt['basis']['old_size']==prior['basis']['old_size']==831 and
              receipt['basis']['fine_size']==prior['basis']['fine_size']==843 and
              receipt['basis']['old_chart_order']==prior['basis']['old_chart_order'] and
              receipt['basis']['appended_order']==prior['basis']['appended_order'],
              'Different ordered phase carrier')
        for key in ('normalization','fixed_material_angle_check','literal_phase_labels','marked_disk'):
            receipt[key]=prior[key]
        receipt['inherited_source_audit']=dict(artifact_id=seed['artifact_id'],summary_sha256=seed['partial_summary_sha256'],
                   source_design_seconds=prior['timing_seconds']['source_design'],source_audit_repeated=False)
        with ZipFile(origin_zip) as z:
            for name in donor['outputs']:
                if name.startswith(('common_material_angles','actual_fixed_phase_label','normalized_source_column','material_marker_disk_angles_')):
                    (a.out/name).write_bytes(member(z,donor,name))
        receipt['timing_seconds']['rebuild_phase_carrier']=time.monotonic()-start
        Anew=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        kept,added,W,inc=complete_allowed(orig,fine,A0,W0,Anew)
        check(W.shape==(843,837) and np.array_equal(kept,np.arange(831)) and np.array_equal(added,np.arange(831,843)),
              'Expected the original 825 shell directions and 12 additional shell coordinates')
        frame_args=copy(a);frame_args.resume_artifact_id=seed['artifact_id']
        frame_args.resume_zip_sha256=seed['zip_sha256'];frame_args.resume_sha256=seed['state_sha256']
        A,W,ref,partial,replay=target_frame(frame_args,q,fine,kept,W0,Anew,W,inc,preserve_arrays,seed['producer_sha256'])
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'})
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A;ex.iso=Isometry(fine)
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['physical_transfer']=pose_inclusion(orig,fine,ex0,ex,x,z0,kept)
        receipt['zero_extension_fingers']=same_material_contact(orig,fine,cp,x,z0,d,theta,p)
        contract=dict(parent_contract=signed['contract'],K=16,M=8,old_phases=list(orig.angles),new_phases=list(fine.angles),
              control_deg=q['theta_deg'],source_rule='g5t512',pad=[48,1536,128.,1.],producer_sha256=seed['producer_sha256'],
              A_sha256=raw(A),W_sha256=raw(W),direct_append_sha256=plan['direct_append_sha256'])
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,fraction):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                 a.grid_dir,budget*fraction,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,1.)
        check(contract==ptr['model_contract'] and ptr['origin']==q,'Different current phase contract')
        seq=0
        def record(ev):
            nonlocal seq
            seq+=1
            dest=a.out/'iterations'/('step_%04d.json'%seq)
            dest.parent.mkdir(exist_ok=True)
            save(dest,ev)
            receipt['last_iteration']=dict(path=str(dest.relative_to(a.out)),sha256=digest(dest),kind=ev.get('kind','material_calibration'))
            flush()
        high.stream=ShoulderMomentTangent(high.stream,record)
        def keep(z,travel,obs):
            ptr=snapshot(a.out,z,travel,q,contract,obs['source_rule'],obs)
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush()
            return ptr
        def compare(a1,b):
            vals=compare_values(a1,b)
            for k,a0,b0 in [('finger_J',a1['finger_J'],b['finger_J']),('plus_travel_mm',a1['finger_travel_mm'][0],b['finger_travel_mm'][0]),
                       ('minus_travel_mm',a1['finger_travel_mm'][1],b['finger_travel_mm'][1])]:
                delta=abs(a0-b0);vals[k]=dict(coarse=a0,fine=b0,absolute=delta,relative_to_fine=delta/abs(b0) if b0 else None)
            return vals
        try:
            initial=prior['embedded_actual']['physical'];receipt['embedded_actual']=prior['embedded_actual']
            z,travel=source_x,source_d
            first=ctrl.read(high,z,travel)
            check(first[2]['proper_pose'] and first[2]['constraint_residual']<1.e-7,
                  'Signed G3 starting field is infeasible on the fine rule')
            receipt['same_starting_field']=dict(previous_rule=ptr['rule'],previous=ptr['observed'],
                   true_fine=first[2],registered_zero_embedding_J=initial['total_potential_J'])
            # The donor iteration and its SHA remain in actual_restart, including after a migration to this G5 stream.
            keep(z,travel,first[2]);start=time.monotonic()
            z,travel,endstate=correct(ctrl,high,z,travel,first,keep,record,guard)
            final=endstate[2]
            receipt['final']=final;receipt['timing_seconds']['actual_equilibrium']=time.monotonic()-start
            check(final['total_potential_J']<=first[2]['total_potential_J'],
                  'Fine correction raised the true source potential')
            receipt['true_fine_energy_relative_to_zero_extension_J']=final['total_potential_J']-initial['total_potential_J']
            if not ctrl.allowed(final):
                receipt['stage']='G5 signed iterate retained; fine residual unresolved';flush();return 2
            if final['total_potential_J']>initial['total_potential_J']+2.e-11:
                receipt['stage']='stationary branch above the registered F15 zero extension; branch disposition unresolved';flush();return 2
            ptr=keep(z,travel,final);out=a.out/'completed'/Path(ptr['file']).name;out.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/ptr['file'],out);check(digest(out)==ptr['state_sha256'],'Endpoint integrity')
            receipt['endpoint']=str(out.relative_to(a.out))
            if not ctrl.allowed(final):receipt['stage']='fine residual unresolved';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];res=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*travel]
            check(len(res)==839 and np.isclose(max(abs(res)),final['projected_inf'],atol=2.e-9,rtol=2.e-7),'Wrong current complete derivative')
            deriv=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                   spring_gradient=p.finger_stiffness*travel,projected_total=res))
            receipt['terminal_arrays']=dict(files=dict(ref['files'],**deriv),x_sha256=raw(z),d_sha256=raw(travel),W_sha256=raw(W),H0_sha256=ref['H0_sha256'])
            receipt['quantities_adjacent']=compare(old,final);receipt['hand']=dict(fingers=stats['fingers'],fit=fit)
            receipt['source_axes']={}
            for label,nt,order,cap in [('g3t512',512,3,16),('g5t256',256,5,32)]:
                other=rule(nt,order,cap,0.)
                try:
                    ob=ctrl.read(other,z,travel)[2];receipt['source_axes'][label]=dict(projected_inf=ob['projected_inf'],stationary=ctrl.allowed(ob),physics=compare(ob,final))
                finally:other.stream.close()
            known=signed['signed_read']
            if raw(z)==raw(z0):
                peaks=known['fine_envelope'];receipt['peak_coordinates']=known['peak_coordinates'];receipt['face_sampling']=known['face_sampling']
            else:
                fields=[('loaded',q['index'],{'fingers':stats['fingers']},z,travel)]
                levels={(nr,nt):read_level(fine,fields,nr,nt)[0] for nr,nt in [(24,512),(48,256),(48,512)]}
                peaks=envelope(levels[48,512]);receipt['peak_coordinates']=levels[48,512]['extrema']
                receipt['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),angular=compare_envelopes(levels[48,256],levels[48,512]))
            receipt['face_adjacent']=difference(known['fine_envelope'],peaks)
            oldhand=finger_quantities({'fingers':known['physical_fingers']['fingers']},old['drive_torque_Nm']*1000,old['contact_J']*1000)
            receipt['hand_adjacent']=difference(oldhand,finger_quantities(stats,mo,ec));flush()
            start=time.monotonic();spec,cal=ctrl.spectrum(high,z,travel,guard)
            check(len(spec['sorted_eigenvalues'])==spec['dimension']==839,'Expected full 837 shell and two-finger spectrum')
            save(a.out/'spectrum.json',dict(spectrum=spec,material_calibration=cal))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            receipt['spectrum_sha256']=digest(a.out/'spectrum.json');receipt['timing_seconds']['full_spectrum']=time.monotonic()-start
            receipt['stage']='complete';flush();return 0
        finally:high.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--continuation',type=Path);parser.add_argument('--continuation-sha256')
    a=parser.parse_args()
    if bool(a.continuation)!=bool(a.continuation_sha256):parser.error('Incomplete later G5 state registration')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]));raise


if __name__=='__main__':
    sys.exit(main())
