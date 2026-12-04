"""Change only the angular and radial finger-pad quadrature of a measured source equilibrium."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save,snapshot
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_measured_finer_pad_field_4f20805d import load_field,reconstruct_shell


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different actual finer-pad registration')
    plan=json.loads(a.plan.read_bytes())
    check(digest(load_field.__code__.co_filename)==plan['loader_sha256'],'Different signed physical-space reader')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    s,q,root,prior,phys,x,d,frame,saved_pad,known=load_field(plan,a.grid_dir/'measured')
    old=s['final'];W,A,H0=(frame[k] for k in ('W','A','H0'))
    n,nshape,nspring=plan['coordinates'];ndim=nshape+nspring
    p=argparse.Namespace(**phys);theta=np.deg2rad(q['theta_deg'])
    check((p.penalty,p.finger_stiffness,p.radius,p.contact_radial,p.contact_angular,p.gtol)==(128.,1.,10.,48,1536,2.e-5)
          and (p.nr,p.nt,p.K,p.M)==(16,128,12,8) and p.h==q['h_mm'],'Wrong reference held model')
    cfg=json.loads(DEFAULT.read_bytes());fm=BASE/cfg['frozen_model_manifest']
    check(digest(fm)==cfg['frozen_model_manifest_sha256'],'Different shell definition')
    manifest=json.loads(fm.read_bytes())
    check(manifest['source_fields_sha256']==root['geometry'],'Frozen material differs')
    for fn,h in root['geometry'].items():check(digest(a.cache/fn)==h,'Different physical geometry '+fn)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Retained the latest real G5 shape and finger coordinates')
    res=dict(stage='signed parent',parent=q,plan_sha256=a.plan_sha256,producer_sha256=digest(__file__),
             old_spectrum=s['spectrum_head'],prior_actual=old,source='g5t512',space=plan['space'],
             coordinates=plan['coordinates'],old_pad=[48,1536],new_pad=[96,3072],kp=128.)
    def flush():save(a.out/'finer_pad_summary.json',res)
    flush()
    from contact_resume_4f20805d import freeze
    with tempfile.TemporaryDirectory(prefix='actual-same-space-fine-pad-') as work:
        before=[Path(k).stem for k in root['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(work),manifest);sys.path.insert(0,str(frozen))
        from q151_geometry import Q151Geometry
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from contact_F15_native_frame_replay_4f20805d import loaded_sources,preserve_arrays
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import ShellRule,LoadedControl,relax
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
        from contact_held_grid_from_terminal_4f20805d import difference,finger_quantities
        from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
        check(loaded_sources(frozen,root['model'],(FreeShell,Contact,Experiment,Q151Geometry),before)['actual_files_match_signed'],
              'Imported physical implementation differs from the signed actual cycle')
        shell,geom=reconstruct_shell(plan,s,root,phys,frame,a.cache,a.grid_dir,guard)
        def held_whitener(rows):
            # The frozen constructor requests the held chart and, for synchronous poles,
            # a second chart used only by polar release. This worker only evaluates held states.
            if rows.shape==A.shape:
                check(np.max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,
                      'Different original six or seven control rows')
                return W
            check(p.end=='sync' and A.shape[0]==7 and rows.shape==A[:6].shape and
                  np.max(np.linalg.norm(rows-A[:6],axis=1)/np.linalg.norm(A[:6],axis=1))<2.e-10,
                  'Unexpected additional pose rows in the held experiment')
            return None
        check(np.max(abs(A@W/np.linalg.norm(A,axis=1)[:,None]))<1.e-7,'Held chart violates signed control rows')
        shell.whitener=held_whitener
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        check(ex.W is W and (ex.Wrel is W if p.end=='free' else ex.Wrel is None),
              'Frozen held operator did not use its signed admissible chart')
        ex.constraint_rows=A
        cp0=Contact(shell,48,1536,p.radius)
        p.contact_radial,p.contact_angular=96,3072
        cp=Contact(shell,96,3072,p.radius)
        check(np.allclose(cp0.rest_centers,cp.rest_centers,rtol=0,atol=1.e-12),'Change in fixed rest geometry')
        contract=dict(parent_contract=prior,x=raw(x),d=raw(d),G5_shell_gradient=raw(frame['shell_gradient']),
                parent_result=q['summary_sha256'],A=raw(A),W=raw(W),H0=raw(H0),fixture=(p.gap,p.end),
                producer_sha256=digest(__file__),fine_pad=[96,3072,128.,1.],source_rule='g5t512')
        # Store tuple-valued input as JSON arrays so local and cross-run contracts compare identically.
        contract['fixture']=list(contract['fixture'])
        identity=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        original=LoadedControl(shell,ex,cp0,W,p,theta,identity+'/old')
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,identity)
        if not nspring:ctrl.refine_contact_switch=True
        budget=min(a.kernel_cache_mib,max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.))
        def rule(nt,order,cap,part):
            stream=StreamedShell(shell,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,budget*part,4,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        def keep(z,dd,obs):
            ptr=snapshot(a.out,z,dd,q,contract,obs['source_rule'],obs)
            res['last_field']={k:ptr[k] for k in ('file','state_sha256','x_sha256','d_sha256','rule')}
            flush();return ptr
        high=rule(512,5,32,.75)
        try:
            predictor=rule(256,3,16,.25)
            try:
                logs=[]
                def record(event):
                    logs.append(event);save(a.out/'material_matrix_checks.json',dict(events=logs))
                if plan['space']=='K16_M8_direct_midpoints':
                    from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent as Tangent
                else:Tangent=ShoulderMomentTangent
                high.stream=Tangent(high.stream,record);predictor.stream=Tangent(predictor.stream,record)
                details={k:old[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                high.bind_signed(x,1000*old['shell_J'],frame['shell_gradient'],details)
                ref=original.read(high,x,d)
                e0,gc0,gd0,m0,stats0=cp0.value(x,theta,d,p.penalty)
                check(np.allclose(gc0,frame['contact_gradient'],rtol=2.e-7,atol=2.e-8) and
                      np.allclose(gd0,frame['contact_travel_gradient'],rtol=2.e-7,atol=2.e-8) and
                      np.allclose(ref[1],frame['projected_total'],rtol=2.e-7,atol=2.e-9) and
                      np.allclose(ref[2]['finger_N'],old['finger_N'],rtol=2.e-7,atol=2.e-8),'Wrong original current shell or finger gradients')
                keys=('drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','total_potential_J','projected_C_mm','projected_S_mm')
                for key in keys:
                    check(np.isclose(ref[2][key],old[key],rtol=2.e-7,atol=2.e-10),'Different original reaction or field '+key)
                ec,gc,gd,_,stats=cp.value(x,theta,d,p.penalty)
                now=ctrl.read(high,x,d)
                expected=W.T@(frame['shell_gradient']+gc)
                if nspring:expected=np.r_[expected,gd+p.finger_stiffness*d]
                check(high.traversals==0 and np.allclose(now[1],expected,rtol=2.e-7,atol=2.e-9),'Changed source shell derivative at original field')
                if saved_pad is not None:
                    check(np.allclose(gc,known['finer_pad_shell_force'],rtol=2.e-7,atol=2.e-8) and
                          np.allclose(gd,known['finer_pad_travel_force'],rtol=2.e-7,atol=2.e-8) and
                          np.allclose(now[1],known['finer_pad_projected_total'],rtol=2.e-7,atol=2.e-9) and
                          np.isclose(ec/1000.,saved_pad['energy_J'],rtol=2.e-7,atol=2.e-11) and
                          [f['active_nodes'] for f in stats['fingers']]==[f['active_nodes'] for f in saved_pad['fingers']],
                          'Changed registered fine finger quadrature')
                    for name in ('upper_drive_torque_Nm','lower_drive_torque_Nm','total_drive_torque_Nm'):
                        key='drive_torque_Nm' if name=='total_drive_torque_Nm' else name
                        check(np.isclose(now[2][key],saved_pad[name],rtol=2.e-7,atol=2.e-10),'Incorrect finer-pad control torque '+name)
                res.update(stage='current G5 finer pad field',initial=now[2],
                           actual_pad_replay=dict(old_torques=[ref[2][k] for k in keys[:3]],fine_torques=[now[2][k] for k in keys[:3]],
                               old_pad_contacts=[f['active_nodes'] for f in stats0['fingers']],fine_pad_contacts=[f['active_nodes'] for f in stats['fingers']],
                               source_shell_traversals=high.traversals,x_sha256=raw(x),d_sha256=raw(d),saved_finer_gradients=saved_pad is not None))
                del original,cp0
                z,dd=x,d;start=now
                if a.continuation:
                    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
                    check(digest(a.continuation)==a.continuation_sha256,'Incorrect optional restart request')
                    later=json.loads(a.continuation.read_bytes());rr,zp=branch_archive(later,a.grid_dir/'partial')
                    with zp as pack:
                        ptr=json.loads(member(pack,rr,'progress.json'));vals=raw_arrays(pack,rr,ptr['file'])
                        md=json.loads(vals['metadata'].item());z,dd=vals['x'],vals['d']
                        check(ptr['state_sha256']==rr['outputs'][ptr['file']]['sha256']==later['endpoint_sha256'] and
                              rr['script_sha256']==digest(__file__) and ptr['origin']==md['origin']==q and
                              md['model_contract']==ptr['model_contract']==contract and md['rule']==ptr['rule']=='g5t512' and
                              raw(z)==md['x_sha256']==ptr['x_sha256'] and raw(dd)==md['d_sha256']==ptr['d_sha256'] and
                              z.shape==x.shape and dd.shape==d.shape and (nspring or np.array_equal(dd,np.zeros(2))),
                              'Different subproblem, stage or signed actual coefficients')
                    start=ctrl.read(high,z,dd)
                keep(z,dd,start[2]);history=[]
                z,dd,actual=relax(ctrl,high,predictor,z,dd,start,keep,guard,history)
                final=actual[2];res['final']=final
                save(a.out/'finer_pad_iterations.json',history)
                ptr=keep(z,dd,final);res['endpoint']=ptr['file']
                if not ctrl.allowed(final) or final['total_potential_J']>now[2]['total_potential_J']+2.e-11:
                    res['stage']='current source equilibrium unresolved';flush();return 2
                ec,gc,gd,mo,stats=cp.value(z,theta,dd,p.penalty);gs=high(z)[1];projected=W.T@(gs+gc)
                derivatives=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd)
                if nspring:
                    derivatives['spring_gradient']=p.finger_stiffness*dd
                    projected=np.r_[projected,gd+p.finger_stiffness*dd]
                else:derivatives['fixed_gap_travel']=dd
                check(np.allclose(projected,actual[1],rtol=2.e-7,atol=2.e-9),'Different final projected gradient')
                derivatives['projected_total']=projected
                res['terminal_arrays']=preserve_arrays(a.out,derivatives)
                res['frame_parent']=dict(anchor=q,raw_A=raw(A),raw_W=raw(W),raw_H0=raw(H0))
                def compare(left,right):
                    table=compare_values(left,right)
                    for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm','finger_J'):
                        lo,hi=left[key],right[key];delta=abs(lo-hi)
                        table[key]=dict(coarse=lo,fine=hi,absolute=delta,relative_to_fine=delta/abs(hi) if hi else None)
                    return table
                res['quantities_adjacent']=compare(old,final)
                res['hand']=dict(fingers=stats['fingers'],fit=ex.iso.evaluate(z,theta,stats))
                oldhand=s.get('current_hand',s.get('hand'))
                res['hand_adjacent']=difference(finger_quantities({'fingers':oldhand['fingers']},old['drive_torque_Nm']*1000.,old['contact_J']*1000.),
                                                finger_quantities(stats,mo,ec))
                doubled=W.T@(gs+2*gc)
                if nspring:doubled=np.r_[doubled,2*gd+p.finger_stiffness*dd]
                res['same_field_doubled_penalty']=dict(penalty=2*p.penalty,projected_inf=float(np.max(abs(doubled))),
                    source_integrals=0,additional_equilibria=0)
                res['source_axes']={}
                for nt,order,cap in [(512,3,16),(256,5,32)]:
                    other=rule(nt,order,cap,0.)
                    try:
                        obs=ctrl.read(other,z,dd)[2]
                        res['source_axes'][other.name]=dict(projected_inf=obs['projected_inf'],stationary=ctrl.allowed(obs),physics=compare(obs,final))
                    finally:other.stream.close()
                nr,nt=plan['common_face_grid'];previous={k:v['fine'] for k,v in s['face_adjacent'].items()}
                if raw(z)==raw(x):
                    peaks=previous;res['face_sampling']=s['face_sampling'];res['peak_coordinates']=s.get('current_peak_coordinates',s.get('peak_coordinates'))
                else:
                    fields=[('loaded',q['index'],{'fingers':stats['fingers']},z,dd)]
                    levels={ij:read_level(shell,fields,*ij)[0] for ij in ((nr//2,nt),(nr,nt//2),(nr,nt))}
                    peaks=envelope(levels[nr,nt]);res['peak_coordinates']=levels[nr,nt]['extrema']
                    res['face_sampling']=dict(radial=compare_envelopes(levels[nr//2,nt],levels[nr,nt]),
                                              angular=compare_envelopes(levels[nr,nt//2],levels[nr,nt]))
                res['common_face_grid']=[nr,nt];res['face_adjacent']=difference(previous,peaks)
                res['stage']='stationary G5 and matched peak read';flush()
                spec,cal=ctrl.spectrum(high,z,dd,guard)
                check(spec['dimension']==len(spec['sorted_eigenvalues'])==ndim,'Incomplete fine-pad spectrum')
                save(a.out/'finer_pad_spectrum.json',dict(spectrum=spec,material_calibration=cal))
                res['spectrum_head']={k:spec[k] for k in ('dimension','classification','active_side_lowest','projected_inf','tolerance')}
                res['spectrum_sha256']=digest(a.out/'finer_pad_spectrum.json');res['stage']='complete';flush()
            finally:predictor.stream.close()
        finally:high.stream.close()
    return 0


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--kernel-cache-mib',type=float,default=6500.)
    ap.add_argument('--continuation',type=Path);ap.add_argument('--continuation-sha256')
    a=ap.parse_args()
    if bool(a.continuation)!=bool(a.continuation_sha256):ap.error('Expected a signed optional continuation')
    try:raise SystemExit(run(a))
    except Exception as e:
        a.out.mkdir(exist_ok=True,parents=True);save(a.out/'failure_small.json',dict(type=type(e).__name__,message=str(e),trace=traceback.format_exc()[-5200:]));raise
