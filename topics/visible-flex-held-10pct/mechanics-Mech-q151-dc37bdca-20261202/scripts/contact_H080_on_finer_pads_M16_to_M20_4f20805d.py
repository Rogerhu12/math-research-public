"""Enrich a measured two-spring shell equilibrium with its finer finger-pad quadrature held fixed."""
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
from contact_H080_soft_K24_M16_fine_grid_terminal_4f20805d import measured_M16
from contact_loaded_ritz_frame_4f20805d import target_frame
from contact_thin_fixed_peak_K16_K20_4f20805d import matched_peak_reads


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured compliant target')
    plan=json.loads(a.plan.read_bytes());parent=plan['anchor']
    check(digest(measured_M16.__code__.co_filename)==plan['loader_sha256'] and
          digest(target_frame.__code__.co_filename)==plan['target_frame_helper_sha256'],'Different measured field or frame loader')
    k0,m0,k1,m1=(plan[n] for n in ('old_K','old_M','target_K','target_M'))
    target=(parent['h_mm'],parent['theta_deg'],parent['index'],k0,m0,k1,m1)
    check(target == (.8,270.,54,24,16,24,20) and parent['direction']=='increasing',
          'Unregistered physical history or displacement enrichment')
    angular=m0!=m1
    n0,n1=3*(2*m0+1)*k0+15,3*(2*m1+1)*k1+15
    w0,w1=n0-6,n1-6
    old_full,new_full=w0+2,w1+2
    check([plan['old_full_allowed'],plan['target_full_allowed']]==[old_full,new_full],
          'Different allowed shell or fingertip dimension')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(matched_peak_reads.__code__.co_filename)==plan['common_peak_reader_sha256'],'Different common peak reader')
    terminal=measured_M16(parent,a.grid_dir/'measured-sources')
    measured=terminal['signed_read']
    signed=dict(x=terminal['x'],d=terminal['d'],final=terminal['final'],frame=terminal['frame'],
                contract=terminal['contract'],root_model=terminal['physics'],parameters=terminal['physics']['parameters'],
                spectrum=terminal['original_spectrum'],hand=measured['physical_fingers'],surface=measured['fine_envelope'],
                surface_axes=measured['face_sampling'],peak_coordinates=measured['peak_coordinates'])
    x,d,old=signed['x'],signed['d'],signed['final'];frame=signed['frame'];prior=signed['contract'];original=signed['root_model']
    phys=signed['parameters'];cfg=json.loads(DEFAULT.read_bytes());f=BASE/cfg['frozen_model_manifest']
    check(digest(f)==cfg['frozen_model_manifest_sha256'],'Different original shell geometry declaration')
    manifest=json.loads(f.read_bytes());check(manifest['source_fields_sha256']==original['geometry'],'Different original geometry')
    for n,h in original['geometry'].items():check(digest(a.cache/n)==h,'Different material data '+n)
    receipt=dict(schema=('q151-loaded-compliant-angular-Ritz-actual-source-v1' if angular else 'q151-loaded-compliant-radial-Ritz-actual-source-v1'),stage='verified source parent',parent=parent,
            producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,
            old_spectrum=signed['spectrum'],old_full_allowed=old_full,fine_full_allowed=new_full,timing_s={})
    receipt.update(dict(fixed_K=k0,old_M=m0,target_M=m1) if angular else dict(fixed_M=m0,old_K=k0,target_K=k1))
    receipt['old_effective_classification']=terminal['effective_classification']
    receipt['old_stability_role']='stationary measured seed with its recorded spectrum classification'
    guard_outer=None
    def flush():
        if guard_outer is not None:
            receipt['native_outer_band_actual']=guard_outer.record()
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
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion,contact_inclusion
        from contact_F15_M16_M20_order_map_4f20805d import coordinate_indices,nested_tangent
        check(digest(coordinate_indices.__code__.co_filename)==plan['azimuthal_coordinate_map_sha256']
              and digest(nested_tangent.__code__.co_filename)==plan['azimuthal_coordinate_map_sha256'],
              'Different higher-order coordinate map')
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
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
        check((prior['K'],prior['M'],prior['h_mm'],prior['theta_deg'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
              (k0,m0,parent['h_mm'],270.,96,3072,128.) and parent['index']==54 and parent['direction']=='increasing',
              'Wrong fine-pad history or measured parent space')
        p.contact_radial,p.contact_angular=prior['contact_radial'],prior['contact_angular']
        geom=Q151Geometry.from_cache(a.cache)
        def shell(k,m):
            sh=FreeShell(a.cache,p.nr,p.nt,k,m,p.h,grid_dir=a.grid_dir);sh._geom=geom;return sh
        coarse,fine=shell(k0,m0),shell(k1,m1)
        from contact_inactive_native_band_4f20805d import install
        from contact_two_spring_activity_probes_4f20805d import refine
        from contact_measured_outer_band_evidence_4f20805d import registered_separation
        check(digest(refine.__code__.co_filename)==plan['soft_probe_sha256'] and
              digest(registered_separation.__code__.co_filename)==plan['separated_band_evidence_sha256'],
              'Different contact refinement or signed evidence reader')
        def check_weights(contact,label):
            replay_band=terminal['native_outer_band'];limit=replay_band['limit']
            signed_weights=replay_band['original'];now=[raw(b.weights) for b in contact.bands]
            check(len(now)==25 and now[1:]==signed_weights[1:] and
                  digest(install.__code__.co_filename)==limit['implementation_sha256'],
                  'The 24 waist bands or separation check differ')
            receipt[label+'_weight_bytes_match_original']=(now==signed_weights)
            if now==signed_weights:
                return None
            return install(contact,limit['current_native_weight_sha256'],limit['signed_native_weight_sha256'],
                           now,signed_weights,raw,lambda issue:save(a.out/(label+'_outer_band_failure.json'),issue))
        if terminal['original_spectrum']['classification']=='inconclusive_active_set_switch_at_probe':
            old_cp=Contact(coarse,p.contact_radial,p.contact_angular,p.radius)
            old_guard=check_weights(old_cp,'old')
            receipt['parent_same_field_switch_checks']=refine(terminal['full_spectrum'],old_cp,x,theta,d,p.penalty,
                         frame['W'],p.finger_stiffness,p.hessian_step,p.gtol,guard)
            if old_guard is not None:
                receipt['old_probe_outer_band_actual']=old_guard.record()
            del old_cp,old_guard
            flush()
        def compare(a0,b):
            data=compare_values(a0,b)
            for key,lo,hi in [('finger_J',a0['finger_J'],b['finger_J']),
                 ('plus_travel_mm',a0['finger_travel_mm'][0],b['finger_travel_mm'][0]),
                 ('minus_travel_mm',a0['finger_travel_mm'][1],b['finger_travel_mm'][1])]:
                diff=abs(hi-lo);data[key]=dict(coarse=lo,fine=hi,absolute=diff,relative_to_fine=diff/abs(hi) if hi else None)
            return data
        A0,W0,H0=(frame[k] for k in ('A','W','H0'))
        coarse._reference=H0;ex0=Experiment(coarse,None,p)
        kept,added=coordinate_indices(coarse,fine)
        da=max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1))
        dh=fine.reference_stiffness()[np.ix_(kept,kept)]-H0
        change=np.linalg.norm(W0.T@dh@W0,2)/max(1.,np.linalg.norm(W0.T@H0@W0,2))
        check(da<2.e-10 and np.linalg.norm(dh)<2.e-8*np.linalg.norm(H0) and change<2.e-4,
              'Original physical pose rows or natural stiffness differ')
        ex0.W=W0;ex0.constraint_rows=A0
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        W,inc=nested_tangent(coarse,fine,A0,W0,A,kept,added)
        check(len(added)==n1-n0 and W.shape==(n1,w1) and W0.shape==(n0,w0),'Wrong nested shell/full system')
        A,W,ref,partial,replay=target_frame(a,parent,fine,kept,W0,A,W,inc,preserve_arrays,digest(__file__))
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'},
              retained_full_gradient_indices=dict(old_shell_half_open=[0,w0],old_plus_and_minus_fingers=[w1,w1+1]),
              material_waist_partition_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),
              finger_stiffness_N_per_mm=p.finger_stiffness,
              parent_reference=dict(max_patch_row_relative=float(da),allowed_natural_H0_relative=float(change)))
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        guard_outer=check_weights(cp,'target')
        receipt['material_transfer']=dict(six_jet=audit_field(coarse,fine,x,kept),
                proper=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept),fingers=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept))
        receipt['parent_material_locations']=read_locations(coarse,x,signed['peak_coordinates'],signed['hand']['fingers'],raw(x))
        ex.iso=Isometry(fine)
        old_hand=finger_quantities(dict(fingers=signed['hand']['fingers']),old['drive_torque_Nm']*1000,old['contact_J']*1000)
        del coarse,ex0,dh,H0
        contract=dict(parent_contract=prior,source_parent_sha256=parent['summary_sha256'],K=k1,M=m1,h_mm=p.h,
                A_sha256=raw(A),W_sha256=raw(W),theta_deg=parent['theta_deg'],source_rule='g5t512',
                contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,finger_stiffness=p.finger_stiffness,
                gap=p.gap,end=p.end,producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,identity)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,share):
            stream=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,.66);mixed=rule(256,3,16,.34)
        def keep(z,travel,ob):
            ptr=snapshot(a.out,z,travel,parent,contract,ob['source_rule'],ob)
            receipt['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')};flush();return ptr
        try:
            here=ctrl.read(high,z0,d);initial=here[2];first=here
            check(len(here[1])==new_full and np.array_equal(initial['finger_travel_mm'],d),'Spring coordinates changed at inclusion')
            for k,v in compare(old,initial).items():
                check(v['absolute']<=2.e-11+2.e-8*abs(v['coarse']),'Zero extension changed '+k)
            _,gc,gd,_,_=cp.value(z0,theta,d,p.penalty);gs=high(z0)[1]
            retained=np.r_[here[1][:w0],here[1][-2:]]
            errors={}
            for key,fval,oldval in [('shell',gs[kept],frame['shell_gradient']),('contact',gc[kept],frame['contact_gradient']),
                    ('contact_travel',gd,frame['contact_travel_gradient']),('springs',d*p.finger_stiffness,frame['spring_gradient']),
                    ('old_shell_and_both_springs',retained,frame['projected_total'])]:
                err=float(np.max(abs(fval-oldval)));check(err<=2.e-8+2.e-7*np.max(abs(oldval)),'Wrong transferred derivative '+key)
                errors[key]=err
            receipt['initial']=dict(actual=initial,retained_full_system_inf=float(max(abs(retained))),
                     added_shell_residual_inf=float(max(abs(here[1][w0:w1]))),component_error_inf=errors)
            receipt['stage']='actual target residual measured';flush();z,travel=z0,d.copy()
            if partial is not None:
                with ZipFile(partial) as pack:
                    data=pack.read('states/'+a.resume_sha256+'.npz');pointer=pack.read('progress.json')
                    ptr=json.loads(pointer)
                    check(ptr['state_sha256']==a.resume_sha256 and ptr['model_contract']==contract and ptr['origin']==parent
                          and ptr['file']=='states/'+a.resume_sha256+'.npz','Different accepted angular continuation link')
                    dest=a.out/ptr['file'];dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(data)
                    (a.out/'progress.json').write_bytes(pointer)
                check(sha256(data).hexdigest()==a.resume_sha256,'Different partial compliant state')
                with np.load(BytesIO(data),allow_pickle=False) as v:
                    z,travel=v['x'].copy(),v['d'].copy();md=json.loads(v['metadata'].item())
                    check(md['model_contract']==contract and md['origin']==parent and z.shape==(n1,) and travel.shape==(2,)
                          and raw(z)==md['x_sha256'] and raw(travel)==md['d_sha256'] and md['rule'] in ('g3t256','g5t512'),
                          'Partial state is outside this angular coordinate set or task')
                first=ctrl.read(high,z,travel)
            tm=time.monotonic();z,travel,trace=candidate(ctrl,mixed,high,z,travel,keep,guard,initial_fine=first);final=trace['final_fine']
            if final['total_potential_J']>initial['total_potential_J']+2.e-11:
                fallback=[];z,travel,accepted=relax(ctrl,high,mixed,z0,d,here,keep,guard,fallback);final=accepted[2]
                receipt['higher_energy_mixed_candidate']=dict(steps=fallback)
            check(final['total_potential_J']<=initial['total_potential_J']+2.e-11,'Enrichment raised the admissible parent potential')
            receipt['trace']=trace;receipt['final']=final;receipt['timing_s']['source_relaxation']=time.monotonic()-tm
            last=keep(z,travel,final);dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Different saved complete state')
            receipt['endpoint']=str(dest.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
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
            matched=matched_peak_reads(lambda:shell(k0,m0),fine,parent_fields,current_fields,old_peaks,peaks,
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
            if plan.get('terminal_material_method')=='shoulder-trial-moments':
                from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
                from contact_grouped_material_tangent_4f20805d import checked_action
                check(digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['shoulder_moment_sha256']
                      and digest(checked_action.__code__.co_filename)==plan['group_action_sha256'],'Different calibrated material implementation')
                events=[]
                def record_moment(ev):
                    events.append(ev)
                    dest=a.out/'shoulder_moment_actual.json'
                    save(dest,dict(implementation_sha256=plan['shoulder_moment_sha256'],source_rule=high.name,
                                   x_sha256=raw(z),W_sha256=raw(W),events=events))
                    receipt['shoulder_moment_actual_sha256']=digest(dest);flush()
                high.stream=ShoulderMomentTangent(high.stream,record_moment)
            spec,checks=ctrl.spectrum(high,z,travel,guard);check(spec['dimension']==new_full,'Incomplete loaded spectrum')
            if spec['classification']=='inconclusive_active_set_switch_at_probe':
                receipt['spectrum_switch_refinement']=refine(spec,cp,z,theta,travel,p.penalty,W,p.finger_stiffness,
                                                            p.hessian_step,p.gtol,guard)
                spec['same_discrete_field_refinement']=receipt['spectrum_switch_refinement']
            save(a.out/'current_soft_spectrum.json',dict(spectrum=spec,material_calibration=checks))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'current_soft_spectrum.json');receipt['timing_s']['full_spectrum']=time.monotonic()-tm
            receipt['stage']='complete';flush()
            # A single inexpensive read on the previous contact quadrature, using the actual current shell material derivative.
            # The two relaxed points in the primary order comparison retain the same 96 x 3072 operator.
            from contact_held_grid_from_terminal_4f20805d import read_rule
            _,old_gc,old_gd,pad48=read_rule(fine,ex.iso,z,travel,theta,p,48,1536)
            old_residual=np.r_[W.T@(gs+old_gc),old_gd+p.finger_stiffness*travel]
            current=finger_quantities(stats,mom,ec)
            both={k:pad48['quantities'][k] for k in current}
            receipt['coarser_pad_at_same_field']=dict(coarse=[48,1536],current=[96,3072],shell_x_sha256=raw(z),
                travels_sha256=raw(travel),actual_fine_projected_inf=float(max(abs(gp))),coarse_projected_inf=float(max(abs(old_residual))),
                absolute_residual_difference_inf=float(max(abs(old_residual-gp))),coarse_to_fine_quantities=difference(both,current),
                reused_source_gradient_sha256=raw(gs),new_material_traversals=0)
            try:
                from contact_held_exterior_local_indentation_4f20805d import read_indentation
                check(digest(read_indentation.__code__.co_filename)==plan['indentation_reader_sha256'],
                      'Different exterior chord and annular measurement')
                local=read_indentation(cp,z,theta,travel,p.penalty,stats)
                dest=a.out/'local_exterior_indentation.json';save(dest,local)
                receipt['local_exterior_indentation']=dict(completed=True,path=dest.name,sha256=digest(dest))
            except Exception as exc:
                receipt['local_exterior_indentation']=dict(completed=False,error=type(exc).__name__,message=str(exc)[:350])
            flush()
            if not plan.get('read_virtual_half_turn',False):return 0
            try:
                from contact_load_half_turn_current_operator_4f20805d import compare_half_turn
                check(digest(compare_half_turn.__code__.co_filename)==plan['half_turn_operator_sha256'],'Different half-turn comparison')
                report=compare_half_turn(ctrl,z,travel,gs,gp,receipt['spectrum_head'],float(theta-np.pi),guard)
                save(a.out/'same_shell_opposite_control.json',report)
                receipt['opposite_control']={name:report[name] for name in ('qualified_virtual_positive_finite_equilibrium',
                    'new_stationary_proper','virtual_full_gradient_inf','active_set_symmetric_difference_after_label_swap',
                    'projected_symmetric_contact_and_spring_difference_Frobenius','minimum_eigenvalue_lower_from_full_current_source',
                    'actual_opposite_history_propagated','drive_torque_difference_Nm')}
                receipt['opposite_control']['signed_details_sha256']=digest(a.out/'same_shell_opposite_control.json')
            except Exception as exc:
                receipt['opposite_control']=dict(completed=False,error=type(exc).__name__,message=str(exc)[:350])
            flush()
        finally:high.stream.close();mixed.stream.close()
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
