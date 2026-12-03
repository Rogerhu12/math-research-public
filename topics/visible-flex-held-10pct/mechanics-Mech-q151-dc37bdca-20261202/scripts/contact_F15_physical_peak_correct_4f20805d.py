"""Correct a signed, source-nonstationary physical peak of an existing fixed-gap free-bottom cycle."""
import argparse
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
from copy import copy
from zipfile import ZipFile

for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_F15_physical_extrema_source_4f20805d import parents


def incoming(a):
    check(digest(a.parent_plan)==a.parent_plan_sha256,'Wrong accepted source readback plan')
    p=json.loads(a.parent_plan.read_bytes())
    official=BASE/p['receipt_path']
    check(digest(official)==p['receipt_sha256'],'Wrong shared readback receipt')
    run=json.loads(official.read_bytes())
    expected_driver=('20b29c237c11c0467a68edc2a95dea7ce789fd4b9e9365ebde5e7b1c01f28f95' if a.state=='outgoing_80'
                     else '238c95acd1fee234ff50e5116e052a3209a73e93d9ffa611e0e3693d5d45abac')
    check(str(run['run_id'])==str(p['run']) and run['source_sha']==p['source_sha'] and run['case']==p['case']
          and run['solver_step']=='success' and run['script_sha256']==expected_driver,
          'Different source-peak producer')
    root=a.grid_dir/'signed_peak_source';root.mkdir(parents=True,exist_ok=True)
    archive=root/(str(p['artifact_id'])+'.zip')
    if not archive.exists():
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(root),str(p['artifact_id'])],check=True)
    check(digest(archive)==p['zip_sha256'] and archive.stat().st_size==p['zip_bytes'],'Different shared ZIP')
    checked={}
    with ZipFile(archive) as z:
        for name in ('physical_peaks_shared.json','partial_source_tiles.npz'):
            meta=run['outputs'][name]
            check(z.getinfo(name).file_size==meta['bytes'],'Different shared member length')
            path=root/name
            with z.open(name) as src,path.open('wb') as dst:
                shutil.copyfileobj(src,dst)
            check(digest(path)==meta['sha256']==p['members'][name],'Different shared member contents')
            checked[name]=path
    head=json.loads(checked['physical_peaks_shared.json'].read_bytes())
    perf=head['stream_performance']
    check(head['stage']=='complete' and head['physical_equilibrium_attempts']==0 and
          head['driver_sha256']==run['script_sha256'] and perf['identity']['source']['zip_sha256']==head['parent']['zip_sha256'],
          'Different physics or incomplete shared-grid integration')
    with np.load(checked['partial_source_tiles.npz'],allow_pickle=False) as ar:
        meta=json.loads(ar['metadata'].item());ident=meta['identity']
        check(ident==perf['identity'] and meta['done']==ident['tile_count']
              and meta['explicit_checks']==perf['explicit_checks'],'Partial or different terminal block accumulator')
        check(all(raw(ar[k])==v for k,v in meta['payload'].items()),'Incorrect accumulated physical field arrays')
        signed=run['outputs']['partial_source_tiles.npz'].get('npy_raw_payload_sha256')
        if signed is not None:
            check(signed=={k+'.npy':raw(ar[k]) for k in ar.files},'Incorrect signed array member identities')
        j=ident['names'].index(a.state)
        E=ar['energy_Nmm'][j].copy();grad=ar['gradient'][j].copy()
    check(E.shape==(2,) and grad.shape==(627,) and np.isfinite(grad).all(),'Invalid stored terminal gradient')
    frame={}
    if a.state=='outgoing_80':
        signature=head['reference_frame_arrays']
        check(set(signature)=={'A','W','H0'} and head['runtime_sources']['actual_files_match_signed'],'Missing signed true-peak frame')
        with ZipFile(archive) as z:
            for key,item in signature.items():
                name=item['path'];signed=run['outputs'][name]
                check(signed['sha256']==item['npz_sha256'] and signed['bytes']==z.getinfo(name).file_size,'Different frame member')
                dest=root/(key+'.npz')
                with z.open(name) as src,dest.open('wb') as dst:
                    shutil.copyfileobj(src,dst)
                check(digest(dest)==signed['sha256'],'The frame archive differs '+key)
                with np.load(dest,allow_pickle=False) as ar:
                    value=ar['values'].copy()
                    check(raw(value)==item['raw_sha256'] and list(value.shape)==item['shape'],'Frame array differs '+key)
                    if signed.get('npy_raw_payload_sha256') is not None:
                        check(signed['npy_raw_payload_sha256']=={'values.npy':raw(value)},'Signed raw frame matrix differs')
                    frame[key]=value
        check(raw(frame['A'])==ident['source']['A_sha256'] and raw(frame['W'])==ident['source']['W_sha256'],
              'The persisted allowed coordinates are from a different source read')
    return p,head,ident,E,grad,frame


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    psource,source,ids,En,gs,saved_frame=incoming(a)
    if a.state=='outgoing_80':
        a.observed_cycle_peak_plan=BASE/'parameters/contact_F15_h060_surface_peak80_4f20805d.json'
    original,cycle,states=parents(a)
    x,d,row=states[a.state]
    head=source['states'][a.state]
    check(source['parent']==original and ids['names'].count(a.state)==1 and
          ids['state_raw_sha256'][a.state]==head['x_sha256']==raw(x) and head['direction']==row['direction'] and
          np.isclose(head['theta_deg'],row['theta_deg'],rtol=0,atol=1.e-10),'Different real peak coefficient field')
    fine0=head['source_same_field']
    expected=psource['source_fields'][a.state]
    check(raw(x)==expected['x_sha256'] and fine0['source_projected_inf']==expected['source_projected_inf']
          and fine0['stationary_on_source_rule']==expected['stationary'],'Physical source residual differs from the signed selection')
    check(not fine0['stationary_on_source_rule'] and fine0['source_projected_inf']>2.e-5,
          'The real peak already passed its signed source stationarity check')
    cfg=json.loads(DEFAULT.read_bytes())
    manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'],'Different original frozen material/geometry')
    native=json.loads(manifest.read_bytes())
    for k,v in native['source_fields_sha256'].items():
        check(digest(a.cache/k)==v,'Different material reference '+k)
    r=dict(schema='q151-existing-free-bottom-peak-source-correction-v1',source_read=psource,selected=a.state,
           stage='signed-raw-source-gradient',new_equilibria=0,updates=[],input_x_sha256=raw(x),
           driver_sha256=digest(__file__),implementation_sha256={k:digest(BASE/'scripts'/k) for k in (
               'contact_F15_ritz_source_correct_4f20805d.py','contact_F15_held_face_peaks_4f20805d.py',
               'contact_parent_stream_rule_4f20805d.py','contact_loaded_tangent_4f20805d.py',
               'contact_multiple_source_tiles_4f20805d.py','contact_F15_native_frame_replay_4f20805d.py')})
    def flush():
        save(a.out/'peak_source_result.json',r)
        small={k:r[k] for k in ('schema','stage','selected','input_x_sha256','source_read','new_equilibria','initial','final',
               'endpoint','independent_source','native_to_relaxed','read_envelopes','spectrum_head','peak_checks','resume','held_archive_readback','frame_identity','loaded_implementations','frame_recovery','primary_stationarity_bound','terminal_gradient_arrays','native_basis_projection_replay','native_physical_replay','physical_source_field_replay','original_frame_matrix_replay') if k in r}
        small['detailed_sha256']=digest(a.out/'peak_source_result.json')
        save(a.out/'peak_source_summary.json',small)
    if a.frame_recovery and a.held_read_plan is not None:
        check(a.held_read_plan_sha256=='16506a96c6f4d920bcadf35d160261135cea81a7d67ed83ba762be0b0bf8b32a','Only the newly returned fourth cycle can accompany this recovery')
    if a.held_read_plan:
        helper=BASE/'scripts'/'contact_held_physical_readback_received_4f20805d.py'
        expected_sha='e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb'
        try:
            if digest(helper)!=expected_sha or digest(a.held_read_plan)!=a.held_read_plan_sha256:
                r['held_archive_readback']=dict(status='separate archive helper or plan SHA differs')
            else:
                args=[sys.executable,str(helper),'--plan',str(a.held_read_plan),'--plan-sha256',a.held_read_plan_sha256,
                      '--grid-dir',str(a.grid_dir),'--out',str(a.out/'held_archives')]
                if a.frame_recovery and a.held_read_plan_sha256=='16506a96c6f4d920bcadf35d160261135cea81a7d67ed83ba762be0b0bf8b32a':
                    args.append('--include-original-compact')
                status=subprocess.run(args,check=False).returncode
                r['held_archive_readback']=dict(exit_code=status,script_sha256=expected_sha,
                                                plan_sha256=a.held_read_plan_sha256)
        except OSError as exc:
            r['held_archive_readback']=dict(status=type(exc).__name__)
    if a.frame_recovery:
        previous=BASE/'results/runs/47063973325/extension-1-contact-F15-return120-source-correction'
        check(digest(previous/'run.json')=='1dae13ba84b89b961e6d6ecb88304b71dc20c5d48024c582e45929956ae27648' and
              digest(previous/'output/failure_small.json')=='e979e6f717253455ccbd617b39d6203436f0aabd2ae0f856639daadcf9ad34a3'
              and a.state=='return_120' and (a.held_read_plan is None or a.held_read_plan_sha256=='16506a96c6f4d920bcadf35d160261135cea81a7d67ed83ba762be0b0bf8b32a'),
              'Different failed physical source or repeated child readback')
        r['frame_recovery']=dict(failed_run=47063973325,failed_job=144106169589,
                             original_error='combined upper-pose or allowed-coordinate identity; individual original failed bytes not recorded')
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:
            raise TimeoutError('Latest physical iterate remains in the checkpoint')
    with tempfile.TemporaryDirectory(prefix='q151-physical-peaks-frozen-') as folder:
        preloaded=[Path(k).stem for k in cycle['model_source_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(folder),native);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import full_loaded_spectrum
        from contact_F15_held_face_peaks_4f20805d import read_level,compare_envelopes,envelope
        from contact_F15_ritz_source_correct_4f20805d import correct,stationary,compare_values
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays,reference_chart,source_replay
        r['loaded_implementations']=loaded_sources(frozen,cycle['model_source_sha256'],(Experiment,FreeShell,Contact,Q151Geometry),preloaded)
        flush()
        check(r['loaded_implementations']['actual_files_match_signed'],'A loaded module differs from the frozen source')
        for k,h in cycle['model_source_sha256'].items():
            check(digest(frozen/k)==h,'Different physical coefficient producer '+k)
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
              (.6,'fixed','free',16,128,12,8,48,1536,128.,2.e-5),'Different physical fixture')
        shell=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache);shell._geom=geom
        cp=Contact(shell,p.contact_radial,p.contact_angular,p.radius)
        ex=Experiment(shell,cp,p);A,W=ex.constraint_rows,ex.W
        equality=dict(original_A_sha256=ids['source']['A_sha256'],actual_A_sha256=raw(A),
                      original_W_sha256=ids['source']['W_sha256'],actual_W_sha256=raw(W),
                      A_bytes_equal=raw(A)==ids['source']['A_sha256'],W_bytes_equal=raw(W)==ids['source']['W_sha256'],
                      A_shape=list(A.shape),W_shape=list(W.shape))
        r['frame_identity']=equality;flush()
        check(A.shape==(6,627) and W.shape==(627,621),'Wrong physical chart dimensions')
        on_original_columns=False
        if saved_frame:
            # The full source arrays exist for the 80-degree field. Keep the exact original W,
            # verify it still spans the independently rebuilt physical constraint tangent, and
            # measure changes of the raw stiffness on every original allowed direction.
            oldA,oldW,oldH=(saved_frame[k] for k in ('A','W','H0'))
            H=shell.reference_stiffness()
            check(oldA.shape==A.shape and oldW.shape==W.shape and oldH.shape==H.shape,'Different archived coordinate dimension')
            normalized=A/np.linalg.norm(A,axis=1)[:,None]
            rows=np.linalg.norm(A-oldA,axis=1)/np.linalg.norm(oldA,axis=1)
            replay=oldW.T@(H-oldH)@oldW
            base=oldW.T@oldH@oldW
            metric=float(np.linalg.norm(replay,2)/max(1.,np.linalg.norm(base,2)))
            old_null=float(np.max(abs(normalized@oldW)))
            rawH=float(np.linalg.norm(H-oldH)/np.linalg.norm(oldH))
            r['original_frame_matrix_replay']=dict(signed_reference_sha=source['reference_frame_arrays'],current_A_sha256=raw(A),
                     reconstructed_W_sha256=raw(W),signed_W_sha256=raw(oldW),current_H0_sha256=raw(H),
                     A_row_relative=rows.tolist(),old_W_in_current_normalized_A_inf=old_null,
                     raw_H0_relative=rawH,complete_621_H0_congruence_relative=metric)
            flush()
            check(max(rows)<2.e-10 and old_null<1.e-7 and rawH<2.e-8 and metric<2.e-4 and
                  np.linalg.matrix_rank(oldW)==621,'The original physical frame or its full natural Koiter metric differs')
            W=oldW;ex.W=oldW
            equality['used_W_sha256']=raw(W)
            equality['used_signed_original_columns']=True
            on_original_columns=True
        migrated=not on_original_columns and not (equality['A_bytes_equal'] and equality['W_bytes_equal'])
        check(not migrated or a.frame_recovery,'Changed native frame SHA; separate control and tangent hashes retained')
        if migrated:
            chart=reference_chart(shell,A,W,ids['source'],a.out)
            r['frame_identity']=chart;flush()
            check(chart['physical_controls_reconstructed'],'Physical upper control or complete Koiter tangent failed reconstruction')
            bound_factor=max(1.,chart['projected_L2_to_independent_reference_bound'])
        else:
            equality['current_reference_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=shell.reference_stiffness()))
            bound_factor=1.
        def stationarity_bound(ob):
            return bound_factor*ob['projected_l2'] if migrated else ob['projected_inf']
        def accepted(ob):
            return stationary(ob,p.gtol) and stationarity_bound(ob)<=p.gtol
        theta=np.deg2rad(row['theta_deg']);scaled=A/np.linalg.norm(A,axis=1)[:,None]
        origin=dict(source_read=psource,original=original['states'][a.state],state=a.state,initial_x_sha256=raw(x))
        contract=dict(original_source=ids['source'],theta_deg=row['theta_deg'],rule='g5t512',
                      original_phase_step_deg=15,original_allowed=621,actual_A_sha256=raw(A),actual_W_sha256=raw(W),
                      physical_metric_recovery=migrated,implementation=r['implementation_sha256'])
        evaluated_gradients={}
        def collect(z,ue,gg,data):
            cp_u,cg,gd,mo,st=cp.value(z,theta,d,p.penalty)
            C,S=shell.natural_observables+shell.observables@z
            g=W.T@(gg+cg);info=dict(data)
            info.update(total_potential_J=(ue+cp_u)/1000,contact_J=cp_u/1000,drive_torque_Nm=mo/1000,
                        finger_N=(-gd).tolist(),finger_area_mm2=[f['active_area_mm2'] for f in st['fingers']],
                        projected_inf=float(np.max(abs(g))),projected_l2=float(np.linalg.norm(g)),
                        constraint_residual=float(np.max(abs(scaled@z))),**ex.pose_branch(z,False),
                        projected_S_mm=float(S),C_over_C0=float(C/shell.natural_C),
                        amplitude_ratio=float(np.hypot(C,S)/abs(shell.natural_C)),x_sha256=raw(z))
            evaluated_gradients[info['x_sha256']]=dict(shell_gradient=gg.copy(),contact_gradient=cg.copy(),projected_total=g.copy())
            return ue+cp_u,g,info
        def evaluate(rule,z):
            guard()
            ue,gg,data=rule.evaluate(z)
            return collect(z,ue,gg,data)
        def checkpoint(z,ob):
            s=snapshot(a.out,z,d,origin,contract,'g5t512',ob)
            r['last_accepted']=dict(file=s['file'],sha256=s['state_sha256'],x_sha256=raw(z));flush()
            return s
        data={k:fine0[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
        check(np.allclose(En/1000,[data['membrane_J'],data['bending_J']],rtol=1.e-13,atol=1.e-14),
              'The signed block accumulator differs from the source energies')
        start=collect(x,float(En.sum()),gs,data)
        coord_check=(np.isclose(start[2]['projected_l2'],fine0['source_projected_l2'],rtol=2.e-5,atol=1.e-8)
                     if migrated else np.isclose(start[2]['projected_inf'],fine0['source_projected_inf'],rtol=1.e-8,atol=1.e-11))
        r['native_basis_projection_replay']=dict(original_G5_inf=fine0['source_projected_inf'],new_coordinates_inf=start[2]['projected_inf'],
            original_G5_l2=fine0['source_projected_l2'],new_coordinates_l2=start[2]['projected_l2'],comparing_inf_directly=not migrated)
        flush()
        check(coord_check and np.isclose(start[2]['total_potential_J'],fine0['total_potential_J'],rtol=1.e-10,atol=1.e-12)
              and np.allclose(start[2]['finger_N'],fine0['hand_force_N'],rtol=1.e-9,atol=1.e-9)
              and np.isclose(start[2]['drive_torque_Nm'],fine0['hand_moment_Nm'],rtol=1.e-9,atol=1.e-10)
              and start[2]['proper_pose'] and start[2]['constraint_residual']<1.e-7,'Different physical field or contact replay')
        r['initial']=start[2];r['stage']='replayed-source-gradient';flush()
        def grid(nt,ncap,order,cache):
            return StreamedShell(shell,SimpleNamespace(geometry=geom),None,'source',nt,None,ncap,order,
                                 a.grid_dir,cache,a.tile_rings,guard)
        fine=grid(512,32,5,a.kernel_cache_mib)
        try:
            check(fine.rule==ids['rule'],'Reconstituted G5t512 source quadrature differs')
            if migrated:
                native_u,native_g=shell.energy_gradient(x)
                cp_u,cg,_,_,_=cp.value(x,theta,d,p.penalty)
                native_total=(native_u+cp_u)/1000
                native_residual=float(np.max(abs(W.T@(native_g+cg))))
                r['native_physical_replay']=dict(original_total_J=head['native_physical_potential_J'],
                         current_total_J=native_total,original_inf=head['native_projected_inf'],current_inf=native_residual)
                flush()
                check(np.isclose(native_total,head['native_physical_potential_J'],rtol=2.e-7,atol=2.e-10)
                      and np.isclose(start[2]['C_over_C0'],head['C_over_C0'],rtol=2.e-7,atol=2.e-9)
                      and np.isclose(start[2]['amplitude_ratio'],head['amplitude_ratio'],rtol=2.e-7,atol=2.e-9),
                      'Changed native physical energy or projected displacement of the parent')
                probes=fine.check_actual_field(x)
                current_u,current_g,current_data=fine.evaluate(x)
                replay=source_replay(fine0,gs,current_data,current_g,probes)
                r['physical_source_field_replay']=replay;flush()
                check(replay['passed'],'Changed full-dimensional raw Koiter coefficient gradient or material source field')
                start=collect(x,current_u,current_g,current_data)
                check(np.isclose(start[2]['projected_l2'],fine0['source_projected_l2'],rtol=2.e-5,atol=1.e-8) and
                      start[2]['proper_pose'] and start[2]['constraint_residual']<1.e-7,'Inconsistent recovered physical baseline')
                r['initial']=start[2];flush()
            z=x.copy()
            if a.resume_artifact_id:
                temp=a.grid_dir/'peak_partial';temp.mkdir(exist_ok=True)
                archive=temp/(str(a.resume_artifact_id)+'.zip')
                if not archive.exists():
                    subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                                    '--out',str(temp),str(a.resume_artifact_id)],check=True)
                check(digest(archive)==a.resume_zip_sha256,'Wrong incomplete physical peak archive')
                with ZipFile(archive) as zr:
                    name='states/'+a.resume_sha256+'.npz'
                    path=temp/(a.resume_sha256+'.npz')
                    path.write_bytes(zr.read(name))
                check(digest(path)==a.resume_sha256,'Wrong retained peak field')
                with np.load(path,allow_pickle=False) as ar:
                    info=json.loads(ar['metadata'].item())
                    check(info['origin']==origin and info['model_contract']==contract and info['rule']=='g5t512'
                          and raw(ar['x'])==info['x_sha256'] and raw(ar['d'])==raw(d)==info['d_sha256']
                          and ar['x'].shape==(627,),'Partial field belongs to another physical extremum')
                    z=ar['x'].copy()
                start=evaluate(fine,z)
                r['resume']=dict(file_sha256=a.resume_sha256,x_sha256=raw(z))
            r['new_equilibria']=int(not accepted(start[2]));flush()
            z,final=correct(fine,cp,z,d,theta,W,p,evaluate,start,checkpoint,guard,r['updates'])
            if migrated and not accepted(final):
                tighter=copy(p);tighter.gtol=p.gtol/(np.sqrt(W.shape[1])*bound_factor)
                r['updates'].append(dict(stage='enforce_full_reference_residual',sufficient_component_target=tighter.gtol))
                z,final=correct(fine,cp,z,d,theta,W,tighter,evaluate,evaluate(fine,z),checkpoint,guard,r['updates'])
            r['primary_stationarity_bound']=dict(type='reference_whitened_L2_upper_bound' if migrated else 'original_projected_inf',
                                               bound=stationarity_bound(final),threshold=p.gtol,passed=accepted(final))
            check(np.isfinite(z).all(),'Non-finite returned state')
            r['final']=final
            check(raw(z) in evaluated_gradients,'The returned field has no actual recorded objective gradient')
            recent=evaluated_gradients[raw(z)]
            check(np.isclose(max(abs(recent['projected_total'])),final['projected_inf'],rtol=1.e-8,atol=1.e-12),
                  'The terminal full residual is not the signed field gradient')
            r['terminal_gradient_arrays']=dict(x_sha256=raw(z),d_sha256=raw(d),W_sha256=raw(W),
                coordinates='original Cartesian coefficients; shell and contact gradients in N mm per coefficient; projected total in the specified W',
                files=preserve_arrays(a.out,{k:recent[k] for k in ('shell_gradient','contact_gradient','projected_total')}))
            evaluated_gradients.clear()
            s=checkpoint(z,final)
            dest=a.out/'completed'/Path(s['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/s['file'],dest);check(digest(dest)==s['state_sha256'],'Endpoint SHA changed')
            r['endpoint']=str(dest.relative_to(a.out))
            if not accepted(final):
                r['stage']='incomplete_stationarity';flush();return 2
            r['native_to_relaxed']=compare_values(r['initial'],final)
            r['native_to_relaxed_scope']='Actual new equilibrium versus the initial signed field measured on the same source rule'
            r['stage']='stationary-source-peak';flush()
            r['independent_source']={}
            for name,nt,ncap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                other=grid(nt,ncap,order,0)
                try:
                    _,_,ob=evaluate(other,z)
                    r['independent_source'][name]=dict(projected_inf=ob['projected_inf'],projected_l2=ob['projected_l2'],
                                                       metric_bound=stationarity_bound(ob),stationary=accepted(ob),
                                                       versus_G5t512=compare_values(ob,final))
                finally:
                    other.close()
                flush()
            st=cp.value(z,theta,d,p.penalty)[4]
            rows=[('loaded',0,{'fingers':st['fingers']},z,d)]
            fields={}
            for nr,nt in ((24,512),(48,256),(48,512)):
                guard();fields[nr,nt]=read_level(shell,rows,nr,nt)[0]
            r['read_envelopes']=dict(fine=envelope(fields[48,512]),
                                    radial=compare_envelopes(fields[24,512],fields[48,512]),
                                    angular=compare_envelopes(fields[48,256],fields[48,512]))
            r['read_locations']=fields[48,512];flush()
            tangent,ind=fine.tangent(z,W)
            spectrum=full_loaded_spectrum(tangent,lambda v:fine.energy_gradient(v)[1],cp,z,theta,d,p.penalty,W,
                          p.hessian_step,p.gtol,final['proper_pose'],guard=guard)
            r['spectrum']=spectrum
            r['spectrum_head']={k:spectrum[k] for k in ('classification','dimension','active_side_lowest','tolerance','projected_inf')}
            r['spectrum_head']['cartesian_HVP_check']=ind
            keys=('membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
                  'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')
            r['peak_checks']=dict(physical_stationary=accepted(final),positive_full=spectrum['classification']=='resolved_positive',
                independent_source_stationary={k:v['stationary'] for k,v in r['independent_source'].items()},
                independent_source_failed={k:[field for field in keys if v['versus_G5t512'][field]['relative_to_fine'] is None
                                             or v['versus_G5t512'][field]['relative_to_fine']>.02] for k,v in r['independent_source'].items()},
                independent_peak_pass={k:r['read_envelopes'][k]['passes'] for k in ('radial','angular')})
            r['stage']='complete';flush()
        finally:
            fine.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','parent-plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--parent-plan-sha256',required=True)
    p.add_argument('--frame-recovery',action='store_true')
    p.add_argument('--held-read-plan',type=Path)
    p.add_argument('--held-read-plan-sha256')
    p.add_argument('--state',required=True,choices=('return_120','outgoing_90','outgoing_80'))
    p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--resume-artifact-id',type=int)
    p.add_argument('--resume-zip-sha256')
    p.add_argument('--resume-sha256')
    a=p.parse_args()
    if bool(a.held_read_plan)!=bool(a.held_read_plan_sha256):
        p.error('Specify the real companion archive plan and its SHA together')
    if min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not (bool(a.resume_artifact_id)==bool(a.resume_sha256)==bool(a.resume_zip_sha256)):
        p.error('Invalid cache, time, block size or signed partial state')
    try:
        return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        frames=traceback.extract_tb(exc.__traceback__)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:640],
             frames=[dict(file=Path(v.filename).name,function=v.name,line=v.lineno) for v in frames[-5:]]))
        raise


if __name__=='__main__':
    sys.exit(main())
