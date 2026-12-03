"""Use the same direct F7.5 trial space at every control, starting from a verified two-spring K16 field."""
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


def run(a):
    from contact_material_marker_disk_4f20805d import marker_disk
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different signed phase-enrichment request')
    plan=json.loads(a.plan.read_bytes());q=plan['anchor']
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
    receipt=dict(schema='q151-actual-two-spring-K16-F15-to-common-direct-F7p5-v1',stage='signed parent',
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
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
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
        rep=representation(orig,fine,small);receipt['function_consistency']=rep
        largest=max(v['full_relative'] for angle in rep['independent_offgrid'].values() for v in angle.values())
        receipt['normalization']=dict(native_original_threshold=rep['normalized_threshold'],native_relative_max=max(rep['normalized_native_column_relative']),
               independent_original_phase_max=largest,passed=rep['all_normalized_native_columns_pass'] and largest<=rep['normalized_threshold'])
        probes=normalized_source_probes(orig,fine,small)
        probe_file=a.out/'normalized_source_column_samples.json'
        save(probe_file,probes)
        receipt['normalization']['separate_source_nodes_and_halfsteps']=dict(file=probe_file.name,sha256=digest(probe_file),
                threshold=probes['threshold'],passed=probes['passed'],precision_bits=probes['extended_precision_bits'],columns=probes['columns'])
        receipt['normalization']['passed']=receipt['normalization']['passed'] and probes['passed']
        angle_file=a.out/'common_material_angles.json'
        checks=fixed_angle_samples(orig,fine,small,a.grid_dir,progress,actual_parent=x,out=a.out);save(angle_file,checks)
        receipt['fixed_material_angle_check']=dict(path=angle_file.name,sha256=digest(angle_file),cases=len(checks['source_field_samples']),
            worst_independent_nonzero_relative={key:max(z[key]['independent_relative'] for z in checks['source_field_samples']
                if z[key]['independent_relative'] is not None) for key in ('F15','F7p5')})
        receipt['literal_phase_labels']=checks['literal_registered_phases']
        receipt['marked_disk']=dict(source_rules=checks['marker_disk']['source_rules'],
              raw_old_labels_exceeding_recorded_absolute_1e_7=checks['marker_disk']['labels_with_legacy_marker_motion'],
              actual_parent_local_sensitivity=checks['marker_disk']['actual_parent_nonlinear_marker_disk'],
              source_table=checks['marker_disk']['polar_phase_banks'])
        receipt['timing_seconds']['source_design']=time.monotonic()-start
        if not receipt['normalization']['passed']:
            receipt['stage']='direct phase coordinate transfer inconclusive';flush();return 2
        Anew=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        kept,added,W,inc=complete_allowed(orig,fine,A0,W0,Anew)
        check(W.shape==(843,837) and np.array_equal(kept,np.arange(831)) and np.array_equal(added,np.arange(831,843)),
              'Expected the original 825 shell directions and 12 additional shell coordinates')
        A,W,ref,partial,replay=target_frame(a,q,fine,kept,W0,Anew,W,inc,preserve_arrays,digest(__file__))
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'})
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A;ex.iso=Isometry(fine)
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['physical_transfer']=pose_inclusion(orig,fine,ex0,ex,x,z0,kept)
        receipt['zero_extension_fingers']=same_material_contact(orig,fine,cp,x,z0,d,theta,p)
        contract=dict(parent_contract=signed['contract'],K=16,M=8,old_phases=list(orig.angles),new_phases=list(fine.angles),
              control_deg=q['theta_deg'],source_rule='g5t512',pad=[48,1536,128.,1.],producer_sha256=digest(__file__),
              A_sha256=raw(A),W_sha256=raw(W),direct_append_sha256=plan['direct_append_sha256'])
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,fraction):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                 a.grid_dir,budget*fraction,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,.66);mixed=rule(256,3,16,.34)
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
            begin=ctrl.read(high,z0,d);initial=begin[2]
            uc,gc,gd,mo,stats=cp.value(z0,theta,d,p.penalty);gs=high(z0)[1];retained=np.r_[begin[1][:825],begin[1][-2:]]
            for k,v in compare(old,initial).items():
                check(v['absolute']<=2.e-11+2.e-8*abs(v['coarse']),'The zero extension changed '+k)
            for k,observed,expected in [('material',gs[kept],frame['shell_gradient']),('pad',gc[kept],frame['contact_gradient']),
                    ('travel',gd,frame['contact_travel_gradient']),('spring',d,frame['spring_gradient']),('old827',retained,frame['projected_total'])]:
                check(np.allclose(observed,expected,atol=2.e-8,rtol=2.e-7),'Unchanged source gradient differs '+k)
            receipt['embedded_actual']=dict(physical=initial,new12_projected_inf=float(max(abs(begin[1][825:837]))),
                   old827_projected_inf=float(max(abs(retained))),spring_indices=[837,838]);flush()
            z,travel=z0,d.copy();first=begin
            if partial is not None:
                with ZipFile(partial) as pack:b=pack.read('states/'+a.resume_sha256+'.npz')
                check(sha256(b).hexdigest()==a.resume_sha256,'Different partial phase state')
                with np.load(BytesIO(b),allow_pickle=False) as f:
                    z,travel=f['x'].copy(),f['d'].copy();md=json.loads(f['metadata'].item())
                check(md['model_contract']==contract and md['origin']==q and md['rule'] in ('g3t256','g5t512')
                      and z.shape==(843,) and travel.shape==(2,) and raw(z)==md['x_sha256'] and raw(travel)==md['d_sha256'],'Different saved chart')
                first=ctrl.read(high,z,travel)
            start=time.monotonic();z,travel,trace=candidate(ctrl,mixed,high,z,travel,keep,guard,initial_fine=first);final=trace['final_fine']
            if final['total_potential_J']>initial['total_potential_J']+2.e-11:
                ev=[];z,travel,best=relax(ctrl,high,mixed,z0,d,begin,keep,guard,ev);final=best[2];receipt['fine_fallback_steps']=len(ev)
            check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,'Relaxation raised potential on the same operator')
            receipt['trace']=trace;receipt['final']=final;receipt['timing_seconds']['actual_equilibrium']=time.monotonic()-start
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
        finally:high.stream.close();mixed.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--resume-artifact-id',type=int);parser.add_argument('--resume-zip-sha256');parser.add_argument('--resume-sha256')
    a=parser.parse_args();keys=(a.resume_artifact_id,a.resume_zip_sha256,a.resume_sha256)
    if any(keys) and not all(keys):parser.error('Incomplete partial-state identity')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4500:]));raise


if __name__=='__main__':
    sys.exit(main())
