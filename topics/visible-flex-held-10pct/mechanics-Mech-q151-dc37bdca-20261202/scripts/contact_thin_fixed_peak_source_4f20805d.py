"""Measure signed thin-shell fixed-finger fields on source quadrature and correct their sampled force/strain peak."""
import argparse
import gzip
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

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def parent_fields(plan, folder):
    summary_path = BASE / plan['received_summary']
    check(digest(summary_path) == plan['received_summary_sha256'], 'Different source selection receipt')
    summary = json.loads(summary_path.read_bytes())
    curves = [v['sha256'] for n,v in summary['source']['small_output_members'].items() if n.endswith('contact_held_complete_curve_small.csv')]
    check(curves == [plan['native_summary_csv_sha256']], 'Different measured native curve')
    peak = plan['states']['peak']
    fine = summary['independent_whole_loaded_cycle_peaks']['surface_abs']['fine']
    force_peak = summary['sampled_whole_cycle_sensor_extrema']['plus_hand_force_N']
    check(fine['index'] == peak['index'] == force_peak[0] and fine['x_sha256'] == peak['x_sha256']
          and fine['value'] == peak['independent_surface_abs'] and force_peak[3] == peak['plus_force_N'],
          'Selected material field differs from the measured surface and force maxima')
    run, pack = archive(plan['original'], folder)
    with pack as z:
        cycle = json.loads(member(z, run, 'cycle.json'))
        states = raw_arrays(z, run, 'states.npz')
        audit = json.loads(gzip.decompress(member(z, run, 'readback.json.gz')))
    check(cycle == json.loads(states['metadata'].item()) and states['x'].shape == (145, 627)
          and states['d'].shape == (145, 2) and np.array_equal(states['theta_deg'], [v['theta_deg'] for v in cycle['states']])
          and all(run['outputs'][name]['sha256'] == sha for name, sha in summary['original_input_identity'].items())
          and audit['cycle_sha256'] == run['outputs']['cycle.json']['sha256']
          and audit['state_archive_sha256'] == run['outputs']['states.npz']['sha256'], 'Different source arrays or independent reader')
    rows = {}
    for name, q in plan['states'].items():
        i = q['index']
        row = cycle['states'][i]
        x, d = states['x'][i].copy(), states['d'][i].copy()
        independent, = [v for v in audit['records'] if v['group'] == 'loaded' and v['index'] == i]
        check(row['stationary'] and row['proper_pose'] and row['direction'] == q['direction'] and row['theta_deg'] == q['theta_deg']
              and raw(x) == q['x_sha256'] == independent['coefficient_raw_sha256']
              and np.array_equal(d, np.zeros(2)) and np.array_equal(d, independent['finger_travel_mm'])
              and row['projected_amplitude_ratio'] == q['amplitude_ratio'] and row['total_potential_J'] == q['total_potential_J']
              and row['drive_torque_Nm'] == q['control_torque_Nm'] and row['fingers'][0]['outward_center_force_N'] == q['plus_force_N']
              and row['fingers'][1]['outward_center_force_N'] == q['minus_force_N'], 'Different actual fixed-finger material state')
        rows[name] = (x, d, row)
    return cycle, rows


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_multiple_source_tiles_4f20805d import evaluate_many
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different fixed-finger peak registration')
    plan=json.loads(a.plan.read_bytes())
    check(plan['source_rules']==dict(predictor='G3t256',final='G5t512',radial_blind='G3t512',angular_blind='G5t256',
            surface_levels=[[24,512],[48,256],[48,512]]),'Changed requested source rules')
    cycle,rows=parent_fields(plan,a.grid_dir/'native-parents')
    manifest_path=BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']
    check(digest(manifest_path)==json.loads(DEFAULT.read_bytes())['frozen_model_manifest_sha256'],'Changed original model')
    manifest=json.loads(manifest_path.read_bytes())
    for n,h in manifest['source_fields_sha256'].items():check(digest(a.cache/n)==h,'Different geometric coefficient '+n)
    receipt=dict(schema='q151-signed-thin-fixed-force-surface-peak-source-v1',producer_sha256=digest(__file__),
                 stage='signed parents',plan_sha256=a.plan_sha256,parents=plan['states'],states={})
    def flush():
        detailed=a.out/'thin_fixed_peak_result.json';save(detailed,receipt)
        small={k:v for k,v in receipt.items() if k not in ('primary_trace','signed_tile_evidence','actual_sources','direct_fine_fallback','last_field','terminal')}
        for k in ('last_field','terminal'):
            if k in receipt:small[k]={j:receipt[k][j] for j in ('file','state_sha256','x_sha256','d_sha256','rule')}
        if 'primary_trace' in receipt:
            tr=receipt['primary_trace'];small['correction_steps']=dict(mixed_optimized=tr['predictor_optimized'],
                    fine_optimized=tr['fine_optimized'],direction_events=len(tr['optimizations']))
        if 'signed_tile_evidence' in receipt:
            e=receipt['signed_tile_evidence'];small['tile_counts']={k:e[k] for k in ('restored_tiles','new_geometry_tiles','source_states','elapsed_seconds')}
        small['detailed_sha256']=digest(detailed)
        save(a.out/'thin_fixed_peak_summary.json',small)
    flush()
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Retained actual source tiles and accepted states are resumable')
    previous=None;restored_frame={}
    if a.resume_artifact_id:
        directory=a.grid_dir/'partial';directory.mkdir(exist_ok=True)
        pack=directory/(str(a.resume_artifact_id)+'.zip')
        if not pack.exists():
            subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(directory),str(a.resume_artifact_id)],check=True)
        check(digest(pack)==a.resume_zip_sha256,'Different partial solve ZIP')
        with ZipFile(pack) as z:
            previous=json.loads(z.read('thin_fixed_peak_summary.json'))
            check(previous['producer_sha256']==receipt['producer_sha256'] and previous['plan_sha256']==a.plan_sha256,
                  'Changed primary calculation on resume')
            if previous.get('reference_arrays'):
                from io import BytesIO
                import hashlib
                for n,v in previous['reference_arrays'].items():
                    data=z.read(v['path'])
                    check(hashlib.sha256(data).hexdigest()==v['npz_sha256'],'Different restored reference archive '+n)
                    with np.load(BytesIO(data),allow_pickle=False) as f:restored_frame[n]=f['values'].copy()
                    check(raw(restored_frame[n])==v['raw_sha256'] and list(restored_frame[n].shape)==v['shape'],'Different physical frame '+n)
            if 'native_source_tiles.npz' in z.namelist():
                (a.out/'native_source_tiles.npz').write_bytes(z.read('native_source_tiles.npz'))
            last=previous.get('last_field')
            if last:
                dst=a.out/last['file'];dst.parent.mkdir(exist_ok=True,parents=True)
                dst.write_bytes(z.read(last['file']))
                check(digest(dst)==last['state_sha256'],'Different last accepted state')
                previous_progress=z.read('progress.json');pointer=json.loads(previous_progress)
                check(all(pointer[k]==last[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule'))
                      and pointer['origin']==plan['states']['peak'],
                      'Different signed previous continuation link')
                (a.out/'progress.json').write_bytes(previous_progress)
            receipt['resumed_source']=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,
                      previous_stage=previous['stage'],last_state_sha256=last['state_sha256'] if last else None,
                      previous_detailed_sha256=previous['detailed_sha256'])
            flush()
    with tempfile.TemporaryDirectory(prefix='q151-thin-fixed-source-') as td:
        seen=[Path(n).stem for n in cycle['model_source_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,candidate,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        modules=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),seen)
        check(modules['actual_files_match_signed'],'Different actual coefficient sources')
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.K,p.M,p.nr,p.nt,p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness,p.gtol)==
              (plan['thickness_mm'],'fixed','free',12,8,16,128,48,1536,128.,1.,2.e-5) and p.h in (.2,.4),
              'Different fixed-finger or shell physics')
        geom=Q151Geometry.from_cache(a.cache)
        sh=FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir);sh._geom=geom
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
        ex=Experiment(sh,cp,p);A=ex.constraint_rows;W=ex.W;H0=sh.reference_stiffness()
        if restored_frame:
            check(set(restored_frame)=={'A','W','H0'},'Incomplete resumed coordinate frame')
            a0,w0,h0=(restored_frame[n] for n in ('A','W','H0'))
            delta=H0-h0
            check(a0.shape==A.shape and w0.shape==W.shape and h0.shape==H0.shape and
                  max(np.linalg.norm(A-a0,axis=1)/np.linalg.norm(a0,axis=1))<2.e-10 and
                  np.linalg.norm(delta)<2.e-8*np.linalg.norm(h0) and
                  np.linalg.norm(w0.T@delta@w0,2)<2.e-4*max(1.,np.linalg.norm(w0.T@h0@w0,2)),
                  'Rebuilt physical pose or natural metric differs from the saved frame')
            A,W,H0=a0,w0,h0;ex.constraint_rows=A;ex.W=W
        receipt['reference_arrays']=preserve_arrays(a.out,dict(A=A,W=W,H0=H0))
        check(W.shape==(627,621) and np.linalg.matrix_rank(W)==621 and
              np.allclose(cp.rest_centers,cycle['rest_centers_mm'],rtol=1.e-10,atol=1.e-9) and
              np.isclose(sh.natural_C,cycle['natural_projected_C_mm'],rtol=1.e-10,atol=1.e-10),'Wrong physical native frame')
        contract=dict(A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H0),
                 geometry=manifest['source_fields_sha256'],model=cycle['model_source_sha256'],
                 source=plan['original'],producer_sha256=receipt['producer_sha256'],K=12,M=8,
                 h_mm=p.h,contact=[p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness],gap=p.gap,end=p.end)
        import hashlib
        identity=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        receipt['frame']=dict(W_sha256=raw(W),A_sha256=raw(A),H0_sha256=contract['H0_sha256'],shell_allowed=621,
                   independent_finger_coordinates=0,complete_allowed=621,
                   provenance='Frame reconstructed from the signed original physical model and checked at the selected archived fields. No historical spectrum is transferred.')
        receipt['actual_sources']=modules;flush()
        controls={};native=ShellRule(None,'native16x128')
        for k,(x,d,row) in rows.items():
            ctr=LoadedControl(sh,ex,cp,W,p,np.deg2rad(row['theta_deg']),identity);controls[k]=ctr
            u,g=sh.energy_gradient(x);v=sh.strains(x)
            fields=dict(membrane_J=v['membrane_J'],bending_J=v['bending_J'],shell_J=v['total_J'],min_area_ratio=v['min_area_ratio'],
                 quadrature_strain_extrema={f+'_'+j:v[('mid' if f=='middle' else f)+'_'+j] for f in ('middle','exterior','interior') for j in ('min','max')})
            native.bind_signed(x,u,g,fields);_,gn,obs=ctr.read(native,x,d)
            check(len(gn)==621 and ctr.allowed(obs) and np.allclose(obs['finger_N'],[a['outward_center_force_N'] for a in row['fingers']],rtol=2.e-7,atol=2.e-7)
                  and np.array_equal(d,np.zeros(2)),'Native hand reaction, derivative or pose changed')
            for key in ('membrane_J','bending_J','contact_J','finger_J','total_potential_J','drive_torque_Nm'):
                check(np.isclose(obs[key],row[key],rtol=2.e-7,atol=2.e-9),'Native physical replay differs '+key)
            check(np.isclose(obs['amplitude_ratio'],row['projected_amplitude_ratio'],rtol=2.e-8,atol=2.e-9),'Different native two-component amplitude')
            receipt['states'][k]=dict(native=obs,original_native_gradient_inf=row['grad_inf_scaled'],native_fixed_finger_reactions_N=obs['finger_N'])
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.);budget=min(available,a.kernel_cache_mib)
        def rule(nt,cap,order,share):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                 a.grid_dir,share*budget,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,32,5,.66);mixed=rule(256,16,3,.34)
        try:
            tiles=a.out/'native_source_tiles.npz';restore=tiles if previous and tiles.exists() else None
            vals,stats=evaluate_many(high.stream,{k:x for k,(x,d,row) in rows.items()},contract,
                                     checkpoint=tiles,restore=restore,save_every=32)
            receipt['signed_tile_evidence']=stats
            source={}
            for k,(x,d,row) in rows.items():
                u,g,v=vals[k];high.bind_signed(x,u,g,v);read=controls[k].read(high,x,d);source[k]=read
                receipt['states'][k].update(same_field_G5=read[2],same_field_source_stationary=controls[k].allowed(read[2]),
                        complete_shell_gradient_inf=float(max(abs(read[1]))),fixed_finger_reactions_N=read[2]['finger_N'],
                        native_to_source=compare_values(receipt['states'][k]['native'],read[2]))
                # Preserve the exact source derivative for independent follow-up at each unchanged historical x.
                state_folder=a.out/'native_source_fields'/k
                state_folder.mkdir(exist_ok=True,parents=True)
                parent_arrays=preserve_arrays(state_folder,dict(x=x,d=d,shell_gradient=g))
                receipt['states'][k]['source_fields']=dict(directory=str(state_folder.relative_to(a.out)),arrays=parent_arrays,
                        shell_energy_Nmm=u,shell_fields=v)
            receipt['stage']='registered native fields measured on G5t512';flush()
            key='peak';x,d,row=rows[key];ctrl=controls[key];seed=source[key];origin=plan['states'][key]
            def keep(z,dd,obs):
                ptr=snapshot(a.out,z,dd,origin,contract,obs['source_rule'],obs)
                receipt['last_field']=ptr;flush()
                return ptr
            z,dd=x.copy(),d.copy();first=seed
            if previous and previous.get('last_field'):
                with np.load(a.out/previous['last_field']['file'],allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());z,dd=f['x'].copy(),f['d'].copy()
                    check(m['model_contract']==contract and m['origin']==origin and raw(z)==m['x_sha256'] and raw(dd)==m['d_sha256']
                          and z.shape==(627,) and dd.shape==(2,),'Different saved fixed-finger continuation')
                first=ctrl.read(high,z,dd)
            z,dd,tr=candidate(ctrl,mixed,high,z,dd,keep,guard,initial_fine=first);final=tr['final_fine']
            if final['total_potential_J']>seed[2]['total_potential_J']+2.e-11:
                events=[];z,dd,last=relax(ctrl,high,mixed,x,d,seed,keep,guard,events)
                receipt['direct_fine_fallback']=events;final=last[2]
            check(final['total_potential_J']<=seed[2]['total_potential_J']+2.e-11,'Relaxation raised the admissible source potential')
            ptr=keep(z,dd,final);receipt['final']=final;receipt['primary_trace']=tr
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
            receipt['native_to_corrected']=compare_values(receipt['states'][key]['native'],final)
            for name,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                probe=rule(nt,cap,order,0.)
                try:
                    trial=ctrl.read(probe,z,dd)[2]
                    receipt.setdefault('independent_source',{})[name]=dict(projected_inf=trial['projected_inf'],
                            stationary=ctrl.allowed(trial),physics=compare_values(trial,final))
                finally:probe.stream.close()
            ec,gc,gd,mo,details=cp.value(z,ctrl.theta,dd,p.penalty)
            fit=ex.iso.evaluate(z,ctrl.theta,details)
            receipt['indentation_and_shape']=dict(fit=fit,fingers=details['fingers'])
            gs=high(z)[1];gt=W.T@(gs+gc)
            check(abs(max(abs(gt))-final['projected_inf'])<1.e-9,'Wrong final fixed-finger shell derivative')
            arrays=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                        fixed_gap_travel=dd,projected_total=gt)
            receipt['terminal_arrays']=dict(files=preserve_arrays(a.out,arrays),x_sha256=raw(z),d_sha256=raw(dd))
            receipt['terminal']=ptr;flush()
            zfields=[('loaded',origin['index'],{'fingers':details['fingers']},z,dd)]
            levels={(nr,nt):read_level(sh,zfields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
            receipt['fine_peaks']=envelope(levels[48,512])
            receipt['fine_peak_axes']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                           angular=compare_envelopes(levels[48,256],levels[48,512]))
            receipt['current_peak_coordinates']=levels[48,512]['extrema']
            ctrl.refine_contact_switch=True
            spec,cal=ctrl.spectrum(high,z,dd,guard);check(spec['dimension']==621,'Incomplete fixed-finger spectrum')
            save(a.out/'thin_fixed_peak_spectrum.json',dict(spectrum=spec,material_calibration=cal))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'thin_fixed_peak_spectrum.json')
            receipt['spectrum_switch_refinement']=spec.get('same_discrete_field_refinement')
            receipt['stage']='complete';flush()
        finally:high.stream.close();mixed.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','out','grid-dir','plan'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=6500.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256')
    a=p.parse_args()
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256) or min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0:
        p.error('Invalid source or resume parameters')
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(type=type(err).__name__,message=str(err)[:500],
                 frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(err.__traceback__)[-6:]]))
        raise


if __name__=='__main__':sys.exit(main())
