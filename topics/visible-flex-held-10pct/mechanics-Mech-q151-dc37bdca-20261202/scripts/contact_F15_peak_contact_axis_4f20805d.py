"""Continue one source-equilibrated held-shell state on a finer material contact quadrature."""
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
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Different contact-grid parent plan')
    plan=json.loads(a.parent_plan.read_bytes())
    official=BASE/plan['receipt_path']
    check(digest(official)==plan['receipt_sha256'],'Different official stationary source receipt')
    run=json.loads(official.read_bytes())
    check(str(run['run_id'])==str(plan['run']) and run['source_sha']==plan['source_sha']
          and run['case']==plan['case'] and run['solver_step']=='success' and
          run['script_sha256']==plan['producer_sha256'],'Wrong completed physical source producer')
    folder=a.grid_dir/'signed_contact_grid_parent';folder.mkdir(parents=True,exist_ok=True)
    archive=folder/(str(plan['artifact_id'])+'.zip')
    if not archive.is_file():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(folder),str(plan['artifact_id'])],check=True)
    check(archive.stat().st_size==plan['zip_bytes'] and digest(archive)==plan['zip_sha256'],'Wrong original endpoint ZIP')
    with ZipFile(archive) as z:
        def member(k):
            data=z.read(k);m=run['outputs'][k]
            import hashlib
            check(len(data)==m['bytes'] and hashlib.sha256(data).hexdigest()==m['sha256'],'Signed member differs '+k)
            return data
        head=json.loads(member('peak_source_summary.json'))
        check(run['outputs']['peak_source_summary.json']['sha256']==plan['summary_sha256'] and head['stage']=='complete'
              and head['spectrum_head']['classification']=='resolved_positive'
              and head['final']['proper_pose'] and head['final']['projected_inf']<=2.e-5,'Invalid original stationarity or spectrum')
        state=head['endpoint'];check(state==plan['endpoint'] and run['outputs'][state]['sha256']==plan['endpoint_sha256'],'Wrong endpoint')
        with np.load(BytesIO(member(state)),allow_pickle=False) as f:
            check({k+'.npy':raw(f[k]) for k in f.files}==run['outputs'][state]['npy_raw_payload_sha256'],'Endpoint payload differs')
            x,d=f['x'].copy(),f['d'].copy();meta=json.loads(f['metadata'].item())
        check(meta['observed']==head['final'] and meta['x_sha256']==raw(x)==plan['x_sha256']
              and meta['d_sha256']==raw(d) and np.all(d==0) and meta['rule']=='g5t512','Different signed physical state')
        def array(info):
            k=info['path'];m=run['outputs'][k]
            check(m['sha256']==info['npz_sha256'],'Array member identity differs '+k)
            with np.load(BytesIO(member(k)),allow_pickle=False) as f:
                val=f['values'].copy()
            check(list(val.shape)==info['shape'] and raw(val)==info['raw_sha256']==m['npy_raw_payload_sha256']['values.npy'],
                  'Raw array differs '+k)
            return val
        grad=head['terminal_gradient_arrays']
        check(grad['x_sha256']==raw(x) and grad['d_sha256']==raw(d),'Gradient and field identities differ')
        check(grad['files']==plan['terminal_gradients'] and grad['W_sha256']==plan['parent_W_sha256'],'Terminal gradient plan differs')
        g={k:array(v) for k,v in grad['files'].items()}
        cmeta=head['frame_identity']['current_reference_arrays']
        check(cmeta==plan['terminal_frame'],'Source upper control and frame plan differs')
        archive_frame={k:array(cmeta[k]) for k in ('A','W','H0')}
        check(raw(archive_frame['W'])==grad['W_sha256']==meta['model_contract']['actual_W_sha256'],
              'Gradient and archived allowed coordinates differ')
    return plan,head,meta,x,d,g,archive_frame


def run(a):
    from contact_resume_4f20805d import freeze
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    plan,head,meta,x,d,terminal,frame=inputs(a)
    old=head['final'];src=meta['model_contract']['original_source'];theta=np.deg2rad(meta['model_contract']['theta_deg'])
    base=json.loads(DEFAULT.read_bytes());manifest=BASE/base['frozen_model_manifest']
    check(digest(manifest)==base['frozen_model_manifest_sha256'],'Different frozen material and fixture')
    nat=json.loads(manifest.read_bytes())
    for k,v in src['physical_geometry'].items():
        check(digest(a.cache/k)==v,'Different physical geometry '+k)
    r=dict(schema='q151-held-source-fixed-finger-quadrature-continuation-v1',source=plan,stage='signed-stationary-source',
           original=head['final'],new_equilibria=0,updates=[],driver_sha256=digest(__file__))
    def flush():
        save(a.out/'contact_grid_result.json',r)
        small={k:r[k] for k in ('schema','stage','source','new_equilibria','initial_residual','final','endpoint','same_field_hand_changes',
             'two_equilibria_hand_changes','shape_and_energy_changes','spectrum','frame','independent_source','physical_sampling',
             'contact_grid_quantities','twice_penalty_on_final_fixed_field','terminal_gradient_arrays','held_archive_readback','between_equilibria_face_values','physical_items','spectral_bound') if k in r}
        if 'spectrum' in small:
            sp=small['spectrum']
            small['spectrum']={k:sp[k] for k in ('classification','dimension','active_side_lowest','active_side_lowest_lower_bound','tolerance') if k in sp}
        small['detailed_sha256']=digest(a.out/'contact_grid_result.json')
        save(a.out/'contact_grid_summary.json',small)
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
        from contact_held_grid_from_terminal_4f20805d import compare_rules,difference,finger_quantities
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
        cp,g0,cr=compare_rules(sh,ex.iso,x,d,theta,p,W,terminal,old,(48,1536),(a.fine_radial,a.fine_angular))
        r['full_contact_measurement']=cr
        r['same_field_hand_changes']=cr['same_field']
        r['initial_residual']={k:cr[k] for k in ('original_projected_inf','projected_contact_delta_inf','triangle_lower',
                              'triangle_upper','new_full_projected_inf','new_full_projected_l2','new_grid_stationary')}
        r['stage']='finer-contact-read';flush()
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
        contract=dict(parent_contract=meta['model_contract'],contact_radial=a.fine_radial,contact_angular=a.fine_angular,
                      penalty=p.penalty,A_sha256=raw(A),W_sha256=raw(W),driver_sha256=digest(__file__))
        def checkpoint(z,ob):
            state=snapshot(a.out,z,d,origin,contract,'g5t512-finer-contact',ob)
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
                    check(m['origin']==origin and m['model_contract']==contract and m['rule']=='g5t512-finer-contact'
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
                    upper=float(v['projected_inf']+cr['projected_contact_delta_inf'])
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
              scope='Single actual K12 state and this contact-grid axis. A zero fine denominator has no relative pass.')
            # At identical x and W the shell matrix cancels exactly in H_fine-H_coarse.
            spec=None
            if raw(z)==raw(x):
                from contact_loaded_tangent_4f20805d import assemble_loaded,validate_loaded
                matrices=[];bounds=[];checks=[]
                for current in (Contact(sh,48,1536,p.radius),cp):
                    hc,cg,active,info=assemble_loaded(current,z,theta,d,p.penalty,W,guard=guard)
                    valid=validate_loaded(current,z,theta,d,p.penalty,W,hc,cg,active,info,p.hessian_step,guard=guard)
                    matrices.append((hc+hc.T)/2)
                    bounds.append(float(info['boundary_switch_operator_scale']))
                    checks.append(bool(valid['all_probed_HVPs_consistent'] and valid['all_probed_active_sets_unchanged']))
                change=float(np.max(abs(np.linalg.eigvalsh(matrices[1]-matrices[0]))))
                previous=head['spectrum_head'];lower=previous['active_side_lowest']-change
                tolerance=max(float(previous['tolerance']),sum(bounds),2.e-4)
                r['spectral_bound']=dict(identical_x_and_W=True,old_smallest=float(previous['active_side_lowest']),
                 contact_symmetric_change_spectral_norm=change,new_smallest_lower_bound=lower,
                 boundary_scales=bounds,coarse_fine_contact_checks=checks,comparison_tolerance=tolerance)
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
    p.add_argument('--fine-radial',type=int,choices=(96,),default=96)
    p.add_argument('--fine-angular',type=int,choices=(3072,),default=3072)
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
