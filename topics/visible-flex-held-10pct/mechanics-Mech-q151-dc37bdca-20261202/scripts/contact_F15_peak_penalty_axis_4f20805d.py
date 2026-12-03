"""Continue one signed held-shell equilibrium on the same material grid with doubled numerical penalty."""
import argparse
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


def inputs(a):
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Different physical penalty parent plan')
    p=json.loads(a.parent_plan.read_bytes());rec=BASE/p['receipt_path']
    check(digest(rec)==p['receipt_sha256'],'Different official fine contact receipt')
    run=json.loads(rec.read_bytes())
    check(run['run_id']==str(p['run']) and run['source_sha']==p['source_sha'] and run['case']==p['case']
          and run['solver_step']=='success' and run['script_sha256']==p['producer_sha256'],'Wrong originating grid solve')
    folder=a.grid_dir/'signed-penalty-parent';folder.mkdir(parents=True,exist_ok=True);pack=folder/(str(p['artifact_id'])+'.zip')
    if not pack.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),'--out',str(folder),str(p['artifact_id'])],check=True)
    check(pack.stat().st_size==p['zip_bytes'] and digest(pack)==p['zip_sha256'],'Wrong complete contact parent archive')
    with ZipFile(pack) as z:
        import hashlib
        def member(k):
            data=z.read(k);record=run['outputs'][k]
            check(len(data)==record['bytes'] and hashlib.sha256(data).hexdigest()==record['sha256'],'Signed member changed '+k)
            return data
        s=json.loads(member('contact_grid_summary.json'))
        head=json.loads(member('contact_grid_result.json'))
        check(run['outputs']['contact_grid_summary.json']['sha256']==p['summary_sha256']
              and run['outputs']['contact_grid_result.json']['sha256']==s['detailed_sha256']
              and s['stage']==head['stage']=='complete' and s['endpoint']==head['endpoint']==p['endpoint'] and run['outputs'][s['endpoint']]['sha256']==p['endpoint_sha256']
              and head['spectrum']['classification'] in ('resolved_positive','positive_by_same_field_matrix_bound'),
              'Missing signed positive stationary fine-contact parent')
        with np.load(BytesIO(member(s['endpoint'])),allow_pickle=False) as f:
            check({k+'.npy':raw(f[k]) for k in f.files}==run['outputs'][s['endpoint']]['npy_raw_payload_sha256'],
                  'Endpoint raw arrays changed')
            x,d=f['x'].copy(),f['d'].copy();meta=json.loads(f['metadata'].item())
        check(meta['observed']==s['final']==head['final'] and raw(x)==s['final']['x_sha256']==p['x_sha256']
              and raw(d)==meta['d_sha256'] and not d.any() and s['final']['projected_inf']<=2.e-5
              and s['final']['proper_pose'] and s['final']['constraint_residual']<1.e-7,'Source field is not stationary')
        def array(v):
            key=v['path'];rec=run['outputs'][key]
            check(rec['sha256']==v['npz_sha256'],'Wrong source matrix or vector '+key)
            with np.load(BytesIO(member(key)),allow_pickle=False) as f:
                a=f['values'].copy()
            check(list(a.shape)==v['shape'] and raw(a)==v['raw_sha256']==rec['npy_raw_payload_sha256']['values.npy'],
                  'Wrong raw array '+key)
            return a
        grad=head['terminal_gradient_arrays'];check(grad['x_sha256']==raw(x) and grad['d_sha256']==raw(d),'Wrong terminal vectors')
        check({k:v['raw_sha256'] for k,v in grad['files'].items()}==p['raw_terminal_gradient_sha256'],'Different terminal gradients')
        terminal={k:array(v) for k,v in grad['files'].items()}
        frame={k:array(v) for k,v in head['terminal_coordinate_arrays'].items()}
        check(raw(frame['W'])==grad['W_sha256']==meta['model_contract']['W_sha256']==p['W_sha256'],'Different physical tangent')
        head['independent_source']=s['independent_source'];head['read_envelopes']=s['physical_sampling']
        head['spectrum_head']=s['spectrum']
        check(all(v['stationary'] for v in s['independent_source'].values()),'Original fine contact rule lacks a source gradient check')
    return p,head,meta,x,d,terminal,frame


def run(a):
    from contact_resume_4f20805d import freeze
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    plan,head,meta,x,d,terminal,frame=inputs(a)
    old=head['final'];grid=meta['model_contract'];origin_chart=grid['parent_contract']
    src=origin_chart['original_source'];theta=np.deg2rad(origin_chart['theta_deg'])
    base=json.loads(DEFAULT.read_bytes());manifest=BASE/base['frozen_model_manifest']
    check(digest(manifest)==base['frozen_model_manifest_sha256'],'Different frozen material and fixture')
    nat=json.loads(manifest.read_bytes())
    for k,v in src['physical_geometry'].items():
        check(digest(a.cache/k)==v,'Different physical geometry '+k)
    r=dict(schema='q151-held-fixed-grid-doubled-finger-penalty-v1',source=plan,stage='signed-stationary-source',
           original=head['final'],new_equilibria=0,updates=[],driver_sha256=digest(__file__))
    def flush():
        save(a.out/'penalty_result.json',r)
        small={k:r[k] for k in ('schema','stage','source','new_equilibria','initial_residual','final','endpoint','same_field_hand_changes',
             'two_equilibria_hand_changes','shape_and_energy_changes','spectrum','frame','independent_source','physical_sampling',
             'contact_grid_quantities','twice_penalty_on_final_fixed_field','terminal_gradient_arrays','held_archive_readback','between_equilibria_face_values','unchanged_material_contact','physical_items','spectral_bound') if k in r}
        if 'spectrum' in small:
            sp=small['spectrum']
            small['spectrum']={k:sp[k] for k in ('classification','dimension','active_side_lowest','active_side_lowest_lower_bound','tolerance') if k in sp}
        small['detailed_sha256']=digest(a.out/'penalty_result.json')
        save(a.out/'penalty_summary.json',small)
    flush()
    if a.held_read_plan:
        tool=BASE/'scripts/contact_held_physical_readback_received_4f20805d.py'
        try:
            check(digest(tool)=='e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb','Different held archive reader')
            rc=subprocess.run([sys.executable,str(tool),'--plan',str(a.held_read_plan),'--plan-sha256',a.held_read_plan_sha256,
                   '--include-original-compact','--grid-dir',str(a.grid_dir),'--out',str(a.out/'held_archive_readback')],check=False)
            r['held_archive_readback']=dict(exit_code=rc.returncode,plan_sha256=a.held_read_plan_sha256)
        except (OSError,ValueError,RuntimeError) as issue:
            r['held_archive_readback']=dict(status=type(issue).__name__,message=str(issue)[:240])
        flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('The last accepted contact-grid physical state is preserved')
    with tempfile.TemporaryDirectory(prefix='q151-held-contact-grid-') as folder:
        before=[Path(k).stem for k in src['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(folder),nat);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_held_grid_from_terminal_4f20805d import read_rule,difference,finger_quantities
        from contact_F15_ritz_source_correct_4f20805d import correct,stationary,compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        for k,v in src['model'].items():
            check(digest(frozen/k)==v,'Physical coefficient model changed '+k)
        imp=loaded_sources(frozen,src['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)
        r['actual_model_imports']=imp;flush();check(imp['actual_files_match_signed'],'Different actual imported coefficients')
        p=argparse.Namespace(**src['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Unexpected signed source fixture')
        sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache);sh._geom=geom
        ex=Experiment(sh,None,p);A,W,H=ex.constraint_rows,frame['W'],sh.reference_stiffness()
        normalized=A/np.linalg.norm(A,axis=1)[:,None]
        rows=np.linalg.norm(A-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
        hdiff=float(np.linalg.norm(H-frame['H0'])/np.linalg.norm(frame['H0']))
        aw=float(np.max(abs(normalized@W)))
        r['frame']=dict(parent_W_sha256=raw(W),new_A_sha256=raw(A),parent_A_sha256=raw(frame['A']),
                        row_relative=rows.tolist(),raw_reference_relative=hdiff,normalized_AW_inf=aw)
        check(max(rows)<2.e-10 and hdiff<2.e-8 and aw<1.e-7 and np.linalg.matrix_rank(W)==621,
              'Recovered frame and full signed allowed coordinates disagree')
        nr,nt,prior_penalty=grid['contact_radial'],grid['contact_angular'],grid['penalty']
        check((nr,nt,prior_penalty)==(96,3072,128.) and a.penalty==2*prior_penalty and [nr,nt]==plan['fixed_material_grid']
              and [prior_penalty,a.penalty]==plan['penalties'],'Different contact grid or penalty step')
        cp,cg,_,baseline=read_rule(sh,ex.iso,x,d,theta,p,nr,nt)
        shell_grad=terminal['shell_gradient']
        oldg=W.T@(shell_grad+cg);gr=terminal['projected_total']
        check(np.allclose(oldg,gr,rtol=2.e-7,atol=1.e-10)
              and np.linalg.norm(cg-terminal['contact_gradient'])<=1.e-9+2.e-7*np.linalg.norm(cg),
              'Different terminal source or contact forces on the unchanged material grid')
        for key,v in head['contact_grid_quantities'].items():
            check(np.isclose(baseline['quantities'][key],v,rtol=2.e-7,atol=2.e-10),'Original fine contact measurement differs '+key)
        p.penalty=a.penalty
        uc,gf,_,mo,stats=cp.value(x,theta,d,p.penalty);ex.iso.evaluate(x,theta,stats)
        finer=finger_quantities(stats,mo,uc);delta=W.T@(gf-cg);g0=W.T@(shell_grad+gf)
        check(np.linalg.norm(gf-2*cg)<=2.e-10+1.e-10*np.linalg.norm(gf),'Same-field quadratic contact does not scale with penalty')
        prior=float(np.max(abs(oldg)));inc=float(np.max(abs(delta)));new=float(np.max(abs(g0)))
        pred=head['twice_penalty_on_final_fixed_field']
        check(pred['penalty']==p.penalty and pred['full_projected_inf']==plan['observed_doubled_penalty_residual'] and abs(new-pred['full_projected_inf'])<=1.e-9+2.e-7*new,
              'Doubled-penalty full gradient does not reproduce the signed parent prediction')
        cr=dict(coarse=baseline,projected_contact_delta_inf=inc)
        r['unchanged_material_contact']=dict(radial=nr,angular=nt,prior_penalty=prior_penalty,new_penalty=p.penalty,
                    same_area_weights=baseline['material_band_weights'],width_mm=baseline['short_axis_initial_skin_width_mm'],
                    coarse_original_energy_J=baseline['quantities']['contact_J'],original_prediction=pred)
        r['same_field_hand_changes']=difference(baseline['quantities'],finer)
        r['initial_residual']=dict(original_projected_inf=prior,projected_contact_delta_inf=inc,
              triangle_lower=max(0.,inc-prior),triangle_upper=inc+prior,new_full_projected_inf=new,
              new_full_projected_l2=float(np.linalg.norm(g0)),new_penalty_stationary=new<=p.gtol)
        r['stage']='doubled-penalty-initial';flush()
        ex.W=W
        evaluated={}
        def collect(z,ue,gs,info):
            uc,gc,gd,m,detail=cp.value(z,theta,d,p.penalty)
            gradient=W.T@(gs+gc)
            C,S=sh.natural_observables+sh.observables@z
            obs=dict(info);obs.update(total_potential_J=(ue+uc)/1000,contact_J=uc/1000,drive_torque_Nm=m/1000,
                finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in detail['fingers']],
                C_over_C0=float(C/sh.natural_C),projected_S_mm=float(S),amplitude_ratio=float(np.hypot(C,S)/abs(sh.natural_C)),
                projected_inf=float(max(abs(gradient))),projected_l2=float(np.linalg.norm(gradient)),
                constraint_residual=float(np.max(abs(normalized@z))),x_sha256=raw(z),**ex.pose_branch(z,False))
            evaluated[raw(z)]=(gs.copy(),gc.copy(),gradient.copy())
            return ue+uc,gradient,obs
        def rule(nt,cap,order,cache):
            return StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,cache,a.tile_rings,guard)
        def eval_on(stage,z):
            guard();return collect(z,*stage.evaluate(z))
        origin=dict(original=plan,x_sha256=raw(x),control_deg=float(np.rad2deg(theta)))
        contract=dict(parent_contract=meta['model_contract'],contact_radial=nr,contact_angular=nt,
                      penalty=p.penalty,A_sha256=raw(A),W_sha256=raw(W),driver_sha256=digest(__file__))
        def checkpoint(z,ob):
            state=snapshot(a.out,z,d,origin,contract,'g5t512-doubled-penalty',ob)
            r['last_accepted']=dict(file=state['file'],x_sha256=raw(z),npz_sha256=state['state_sha256']);flush()
            return state
        shell_info={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
        start=collect(x,1000*old['shell_J'],terminal['shell_gradient'],shell_info)
        check(np.max(abs(start[1]-g0))<1.e-9,'The production contact and measured contact differ on the initial shell')
        g5=rule(512,32,5,a.kernel_cache_mib)
        try:
            z=x.copy()
            if a.resume_artifact_id:
                base=a.grid_dir/'retained_contact_grid';base.mkdir(exist_ok=True)
                pack=base/(str(a.resume_artifact_id)+'.zip')
                if not pack.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(base),str(a.resume_artifact_id)],check=True)
                check(digest(pack)==a.resume_zip_sha256,'Incorrect partial fine contact ZIP')
                with ZipFile(pack) as zp:
                    payload=zp.read('states/'+a.resume_sha256+'.npz')
                import hashlib
                check(hashlib.sha256(payload).hexdigest()==a.resume_sha256,'Incorrect partial fine contact state')
                with np.load(BytesIO(payload),allow_pickle=False) as state:
                    m=json.loads(state['metadata'].item());z=state['x'].copy()
                    check(m['origin']==origin and m['model_contract']==contract and m['rule']=='g5t512-doubled-penalty'
                          and raw(z)==m['x_sha256'] and raw(state['d'])==raw(d)==m['d_sha256'],'Different physical partial')
                start=eval_on(g5,z)
            need=not stationary(start[2],p.gtol)
            r['new_equilibria']=int(need);flush()
            if need:
                z,final=correct(g5,cp,z,d,theta,W,p,eval_on,start,checkpoint,guard,r['updates'])
            else:
                final=start[2]
            r['final']=final;state=checkpoint(z,final)
            dest=a.out/'completed'/Path(state['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/state['file'],dest);check(digest(dest)==state['state_sha256'],'Corrupted fine contact endpoint')
            r['endpoint']=str(dest.relative_to(a.out))
            if not stationary(final,p.gtol):
                r['stage']='incomplete-stationarity';flush();return 2
            gs,gc,g=evaluated[raw(z)]
            r['terminal_gradient_arrays']=dict(x_sha256=raw(z),d_sha256=raw(d),W_sha256=raw(W),
                  files=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,projected_total=g)))
            r['terminal_coordinate_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=H));evaluated.clear()
            uc,_,_,m,stats=cp.value(z,theta,d,p.penalty)
            ex.iso.evaluate(z,theta,stats)
            values=finger_quantities(stats,m,uc)
            r['contact_grid_quantities']=values;r['two_equilibria_hand_changes']=difference(cr['coarse']['quantities'],values)
            r['shape_and_energy_changes']=compare_values(old,final)
            twice=W.T@(gs+2*gc)
            r['twice_penalty_on_final_fixed_field']=dict(penalty=2*p.penalty,full_projected_inf=float(max(abs(twice))),
                                              source_stationary=bool(max(abs(twice))<=p.gtol),re_equilibrated=False)
            flush()
            if raw(z)==raw(x):
                # Shell strains/energy and derivative are invariant on this identical material field.
                r['physical_sampling']=dict(inherited_signed_summary=plan['summary_sha256'],fine=head['read_envelopes']['fine'],
                        explanation='Signed global shell extrema from the same displacement; fine-grid fingertip positions and indentation are reported separately. No finer neighborhood strain peak is claimed.')
                r['independent_source']={}
                for label,v in head['independent_source'].items():
                    upper=float(v.get('projected_inf',v.get('upper_bound'))+cr['projected_contact_delta_inf'])
                    r['independent_source'][label]=dict(upper_bound=upper,stationary=upper<=p.gtol)
            else:
                r['independent_source']={}
            for name,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                if r['independent_source'].get(name,{}).get('stationary') is True:
                    continue
                other=rule(nt,cap,order,0)
                try:
                    _,_,ob=eval_on(other,z)
                    r['independent_source'][name]=dict(projected_inf=ob['projected_inf'],stationary=stationary(ob,p.gtol),
                                                       versus_G5t512=compare_values(ob,final))
                finally:
                    other.close()
                flush()
            if raw(z)!=raw(x):
                rs=[('loaded',0,{'fingers':stats['fingers']},z,d)]
                levels={}
                for nr,nt in ((24,512),(48,256),(48,512)):
                    guard();levels[nr,nt]=read_level(sh,rs,nr,nt)[0]
                r['physical_sampling']=dict(fine=envelope(levels[48,512]),
                    radial=compare_envelopes(levels[24,512],levels[48,512]),
                    angular=compare_envelopes(levels[48,256],levels[48,512]))
            r['between_equilibria_face_values']=difference(head['read_envelopes']['fine'],r['physical_sampling']['fine'])
            core=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain',
                  'surface_most_compressive_strain','surface_most_tensile_strain']
            r['physical_items']=dict(global_face_strains={k:r['between_equilibria_face_values'][k] for k in core},
              hand_and_gap=r['two_equilibria_hand_changes'],energy_shape=r['shape_and_energy_changes'],
              scope='Single actual K12 state and this penalty axis on the fine contact grid. A zero fine denominator has no relative pass.')
            # At identical x and W the shell matrix cancels exactly in H_fine-H_coarse.
            spec=None
            if raw(z)==raw(x):
                from contact_loaded_tangent_4f20805d import assemble_loaded,validate_loaded
                matrices=[];bounds=[];checks=[]
                for coefficient in (prior_penalty,p.penalty):
                    hc,cg,active,info=assemble_loaded(cp,z,theta,d,coefficient,W,guard=guard)
                    valid=validate_loaded(cp,z,theta,d,coefficient,W,hc,cg,active,info,p.hessian_step,guard=guard)
                    matrices.append((hc+hc.T)/2)
                    bounds.append(float(info['boundary_switch_operator_scale']))
                    checks.append(bool(valid['all_probed_HVPs_consistent'] and valid['all_probed_active_sets_unchanged']))
                delta_eig=np.linalg.eigvalsh(matrices[1]-matrices[0])
                previous=head['spectrum_head']
                prev_low=previous.get('active_side_lowest',previous.get('active_side_lowest_lower_bound'))
                lower=prev_low+float(delta_eig[0])
                tolerance=max(float(previous['tolerance']),sum(bounds),2.e-4)
                r['spectral_bound']=dict(identical_x_and_W=True,parent_smallest_or_lower_bound=prev_low,
                 contact_change_min_eigenvalue=float(delta_eig[0]),contact_change_spectral_norm=float(max(abs(delta_eig))),
                 new_smallest_lower_bound=lower,boundary_scales=bounds,coarse_fine_contact_checks=checks,comparison_tolerance=tolerance)
                if min(checks) and lower>tolerance:
                    spec=dict(classification='positive_by_same_field_matrix_bound',dimension=W.shape[1],
                              active_side_lowest_lower_bound=lower,tolerance=tolerance,repeated_shell_spectrum=False)
            if spec is None:
                h,check_h=g5.tangent(z,W)
                spec=full_loaded_spectrum(h,lambda y:g5.energy_gradient(y)[1],cp,z,theta,d,p.penalty,W,
                                          p.hessian_step,p.gtol,final['proper_pose'],guard=guard)
                r['shell_HVP_calibration']=check_h
            r['spectrum']=spec;r['stage']='complete';flush()
        finally:
            g5.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','parent-plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--parent-plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--held-read-plan',type=Path);p.add_argument('--held-read-plan-sha256')
    p.add_argument('--penalty',type=float,choices=(256.,),default=256.)
    p.add_argument('--tile-rings',type=int,default=4);p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-sha256');p.add_argument('--resume-zip-sha256')
    a=p.parse_args()
    if (min(a.tile_rings,a.minutes)<=0 or a.kernel_cache_mib<0 or bool(a.held_read_plan)!=bool(a.held_read_plan_sha256)
            or not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256))):
        p.error('Invalid refinement time, cache or partial physical-state identity')
    try:
        return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        frames=traceback.extract_tb(exc.__traceback__)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],
              frames=[dict(file=Path(t.filename).name,line=t.lineno,function=t.name) for t in frames[-5:]]))
        raise


if __name__=='__main__':
    sys.exit(main())
