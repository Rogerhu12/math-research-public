"""Correct a measured two-spring state on the finer finger-pad quadrature at fixed shell space."""
import argparse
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

for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[variable]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays
from contact_source_higher_angular_terminal_4f20805d import endpoint


def parent(plan,folder):
    q=plan['anchor'];original=plan['original']
    run,pack=archive(original,folder)
    with pack as src:
        native=json.loads(member(src,run,'cycle.json'))
    signed=endpoint(q,native,dict(source=original),folder)
    run,pack=archive(q,folder)
    with pack as src:
        pad=json.loads(member(src,run,'moving_pad/same_field.json'))
        check(run['outputs']['moving_pad/same_field.json']['sha256']==plan['pad_same_field_sha256']
              and pad['x_sha256']==raw(signed['x']) and pad['d_sha256']==raw(signed['d'])
              and pad['W_sha256']==raw(signed['frame']['W']) and pad['original_shell_gradient_sha256']==raw(signed['frame']['shell_gradient'])
              and pad['signed_projected_total_sha256']==raw(signed['frame']['projected_total']),'Different source of the pad variation')
        fields={}
        for key,n,signature in [('contact_gradient',len(signed['x']),'initial_pad_shell_gradient_sha256'),
                                ('contact_travel_gradient',2,'initial_pad_travel_gradient_sha256'),
                                ('projected_total',len(signed['frame']['projected_total']),'initial_projected_sha256')]:
            spec=pad['fine_arrays'][key];name='moving_pad/'+spec['path']
            v=raw_arrays(src,run,name)['values']
            check(v.shape==(n,) and raw(v)==spec['raw_sha256']==plan[signature]
                  and run['outputs'][name]['sha256']==spec['npz_sha256'],'Wrong fine pad derivative '+key)
            fields[key]=v
    return signed,pad,fields


def partial_state(a,contract,origin):
    if a.resume_artifact_id is None:
        return None
    folder=a.grid_dir/'pad-partial';folder.mkdir(exist_ok=True)
    path=folder/(str(a.resume_artifact_id)+'.zip')
    if not path.is_file():
        collector=BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'
        subprocess.run([sys.executable,str(collector),'--out',str(folder),str(a.resume_artifact_id)],check=True)
    check(digest(path)==a.resume_zip_sha256,'Different partial archive')
    with ZipFile(path) as z:
        data=z.read('states/'+a.resume_sha256+'.npz')
    check(sha256(data).hexdigest()==a.resume_sha256,'Different retained state')
    with np.load(BytesIO(data),allow_pickle=False) as vals:
        x,d=vals['x'].copy(),vals['d'].copy();meta=json.loads(vals['metadata'].item())
    check(meta['origin']==origin and meta['model_contract']==contract and meta['rule'] in ('g3t256','g5t512')
          and x.shape==(1815,) and d.shape==(2,) and raw(x)==meta['x_sha256'] and raw(d)==meta['d_sha256'],
          'Partial is outside this registered pad model')
    return x,d


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different parent plan');plan=json.loads(a.plan.read_bytes());q=plan['anchor']
    check(digest(endpoint.__code__.co_filename)==plan['loader_sha256'],'Different measured-state loader')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    signed,pad,fine_grad=parent(plan,a.grid_dir/'signed-pad-parents')
    x,d=signed['x'],signed['d'];frame=signed['frame'];old=signed['final']
    W,A,H=frame['W'],frame['A'],frame['H0'];phys=signed['physics'];theta=np.deg2rad(q['theta_deg'])
    p=argparse.Namespace(**phys['parameters'])
    check((p.gap,p.end,p.finger_stiffness,p.nr,p.nt,p.K,p.M,p.penalty,p.radius,p.gtol)==
          ('compliant','free',1.,16,128,12,8,128.,10.,2.e-5) and x.shape==(1815,) and W.shape==(1815,1809)
          and [p.contact_radial,p.contact_angular]==plan['original_pad']==[48,1536] and plan['target_pad']==[96,3072]
          and signed['control']['K']==24 and signed['control']['M']==12 and q['h_mm']==p.h==.8 and q['index']==54 and q['theta_deg']==270. and signed['control']['penalty']==p.penalty,
          'Unexpected shell, gauge, finger or contact rule')
    check(signed['material_assembly']=='shoulder-moment' and signed['shoulder_moment_sha256']==plan['material_moment_sha256'],
          'Expected the source-calibrated signed shoulder operator')
    check(pad['rules']['fine']['full_projected_inf']==plan['fine_quadrature_projected_inf'] and
          np.isclose(np.max(abs(fine_grad['projected_total'])),plan['fine_quadrature_projected_inf'],rtol=2.e-10,atol=1.e-12)
          and pad['rules']['fine']['stationary_at_this_field']==(plan['fine_quadrature_projected_inf']<=p.gtol),
          'Wrong fine-rule residual at the parent')
    cfg=json.loads(DEFAULT.read_bytes());path=BASE/cfg['frozen_model_manifest']
    check(digest(path)==cfg['frozen_model_manifest_sha256'],'Different natural material definition')
    manifest=json.loads(path.read_bytes());check(manifest['source_fields_sha256']==phys['geometry'],'Different material source')
    for name,sha in phys['geometry'].items():check(digest(a.cache/name)==sha,'Different material '+name)
    cutoff=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=cutoff:raise TimeoutError('Last signed accepted physical field is resumable')
    result=dict(schema='q151-held-soft-finer-pad-at-fixed-K24-M12-and-two-travels-v1',stage='signed parent',
                producer_sha256=digest(__file__),parent=q,plan_sha256=a.plan_sha256,old_spectrum=signed['original_spectrum'],
                old=old,original_pad=plan['original_pad'],target_pad=plan['target_pad'],timing_seconds={},
                frame={key:raw(frame[key]) for key in ('A','W','H0')},complete_dimension=1811)
    outer_guard=None
    def flush():
        if outer_guard is not None:result['native_outer_band_guard']=outer_guard.record()
        save(a.out/'fine_pad_result.json',result)
        summary={key:value for key,value in result.items() if key not in ('trace','fallback','spectrum','source_modules')}
        summary['detailed_sha256']=digest(a.out/'fine_pad_result.json');save(a.out/'fine_pad_summary.json',summary)
    flush()
    from contact_resume_4f20805d import freeze
    with tempfile.TemporaryDirectory(prefix='q151-actual-moving-pad-') as tmp:
        before=[Path(n).stem for n in phys['model'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
        from contact_held_grid_from_terminal_4f20805d import read_rule,difference,finger_quantities
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['material_moment_sha256'],
              'Different calibrated fine shell tangent')
        result['source_modules']=loaded_sources(frozen,phys['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)
        check(result['source_modules']['actual_files_match_signed'],'Different loaded physical code')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,p.nr,p.nt,24,12,p.h,grid_dir=a.grid_dir)
        sh._geom=geom;sh._reference=H;ex=Experiment(sh,None,p)
        row_error=np.linalg.norm(ex.constraint_rows-A,axis=1)/np.linalg.norm(A,axis=1)
        check(np.max(row_error)<2.e-10 and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,'Different pose constraint')
        ex.W=ex.Wrel=W;ex.constraint_rows=A
        p.contact_radial,p.contact_angular=plan['target_pad']
        cp,gc0,gd0,initial_pad=read_rule(sh,ex.iso,x,d,theta,p,p.contact_radial,p.contact_angular)
        predicted=np.r_[W.T@(frame['shell_gradient']+gc0),gd0+p.finger_stiffness*d]
        def vector_check(actual, expected):
            delta=actual-expected
            j=int(np.argmax(np.abs(delta)))
            return dict(matches=bool(np.allclose(actual,expected,rtol=2.e-7,atol=2.e-9)),
                        actual_sha256=raw(actual),signed_sha256=raw(expected),length=int(actual.size),
                        max_abs_difference=float(abs(delta[j])),index_of_max=j,
                        actual_at_max=float(actual[j]),signed_at_max=float(expected[j]),
                        norm_difference=float(np.linalg.norm(delta)),reference_norm=float(np.linalg.norm(expected)))
        fine_info=pad['rules']['fine']
        current_centers=np.asarray(initial_pad['rest_centers'])
        old_centers=np.asarray(fine_info['rest_centers'])
        centers=dict(matches=bool(np.allclose(current_centers,old_centers,rtol=0,atol=1.e-12)),
                     actual=current_centers.tolist(),signed=old_centers.tolist(),
                     max_abs_difference=float(np.max(abs(current_centers-old_centers))))
        weights=dict(matches=initial_pad['material_band_weights']==fine_info['material_band_weights'],
                     current=initial_pad['material_band_weights'],signed=fine_info['material_band_weights'],
                     current_area_mm2=initial_pad['reference_material_area_mm2'],
                     signed_area_mm2=fine_info['reference_material_area_mm2'])
        pieces=dict(contact_shell=vector_check(gc0,fine_grad['contact_gradient']),
                    contact_travel=vector_check(gd0,fine_grad['contact_travel_gradient']),
                    full_projected=vector_check(predicted,fine_grad['projected_total']),
                    centers=centers,reference_weight_hashes=weights)
        replay=dict(raw_checks=pieces,
                    failed=[key for key,item in pieces.items() if not item['matches']],
                    original_pad_read_sha256=plan['pad_same_field_sha256'],
                    current_actual=initial_pad['quantities'],signed_actual=fine_info['quantities'],
                    current_active_counts=initial_pad['active_node_counts'],signed_active_counts=fine_info['active_node_counts'],
                    material_source=phys['geometry'],model_source=result['source_modules'])
        raw_failed=list(replay['failed'])
        if raw_failed==['reference_weight_hashes'] and 'inactive_native_band' in plan:
            from contact_inactive_native_band_4f20805d import install
            limit=plan['inactive_native_band']
            check(digest(install.__code__.co_filename)==limit['implementation_sha256'],'Different geometric separation check')
            check(replay['current_active_counts']==replay['signed_active_counts'] and
                  np.isclose(weights['current_area_mm2'],weights['signed_area_mm2'],rtol=2.e-12,atol=1.e-10),'Pad areas or active counts differ')
            outer_guard=install(cp,limit['current_native_weight_sha256'],limit['signed_native_weight_sha256'],
                                weights['current'],weights['signed'],raw,lambda issue:save(a.out/'outer_band_guard_failure.json',issue))
            guarded_e,guarded_g,guarded_d,guarded_m,guarded_stats=cp.value(x,theta,d,p.penalty)
            check(outer_guard.calls>0 and np.allclose(guarded_g,gc0,rtol=1.e-12,atol=1.e-12)
                  and np.allclose(guarded_d,gd0,rtol=1.e-12,atol=1.e-12)
                  and np.isclose(guarded_e/1000.,initial_pad['quantities']['contact_J'],rtol=1.e-12,atol=1.e-12)
                  and [f['active_nodes'] for f in guarded_stats['fingers']]==replay['signed_active_counts'],
                  'Guarded band or initial contact field changed the physical response')
            replay['effective_failed']=[]
            replay['inactive_native_band']=outer_guard.record()
            replay['same_weight_bytes']=False
        else:
            replay['effective_failed']=raw_failed
            replay['same_weight_bytes']=not raw_failed
        save(a.out/'pad_replay_components.json',replay)
        result['pad_gradient_replay']=dict(registered_sha256=digest(a.out/'pad_replay_components.json'),failed=replay['failed'],effective_failed=replay['effective_failed'],same_weight_bytes=replay['same_weight_bytes'])
        flush()
        check(not replay['effective_failed'],'Signed fine-pad replay failed: '+', '.join(replay['effective_failed']))
        contract=dict(parent_contract=signed['contract'],source_parent_sha256=q['summary_sha256'],K=24,M=12,h_mm=p.h,
                      theta_deg=q['theta_deg'],source_rule='g5t512',gap=p.gap,end=p.end,finger_stiffness=p.finger_stiffness,
                      contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,
                      A_sha256=raw(A),W_sha256=raw(W),producer_sha256=digest(__file__),axis='finger-pad quadrature')
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(sh,ex,cp,W,p,theta,identity)
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,fraction):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                 a.grid_dir,budget*fraction,a.tile_rings,guard)
            return ShellRule(stream,f'g{order}t{nt}')
        high=rule(512,5,32,.66);mixed=rule(256,3,16,.34)
        def keep(z,travel,obs):
            ptr=snapshot(a.out,z,travel,q,contract,obs['source_rule'],obs)
            result['last_field']={key:ptr[key] for key in ('file','state_sha256','x_sha256','d_sha256','rule')}
            flush()
            return ptr
        def compare(left,right):
            table=compare_values(left,right)
            for key,a0,b in [('finger_J',left['finger_J'],right['finger_J']),
                             ('plus_travel_mm',left['finger_travel_mm'][0],right['finger_travel_mm'][0]),
                             ('minus_travel_mm',left['finger_travel_mm'][1],right['finger_travel_mm'][1])]:
                delta=abs(a0-b)
                table[key]=dict(coarse=a0,fine=b,absolute=delta,relative_to_fine=delta/abs(b) if b else None)
            return table
        try:
            details={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
            high.bind_signed(x,old['shell_J']*1000.,frame['shell_gradient'],details)
            first=ctrl.read(high,x,d)
            check(high.traversals==0 and np.allclose(first[1],predicted,rtol=2.e-7,atol=2.e-9) and
                  abs(first[2]['total_potential_J']-pad['rules']['fine']['quantities']['total_J'])<=2.e-11,'Parent source reuse differs')
            result['initial']=dict(fine=first[2],measured_parent_inf=old['projected_inf'],
                 shell_source_traversals=high.traversals,direct_replay_gradient_abs_inf=float(np.max(abs(first[1]-fine_grad['projected_total']))))
            z,travel=x.copy(),d.copy();warm=partial_state(a,contract,q)
            test=first
            if warm is not None:
                z,travel=warm;test=ctrl.read(high,z,travel)
                result['resume_source']=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,state_sha256=a.resume_sha256)
            flush();start=time.monotonic()
            z,travel,trace=candidate(ctrl,mixed,high,z,travel,keep,guard,initial_fine=test);final=trace['final_fine']
            if final['total_potential_J']>first[2]['total_potential_J']+2.e-11:
                fallback=[];z,travel,ev=relax(ctrl,high,mixed,x,d,first,keep,guard,fallback);final=ev[2];result['fallback']=fallback
            check(final['total_potential_J']<=first[2]['total_potential_J']+2.e-11,'Finer-pad relaxation increased the same-operator energy')
            result['trace']=trace;result['final']=final;result['timing_seconds']['relaxation']=time.monotonic()-start
            last=keep(z,travel,final);dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Endpoint bytes differ')
            result['endpoint']=str(dest.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                result['stage']='unresolved source stationarity';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];full=np.r_[W.T@(gs+gc),gd+p.finger_stiffness*travel]
            check(len(full)==1811 and np.isclose(max(abs(full)),final['projected_inf'],atol=2.e-9,rtol=2.e-7),'Terminal gradient mismatch')
            result['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                    spring_gradient=p.finger_stiffness*travel,projected_total=full))
            result['frame_parent']=dict(artifact=q['artifact_id'],zip_sha256=q['zip_sha256'],summary_sha256=q['summary_sha256'],
                                        retained_full_allowed=1811,A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H))
            result['quantities_adjacent']=compare(old,final);result['hand']=dict(fingers=stats['fingers'],fit=fit)
            now=finger_quantities(stats,mo,ec)
            oldpad=pad['rules']['coarse']['quantities']
            result['hand_adjacent']=difference({k:oldpad[k] for k in now},now)
            result['spring_force_balance_N']=full[-2:].tolist()
            result['twice_penalty_same_field']=dict(penalty=2*p.penalty,full_projected_inf=float(max(abs(np.r_[W.T@(gs+2*gc),2*gd+p.finger_stiffness*travel]))))
            result['source_axes']={}
            for label,nt,order,cap in [('g3t512',512,3,16),('g5t256',256,5,32)]:
                other=rule(nt,order,cap,0.)
                try:
                    v=ctrl.read(other,z,travel)[2]
                    result['source_axes'][label]=dict(projected_inf=v['projected_inf'],stationary=ctrl.allowed(v),physics=compare(v,final))
                finally:other.stream.close()
            start=time.monotonic();fields=[('loaded',q['index'],{'fingers':stats['fingers']},z,travel)]
            if raw(z)==raw(x):
                known=signed['signed_read'];peaks=known['fine_envelope']
                result['peak_coordinates']=known['peak_coordinates'];result['face_sampling']=known['face_sampling']
            else:
                levels={(nr,nt):read_level(sh,fields,nr,nt)[0] for nr,nt in ((24,512),(48,256),(48,512))}
                peaks=envelope(levels[48,512]);result['peak_coordinates']=levels[48,512]['extrema']
                result['face_sampling']=dict(radial=compare_envelopes(levels[24,512],levels[48,512]),
                                             angular=compare_envelopes(levels[48,256],levels[48,512]))
            result['face_adjacent']=difference(signed['signed_read']['fine_envelope'],peaks)
            result['timing_seconds']['face_peaks']=time.monotonic()-start
            events=[]
            def record(event):
                events.append(event)
                dest=a.out/'shoulder_moment_actual.json'
                save(dest,dict(implementation_sha256=plan['material_moment_sha256'],x_sha256=raw(z),W_sha256=raw(W),source_rule=high.name,events=events))
                result['shoulder_moment_actual_sha256']=digest(dest);flush()
            high.stream=ShoulderMomentTangent(high.stream,record)
            result['stage']='stationary fine-pad field';flush();start=time.monotonic()
            spec,calibration=ctrl.spectrum(high,z,travel,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==1811,'Wrong two-spring terminal spectrum')
            save(a.out/'current_soft_spectrum.json',dict(spectrum=spec,material_calibration=calibration))
            result['spectrum_head']={key:spec[key] for key in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            if 'same_discrete_field_refinement' in spec:result['spectrum_refinement']=spec['same_discrete_field_refinement']
            result['spectrum_sha256']=digest(a.out/'current_soft_spectrum.json')
            result['timing_seconds']['full_spectrum']=time.monotonic()-start
            result['stage']='complete';flush();return 0
        finally:
            high.stream.close();mixed.stream.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--kernel-cache-mib',type=float,default=6500.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--resume-artifact-id',type=int);parser.add_argument('--resume-zip-sha256');parser.add_argument('--resume-sha256')
    a=parser.parse_args();keys=(a.resume_artifact_id,a.resume_zip_sha256,a.resume_sha256)
    if any(keys) and not all(keys):parser.error('Expected the complete partial-state identity')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure.json',dict(error=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-6000:]));raise


if __name__=='__main__':
    raise SystemExit(main())
