"""Re-equilibrate the measured returning 310 degree fixed/synchronous K24/M12 field on its same physical pads with doubled penalty."""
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
from contact_H080_fixed_sync_measured_fine_pad_parent_4f20805d import measured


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
    check(digest(measured.__code__.co_filename)==plan['loader_sha256'],'Different actual finer-pad source loader')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    signed=measured(q,a.grid_dir/'signed-penalty-parent')
    x,d=signed['x'],signed['d'];frame=signed['frame'];old=signed['final']
    W,A,H=frame['W'],frame['A'],frame['H0'];phys=signed['physics'];theta=np.deg2rad(q['theta_deg'])
    p=argparse.Namespace(**phys['parameters'])
    check((p.gap,p.end,p.finger_stiffness,p.nr,p.nt,p.K,p.M,p.penalty,p.radius,p.gtol)==
          ('fixed','sync',1.,16,128,12,8,128.,10.,2.e-5) and x.shape==(1815,) and W.shape==(1815,1808)
          and [p.contact_radial,p.contact_angular]==[48,1536] and [signed['control']['radial'],signed['control']['angular']]==plan['fixed_pad']==[96,3072] and plan['penalties']==[128.,256.]
          and signed['control']['K']==24 and signed['control']['M']==12 and q['h_mm']==p.h and q['direction']=='decreasing' and (q['h_mm'],q['index'],q['theta_deg'])==(.8,82,310.) and signed['control']['penalty']==p.penalty and np.array_equal(d,np.zeros(2)) and signed['signed_read']['grid']==plan['matched_face_grid'] and plan['matched_face_grid'] in ([48,512],[96,512]),
          'Unexpected shell, gauge, finger or contact rule')
    cfg=json.loads(DEFAULT.read_bytes());path=BASE/cfg['frozen_model_manifest']
    check(digest(path)==cfg['frozen_model_manifest_sha256'],'Different natural material definition')
    manifest=json.loads(path.read_bytes());check(manifest['source_fields_sha256']==phys['geometry'],'Different material source')
    for name,sha in phys['geometry'].items():check(digest(a.cache/name)==sha,'Different material '+name)
    cutoff=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=cutoff:raise TimeoutError('Last signed accepted physical field is resumable')
    result=dict(schema='q151-held-080-fixed-sync-K24-M12-penalty-axis-v1',stage='signed parent',
                producer_sha256=digest(__file__),parent=q,plan_sha256=a.plan_sha256,old_spectrum=signed['original_spectrum'],
                old=old,fixed_pad=plan['fixed_pad'],penalties=plan['penalties'],timing_seconds={},
                frame={key:raw(frame[key]) for key in ('A','W','H0')},complete_dimension=1808)
    def flush():
        save(a.out/'penalty_result.json',result)
        summary={key:value for key,value in result.items() if key not in ('trace','fallback','spectrum','source_modules')}
        summary['detailed_sha256']=digest(a.out/'penalty_result.json');save(a.out/'penalty_summary.json',summary)
    flush()
    from contact_resume_4f20805d import freeze
    with tempfile.TemporaryDirectory(prefix='q151-measured-fixed-gap-pad-') as tmp:
        before=[Path(n).stem for n in phys['model'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(tmp),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,candidate,relax
        from contact_held_grid_from_terminal_4f20805d import compare_rules,difference,finger_quantities
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(digest(ShoulderMomentTangent.tangent.__code__.co_filename)==plan['material_moment_sha256'],
              'Different calibrated fine shell tangent')
        result['source_modules']=loaded_sources(frozen,phys['model'],(FreeShell,Experiment,Contact,Q151Geometry),before)
        check(result['source_modules']['actual_files_match_signed'],'Different loaded physical code')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,p.nr,p.nt,24,12,p.h,grid_dir=a.grid_dir)
        sh._geom=geom;sh._reference=H
        def measured_whitener(rows):
            if rows.shape==A[:6].shape:
                check(np.max(np.linalg.norm(rows-A[:6],axis=1)/np.linalg.norm(A[:6],axis=1))<2.e-10,
                      'Different upper-patch coordinate rows')
                return None
            check(rows.shape==A.shape and np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,
                  'The current fixed-gap model requested a different allowed tangent')
            return W
        sh.whitener=measured_whitener
        try:ex=Experiment(sh,None,p)
        finally:del sh.whitener
        row_error=np.linalg.norm(ex.constraint_rows-A,axis=1)/np.linalg.norm(A,axis=1)
        check(np.max(row_error)<2.e-10 and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,'Different pose constraint')
        check(ex.W is W and ex.Wrel is None,'Unexpected seven-row held chart')
        ex.constraint_rows=A
        p.contact_radial,p.contact_angular=plan['fixed_pad']
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
        ec0,gc0,gd0,m0,stats0=cp.value(x,theta,d,p.penalty)
        ex.iso.evaluate(x,theta,stats0)
        old_hand=finger_quantities(stats0,m0,ec0)
        check(np.isclose(ec0/1000,old['contact_J'],rtol=2.e-7,atol=2.e-11) and
              np.isclose(m0/1000,old['drive_torque_Nm'],rtol=2.e-7,atol=2.e-10) and
              np.allclose(gc0,frame['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
              np.allclose(gd0,frame['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8),
              'Fine-pad reactions, moment or full old gradient differ')
        scale=plan['penalties'][1]/p.penalty;p.penalty=plan['penalties'][1]
        terms=cp.value(x,theta,d,p.penalty);predicted=W.T@(frame['shell_gradient']+scale*frame['contact_gradient'])
        check(np.isclose(terms[0],scale*ec0,rtol=1.e-11,atol=1.e-11) and
              np.allclose(terms[1],scale*gc0,rtol=2.e-10,atol=2.e-10) and
              np.allclose(terms[2],scale*gd0,rtol=2.e-10,atol=2.e-10) and
              np.isclose(np.max(abs(predicted)),signed['penalty_test']['full_projected_inf'],rtol=2.e-7,atol=2.e-9)
              and p.penalty==signed['penalty_test']['penalty'],'Incomplete replay of actual doubled-penalty gradient')
        result['fixed_nodes']=dict(rest_centers_mm=cp.rest_centers.tolist(),reference_band_weights=[raw(b.weights) for b in cp.bands],
                    original_force=old_hand,old_penalty=plan['penalties'][0],new_penalty=p.penalty,
                    old_projected_inf=old['projected_inf'],new_projected_inf=float(np.max(abs(predicted))))
        flush()
        contract=dict(parent_contract=signed['contract'],source_parent_sha256=q['summary_sha256'],K=24,M=12,h_mm=p.h,
                      theta_deg=q['theta_deg'],source_rule='g5t512',gap=p.gap,end=p.end,finger_stiffness=p.finger_stiffness,
                      contact_radial=p.contact_radial,contact_angular=p.contact_angular,penalty=p.penalty,
                      A_sha256=raw(A),W_sha256=raw(W),producer_sha256=digest(__file__),axis='contact penalty at the same fine pads')
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        ctrl=LoadedControl(sh,ex,cp,W,p,theta,identity)
        ctrl.refine_contact_switch=True
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        log=[]
        class LoggedMoment(ShoulderMomentTangent):
            def tangent(self,point,mapping):
                self.current_field=raw(point)
                self.current_map=raw(mapping)
                return super().tangent(point,mapping)
        def rule(nt,order,cap,fraction):
            stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,
                                 a.grid_dir,budget*fraction,a.tile_rings,guard)
            name=f'g{order}t{nt}'
            if fraction:
                def record(event):
                    log.append(dict(rule=name,x_sha256=operator.current_field,W_sha256=operator.current_map,event=event))
                    save(a.out/'material_operator_log.json',dict(implementation_sha256=plan['material_moment_sha256'],events=log))
                    result['material_operator_log_sha256']=digest(a.out/'material_operator_log.json');flush()
                operator=LoggedMoment(stream,record)
                stream=operator
            return ShellRule(stream,name)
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
            from copy import copy
            p128=copy(p);p128.penalty=128.
            replay128=LoadedControl(sh,ex,cp,W,p128,theta,identity+'/baseline').read(high,x,d)
            for k in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','total_potential_J'):
                check(np.isclose(replay128[2][k],old[k],rtol=2.e-7,atol=2.e-10),'Different actual synchronous reaction '+k)
            check(np.allclose(replay128[1],frame['projected_total'],rtol=2.e-7,atol=2.e-9),'Different seven-row baseline derivative')
            first=ctrl.read(high,x,d)
            check(high.traversals==0 and np.allclose(first[1],predicted,rtol=2.e-7,atol=2.e-9) and
                  abs(first[2]['contact_J']-terms[0]/1000.)<=2.e-11 and
                  abs(first[2]['total_potential_J']-old['shell_J']-first[2]['contact_J'])<=2.e-11,'Parent source reuse differs')
            result['initial']=dict(fine=first[2],measured_parent_inf=old['projected_inf'],
                 shell_source_traversals=high.traversals,direct_replay_gradient_abs_inf=float(np.max(abs(first[1]-predicted))))
            z,travel=x.copy(),d.copy();warm=partial_state(a,contract,q)
            test=first
            if warm is not None:
                z,travel=warm;test=ctrl.read(high,z,travel)
                result['resume_source']=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,state_sha256=a.resume_sha256)
            flush();start=time.monotonic()
            z,travel,trace=candidate(ctrl,mixed,high,z,travel,keep,guard,initial_fine=test);final=trace['final_fine']
            if final['total_potential_J']>first[2]['total_potential_J']+2.e-11:
                fallback=[];z,travel,ev=relax(ctrl,high,mixed,x,d,first,keep,guard,fallback);final=ev[2];result['fallback']=fallback
            check(final['total_potential_J']<=first[2]['total_potential_J']+2.e-11,'Doubled-penalty relaxation increased the same-operator energy')
            result['trace']=trace;result['final']=final;result['timing_seconds']['relaxation']=time.monotonic()-start
            result['split_torque_adjacent']={}
            for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
                a0,b0=old[key],final[key];diff=abs(a0-b0)
                result['split_torque_adjacent'][key]=dict(prior=a0,current=b0,absolute_change_Nm=diff,
                                                          relative_to_fine=diff/abs(b0) if b0 else None)
            last=keep(z,travel,final);dest=a.out/'completed'/Path(last['file']).name;dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(a.out/last['file'],dest);check(digest(dest)==last['state_sha256'],'Endpoint bytes differ')
            result['endpoint']=str(dest.relative_to(a.out));flush()
            if not ctrl.allowed(final):
                result['stage']='unresolved source stationarity';flush();return 2
            ec,gc,gd,mo,stats=cp.value(z,theta,travel,p.penalty);fit=ex.iso.evaluate(z,theta,stats)
            gs=high(z)[1];full=W.T@(gs+gc)
            check(np.array_equal(travel,np.zeros(2)) and np.allclose(-gd,final['finger_N'],atol=2.e-8,rtol=2.e-7),'Two fixed fingers or their reactions changed')
            check(len(full)==1808 and np.isclose(max(abs(full)),final['projected_inf'],atol=2.e-9,rtol=2.e-7),'Terminal gradient mismatch')
            result['terminal_arrays']=preserve_arrays(a.out,dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,
                    fixed_gap_travel=travel,projected_total=full))
            result['frame_parent']=dict(artifact=q['artifact_id'],zip_sha256=q['zip_sha256'],summary_sha256=q['summary_sha256'],
                                        retained_full_allowed=1808,A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H))
            result['quantities_adjacent']=compare(old,final);result['hand']=dict(fingers=stats['fingers'],fit=fit)
            now=finger_quantities(stats,mo,ec)
            oldpad=old_hand
            result['hand_adjacent']=difference({k:oldpad[k] for k in now},now)
            result['fixed_finger_reaction_N']=(-gd).tolist()
            result['twice_penalty_same_field']=dict(penalty=2*p.penalty,full_projected_inf=float(max(abs(W.T@(gs+2*gc)))))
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
                nr,nt=plan['matched_face_grid']
                level=read_level(sh,fields,nr,nt)[0]
                radial=read_level(sh,fields,nr//2,nt)[0];angular=read_level(sh,fields,nr,nt//2)[0]
                peaks=envelope(level);result['peak_coordinates']=level['extrema']
                result['face_sampling']=dict(radial=compare_envelopes(radial,level),angular=compare_envelopes(angular,level))
            result['face_comparison_grid']=plan['matched_face_grid']
            result['face_adjacent']=difference(signed['signed_read']['fine_envelope'],peaks)
            result['timing_seconds']['face_peaks']=time.monotonic()-start
            result['stage']='stationary doubled-penalty field';flush();start=time.monotonic()
            spec,calibration=ctrl.spectrum(high,z,travel,guard)
            check(spec['dimension']==len(spec['sorted_eigenvalues'])==1808,'Incomplete fixed-gap terminal spectrum')
            save(a.out/'current_fixed_spectrum.json',dict(spectrum=spec,material_calibration=calibration))
            result['spectrum_head']={key:spec[key] for key in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
            if 'same_discrete_field_refinement' in spec:result['spectrum_refinement']=spec['same_discrete_field_refinement']
            result['spectrum_sha256']=digest(a.out/'current_fixed_spectrum.json')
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
