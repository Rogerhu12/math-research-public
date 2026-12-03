"""Check two saved 0.8-mm compliant-finger fields on the source shell and correct the minimum-amplitude field."""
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


def parent_fields(plan,folder):
    receipt=BASE/plan['received_summary']
    check(digest(receipt)==plan['received_summary_sha256'],'Different measured source selection')
    received=json.loads(receipt.read_bytes());ext=received['sampled_whole_cycle_sensor_extrema']
    check(ext['min_true_two_component_amplitude_ratio'][0]==plan['states']['minimum_amplitude']['index']
          and ext['max_total_potential_J'][0]==plan['states']['maximum_energy']['index']
          and received['independent_whole_loaded_cycle_peaks']['surface_abs']['fine']['index']==plan['states']['maximum_energy']['index'],
          'The registered practical extrema belong to different material states')
    run,pack=archive(plan['original'],folder)
    with pack as z:
        cycle=json.loads(member(z,run,'cycle.json'));states=raw_arrays(z,run,'states.npz')
        audit=json.loads(gzip.decompress(member(z,run,'readback.json.gz')))
    check(cycle==json.loads(states['metadata'].item()) and states['x'].shape==(145,627) and states['d'].shape==(145,2)
          and audit['cycle_sha256']==run['outputs']['cycle.json']['sha256'] and audit['state_archive_sha256']==run['outputs']['states.npz']['sha256'],
          'Different native cycle, array or independent reader')
    rows={}
    for key,q in plan['states'].items():
        i=q['index'];row=cycle['states'][i];x=states['x'][i].copy();d=states['d'][i].copy()
        independent,=[v for v in audit['records'] if v['group']=='loaded' and v['index']==i]
        check(row['stationary'] and row['proper_pose'] and row['direction']=='increasing' and row['theta_deg']==q['theta_deg']
              and raw(x)==q['x_sha256']==independent['coefficient_raw_sha256'] and
              np.array_equal(d,q['finger_travel_mm']) and np.array_equal(d,independent['finger_travel_mm'])
              and row['projected_amplitude_ratio']==q['amplitude_ratio'] and row['total_potential_J']==q['total_potential_J'],
              'Wrong signed state, potential, amplitude or compliant finger travel')
        rows[key]=(x,d,row)
    return cycle,rows


def exchange_half_turn(rows,controls,source,high):
    """At both archived shell fields change only the specified angle and exchange the two spring coordinates."""
    from scipy.linalg import lstsq
    from contact_waist_4f20805d import SIGNS,rotate_z
    one,two='minimum_amplitude','maximum_energy'
    c1,c2=controls[one],controls[two]
    check(abs(abs(c1.theta-c2.theta)-np.pi)<1.e-12 and c1.stiffness==c2.stiffness==1.,
          'The archived case pair is not a half-turn with the same two elastic fingers')
    cp=c1.cp;zero=np.zeros(2)
    def centers(theta,d):
        c=cp.rest_centers.copy();c[:,1]+=SIGNS*d
        return c@rotate_z(np.eye(3),theta).T
    report=dict(rest_centers_mm=cp.rest_centers.tolist(),
           rest_center_half_turn_swap_error_mm=np.linalg.norm(centers(c1.theta,zero)-centers(c2.theta,zero)[::-1],axis=1).tolist(),
           case_finger_radius_mm=float(cp.radius),case_each_spring_N_per_mm=c1.stiffness,actual_fields={},
           scope='The two sphere controls are tested on each unchanged archived shell field with the original directional derivative and finger ordering.')
    for label,other in ((one,two),(two,one)):
        x,d,row=rows[label];control=controls[label];swapped=controls[other]
        base=source[label];_,gs,_=high(x)
        test=swapped.read(high,x,d[::-1].copy())
        _,gc,_,_,_=cp.value(x,control.theta,d,control.p.penalty)
        _,swgc,_,_,_=cp.value(x,swapped.theta,d[::-1],control.p.penalty)
        observed=base[2];virtual=test[2]
        gradient=np.r_[test[1][:-2],test[1][-2:][::-1]]-base[1]
        report['actual_fields'][label]=dict(original_index=row['index'],same_x_sha256=raw(x),
              from_theta_deg=row['theta_deg'],to_theta_deg=rows[other][2]['theta_deg'],
              finger_travel_mm=d.tolist(),swapped_finger_travel_mm=d[::-1].tolist(),
              moved_center_swap_error_mm=np.linalg.norm(centers(control.theta,d)-centers(swapped.theta,d[::-1])[::-1],axis=1).tolist(),
              total_energy_difference_J=virtual['total_potential_J']-observed['total_potential_J'],
              contact_energy_difference_J=virtual['contact_J']-observed['contact_J'],
              spring_energy_difference_J=virtual['finger_J']-observed['finger_J'],
              shell_source_gradient_reused=raw(gs),raw_shell_force_difference_inf=float(max(abs(swgc-gc))),
              allowed_623_derivative_difference_inf=float(max(abs(gradient))),
              allowed_623_derivative_difference_l2=float(np.linalg.norm(gradient)),
              swapped_net_finger_derivative_difference_N=gradient[-2:].tolist(),
              swapped_contact_force_difference_N=(np.asarray(virtual['finger_N'])[::-1]-observed['finger_N']).tolist(),
              swapped_contact_area_difference_mm2=(np.asarray(virtual['finger_area_mm2'])[::-1]-observed['finger_area_mm2']).tolist(),
              torque_difference_Nm=virtual['drive_torque_Nm']-observed['drive_torque_Nm'])
    x1,d1,_=rows[one];x2,d2,_=rows[two];delta=x1-x2
    W=c1.W;z,_,rank,_=lstsq(W,delta,lapack_driver='gelsy');jet=c1.shell.basis.apply(delta)
    check(rank==621,'Incomplete native chart in the original-history comparison')
    report['two_original_histories']=dict(indices=[rows[one][2]['index'],rows[two][2]['index']],
           original_x_sha256=[raw(x1),raw(x2)],identical_shell_coefficients=bool(np.array_equal(x1,x2)),
           original_d_sha256=[raw(d1),raw(d2)],identical_exchanged_travel=bool(np.array_equal(d1,d2[::-1])),
           coefficient_difference_l2=float(np.linalg.norm(delta)),allowed_shell_coordinate_difference_l2=float(np.linalg.norm(z)),
           allowed_reconstruction_error_l2=float(np.linalg.norm(W@z-delta)),exchanged_travel_difference_mm=(d1-d2[::-1]).tolist(),
           natural_Koiter_difference_Nmm=float(.5*delta@(c1.shell.reference_stiffness()@delta)),
           sampled_native_six_jet_max_vector_difference=np.max(np.linalg.norm(jet,axis=-1),axis=(1,2)).tolist(),
           jet_order=['X','Xq','Xu','Xqq','Xqu','Xuu'],jet_grid='original native 16x128',
           other_source_equilibria_solved=0,history_reused=False)
    return report


def run(a):
    from contact_resume_4f20805d import freeze
    from contact_multiple_source_tiles_4f20805d import evaluate_many
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different compliant-state registration')
    plan=json.loads(a.plan.read_bytes());cycle,rows=parent_fields(plan,a.grid_dir/'native-parents')
    manifest_path=BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']
    check(digest(manifest_path)==json.loads(DEFAULT.read_bytes())['frozen_model_manifest_sha256'],'Changed original model')
    manifest=json.loads(manifest_path.read_bytes())
    for n,h in manifest['source_fields_sha256'].items():check(digest(a.cache/n)==h,'Different geometric coefficient '+n)
    receipt=dict(schema='q151-actual-compliant-minimum-amplitude-source-v1',producer_sha256=digest(__file__),
                 stage='signed parents',plan_sha256=a.plan_sha256,parents=plan['states'],states={})
    def flush():
        detailed=a.out/'compliant_source_result.json';save(detailed,receipt)
        small={k:v for k,v in receipt.items() if k not in ('primary_trace','signed_tile_evidence','actual_sources','direct_fine_fallback','last_field','terminal')}
        for k in ('last_field','terminal'):
            if k in receipt:small[k]={j:receipt[k][j] for j in ('file','state_sha256','x_sha256','d_sha256','rule')}
        if 'primary_trace' in receipt:
            tr=receipt['primary_trace'];small['correction_steps']=dict(mixed_optimized=tr['predictor_optimized'],
                    fine_optimized=tr['fine_optimized'],direction_events=len(tr['optimizations']))
        if 'signed_tile_evidence' in receipt:
            e=receipt['signed_tile_evidence'];small['tile_counts']={k:e[k] for k in ('restored_tiles','new_geometry_tiles','source_states','elapsed_seconds')}
        small['detailed_sha256']=digest(detailed)
        save(a.out/'compliant_source_summary.json',small)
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
            previous=json.loads(z.read('compliant_source_summary.json'))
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
                      and pointer['origin']==plan['states']['minimum_amplitude'],
                      'Different signed previous continuation link')
                (a.out/'progress.json').write_bytes(previous_progress)
            receipt['resumed_source']=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,
                      previous_stage=previous['stage'],last_state_sha256=last['state_sha256'] if last else None,
                      previous_detailed_sha256=previous['detailed_sha256'])
            flush()
    with tempfile.TemporaryDirectory(prefix='q151-compliant-source-') as td:
        seen=[Path(n).stem for n in cycle['model_source_sha256'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule,candidate,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        def compare_soft(a,b):
            result=compare_values(a,b)
            quantities=[('finger_J',a['finger_J'],b['finger_J'])]
            for i in range(2):
                quantities.append((f'finger_travel_mm_{i}',a['finger_travel_mm'][i],b['finger_travel_mm'][i]))
            for name,co,fi in quantities:
                delta=abs(co-fi)
                result[name]=dict(coarse=co,fine=fi,absolute=delta,relative_to_fine=delta/abs(fi) if fi else None)
            return result
        modules=loaded_sources(frozen,cycle['model_source_sha256'],(FreeShell,Contact,Experiment,Q151Geometry),seen)
        check(modules['actual_files_match_signed'],'Different actual coefficient sources')
        p=argparse.Namespace(**cycle['parameters'])
        check((p.h,p.gap,p.end,p.K,p.M,p.nr,p.nt,p.contact_radial,p.contact_angular,p.penalty,p.finger_stiffness,p.gtol)==
              (.8,'compliant','free',12,8,16,128,48,1536,128.,1.,2.e-5),'Different finger or shell physics')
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
                   independent_finger_coordinates=2,complete_allowed=623,
                   provenance='Frame reconstructed from the signed original physical model and checked at both archived fields. No historical spectrum is transferred.')
        receipt['actual_sources']=modules;flush()
        controls={};native=ShellRule(None,'native16x128')
        for k,(x,d,row) in rows.items():
            ctr=LoadedControl(sh,ex,cp,W,p,np.deg2rad(row['theta_deg']),identity);controls[k]=ctr
            u,g=sh.energy_gradient(x);v=sh.strains(x)
            fields=dict(membrane_J=v['membrane_J'],bending_J=v['bending_J'],shell_J=v['total_J'],min_area_ratio=v['min_area_ratio'],
                 quadrature_strain_extrema={f+'_'+j:v[('mid' if f=='middle' else f)+'_'+j] for f in ('middle','exterior','interior') for j in ('min','max')})
            native.bind_signed(x,u,g,fields);_,gn,obs=ctr.read(native,x,d)
            check(len(gn)==623 and ctr.allowed(obs) and np.allclose(obs['finger_N'],[a['outward_center_force_N'] for a in row['fingers']],rtol=2.e-7,atol=2.e-7)
                  and max(abs(gn[-2:]))<=p.gtol,'Native physical spring, shell derivative or pose changed')
            for key in ('membrane_J','bending_J','contact_J','finger_J','total_potential_J','drive_torque_Nm'):
                check(np.isclose(obs[key],row[key],rtol=2.e-7,atol=2.e-9),'Native physical replay differs '+key)
            check(np.isclose(obs['amplitude_ratio'],row['projected_amplitude_ratio'],rtol=2.e-8,atol=2.e-9),'Different native two-component amplitude')
            receipt['states'][k]=dict(native=obs,original_native_gradient_inf=row['grad_inf_scaled'],native_net_finger_residual_N=gn[-2:].tolist())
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
                        complete_shell_gradient_inf=float(max(abs(read[1][:-2]))),finger_gradient_N=read[1][-2:].tolist(),
                        native_to_source=compare_soft(receipt['states'][k]['native'],read[2]))
            receipt['stage']='two genuine archived fields measured';flush()
            try:
                receipt['half_turn_and_exchanged_fingers']=exchange_half_turn(rows,controls,source,high)
            except Exception as exc:
                receipt['half_turn_and_exchanged_fingers']=dict(completed=False,error=type(exc).__name__,
                        message=str(exc)[:350],history_reused=False)
            flush()
            key='minimum_amplitude';x,d,row=rows[key];ctrl=controls[key];seed=source[key];origin=plan['states'][key]
            def keep(z,dd,obs):
                ptr=snapshot(a.out,z,dd,origin,contract,obs['source_rule'],obs)
                receipt['last_field']=ptr;flush()
                return ptr
            z,dd=x.copy(),d.copy();first=seed
            if previous and previous.get('last_field'):
                with np.load(a.out/previous['last_field']['file'],allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());z,dd=f['x'].copy(),f['d'].copy()
                    check(m['model_contract']==contract and m['origin']==origin and raw(z)==m['x_sha256'] and raw(dd)==m['d_sha256']
                          and z.shape==(627,) and dd.shape==(2,),'Different saved compliant continuation')
                first=ctrl.read(high,z,dd)
            z,dd,tr=candidate(ctrl,mixed,high,z,dd,keep,guard,initial_fine=first);final=tr['final_fine']
            if final['total_potential_J']>seed[2]['total_potential_J']+2.e-11:
                events=[];z,dd,last=relax(ctrl,high,mixed,x,d,seed,keep,guard,events)
                receipt['direct_fine_fallback']=events;final=last[2]
            check(final['total_potential_J']<=seed[2]['total_potential_J']+2.e-11,'Relaxation raised the admissible source potential')
            ptr=keep(z,dd,final);receipt['final']=final;receipt['primary_trace']=tr
            if not ctrl.allowed(final):
                receipt['stage']='unresolved source stationarity';flush();return 2
            receipt['native_to_corrected']=compare_soft(receipt['states'][key]['native'],final)
            for name,nt,cap,order in [('g3t512',512,16,3),('g5t256',256,32,5)]:
                probe=rule(nt,cap,order,0.)
                try:
                    trial=ctrl.read(probe,z,dd)[2]
                    receipt.setdefault('independent_source',{})[name]=dict(projected_inf=trial['projected_inf'],
                            stationary=ctrl.allowed(trial),physics=compare_soft(trial,final))
                finally:probe.stream.close()
            ec,gc,gd,mo,details=cp.value(z,ctrl.theta,dd,p.penalty)
            fit=ex.iso.evaluate(z,ctrl.theta,details)
            receipt['indentation_and_shape']=dict(fit=fit,fingers=details['fingers'])
            gs=high(z)[1];gt=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*dd]
            check(abs(max(abs(gt))-final['projected_inf'])<1.e-9,'Wrong final shell/finger derivative')
            arrays=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                        spring_gradient=p.finger_stiffness*dd,projected_total=gt)
            receipt['terminal_arrays']=dict(files=preserve_arrays(a.out,arrays),x_sha256=raw(z),d_sha256=raw(dd))
            receipt['terminal']=ptr;flush()
            zfields=[('loaded',origin['index'],{'fingers':details['fingers']},z,dd)]
            levels={(nr,nt):read_level(sh,zfields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
            receipt['fine_peaks']=envelope(levels[48,512])
            receipt['fine_peak_axes']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                           angular=compare_envelopes(levels[48,256],levels[48,512]))
            receipt['current_peak_coordinates']=levels[48,512]['extrema']
            spec,cal=ctrl.spectrum(high,z,dd,guard);check(spec['dimension']==623,'Incomplete compliant spectrum')
            save(a.out/'compliant_spectrum.json',dict(spectrum=spec,material_calibration=cal))
            receipt['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
            receipt['spectrum_sha256']=digest(a.out/'compliant_spectrum.json')
            receipt['stage']='complete';flush()
        finally:high.stream.close();mixed.stream.close()
    return 0


def read_K24_pair(a):
    """Read the two actual K24 fields once, with a separate output and time budget."""
    dest=a.out/'two_K24_fields';dest.mkdir(exist_ok=True,parents=True)
    start=time.monotonic();status=dict(new_equilibria=0)
    try:
        worker=BASE/'scripts/contact_F15_K24_signed_pair_fields_4f20805d.py';plan=BASE/'parameters/contact_F15_K24_signed_pair_fields_4f20805d.json'
        check(digest(worker)=='7518d3857ae3ffbabd220a70644775a1be7821f0275ff4c3af1e787ca8978c24' and
              digest(plan)=='5026134f2dd14ada613a090af841b20b4d71251608099e4e4a7cc4a3fa921b2a','Different independent field-comparison source')
        proc=subprocess.run([sys.executable,str(worker),'--cache',str(a.cache),'--grid-dir',str(a.grid_dir/'K24-pair'),
                '--out',str(dest),'--plan',str(plan),'--plan-sha256',digest(plan),'--minutes','14','--tile-rings','4'],
                timeout=900,check=False)
        status.update(exit_code=proc.returncode,completed=proc.returncode==0)
    except Exception as exc:
        status.update(completed=False,error=type(exc).__name__,message=str(exc)[:350])
    status['seconds']=time.monotonic()-start
    try:save(dest/'independent_stage.json',status)
    except OSError as exc:print('K24 auxiliary receipt could not be written:',type(exc).__name__,flush=True)


def read_H080_sync_archive(a):
    """Reduce the independent native 0.8-mm synchronous artifact in its own directory."""
    dest=a.out/'held_h080cs';dest.mkdir(exist_ok=True,parents=True)
    grid=a.grid_dir/'received-H080-sync';grid.mkdir(exist_ok=True,parents=True)
    worker=BASE/'scripts/contact_held_physical_readback_received_4f20805d.py'
    plan=BASE/'parameters/contact_h080_compliant_sync_independent_archive_4f20805d.json'
    start=time.monotonic();status=dict(new_equilibria=0,original_artifact_id=15734418475)
    try:
        check(digest(worker)=='e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb' and
              digest(plan)=='63f1adf331f4b75f161325f6ee6e39c0962e0aa86ecf963c3f411fbb7b8d2694','Different signed native 0.8-mm synchronous reader')
        proc=subprocess.run([sys.executable,str(worker),'--out',str(dest),'--grid-dir',str(grid),'--plan',str(plan),
                 '--plan-sha256',digest(plan),'--include-original-compact'],check=False,timeout=600)
        status.update(exit_code=proc.returncode,completed=proc.returncode==0)
    except Exception as exc:
        status.update(completed=False,error=type(exc).__name__,message=str(exc)[:350])
    status['seconds']=time.monotonic()-start
    save(dest/'independent_stage.json',status)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','out','grid-dir','plan'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=6500.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256')
    p.add_argument('--read-two-K24-fields',action='store_true')
    p.add_argument('--read-H080-compliant-sync-archive',dest='read_sync_archive',action='store_true')
    a=p.parse_args()
    if bool(a.resume_artifact_id)!=bool(a.resume_zip_sha256) or min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0:
        p.error('Invalid source or resume parameters')
    try:return run(a)
    except Exception as err:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(type=type(err).__name__,message=str(err)[:500],
                 frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(err.__traceback__)[-6:]]))
        raise
    finally:
        stages=[]
        if a.read_two_K24_fields:stages.append(read_K24_pair)
        if a.read_sync_archive:stages.append(read_H080_sync_archive)
        if stages:
            try:
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(max_workers=len(stages)) as pool:
                    pending=[(stage.__name__,pool.submit(stage,a)) for stage in stages]
                    for name,future in pending:
                        try:future.result()
                        except Exception as exc:print(name,type(exc).__name__,str(exc)[:200],flush=True)
            except Exception as exc:print('Independent archive stages:',type(exc).__name__,str(exc)[:200],flush=True)


if __name__=='__main__':sys.exit(main())
