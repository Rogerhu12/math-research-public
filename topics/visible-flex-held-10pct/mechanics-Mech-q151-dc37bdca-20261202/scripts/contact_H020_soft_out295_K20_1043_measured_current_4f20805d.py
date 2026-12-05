"""Continue the H020 outgoing 295-degree K20 phase point with the current G5 material and contact tangent."""
import argparse
from copy import copy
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

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_H020_true_phase_finepad_terminal_4f20805d import measured_parent
from contact_loaded_ritz_frame_4f20805d import target_frame
from contact_thin_fixed_peak_K16_K20_4f20805d import matched_peak_reads


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured compliant target')
    plan=json.loads(a.plan.read_bytes());parent=plan['anchor']
    from contact_H020_phase_radial_chart_4f20805d import enrich_radial_chart
    from contact_H020_true_radial_fine_recovery_4f20805d import recover
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_saved_secant_source_1245_4f20805d import state_path
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    check(digest(a.source_checkpoint)==a.source_checkpoint_sha256,'Different actual budget handoff')
    handoff=json.loads(a.source_checkpoint.read_bytes())
    check(handoff['original_plan_sha256']==a.plan_sha256 and digest(recover.__code__.co_filename)==handoff['loader_sha256'],
          'Different source restoration or material-force registration')
    for path, sign in handoff['implementations'].items():
        check(digest(BASE/path)==sign,'Different registered source '+path)
    from contact_measured_finer_pad_field_4f20805d import reconstruct_shell
    check(digest(measured_parent.__code__.co_filename)==plan['loader_sha256']
          and digest(target_frame.__code__.co_filename)==plan['target_frame_helper_sha256']
          and digest(enrich_radial_chart.__code__.co_filename)==plan['chart_sha256']
          and digest(matched_peak_reads.__code__.co_filename)==plan['common_peak_reader_sha256']
          and digest(reconstruct_shell.__code__.co_filename)==plan['phase_parent_builder_sha256'],
          'Different signed shell, angular functions or native reference definitions')
    refs=BASE/plan['reference_plan']
    check(digest(refs)==plan['reference_plan_sha256'],'Different measured K16 and K20 reference owners')
    registered=json.loads(refs.read_bytes())
    k0,k1,m0,m1=16,20,8,8
    n0,n1,w0,w1,old_full,new_full=843,1047,837,1041,839,1043
    check([plan['old_full_allowed'],plan['target_full_allowed'],plan['phase_columns']]==[839,1043,27],
          'Different angular and radial projection sizes')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    signed=measured_parent(parent,a.grid_dir/'measured-sources')
    original=signed['root'];prior=signed['contract'];frame=signed['frame'];x,d,old=signed['x'],signed['d'],signed['final']
    check(registered['phase_K16']['artifact_id']==signed['old_plan']['anchor']['artifact_id']
          and registered['phase_K16']['target_frame_identity']['H0_sha256']==raw(frame['H0']),
          'The actual finer pads did not inherit the registered direct-phase natural frame')
    phys=signed['parameters'];cfg=json.loads(DEFAULT.read_bytes());f=BASE/cfg['frozen_model_manifest']
    check(digest(f)==cfg['frozen_model_manifest_sha256'],'Different original shell geometry declaration')
    manifest=json.loads(f.read_bytes());check(manifest['source_fields_sha256']==original['geometry'],'Different original geometry')
    for n,h in original['geometry'].items():check(digest(a.cache/n)==h,'Different material data '+n)
    receipt=dict(schema='q151-measured-direct-phase-and-two-moving-fingers-K16-K20-v1',stage='verified source parent',parent=parent,
            producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
            old_spectrum=signed['spectrum'],old_full_allowed=old_full,fine_full_allowed=new_full,timing_s={})
    receipt.update(fixed_M=m0,old_K=k0,target_K=k1,retained_enrichment=27,physical_finger_travels=2)
    def flush():
        dest=a.out/'ritz_result.json';save(dest,receipt)
        omit=('source_modules','material_transfer','trace','spectrum','geometry','target_frame','higher_energy_mixed_candidate')
        small={k:v for k,v in receipt.items() if k not in omit}
        if 'target_frame' in receipt and 'terminal_arrays' not in receipt:small['target_frame']=receipt['target_frame']
        small['detailed_sha256']=digest(dest);save(a.out/'ritz_summary.json',small)
    flush()
    cutoff=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=cutoff:raise TimeoutError('Actual target frame and accepted shell and finger states are resumable')
    with tempfile.TemporaryDirectory(prefix='compliant-fine-pad-ritz-') as td:
        previous=[Path(k).stem for k in original['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_held_actual_fine_direction_4f20805d import correct as original_tangent
        from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        check(digest(read_locations.__code__.co_filename)==plan['location_reader_sha256'],'Different pressure-location implementation')
        mods=loaded_sources(frozen,original['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
        check(mods['actual_files_match_signed'],'Different active shell model');receipt['source_modules']=mods
        p=argparse.Namespace(**phys);theta=np.deg2rad(parent['theta_deg'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (parent['h_mm'],16,128,12,8,'compliant','free',1.,10.,48,1536,128.,2.e-5),'Different actuator, material or physical control')
        check(prior['fine_pad']==[96,3072,128.,1.] and prior['fixture']==[p.gap,p.end]
              and prior['source_rule']=='g5t512','Different actual finer-pad operator')
        p.contact_radial,p.contact_angular=96,3072
        coarse,geom=reconstruct_shell(signed['old_plan'],signed['source'],original,phys,frame,a.cache,a.grid_dir,guard)
        base=FreeShell(a.cache,p.nr,p.nt,k1,m1,p.h,grid_dir=a.grid_dir);base._geom=coarse._geom
        fine,kept,added=enrich_radial_chart(coarse,base)
        checkpoint=recover(a,parent,prior,frame,kept,fine,handoff)
        ptr=checkpoint['pointer']; expected=handoff['source_gradient']
        check(checkpoint['raw_gradient'] is not None and
              raw(checkpoint['raw_gradient'])==expected['raw_sha256'] and
              digest(a.out/'latest_accepted_shell_g.npz')==expected['file_sha256'] and
              ptr['state_sha256']==expected['state_sha256'], 'Missing or changed actual G5 source gradient')
        optimizer=handoff.get('saved_optimizer')
        if optimizer is not None:
            key=state_path(a.out,checkpoint['x'],checkpoint['d'])
            official,pack=branch_archive(handoff['checkpoint'],a.grid_dir/'actual-K20-budget')
            with pack as z:
                check(key.name==optimizer['path'] and official['outputs'][key.name]['sha256']==optimizer['sha256'],
                      'Different saved G5 secant history')
                key.write_bytes(member(z,official,key.name))
        A,W,H=checkpoint['A'],checkpoint['W'],checkpoint['H0'];ref=checkpoint['ref'];inc=checkpoint['detail']['inclusion']
        del base
        def compare(a0,b):
            data=compare_values(a0,b)
            for key,lo,hi in [('finger_J',a0['finger_J'],b['finger_J']),
                 ('plus_travel_mm',a0['finger_travel_mm'][0],b['finger_travel_mm'][0]),
                 ('minus_travel_mm',a0['finger_travel_mm'][1],b['finger_travel_mm'][1])]:
                diff=abs(hi-lo);data[key]=dict(coarse=lo,fine=hi,absolute=diff,relative_to_fine=diff/abs(hi) if hi else None)
            return data
        A0,W0,H0=(frame[k] for k in ('A','W','H0'))
        coarse._reference=H0
        def use_original(rows):
            relative=np.linalg.norm(rows-A0,axis=1)/np.linalg.norm(A0,axis=1)
            check(rows.shape==A0.shape and max(relative)<2.e-10,'Different physical upper registration')
            return W0
        coarse.whitener=use_original
        try:ex0=Experiment(coarse,None,p)
        finally:del coarse.whitener
        da=max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1))
        dh=fine.reference_stiffness()[np.ix_(kept,kept)]-H0
        change=np.linalg.norm(W0.T@dh@W0,2)/max(1.,np.linalg.norm(W0.T@H0@W0,2))
        check(da<2.e-10 and np.linalg.norm(dh)<2.e-8*np.linalg.norm(H0) and change<2.e-4,
              'Original physical pose rows or natural stiffness differ')
        ex0.W=W0;ex0.constraint_rows=A0
        actual_rows=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        check(max(np.linalg.norm(A-actual_rows,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,'Actual K20 upper-patch rows differ')
        check(len(added)==n1-n0 and W.shape==(n1,w1) and W0.shape==(n0,w0),'Wrong nested shell/full system')
        receipt.update(continuation=dict(checkpoint=handoff['checkpoint'],original_chart_producer=handoff['original_producer_sha256'],
                     natural_action_relative_errors=checkpoint['probe_errors'],uses_signed_target_frame=True),
                       joined_native_reference=checkpoint['detail']['joined_native_reference'])
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'},
              retained_full_gradient_indices=dict(old_shell_half_open=[0,w0],old_plus_and_minus_fingers=[w1,w1+1]),
              material_waist_partition_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),
              finger_stiffness_N_per_mm=p.finger_stiffness,
              parent_reference=dict(max_patch_row_relative=float(da),allowed_natural_H0_relative=float(change)))
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['material_transfer']=checkpoint['detail']['material_transfer']
        receipt['parent_material_locations']=checkpoint['detail']['parent_material_locations']
        ex.iso=Isometry(fine)
        old_hand=finger_quantities(dict(fingers=signed['hand']['fingers']),old['drive_torque_Nm']*1000,old['contact_J']*1000)
        del ex0,dh,H0
        contract=checkpoint['contract']
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,identity)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        receipt['fixed_sample_caches']=[]
        def rule(nt,order,cap,share):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if share>0:
                receipt['fixed_sample_caches'].append(attach(stream,a.grid_dir,share*budget,
                    dict(actual_K20=contract['W_sha256'],material_phase_columns=27,angular=nt,order=order,
                         shell_input=original['geometry'],chart=plan['chart_sha256']),guard))
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,1.)
        def record(ev):
            with (a.out/'fine_correction_events.jsonl').open('a',encoding='utf-8') as log:
                log.write(json.dumps(ev,separators=(',',':'))+'\n')
        check(digest(original_tangent.__code__.co_filename)==plan['descent_sha256'] and
              digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['phase_moment_sha256'],
              'Different direct fine descent or 27-column material Hessian')
        high.stream=ShoulderMomentTangent(high.stream,record)
        def keep(z,travel,ob):
            current_ptr=a.out/'progress.json'
            oldptr=json.loads(current_ptr.read_bytes()) if current_ptr.is_file() else {}
            if (oldptr.get('x_sha256'),oldptr.get('d_sha256'),oldptr.get('observed'))==(raw(z),raw(travel),ob):
                ptr=oldptr
            else:ptr=snapshot(a.out,z,travel,parent,contract,ob['source_rule'],ob)
            g=high(z)[1]
            metadata=dict(state_sha256=ptr['state_sha256'],x_sha256=raw(z),d_sha256=raw(travel),
                          operator=ob['operator_identity'],raw_sha256=raw(g))
            with tempfile.NamedTemporaryFile(dir=a.out,delete=False) as tmp:
                pp=Path(tmp.name);np.savez_compressed(tmp,metadata=json.dumps(metadata,sort_keys=True),shell_gradient=g)
                tmp.flush();os.fsync(tmp.fileno())
            pp.replace(a.out/'latest_accepted_shell_g.npz')
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush();return ptr
        try:
            ptr=checkpoint['pointer'];z=checkpoint['x'];travel=checkpoint['d'];observed=ptr['observed']
            receipt['initial']=checkpoint['detail']['initial'];initial=receipt['initial']['actual']
            receipt['stage']='real accepted K20 state and signed frame recovered'
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')}
            receipt['target_frame']=ref;flush()
            if checkpoint['raw_gradient'] is not None:
                parts={key:observed[key] for key in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                high.bind_signed(z,1000.*observed['shell_J'],checkpoint['raw_gradient'],parts)
            first=ctrl.read(high,z,travel)
            check(observed['operator_identity']==ctrl.operator_identity and len(first[1])==1043 and
                  abs(first[2]['projected_inf']-observed['projected_inf'])<2e-8 and
                  abs(first[2]['projected_l2']-observed['projected_l2'])<2e-8 and
                  all(abs(first[2][k]-observed[k])<2e-10 for k in ('shell_J','membrane_J','bending_J','total_potential_J')) and
                  np.allclose(first[2]['finger_N'],observed['finger_N'],rtol=3e-7,atol=2e-7) and
                  abs(first[2]['drive_torque_Nm']-observed['drive_torque_Nm'])<3e-8 and first[2]['proper_pose'] and
                  first[2]['constraint_residual']<1e-7,'The real K20 source state does not replay')
            if checkpoint['postprocessing_only']:
                known=checkpoint['detail'];keep_continuation=receipt['continuation']
                receipt.clear();receipt.update(known,continuation=keep_continuation,producer_sha256=digest(__file__))
                spec,checks=ctrl.spectrum(high,z,travel,guard);check(spec['dimension']==new_full,'Incomplete actual spectrum')
                save(a.out/'current_soft_spectrum.json',dict(spectrum=spec,material_calibration=checks))
                receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
                receipt['spectrum_sha256']=digest(a.out/'current_soft_spectrum.json');receipt['stage']='complete';flush();return 0
            tm=time.monotonic()
            check(high.traversals==0,'Signed starting G5 derivative was needlessly traversed')
            receipt['restored_initial_gradient']=dict(raw_sha256=raw(checkpoint['raw_gradient']),traversals=high.traversals,
                projected_inf=first[2]['projected_inf'],projected_l2=first[2]['projected_l2'],
                optimizer_owner=optimizer,source_state=ptr['state_sha256'])
            flush()
            check(digest(original_tangent.__code__.co_filename)==handoff['current_tangent_sha256'],
                  'Different current G5 material/contact Newton corrector')
            z,travel,accepted=original_tangent(ctrl,high,z,travel,first,keep,record,guard)
            final=accepted[2];check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,
                                    'The direct G5 correction raised the embedded physical potential')
            receipt['final']=final;receipt['timing_s']['source_relaxation']=time.monotonic()-tm
            last=keep(z,travel,final)
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
            dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Different saved complete state')
            receipt['endpoint']=str(dest.relative_to(a.out));flush()
            ec,gc,gd,mom,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];gp=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*travel]
            check(len(gp)==new_full and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong saved complete gradient')
            deriv=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                    spring_gradient=p.finger_stiffness*travel,projected_total=gp))
            receipt['terminal_arrays']=dict(files=dict(ref['files'],**deriv),x_sha256=raw(z),d_sha256=raw(travel),
                                           W_sha256=ref['W_sha256'],H0_sha256=ref['H0_sha256'])
            receipt['quantities_adjacent']=compare(old,final)
            receipt['hand_adjacent']=difference(old_hand,finger_quantities(stats,mom,ec))
            receipt['current_hand']=dict(fit=fit,fingers=stats['fingers'],definition_of_inward='Normal offset from a phase-only global family fit, including any change in overall waist amplitude.')
            receipt['source_axes']={}
            for key,nt,order,cap in [('g3t512',512,3,16),('g5t256',256,5,32)]:
                other=rule(nt,order,cap,0.)
                try:
                    v=ctrl.read(other,z,travel)[2]
                    receipt['source_axes'][key]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),physics=compare(v,final))
                finally:other.stream.close()
            tm=time.monotonic()
            if raw(z)==raw(z0) and np.array_equal(travel,d):
                peaks=signed['surface'];receipt['face_sampling']=signed['surface_axes']
                receipt['current_peak_coordinates']=signed['peak_coordinates']
                receipt['current_material_locations']=dict(receipt['parent_material_locations'],x_sha256=raw(z),K=k1,M=m1,reused_from_parent=True)
            else:
                fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
                levels={(nr,nt):read_level(fine,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
                peaks=envelope(levels[48,512]);receipt['current_peak_coordinates']=levels[48,512]['extrema']
                receipt['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                              angular=compare_envelopes(levels[48,256],levels[48,512]))
                receipt['current_material_locations']=read_locations(fine,z,receipt['current_peak_coordinates'],stats['fingers'],raw(z))
            grid=(48,512)
            old_peaks=signed['surface']
            parent_fields=[('loaded',parent['index'],{'fingers':signed['hand']['fingers']},x,d)]
            current_fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
            matched=matched_peak_reads(lambda:coarse,fine,parent_fields,current_fields,old_peaks,peaks,
                                       signed['surface_axes'],receipt['face_sampling'],read_level,envelope,
                                       raw(z)==raw(z0) and np.array_equal(travel,d),grid)
            receipt['face_comparison_grid']=list(grid)
            if matched is not None:
                before,after=matched['fields']['parent'],matched['fields']['current']
                old_peaks,peaks=before['peaks'],after['peaks']
                receipt['face_first_current_axes']=receipt['face_sampling']
                receipt['face_sampling']=after['axes']
                receipt['parent_sampling_on_comparison_grid']=before['axes']
                receipt['face_comparison_grid']=matched['grid']
                receipt['face_grid_trigger']={k:v for k,v in matched.items() if k!='fields'}
                receipt['current_peak_coordinates']=after['extrema']
                receipt['current_material_locations']=read_locations(fine,z,after['extrema'],stats['fingers'],raw(z))
            receipt['face_adjacent']=difference(old_peaks,peaks);receipt['timing_s']['independent_peaks']=time.monotonic()-tm
            receipt['stage']='stationary field and source axes saved';flush();tm=time.monotonic()
            spec,checks=ctrl.spectrum(high,z,travel,guard);check(spec['dimension']==new_full,'Incomplete loaded spectrum')
            save(a.out/'current_soft_spectrum.json',dict(spectrum=spec,material_calibration=checks))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'current_soft_spectrum.json');receipt['timing_s']['full_spectrum']=time.monotonic()-tm
            receipt['stage']='complete';flush()
        finally:high.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--source-checkpoint',type=Path,required=True);p.add_argument('--source-checkpoint-sha256',required=True)
    a=p.parse_args()
    if min(a.minutes,a.tile_rings)<=0:p.error('Invalid numerical budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
              frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':sys.exit(main())
