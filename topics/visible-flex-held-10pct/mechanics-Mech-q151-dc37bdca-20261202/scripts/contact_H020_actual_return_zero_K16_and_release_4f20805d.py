"""Test both releases of the measured H020 return-zero branch on K16 and track missing material-phase directions."""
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

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_measured_fixed_return_K12_terminal_4f20805d import measured_parent
from contact_nested_terminal_releases_4f20805d import release_both
from contact_loaded_ritz_frame_4f20805d import target_frame


def matched_peak_reads(old_shell, fine_shell, old_fields, fine_fields, old_peaks, fine_peaks, old_axes, fine_axes, read, envelope, unchanged):
    """Use one extra level only on a measured failing peak axis; compare both actual fields at the same points."""
    required = ('membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
                'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
    def unresolved(axes, axis):
        return any(not axes[axis]['items'][k]['within_two_percent'] for k in required)
    radial = unresolved(old_axes,'radial') or unresolved(fine_axes,'radial')
    angular = unresolved(old_axes,'angular') or unresolved(fine_axes,'angular')
    if not (radial or angular):
        return None
    nr, nt = (96 if radial else 48), (1024 if angular else 512)
    wanted = ((nr,nt),(nr//2,nt),(nr,nt//2))
    evaluated = {}
    old = old_shell()
    try:
        for key, model, fields, peaks, axes in [('parent',old,old_fields,old_peaks,old_axes),
                                                 ('current',fine_shell,fine_fields,fine_peaks,fine_axes)]:
            if key=='current' and unchanged:
                evaluated[key]=evaluated['parent']
                continue
            known = {(48,512):peaks,(24,512):{k:v['coarse'] for k,v in axes['radial']['items'].items()},
                                      (48,256):{k:v['coarse'] for k,v in axes['angular']['items'].items()}}
            extrema = None
            for grid in wanted:
                if grid not in known:
                    result = read(model,fields,*grid)[0]
                    known[grid] = envelope(result)
                    if grid == (nr,nt):
                        extrema = result['extrema']
            last = known[nr,nt]
            checked = {}
            for axis, grid in zip(('radial','angular'),wanted[1:]):
                items = {}
                for name, v in last.items():
                    c = known[grid][name]
                    diff = abs(c-v)
                    rel = diff/abs(v) if v else None
                    items[name] = dict(coarse=c,fine=v,abs_difference=diff,relative_to_fine=rel,
                                       within_two_percent=rel is not None and rel<=.02)
                failed = [k for k,v in items.items() if not v['within_two_percent']]
                checked[axis]=dict(items=items,passes=not failed,failed=failed)
            evaluated[key]=dict(peaks=last,axes=checked,extrema=extrema)
    finally:
        del old
    return dict(grid=[nr,nt],previous_grid=[48,512],radial_trigger=radial,angular_trigger=angular,
                trigger_quantities=list(required),fields=evaluated)


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256,'Different measured thin fixed-finger target')
    plan=json.loads(a.plan.read_bytes());parent=plan['anchor']
    check(digest(measured_parent.__code__.co_filename)==plan['loader_sha256'] and
          digest(target_frame.__code__.co_filename)==plan['target_frame_helper_sha256'] and
          (plan['old_K'],plan['target_K'],plan['fixed_M'],plan['old_full_allowed'],plan['target_full_allowed'])==
          (12,16,8,621,825),'Different loaded transfer definition')
    check(parent['branch']=='return_zero' and parent['index']==144 and parent['theta_deg']==0 and parent['direction']=='decreasing',
          'Another terminal history or control angle')
    for script,expected in plan['new_helpers_sha256'].items():
        check(Path(script).name==script and digest(BASE/'scripts'/script)==expected,'Different released terminal source '+script)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    signed=measured_parent(parent,a.grid_dir/'measured-sources')
    x,d,old=signed['x'],signed['d'],signed['final'];frame=signed['frame'];prior=signed['contract']
    phys=signed['parameters'];cfg=json.loads(DEFAULT.read_bytes());f=BASE/cfg['frozen_model_manifest']
    check(digest(f)==cfg['frozen_model_manifest_sha256'],'Different original shell geometry declaration')
    manifest=json.loads(f.read_bytes());check(manifest['source_fields_sha256']==prior['geometry'],'Different original geometry')
    for n,h in prior['geometry'].items():check(digest(a.cache/n)==h,'Different material data '+n)
    receipt=dict(schema='q151-thin-fixed-radial-Ritz-actual-source-v1',stage='verified source parent',parent=parent,
            producer_sha256=digest(__file__),plan_sha256=a.plan_sha256,old_K=12,target_K=16,fixed_M=8,
            old_spectrum=signed['spectrum'],old_stability_role=signed['stability_role'],old_effective_classification=signed['effective_classification'],
            old_full_allowed=621,fine_full_allowed=825,timing_s={})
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
        previous=[Path(k).stem for k in prior['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment,Isometry
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_F15_nested_ritz_4f20805d import embed,audit_field,pose_inclusion,contact_inclusion
        from contact_F15_ritz_order_map_4f20805d import coordinate_indices,nested_tangent
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_held_peak_material_locations_4f20805d import read_locations
        check(digest(read_locations.__code__.co_filename)==plan['location_reader_sha256'],'Different pressure-location implementation')
        mods=loaded_sources(frozen,prior['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
        check(mods['actual_files_match_signed'],'Different active shell model');receipt['source_modules']=mods
        p=argparse.Namespace(**phys);theta=np.deg2rad(parent['theta_deg'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (parent['h_mm'],16,128,12,8,'fixed','free',1.,10.,48,1536,128.,2.e-5),'Different actuator, material or physical control')
        geom=Q151Geometry.from_cache(a.cache)
        def shell(k):
            sh=FreeShell(a.cache,p.nr,p.nt,k,p.M,p.h,grid_dir=a.grid_dir);sh._geom=geom;return sh
        coarse,fine=shell(12),shell(16)
        compare=compare_values
        ex0=Experiment(coarse,None,p);A0,W0,H0=(frame[k] for k in ('A','W','H0'))
        da=max(np.linalg.norm(ex0.constraint_rows-A0,axis=1)/np.linalg.norm(A0,axis=1))
        dh=coarse.reference_stiffness()-H0
        change=np.linalg.norm(W0.T@dh@W0,2)/max(1.,np.linalg.norm(W0.T@H0@W0,2))
        check(da<2.e-10 and np.linalg.norm(dh)<2.e-8*np.linalg.norm(H0) and change<2.e-4,
              'Original physical pose rows or natural stiffness differ')
        ex0.W=W0;ex0.constraint_rows=A0
        from contact_released_material_phase_4f20805d import measure
        prior_polar=signed['prior_releases']['polar'];old_cp=Contact(coarse,p.contact_radial,p.contact_angular,p.radius)
        phase_out=a.out/'released_K12_actual_slide.json'
        try:
            phase_owner=dict(plan=a.plan_sha256,helper=digest(measure.__code__.co_filename),x=raw(prior_polar['x']),
                   extra=raw(prior_polar['extra']),source=parent['summary_sha256'],geometry=prior['geometry'],model=prior['model'],
                   K=12,M=8,offsets=[-4,-2,-1,0,1,2,4],material_rules=['g3t256','g3t512','g5t256','g5t512'])
            reg=a.out/'old_released_phase_registration.json'
            archive_id=a.phase_artifact_id or a.resume_artifact_id
            expected=a.phase_zip_sha256 if a.phase_artifact_id else a.resume_zip_sha256
            if archive_id and not reg.is_file():
                folder=a.grid_dir/'actual-ritz-partial';folder.mkdir(exist_ok=True)
                archive=folder/(str(archive_id)+'.zip')
                if not archive.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(folder),str(archive_id)],check=True)
                check(digest(archive)==expected,'Different previous material-phase inventory')
                with ZipFile(archive) as z:
                    if reg.name in z.namelist():
                        r=json.loads(z.read(reg.name));payload=z.read(phase_out.name)
                        check(r['owner']==phase_owner and r['sha256']==sha256(payload).hexdigest(),
                              'Previous shifted-field quadrature belongs to another source or rule')
                        phase_out.write_bytes(payload);save(reg,r)
            if reg.is_file():
                r=json.loads(reg.read_bytes())
                check(r['owner']==phase_owner and digest(phase_out)==r['sha256'],'Different stored material-phase receipt')
                receipt['old_released_phase_reused']=True
            else:
                phase=measure(coarse,old_cp,geom,a.grid_dir,prior_polar['x'],prior_polar['extra'],prior_polar['record'],guard)
                save(phase_out,phase);save(reg,dict(owner=phase_owner,sha256=digest(phase_out)))
            receipt['old_released_phase_probe_sha256']=digest(phase_out)
        except TimeoutError:raise
        except Exception as exc:
            save(a.out/'old_released_phase_failure.json',dict(error=type(exc).__name__,message=str(exc)[:600],
                 trace=traceback.format_exc()[-3500:],x_sha256=raw(prior_polar['x']),extra_sha256=raw(prior_polar['extra'])))
            receipt['old_released_phase_failure_sha256']=digest(a.out/'old_released_phase_failure.json')
        flush();del old_cp
        kept,added=coordinate_indices(coarse,fine)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        W,inc=nested_tangent(coarse,fine,A0,W0,A,kept,added)
        check(len(added)==204 and W.shape==(831,825) and W0.shape==(627,621),'Wrong nested shell/full system')
        A,W,ref,partial,replay=target_frame(a,parent,fine,kept,W0,A,W,inc,preserve_arrays,digest(__file__))
        receipt.update(inclusion=inc,target_frame=ref,target_frame_identity={k:v for k,v in ref.items() if k!='files'},
              retained_full_gradient_indices=dict(old_shell_half_open=[0,621],new_shell_half_open=[621,825]),
              material_waist_partition_source_units=float(min(L,np.ceil(.30*p.nr/L)*L/p.nr)),
              fixed_travel_mm=d.tolist(),
              parent_reference=dict(max_patch_row_relative=float(da),allowed_natural_H0_relative=float(change)))
        if replay:receipt['resumed_target_frame']=replay
        ex=copy(ex0);ex.shell=fine;ex.W=ex.Wrel=W;ex.constraint_rows=A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius);z0=embed(x,fine.size,kept)
        receipt['material_transfer']=dict(six_jet=audit_field(coarse,fine,x,kept),
                proper=pose_inclusion(coarse,fine,ex0,ex,x,z0,kept),fingers=contact_inclusion(coarse,fine,cp,x,z0,d,theta,p,kept))
        receipt['parent_material_locations']=read_locations(coarse,x,signed['peak_coordinates'],signed['hand']['fingers'],raw(x))
        ex.iso=Isometry(fine)
        old_hand=finger_quantities(dict(fingers=signed['hand']['fingers']),old['drive_torque_Nm']*1000,old['contact_J']*1000)
        del coarse,ex0,dh,H0
        contract=dict(parent_contract=prior,source_parent_sha256=parent['summary_sha256'],K=16,M=8,h_mm=p.h,
                A_sha256=raw(A),W_sha256=raw(W),theta_deg=parent['theta_deg'],source_rule='g5t512',
                contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,finger_stiffness=p.finger_stiffness,
                gap=p.gap,end=p.end,producer_sha256=digest(__file__))
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(fine,ex,cp,W,p,theta,identity);ctrl.refine_contact_switch=True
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
            check(len(here[1])==825 and np.array_equal(initial['finger_travel_mm'],d) and np.array_equal(d,np.zeros(2)),
                  'Fixed travel or complete allowed shell space changed at inclusion')
            for k,v in compare(old,initial).items():
                check(v['absolute']<=2.e-11+2.e-8*abs(v['coarse']),'Zero extension changed '+k)
            _,gc,gd,_,_=cp.value(z0,theta,d,p.penalty);gs=high(z0)[1]
            retained=here[1][:621]
            errors={}
            for key,fval,oldval in [('shell',gs[kept],frame['shell_gradient']),('contact',gc[kept],frame['contact_gradient']),
                    ('contact_travel',gd,frame['contact_travel_gradient']),('fixed_travel',d,frame['fixed_gap_travel']),
                    ('all_old_621',retained,frame['projected_total'])]:
                err=float(np.max(abs(fval-oldval)));check(err<=2.e-8+2.e-7*np.max(abs(oldval)),'Wrong transferred derivative '+key)
                errors[key]=err
            receipt['initial']=dict(actual=initial,retained_full_621_inf=float(max(abs(retained))),
                     new_shell_204_inf=float(max(abs(here[1][621:825]))),component_error_inf=errors)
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
                    check(md['model_contract']==contract and md['origin']==parent and z.shape==(831,) and travel.shape==(2,)
                          and raw(z)==md['x_sha256'] and raw(travel)==md['d_sha256'] and md['rule'] in ('g3t256','g5t512'),
                          'Partial state is outside this radial coordinate set or task')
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
            gs=high(z)[1];gp=W.T@(gs+gc)
            check(len(gp)==825 and abs(max(abs(gp))-final['projected_inf'])<1.e-9,'Wrong saved complete gradient')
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
                receipt['current_material_locations']=dict(receipt['parent_material_locations'],x_sha256=raw(z),K=16,reused_from_parent=True)
            else:
                fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
                levels={(nr,nt):read_level(fine,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
                peaks=envelope(levels[48,512]);receipt['current_peak_coordinates']=levels[48,512]['extrema']
                receipt['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                              angular=compare_envelopes(levels[48,256],levels[48,512]))
                receipt['current_material_locations']=read_locations(fine,z,receipt['current_peak_coordinates'],stats['fingers'],raw(z))
            old_peaks=signed['surface']
            parent_fields=[('loaded',parent['index'],{'fingers':signed['hand']['fingers']},x,d)]
            current_fields=[('loaded',parent['index'],{'fingers':stats['fingers']},z,travel)]
            matched=matched_peak_reads(lambda:shell(12),fine,parent_fields,current_fields,old_peaks,peaks,
                                       signed['surface_axes'],receipt['face_sampling'],read_level,envelope,
                                       raw(z)==raw(z0) and np.array_equal(travel,d))
            receipt['face_comparison_grid']=[48,512]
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
            if 'grouped_tangent_sha256' in plan:
                from contact_grouped_material_tangent_4f20805d import GroupedMaterialTangent
                check(digest(GroupedMaterialTangent.tangent.__code__.co_filename)==plan['grouped_tangent_sha256'],
                      'Different grouped material tangent')
                events=[]
                def record_tangent(event):
                    events.append(event)
                    save(a.out/'grouped_material_tangent_actual.json',dict(x_sha256=raw(z),W_sha256=raw(W),
                         source_rule=high.name,operator_sha256=plan['grouped_tangent_sha256'],events=events))
                original=high.stream
                high.stream=GroupedMaterialTangent(original,record_tangent)
                try:spec,checks=ctrl.spectrum(high,z,travel,guard)
                finally:high.stream=original
                receipt['grouped_material_tangent_sha256']=digest(a.out/'grouped_material_tangent_actual.json')
            else:
                spec,checks=ctrl.spectrum(high,z,travel,guard)
            check(spec['dimension']==825,'Incomplete loaded spectrum')
            save(a.out/'current_fixed_spectrum.json',dict(spectrum=spec,material_calibration=checks))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'current_fixed_spectrum.json');receipt['timing_s']['full_spectrum']=time.monotonic()-tm
            receipt['spectrum_switch_refinement']=spec.get('same_discrete_field_refinement')
            receipt['stage']='complete';flush()
            both=release_both(a.out,fine,ex,cp,p,identity,mixed,high,rule,guard,z,travel,receipt,
                              signed['prior_releases'],parent)
            if not both:return 2
            summary_path=a.out/'nested_release_summary.json'
            summary=json.loads(summary_path.read_bytes());released=summary['releases']['polar']
            archive_path=a.out/'release_source'/'144-polar'/released['final_state']
            check(digest(archive_path)==released['final_state'][:-4], 'Different new polar release at material-angle check')
            with np.load(archive_path,allow_pickle=False) as payload:
                rx,extra=payload['x'].copy(),payload['extra'].copy()
            record=dict(source=released['source'],observed=released['actual'])
            phase=measure(fine,cp,geom,a.grid_dir,rx,extra,record,guard,high_rule=high,label='K16')
            phase_out=a.out/'released_K16_actual_slide.json';save(phase_out,phase)
            summary['new_polar_material_phase_sha256']=digest(phase_out)
            save(summary_path,summary)
            if 'old_released_phase_failure_sha256' in receipt:return 2
        finally:high.stream.close();mixed.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','out','grid-dir','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-sha256')
    p.add_argument('--phase-artifact-id',type=int);p.add_argument('--phase-zip-sha256')
    a=p.parse_args()
    if bool(a.phase_artifact_id)!=bool(a.phase_zip_sha256):p.error('Incomplete earlier material-phase artifact')
    if not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)) or min(a.minutes,a.tile_rings)<=0:
        p.error('Incomplete resume identity or invalid budget')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:450],
              frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':sys.exit(main())
