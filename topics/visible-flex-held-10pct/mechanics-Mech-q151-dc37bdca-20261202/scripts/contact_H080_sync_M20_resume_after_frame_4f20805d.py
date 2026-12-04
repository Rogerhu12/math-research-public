"""Continue a measured synchronous fixed-finger state at K24 from M16 to M20 on its measured fine pads at penalty 256, retaining seven actuator rows, two drive torques, and its matched peak grid."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_H080_sync_M16_penalty256_terminal_4f20805d import measured_parent
from contact_H080_sync_failed_M20_frame_4f20805d import failed_frame,accepted_archive


from contact_thin_fixed_peak_K16_K20_4f20805d import matched_peak_reads


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured synchronous fixed-finger target')
    plan=json.loads(a.plan.read_bytes());parent=plan['anchor']
    check(digest(measured_parent.__code__.co_filename)==plan['loader_sha256'] and
          digest(failed_frame.__code__.co_filename)==plan['failed_frame_reader_sha256'] and
          digest(BASE/plan['original_plan'])==plan['original_plan_sha256'] and
          digest(BASE/plan['original_worker'])==plan['failed_registration']['producer_sha256'] and
          json.loads((BASE/plan['original_plan']).read_bytes())['anchor']==parent and
          (plan['old_M'],plan['target_M'],plan['fixed_K'],plan['old_full_allowed'],plan['target_full_allowed'])==
          (16,20,24,2384,2960),'Different loaded transfer definition')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    signed=measured_parent(parent,a.grid_dir/'measured-sources')
    x,d,old=signed['x'],signed['d'],signed['final'];frame=signed['frame'];prior=signed['contract']
    root=signed['root_contract'];grid=signed['face_grid']
    check(len(grid)==2 and min(grid)>0 and all(n%2==0 for n in grid),'Invalid matched parent peak grid')
    phys=signed['parameters'];cfg=json.loads(DEFAULT.read_bytes());f=BASE/cfg['frozen_model_manifest']
    check(digest(f)==cfg['frozen_model_manifest_sha256'],'Different original shell geometry declaration')
    manifest=json.loads(f.read_bytes());check(manifest['source_fields_sha256']==root['geometry'],'Different original geometry')
    for n,h in root['geometry'].items():check(digest(a.cache/n)==h,'Different material data '+n)
    receipt=dict(schema='q151-fixed-synchronous-azimuthal-Ritz-actual-source-v1',stage='verified source parent',parent=parent,
            producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,old_M=16,target_M=20,fixed_K=24,
            old_spectrum=signed['spectrum'],old_stability_role=signed['stability_role'],old_effective_classification=signed['effective_classification'],
            old_full_allowed=2384,fine_full_allowed=2960,timing_s={})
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
    with tempfile.TemporaryDirectory(prefix='thin-fixed-source-ritz-') as td:
        previous=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion,contact_inclusion
        from contact_sync_fixed_K24_M16_M20_map_4f20805d import coordinate_indices,nested_tangent
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl
        from contact_H080_fixed_sync_M20_source_descent_4f20805d import correct
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_actual_fixed_sync_source_histories_4f20805d import richer_comparison
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        check(digest(read_locations.__code__.co_filename)==plan['location_reader_sha256'],'Different pressure-location implementation')
        mods=loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
        check(mods['actual_files_match_signed'],'Different active shell model');receipt['source_modules']=mods
        p=argparse.Namespace(**phys);theta=np.deg2rad(parent['theta_deg'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (parent['h_mm'],16,128,12,8,'fixed','sync',1.,10.,48,1536,128.,2.e-5),'Different actuator, material or physical control')
        check((parent['h_mm'],parent['index'],parent['direction'],parent['theta_deg'])==(.8,82,'decreasing',310.)
              and (grid==[96,512] or tuple(grid)==(96,512)) and np.array_equal(d,np.zeros(2)),
              'Different actual synchronous fine-penalty branch')
        check([prior['contact_radial'],prior['contact_angular'],prior['penalty']]==[96,3072,256.] and
              (prior['K'],prior['M'],prior['gap'],prior['end'])==(24,16,'fixed','sync'),'Different measured pressure operator')
        p.contact_radial,p.contact_angular,p.penalty=96,3072,256.
        geom=Q151Geometry.from_cache(a.cache)
        def shell(m):
            sh=FreeShell(a.cache,p.nr,p.nt,24,m,p.h,grid_dir=a.grid_dir);sh._geom=geom;return sh
        coarse,fine=shell(16),shell(20)
        check(digest(nested_tangent.__code__.co_filename)==plan['synchronous_map_sha256']
              and digest(coordinate_indices.__code__.co_filename)==plan['radial_index_map_sha256']
              and digest(matched_peak_reads.__code__.co_filename)==plan['common_peak_reader_sha256'],
              'Different seven-control target mapping, azimuthal index, or common peak reader')
        def compare(a,b):
            return richer_comparison(compare_values,a,b)
        A0,W0,H0=(frame[k] for k in ('A','W','H0'))
        coarse._reference=H0
        def reuse_loaded(rows):
            if rows.shape==A0.shape:
                check(np.max(np.linalg.norm(rows-A0,axis=1)/np.linalg.norm(A0,axis=1))<2.e-10,'Different current synchronous rows')
                return W0
            check(rows.shape==(6,2391) and np.allclose(rows,A0[:6],rtol=2.e-10,atol=2.e-10),'Wrong auxiliary release-only control rows')
            return None
        coarse.whitener=reuse_loaded
        try:ex0=Experiment(coarse,None,p)
        finally:del coarse.whitener
        da=max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1))
        kept,added=coordinate_indices(coarse,fine)
        matrices,ref,failed,error=failed_frame(plan['failed_registration'],parent,plan['original_plan_sha256'],
                                                a.grid_dir/'measured-sources',a.out)
        check(failed['parent_material_locations']['x_sha256']==raw(x) and
              raw(W0)==failed['inclusion']['old_W_sha256'] and
              (failed['inclusion']['old_coordinates'],failed['inclusion']['fine_coordinates'],
               failed['inclusion']['old_allowed'],failed['inclusion']['fine_allowed'],failed['inclusion']['added'])==
              (2391,2967,2384,2960,576),'Different M16 parent or M20 matrix coordinates')
        A,W=matrices['A'],matrices['W'];fine._reference=matrices['H0']
        dh=fine._reference[np.ix_(kept,kept)]-H0
        relative_H=float(np.linalg.norm(dh)/np.linalg.norm(H0))
        check(relative_H<2.e-9 and np.array_equal(W[kept,:2384],W0) and np.count_nonzero(W[added,:2384])==0,
              'The archived M20 frame lost its registered M16 reference')
        ex0.W=W0;ex0.constraint_rows=A0
        top,lower=(fine.frame(((fine.grid.d<=.1*D)&(sign*fine.grid.side>0))[:,None]) for sign in (1,-1))
        physical=np.vstack((top,lower[-1]));row_error=float(max(np.linalg.norm(physical-A,axis=1)/np.linalg.norm(A,axis=1)))
        control_residual=float(np.max(abs((physical/np.linalg.norm(physical,axis=1)[:,None])@W)))
        check(da<2.e-10 and row_error<2.e-10 and control_residual<1.e-7 and
              W.shape==(2967,2960) and len(added)==576,'Different actual top or bottom control on the saved tangent')
        inc=failed['inclusion'];change=failed['parent_reference']['allowed_natural_H0_relative']
        partial=accepted_archive(a,parent,digest(__file__),ref,a.plan_sha256)
        replay=dict(source=plan['failed_registration'],earlier_failure=error,chart_blocks=len(ref['files']),
                    current_target_rows_relative=row_error,current_target_control_residual=control_residual,
                    H0_parent_restriction_relative=relative_H,old_metric_comparison_source='signed #95 with identical parent and target charts',
                    nonlinear_steps_before_failure=0,new_target_reference_assemblies=0,new_target_whitenings=0,
                    initial_full_gradient_source='one G5 shell evaluation for the unsaved 576 components')
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'},
              retained_full_gradient_indices=dict(old_shell_half_open=[0,2384],new_shell_half_open=[2384,2960]),
              material_waist_partition_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),
              fixed_travel_mm=d.tolist(),
              parent_reference=dict(max_patch_row_relative=float(da),allowed_natural_H0_relative=float(change)))
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=W;ex.Wrel=None;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['material_transfer']=dict(six_jet=audit_field(coarse,fine,x,kept),
                proper=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept),fingers=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept))
        before_pose=ex0.pose_branch(x,True);after_pose=ex.pose_branch(z0,True)
        check(before_pose['proper_pose'] and after_pose['proper_pose'] and
              abs(before_pose['lower_yaw_correlation']-after_pose['lower_yaw_correlation'])<=1.e-9,
              'The unchanged field lost its lower synchronous pose')
        receipt['synchronous_pose_inclusion']=dict(coarse=before_pose,fine=after_pose)
        receipt['parent_material_locations']=read_locations(coarse,x,signed['peak_coordinates'],signed['hand']['fingers'],raw(x))
        ex.iso=Isometry(fine)
        old_hand=finger_quantities(dict(fingers=signed['hand']['fingers']),old['drive_torque_Nm']*1000,old['contact_J']*1000)
        del ex0,dh,H0
        contract=dict(parent_contract=prior,source_parent_sha256=parent['summary_sha256'],K=24,M=20,h_mm=p.h,
                A_sha256=raw(A),W_sha256=raw(W),theta_deg=parent['theta_deg'],source_rule='g5t512',
                contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,finger_stiffness=p.finger_stiffness,
                gap=p.gap,end=p.end,producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,identity);ctrl.refine_contact_switch=True
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,share):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,1.)
        def keep(z,travel,ob):
            ptr=snapshot(a.out,z,travel,parent,contract,ob['source_rule'],ob)
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush();return ptr
        try:
            if partial is not None:
                with ZipFile(partial) as pack:
                    old_receipt=json.loads(pack.read('ritz_summary.json'))
                    info=old_receipt['initial_gradient_arrays']['initial_shell_gradient']
                    data=pack.read(info['path'])
                    check(info['path']=='reference_arrays/initial_shell_gradient.npz' and
                          sha256(data).hexdigest()==info['npz_sha256'],'Different saved M20 initial shell gradient member')
                    with np.load(BytesIO(data),allow_pickle=False) as arr:gradient=arr['values'].copy()
                    check(raw(gradient)==info['raw_sha256'] and gradient.shape==(2967,) and
                          old_receipt['initial']['actual']['x_sha256']==raw(z0),'Wrong M20 initial material field')
                    ob=old_receipt['initial']['actual'];u=(ob['membrane_J']+ob['bending_J'])*1000.
                    high.bind_signed(z0,u,gradient,ob)
            here=ctrl.read(high,z0,d);initial=here[2];first=here
            check(len(here[1])==2960 and np.array_equal(initial['finger_travel_mm'],d) and np.array_equal(d,np.zeros(2)),
                  'Fixed travel or complete allowed shell space changed at inclusion')
            for k,v in compare_values(old,initial).items():
                check(v['absolute']<=2.e-11+2.e-8*abs(v['coarse']),'Zero extension changed '+k)
            _,gc,gd,_,_=cp.value(z0,theta,d,p.penalty);gs=high(z0)[1]
            # The old multipliers are recovered on the parent physical coordinates.
            # Away from stationarity the full target multipliers also depend on the new forces.
            norm0=np.linalg.norm(A0,axis=1)
            lam0=np.linalg.lstsq((A0/norm0[:,None]).T,(gs+gc)[kept],rcond=None)[0]/norm0
            lower_replayed=float(lam0[-1]*ctrl.lower_reference*initial['lower_yaw_correlation']/1000.)
            require_split=np.array([initial['drive_torque_Nm']-lower_replayed,lower_replayed])
            check(np.allclose(require_split,[old['upper_drive_torque_Nm'],old['lower_drive_torque_Nm']],atol=3.e-10,rtol=2.e-7),
                  'Restriction of the new physical gradient lost the original actuator readings')
            receipt['zero_extension_control_torques_Nm']=dict(original_replayed=require_split.tolist(),
                  unchanged_field_in_augmented_space=[initial['upper_drive_torque_Nm'],initial['lower_drive_torque_Nm']],
                  total=initial['drive_torque_Nm'])
            retained=here[1][:2384]
            errors={}
            for key,fval,oldval in [('shell',gs[kept],frame['shell_gradient']),('contact',gc[kept],frame['contact_gradient']),
                    ('contact_travel',gd,frame['contact_travel_gradient']),('fixed_travel',d,frame['fixed_gap_travel']),
                    ('all_old_2384',retained,frame['projected_total'])]:
                err=float(np.max(abs(fval-oldval)));check(err<=2.e-8+2.e-7*np.max(abs(oldval)),'Wrong transferred derivative '+key)
                errors[key]=err
            receipt['initial']=dict(actual=initial,retained_full_2384_inf=float(max(abs(retained))),
                     new_shell_576_inf=float(max(abs(here[1][2384:2960]))),component_error_inf=errors)
            prior_initial=failed['initial']
            check(initial['x_sha256']==prior_initial['actual']['x_sha256'] and initial['d_sha256']==prior_initial['actual']['d_sha256']
                  and np.allclose([receipt['initial']['new_shell_576_inf'],receipt['initial']['retained_full_2384_inf']],
                                  [prior_initial['new_shell_576_inf'],prior_initial['retained_full_2384_inf']],
                                  atol=2.e-8,rtol=2.e-7),'Replayed complete M20 force does not match the signed failed job')
            receipt['initial_gradient_arrays']=preserve_arrays(a.out,dict(initial_shell_gradient=gs,initial_projected_total=here[1]))
            receipt['stage']='actual target residual measured';flush();z,travel=z0,d.copy()
            if partial is not None:
                with ZipFile(partial) as pack:
                    data=pack.read('states/'+a.resume_sha256+'.npz')
                    pointer_data=pack.read('progress.json')
                    previous=json.loads(pointer_data)
                    check(previous['state_sha256']==a.resume_sha256 and previous['model_contract']==contract
                          and previous['origin']==parent and previous['file']=='states/'+a.resume_sha256+'.npz',
                          'The partial state is not the signed accepted link')
                    state_file=a.out/previous['file'];state_file.parent.mkdir(exist_ok=True)
                    state_file.write_bytes(data);(a.out/'progress.json').write_bytes(pointer_data)
                check(sha256(data).hexdigest()==a.resume_sha256,'Different partial fixed-finger state')
                with np.load(BytesIO(data),allow_pickle=False) as v:
                    z,travel=v['x'].copy(),v['d'].copy();md=json.loads(v['metadata'].item())
                    check(md['model_contract']==contract and md['origin']==parent and z.shape==(2967,) and travel.shape==(2,)
                          and raw(z)==md['x_sha256'] and raw(travel)==md['d_sha256'] and md['rule'] in ('g3t256','g5t512'),
                          'Partial state is outside this azimuthal coordinate set or task')
                first=ctrl.read(high,z,travel)
            check(digest(correct.__code__.co_filename)==plan['fine_descent_sha256'] and
                  digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['shoulder_moment_sha256'],
                  'Different true source descent or calibrated material derivative')
            def record(event):
                with (a.out/'fine_descent_events.jsonl').open('a',encoding='utf-8') as f:
                    f.write(json.dumps(event,allow_nan=False,separators=(',',':'))+'\n')
            high.stream=ShoulderMomentTangent(high.stream,record)
            tm=time.monotonic();z,travel,accepted=correct(ctrl,high,z,travel,first,keep,record,guard)
            final=accepted[2];trace=dict(initial_G5=first[2],final_fine=final,event_file='fine_descent_events.jsonl')
            if not ctrl.allowed(final):
                keep(z,travel,final);receipt.update(stage='unresolved G5 stationarity',final=final,trace=trace);flush();return 2
            check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,'Enrichment raised the admissible parent potential')
            receipt['trace']=trace;receipt['final']=final;receipt['timing_s']['source_relaxation']=time.monotonic()-tm
            last=keep(z,travel,final);dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Different saved complete state')
            receipt['endpoint']=str(dest.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
            ec,gc,gd,mom,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];gp=W.T@(gs+gc)
            check(len(gp)==2960 and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong saved complete gradient')
            deriv=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                    fixed_gap_travel=travel,projected_total=gp))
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
                receipt['current_material_locations']=dict(receipt['parent_material_locations'],x_sha256=raw(z),K=24,M=20,reused_from_parent=True)
            else:
                fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
                r0,t0=grid
                levels={ij:read_level(fine,fields,*ij)[0] for ij in ((r0//2,t0),(r0,t0//2),grid)}
                peaks=envelope(levels[grid]);receipt['current_peak_coordinates']=levels[grid]['extrema']
                receipt['face_sampling']=dict(radial=compare_envelopes(levels[r0//2,t0],levels[grid]),
                                              angular=compare_envelopes(levels[r0,t0//2],levels[grid]))
                receipt['current_material_locations']=read_locations(fine,z,receipt['current_peak_coordinates'],stats['fingers'],raw(z))
            old_peaks=signed['surface']
            parent_fields=[('loaded',parent['index'],{'fingers':signed['hand']['fingers']},x,d)]
            current_fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
            matched=matched_peak_reads(lambda:shell(16),fine,parent_fields,current_fields,old_peaks,peaks,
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
            spec,checks=ctrl.spectrum(high,z,travel,guard)
            check(spec['dimension']==2960,'Incomplete loaded spectrum')
            save(a.out/'current_fixed_spectrum.json',dict(spectrum=spec,material_calibration=checks))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'current_fixed_spectrum.json');receipt['timing_s']['full_spectrum']=time.monotonic()-tm
            receipt['spectrum_switch_refinement']=spec.get('same_discrete_field_refinement')
            receipt['stage']='complete';flush()
        finally:high.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-sha256')
    a=p.parse_args()
    if not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)) or min(a.minutes,a.tile_rings)<=0:
        p.error('Incomplete resume identity or invalid budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
              frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':sys.exit(main())
