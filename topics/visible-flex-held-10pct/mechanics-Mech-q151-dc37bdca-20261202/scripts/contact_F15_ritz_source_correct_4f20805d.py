"""Correct a signed K12 F15 source equilibrium on the explicitly nested K16 space."""
import argparse
from copy import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile
from types import SimpleNamespace

for thread_key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[thread_key]='1'
import numpy as np
from scipy.optimize import minimize

from contact_F15_30deg_fine_4f20805d import BASE, DEFAULT, check, digest, failures, raw, save, snapshot
from contact_F15_nested_ritz_4f20805d import audit_field, contact_inclusion, coordinate_indices, embed, nested_tangent, pose_inclusion
from contact_F15_ritz_source_inputs_4f20805d import load_parents


def quantities(obs):
    out={k:obs[k] for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J',
                             'drive_torque_Nm','C_over_C0','amplitude_ratio','projected_S_mm')}
    peaks=obs['quadrature_strain_extrema']
    out.update(peaks)
    for face in ('middle','exterior','interior'):
        out[face+'_max_abs_strain']=max(abs(peaks[face+'_min']),abs(peaks[face+'_max']))
    out['surface_most_compressive_strain']=min(peaks[f+'_min'] for f in ('exterior','interior'))
    out['surface_most_tensile_strain']=max(peaks[f+'_max'] for f in ('exterior','interior'))
    for k in ('finger_area_mm2','finger_N'):
        out.update({k+'_'+str(i):v for i,v in enumerate(obs[k])})
    return out


def compare_values(a,b):
    left,right=quantities(a),quantities(b)
    return {k:dict(coarse=l,fine=right[k],absolute=abs(l-right[k]),
                   relative_to_fine=abs(l-right[k])/abs(right[k]) if right[k] else None) for k,l in left.items()}


def stationary(obs,gtol):
    return obs['proper_pose'] and obs['constraint_residual']<1.e-7 and obs['projected_inf']<=gtol


def correct(shell,cp,z,d,theta,W,p,evaluate,start_eval,save_iter,guard,updates):
    from contact_loaded_tangent_4f20805d import assemble_loaded, validate_loaded
    val,g,obs=start_eval
    if stationary(obs,p.gtol):
        return z,obs
    active_signature=None
    for j in range(3):
        guard()
        hc,gc,active,detail=assemble_loaded(cp,z,theta,d,p.penalty,W,guard=guard)
        contact_gradient=cp.value(z,theta,d,p.penalty)[1]
        gerr=np.linalg.norm(gc-W.T@contact_gradient)
        if gerr>1.e-8+1.e-7*np.linalg.norm(W.T@contact_gradient):
            updates.append(dict(stage='analytic-contact-gradient-mismatch',absolute_error=float(gerr)))
            break
        if active!=active_signature:
            check_h=validate_loaded(cp,z,theta,d,p.penalty,W,hc,gc,active,detail,p.hessian_step,guard=guard)
            ok=check_h['all_probed_HVPs_consistent'] and check_h['all_probed_active_sets_unchanged']
            updates.append(dict(stage='current-activity-calibration',passed=ok,
                                active_counts=check_h['original_active_counts'],gradient_error=float(gerr)))
            if not ok:
                break
            active_signature=active
        hs,block_check=shell.tangent(z,W)
        h=hs+hc
        ev,V=np.linalg.eigh((h+h.T)/2)
        floor=max(1.e-7,1.e-8*max(abs(ev)))
        step=-(V@((V.T@g)/np.maximum(ev,floor)))
        slope=float(g@step)
        if not np.isfinite(step).all() or slope>=0:
            break
        accepted=False
        for k in range(18):
            t=2.**(-k)
            candidate=z+W@(step*t)
            try:
                trial,trial_g,o=evaluate(shell,candidate)
            except ValueError as err:
                if str(err)!='Degenerate or nonfinite fine-rule field':
                    raise
                continue
            if o['proper_pose'] and o['constraint_residual']<1.e-7 and trial<=val+1.e-4*t*slope:
                z,val,g,obs=candidate,trial,trial_g,o
                accepted=True
                break
        updates.append(dict(stage='newton',index=j,accepted=accepted,step=t,
                            lowest_current_curvature=float(ev[0]),shell_HVP_relative=block_check))
        if not accepted:
            break
        save_iter(z,obs)
        if stationary(obs,p.gtol):
            return z,obs
    for _ in range(p.restarts+1):
        center=z.copy()
        last={}
        last_proper=[z,obs]
        def fg(v):
            trial=center+W@v
            value,grad,record=evaluate(shell,trial)
            last.update(v=v.copy(),x=trial,obs=record)
            return value,grad
        def callback(v):
            if 'v' not in last or not np.array_equal(v,last['v']):
                fg(v)
            if last['obs']['proper_pose'] and last['obs']['constraint_residual']<1.e-7:
                last_proper[:]=[last['x'].copy(),last['obs']]
                save_iter(last['x'],last['obs'])
        ans=minimize(fg,np.zeros(W.shape[1]),jac=True,method='L-BFGS-B',callback=callback,
                     options=dict(maxiter=p.maxiter,maxcor=24,maxls=40,gtol=p.gtol/4,ftol=2.e-15))
        z=center+W@ans.x
        _,_,obs=evaluate(shell,z)
        updates.append(dict(stage='lbfgs',iterations=int(ans.nit),message=str(ans.message)))
        if obs['proper_pose'] and obs['constraint_residual']<1.e-7:
            save_iter(z,obs)
        else:
            z,obs=last_proper
            updates.append(dict(stage='restore-last-proper-iterate'))
        if stationary(obs,p.gtol):
            break
    return z,obs


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    plan,parents=load_parents(a.parent_plan,a.parent_plan_sha256,a.grid_dir)
    x,d,meta,parent_head,parent_detail=parents[a.direction]
    theta=np.deg2rad(meta['model_contract']['theta_deg'])
    coarse=meta['observed']
    old_contract=meta['model_contract']
    check(digest(DEFAULT)=='81ebef66da369966586e0a75e03f3655ea6cf83afa3e396470091b6392615ef3','Wrong legacy parent plan')
    old_plan=json.loads(DEFAULT.read_bytes())
    manifest=BASE/old_plan['frozen_model_manifest']
    check(digest(manifest)==old_plan['frozen_model_manifest_sha256'],'Wrong original material and fixture manifest')
    native=json.loads(manifest.read_bytes())
    historical=BASE/Path(old_plan['receipt_path']).parent/'output/angle_path_run.json'
    check(digest(historical)==old_plan['angle_summary_sha256'],'Wrong original upstream implementation receipt')
    original=json.loads(historical.read_bytes())
    check(old_contract['frozen_model']==original['producer_files']==native['source_files_sha256'] and
          old_contract['geometry']==original['geometry_inputs']==native['source_fields_sha256'] and
          meta['origin']['x_sha256']==old_plan['parents'][a.direction]['source_x_sha256'],
          'The incoming displacement basis is not the frozen 627-coordinate F15 chart')
    for path,sha in old_contract['geometry'].items():
        check(digest(a.cache/path)==sha,'Wrong source geometry '+path)
    for path,sha in old_contract['implementations'].items():
        check(digest(BASE/'scripts'/path)==sha,'Wrong source integral or tangent '+path)
    report=dict(schema='q151-F15-K12-K16-source-eq-v1',stage='signed-angular-parent',direction=a.direction,
                param_sha256=digest(a.parent_plan),producer_sha256=digest(__file__),signed_parent=plan['parents'][a.direction],
                source_sha256={n:digest(BASE/'scripts'/n) for n in ('contact_F15_nested_ritz_4f20805d.py',
                'contact_F15_ritz_source_inputs_4f20805d.py','contact_F15_held_face_peaks_4f20805d.py',
                'contact_F15_30deg_fine_4f20805d.py')},
                retained_G5x512=coarse,newton_or_lbfgs=[],new_equilibrium_attempts=0)
    def publish():
        save(a.out/'result.json',report)
        keep=('schema','stage','direction','param_sha256','producer_sha256','signed_parent','nesting','embedded_initial',
              'physical_adjacent','final','new_equilibrium_attempts','independent_source','independent_sampling',
              'endpoint','spectrum_head','global_face_envelopes','support_readback','signed_G5x512_angular_result','same_readback_K12_to_K16','contact_inclusion','pose_inclusion','finite_point_gates')
        small={k:report[k] for k in keep if k in report}
        small['result_sha256']=digest(a.out/'result.json')
        save(a.out/'summary.json',small)
    if a.direction=='increasing':
        helper=BASE/'scripts'/'contact_held_support_received_4f20805d.py'
        expected='f650ea0abb53664af7bbc9b79e02cbd8a04837bd1c30d3472105d21b0c9b07b3'
        try:
            seen=digest(helper)
            if seen==expected:
                rc=subprocess.run([sys.executable,str(helper),'--out',str(a.out/'held_support')],check=False).returncode
                report['support_readback']=dict(script_sha256=seen,exit_code=rc)
            else:
                report['support_readback']=dict(script_sha256=seen,status='supplemental source SHA differs')
        except OSError as e:
            report['support_readback']=dict(status=type(e).__name__)
    publish()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('Latest accepted field remains in the atomic checkpoint')
    with tempfile.TemporaryDirectory(prefix='q151-held-K16-frozen-') as directory:
        frozen,upstream=freeze(Path(directory),native)
        check(upstream==original['upstream_sha256'],'Wrong raw patch geometry implementation')
        sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum
        from contact_readback_4f20805d import audit_level,compare,regions
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        p=argparse.Namespace(**old_contract['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Changed held control')
        check(np.isclose(theta,np.pi/6,rtol=0,atol=1.e-12) and old_contract['waist_qmax_source_units']==min(L,np.ceil(.30*p.nr/L)*L/p.nr),
              'Angular parent is not the fixed 30-degree case or waist partition differs')
        old=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        ex0=Experiment(old,None,p)
        check(raw(ex0.W)==parent_detail['actual_W_sha256'] and raw(ex0.constraint_rows)==old_contract['A_sha256'],
              'Changed native physical K12 coordinates')
        fine=FreeShell(a.cache,p.nr,p.nt,16,p.M,p.h,grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache)
        old._geom=fine._geom=geom
        kept,added=coordinate_indices(old,fine)
        report['field_inclusion']=audit_field(old,fine,x,kept)
        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])
        W,report['nesting']=nested_tangent(old,fine,ex0.constraint_rows,ex0.W,A,kept,added)
        ex=copy(ex0)
        ex.shell,ex.W,ex.Wrel,ex.constraint_rows=fine,W,W,A
        cp=Contact(fine,p.contact_radial,p.contact_angular,p.radius)
        scaled=A/np.linalg.norm(A,axis=1)[:,None]
        z=embed(x,fine.size,kept)
        z_start=raw(z)
        report['contact_inclusion']=contact_inclusion(old,fine,cp,x,z,d,theta,p,kept)
        report['pose_inclusion']=pose_inclusion(old,fine,ex0,ex,x,z,kept)
        report['stage']='preserved_control_and_material_contact'
        publish()
        contract=dict(parent_model_contract=old_contract,nested_K=16,M=8,coordinates=831,allowed=825,
                      A_sha256=raw(A),W_sha256=raw(W),added_count=204,source_rule='g5t512',
                      nested_implementation=report['source_sha256'],producer_sha256=digest(__file__))
        origin=dict(signed_K12_parent=plan['parents'][a.direction],source_run=plan['run'],source_sha=plan['source_sha'],
                    direction=a.direction,original=meta['origin'])
        def evaluate(shell,z):
            guard()
            u,g,info=shell.evaluate(z)
            c,cg,gd,torque,stats=cp.value(z,theta,d,p.penalty)
            grad=W.T@(g+cg)
            C,S=fine.natural_observables+fine.observables@z
            info.update(total_potential_J=(u+c)/1000,contact_J=c/1000,drive_torque_Nm=torque/1000,
                        finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in stats['fingers']],
                        C_over_C0=float(C/fine.natural_C),projected_S_mm=float(S),amplitude_ratio=float(np.hypot(C,S)/abs(fine.natural_C)),
                        projected_inf=float(np.max(abs(grad))),retained_621_inf=float(np.max(abs(grad[:621]))),
                        appended_204_inf=float(np.max(abs(grad[621:]))),constraint_residual=float(np.max(abs(scaled@z))),
                        x_sha256=raw(z),**ex.pose_branch(z,False))
            return u+c,grad,info
        def checkpoint(z,obs):
            state=snapshot(a.out,z,d,origin,contract,'K16-g5t512',obs)
            report['last_accepted']={k:state[k] for k in ('state_sha256','file','x_sha256')}
            publish()
            return state
        shell=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',512,None,32,5,a.grid_dir,
                            a.kernel_cache_mib,a.tile_rings,guard)
        try:
            report['stream_checks']=shell.check_actual_field(z)
            start_eval=evaluate(shell,z);initial=start_eval[2]
            report['embedded_initial']=initial
            delta=compare_values(coarse,initial)
            for k,t in delta.items():
                check(t['absolute']<=2.e-11+2.e-8*abs(t['coarse']),'The embedded physical parent changed '+k)
            check(abs(initial['retained_621_inf']-coarse['projected_inf'])<=3.e-8+2.e-6*abs(coarse['projected_inf']),
                  'The embedded old gradient differs')
            report['physical_replay']=delta
            report['stage']='K16-full-residual'
            publish()
            if a.resume_artifact_id:
                area=a.grid_dir/'retained-K16';area.mkdir(exist_ok=True)
                archive=area/(str(a.resume_artifact_id)+'.zip')
                if not archive.is_file():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(area),str(a.resume_artifact_id)],check=True)
                check(digest(archive)==a.resume_zip_sha256,'Wrong partial K16 ZIP')
                with ZipFile(archive) as zf:
                    found=[v for v in ('states/'+a.resume_sha256+'.npz','completed/'+a.resume_sha256+'.npz') if v in zf.namelist()]
                    check(found,'Signed partial K16 state is absent')
                    a.resume_state=area/(a.resume_sha256+'.npz')
                    a.resume_state.write_bytes(zf.read(found[0]))
            if a.resume_state:
                check(digest(a.resume_state)==a.resume_sha256,'Partial K16 NPZ differs')
                with np.load(a.resume_state,allow_pickle=False) as saved:
                    history=json.loads(saved['metadata'].item())
                    check(history['origin']==origin and history['model_contract']==contract and history['rule']=='K16-g5t512'
                          and history['x_sha256']==raw(saved['x']) and history['d_sha256']==raw(saved['d'])==raw(d)
                          and saved['x'].shape==(831,),'Wrong partial K16 physical axis')
                    z=saved['x'].copy()
                start_eval=evaluate(shell,z);initial=start_eval[2]
            if not stationary(initial,p.gtol):
                report['new_equilibrium_attempts']=1
                z,final=correct(shell,cp,z,d,theta,W,p,evaluate,start_eval,checkpoint,guard,report['newton_or_lbfgs'])
            else:
                final=initial
            report['final']=final
            report['physical_adjacent']=compare_values(coarse,final)
            state=checkpoint(z,final)
            out=a.out/'completed'
            out.mkdir(exist_ok=True)
            dest=out/(state['state_sha256']+'.npz')
            shutil.copyfile(a.out/state['file'],dest)
            check(digest(dest)==state['state_sha256'],'Final K16 state copy mismatch')
            report['endpoint']=str(dest.relative_to(a.out))
            if not stationary(final,p.gtol):
                report['stage']='incomplete_stationarity';publish()
                return 2
            report['independent_source']={}
            for label,nt,ncap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                independent=StreamedShell(fine,SimpleNamespace(geometry=geom),None,'source',nt,None,ncap,order,
                                           a.grid_dir,0,a.tile_rings,guard)
                try:
                    independent.check_actual_field(z)
                    _,_,blind=evaluate(independent,z)
                    report['independent_source'][label]=dict(observed=blind,stationary=stationary(blind,p.gtol),
                                                              versus_G5t512=compare_values(blind,final))
                finally:
                    independent.close()
                publish()
            report['signed_G5x512_angular_result']=parent_head['targeted_angular_readback']
            ptargets=parent_detail['targeted_angular_readback']['measured']
            coarse_fields={'extrema':{},'regional_strains':{}}
            for k,r in ptargets['strict_global'].items():
                if k.endswith('_J'):
                    coarse_fields[k]=r['fine']
                else:
                    coarse_fields['extrema'][k]={'strain':r['fine']}
            for key,r in ptargets['strict_regional'].items():
                region,k=key.rsplit('/',1)
                coarse_fields['regional_strains'].setdefault(region,{})[k]=r['fine']
            from contact_F15_held_face_peaks_4f20805d import compare_envelopes, envelope, read_level
            # The previous K12 reader did not publish von Mises peaks. Read both actual
            # fields together on the same material blocks; their contact footprints can differ.
            zold=embed(x,fine.size,kept)
            fields=[zold] if raw(z)==z_start else [zold,z]
            rows=[]
            for n,value in enumerate(fields):
                fingers=cp.value(value,theta,d,p.penalty)[4]['fingers']
                rows.append(('loaded',n,{'fingers':fingers},value,d))
            levels={}
            for nr,nt in ((24,512),(48,256),(48,512)):
                guard()
                levels[nr,nt]=read_level(fine,rows,nr,nt)
            current=levels[48,512]
            report['global_face_envelopes']=dict(
                K12=envelope(current[0]),K16=envelope(current[-1]),
                K12_K16=compare_envelopes(current[0],current[-1]),sampling={})
            for name,idx in [('K12',0),('K16',-1)]:
                report['global_face_envelopes']['sampling'][name]={
                    axis:compare_envelopes(levels[key][idx],current[idx])
                    for axis,key in [('radial',(24,512)),('angular',(48,256))]}
            final_fields=current[-1]
            report['detailed_48x512']=final_fields
            report['K12_detailed_48x512']=current[0]
            report['signed_K12_peak_replay_with_added_VM_hotspots']={
                k:dict(signed=coarse_fields['extrema'][k]['strain'],current=v['strain'])
                for k,v in current[0]['extrema'].items()}
            report['independent_sampling']={}
            for axis,key in [('radial',(24,512)),('angular',(48,256))]:
                l,r=levels[key][-1],final_fields
                measured=failures(dict(coarse=l,fine=r,comparison=compare(l,r),regional_comparison=regions(l,r)))
                report['independent_sampling'][axis]=dict(original_pass=measured['raw_original_pass'],
                    failed=measured['raw_original_failed'],strict_global=measured['strict_global'],
                    strict_global_pass=all(v['relative_to_fine'] is not None and v['relative_to_fine']<=.02
                                           for v in measured['strict_global'].values()))
            l,r=current[0],final_fields
            axis=failures(dict(coarse=l,fine=r,comparison=compare(l,r),regional_comparison=regions(l,r)))
            report['same_readback_K12_to_K16']=dict(original_pass=axis['raw_original_pass'],failed=axis['raw_original_failed'],
                    strict_global=axis['strict_global'],strict_global_pass=all(r['relative_to_fine'] is not None
                    and r['relative_to_fine']<=.02 for r in axis['strict_global'].values()))
            report['full_same_readback_K12_to_K16']=axis
            publish()
            hs,checks=shell.tangent(z,W)
            spectrum=full_loaded_spectrum(hs,lambda y:shell.energy_gradient(y)[1],cp,z,theta,d,p.penalty,W,
                                          p.hessian_step,p.gtol,final['proper_pose'],guard=guard)
            report['spectrum']=spectrum
            report['spectrum_head']={k:spectrum[k] for k in ('classification','dimension','active_side_lowest','tolerance','projected_inf')}
            report['spectrum_head']['cartesian_shell_HVP_relative']=checks
            space_keys=('drive_torque_Nm','finger_N_0','finger_N_1','membrane_J','bending_J','shell_J','contact_J',
                        'total_potential_J','C_over_C0','amplitude_ratio','middle_max_abs_strain','exterior_max_abs_strain',
                        'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
            integration_keys=('membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
                              'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
            def failed_items(table,keys):
                return [k for k in keys if table[k]['relative_to_fine'] is None or table[k]['relative_to_fine']>.02]
            fails=failed_items(report['physical_adjacent'],space_keys)
            axes={k:dict(full_stationary=v['stationary'],failed_two_percent=failed_items(v['versus_G5t512'],integration_keys))
                  for k,v in report['independent_source'].items()}
            physical=dict(proper_and_stationary=stationary(final,p.gtol),source_axes=axes,
                          K12_K16_physical_fields=space_keys,K12_K16_failed_two_percent=fails,
                          K12_K16_fixed_search_pass=report['global_face_envelopes']['K12_K16']['passes'],
                          independent_search_pass=all(v['passes'] for axes_by_name in
                              report['global_face_envelopes']['sampling'].values() for v in axes_by_name.values()),
                          regional_and_smaller_signed_peaks='reported separately; assess a local claim on its own data',
                          positive_K16_spectrum=spectrum['classification']=='resolved_positive')
            physical['all_listed_finite_point_checks']=bool(physical['proper_and_stationary'] and not fails and
                all(v['full_stationary'] and not v['failed_two_percent'] for v in axes.values()) and
                physical['K12_K16_fixed_search_pass'] and physical['independent_search_pass'] and physical['positive_K16_spectrum'])
            report['finite_point_gates']=physical
            report['stage']='complete';publish()
        finally:
            shell.close()
    return 0


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','parent-plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--direction',choices=('increasing','decreasing'),required=True)
    parser.add_argument('--parent-plan-sha256',required=True)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    continued=parser.add_mutually_exclusive_group()
    continued.add_argument('--resume-state',type=Path)
    continued.add_argument('--resume-artifact-id',type=int)
    parser.add_argument('--resume-zip-sha256')
    parser.add_argument('--resume-sha256')
    a=parser.parse_args()
    hashes=(a.parent_plan_sha256,a.resume_sha256,a.resume_zip_sha256)
    if (bool(a.resume_state or a.resume_artifact_id)!=bool(a.resume_sha256) or bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256)
            or any(v is not None and (len(v)!=64 or any(c not in '0123456789abcdef' for c in v)) for v in hashes)
            or a.resume_artifact_id is not None and a.resume_artifact_id<=0
            or min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not np.isfinite([a.minutes,a.kernel_cache_mib]).all()):
        parser.error('Invalid time, tile, cache or continuation input')
    try:
        return run(a)
    except TimeoutError as e:
        save(a.out/'incomplete.json',dict(stage='time_budget',message=str(e)))
        return 2


if __name__=='__main__':
    sys.exit(main())
