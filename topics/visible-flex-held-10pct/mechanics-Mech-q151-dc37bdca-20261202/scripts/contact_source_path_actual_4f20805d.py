"""Follow a signed loaded q151 path using mixed source-rule predictions and blind full-rule checks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw
from contact_source_path_inputs_4f20805d import anchor,K12_backup,native_fields
from contact_source_path_history_4f20805d import encoded,put,History,recover


def run(a):
    from contact_resume_4f20805d import freeze
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    check(digest(a.path_plan)==a.path_plan_sha256,'Path parameter SHA differs')
    plan=json.loads(a.path_plan.read_bytes());start=plan['anchor']
    alg=BASE/plan['algorithm_parameters']
    check(digest(alg)==plan['algorithm_sha256'],'Changed source continuation parameters')
    method=json.loads(alg.read_bytes())
    check(method['predictor']==dict(order=3,angular=256,cap_panels=16) and
          method['fine']==dict(order=5,angular=512,cap_panels=32)
          and method['stationarity']==2.e-5 and method['adjacent_relative_to_fine']==.02,
          'Unexpected source rule or physical acceptance')
    native,nx,nd,native_id=native_fields(plan,a.grid_dir/'parent-archives')
    x,d,initial,spectrum,target,frame,gs=anchor(start,a.grid_dir/'parent-archives')
    i0=start['index'];indices=plan['indices']
    start_mode=plan.get('sequence_start','registered_endpoint')
    check(start_mode in ('registered_endpoint','verified_natural_zero'), 'Unknown path start')
    previous_index=-1 if start_mode=='verified_natural_zero' else i0
    check(indices and len(set(indices))==len(indices) and all(0<=i<145 for i in [i0,*indices])
          and all(b==a0+1 for a0,b in zip([previous_index,*indices],indices))
          and native['states'][i0]['theta_deg']==target['theta_deg'],'Expected forward continuation along the saved 0–360–0 sequence')
    reg=json.loads(DEFAULT.read_bytes());manifest=BASE/reg['frozen_model_manifest']
    check(digest(manifest)==reg['frozen_model_manifest_sha256'],'Wrong original model manifest')
    orig=json.loads(manifest.read_bytes())
    for name,h in orig['source_fields_sha256'].items():check(digest(a.cache/name)==h,'Different material geometry '+name)
    p=argparse.Namespace(**native['parameters']);check(p.gtol==2.e-5 and p.K==12 and p.M==8,'Wrong original material model')
    if a.resume_artifact_id:
        recover(a.out,a.grid_dir,a.resume_artifact_id,a.resume_zip_sha256,a.resume_pointer_sha256)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>=deadline:raise TimeoutError('Saved accepted candidates and path nodes are resumable')
    receipt=dict(schema='q151-loaded-source-path-mixed-predictor-v1',plan_sha256=a.path_plan_sha256,algorithm_sha256=digest(alg),
                 source_anchor=start,native=native_id,stage='signed-inputs',completed=[],driver_sha256=digest(__file__))
    def flush():put(a.out/'source_path_summary.json',encoded(receipt))
    flush()
    with tempfile.TemporaryDirectory(prefix='q151-source-path-') as td:
        before=[Path(k).stem for k in native['model_source_sha256'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),orig);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D,L
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_F15_nested_ritz_4f20805d import coordinate_indices,nested_tangent,embed
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_source_path_select_4f20805d import advance
        from contact_source_path_sampling_4f20805d import audit
        modules=loaded_sources(frozen,native['model_source_sha256'],(Contact,Experiment,FreeShell,Q151Geometry),before)
        check(modules['actual_files_match_signed'],'Unexpected actual imported mechanics modules')
        geo=Q151Geometry.from_cache(a.cache)
        def make(k):
            ob=FreeShell(a.cache,p.nr,p.nt,k,p.M,p.h,grid_dir=a.grid_dir);ob._geom=geo
            return ob
        sh12=make(12);ex12=Experiment(sh12,None,p)
        if target['K']==12:
            sh,ex=sh12,ex12;A,W,H=ex.constraint_rows,frame['W'],sh.reference_stiffness()
            rows=np.linalg.norm(A-frame['A'],axis=1)/np.linalg.norm(frame['A'],axis=1)
            dw=W.T@(H-frame['H0'])@W
            metric=float(np.linalg.norm(dw,2)/max(1.,np.linalg.norm(W.T@frame['H0']@W,2)))
            dis=float(np.linalg.norm(H-frame['H0'])/np.linalg.norm(frame['H0']))
            check(max(rows)<2.e-10 and metric<2.e-4 and dis<2.e-8 and raw(W)==target['W_sha256'],
                  'Original upper control or complete natural reference metric differs')
            replay_spectrum=raw(A)==target['A_sha256'] and raw(H)==raw(frame['H0'])
            def native_embedded(v):return v.copy()
        elif target['K']==16:
            ref=K12_backup(a.grid_dir/'parent-archives')
            # This signed source presently exists for the H060 fixed/free fixture.
            check(p.h==.6 and p.end=='free' and p.gap=='fixed','Different signed K12-to-K16 space')
            sh=make(16);ex=Experiment(sh,None,p)
            kept,added=coordinate_indices(sh12,sh)
            A=ex.constraint_rows
            W,rec=nested_tangent(sh12,sh,ref['A'],ref['W'],A,kept,added)
            check(raw(A)==target['A_sha256'] and raw(W)==target['W_sha256'],'Exact signed K16 pose or complete tangent differs')
            replay_spectrum=True
            def native_embedded(v):return embed(v,sh.size,kept)
        else:raise ValueError('No signed source path anchor is registered on this displacement space')
        ex.W=W
        p.contact_radial=target['radial'];p.contact_angular=target['angular'];p.penalty=target['penalty']
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
        # Two source quadratures coexist. Allocate from a single available disk budget.
        import shutil
        available=max(0.,shutil.disk_usage(a.grid_dir).free/2**20-512.)
        budget=min(available,a.kernel_cache_mib)
        def stream(lab,share):
            c=method[lab]
            return StreamedShell(sh,SimpleNamespace(geometry=geo),None,'source',c['angular'],None,c['cap_panels'],
                                 c['order'],a.grid_dir,share*budget,a.tile_rings,guard)
        low=ShellRule(stream('predictor',.34),'g3t256')
        high=ShellRule(stream('fine',.66),'g5t512')
        try:
            identity=dict(geometry=orig['source_fields_sha256'],model_sources=native['model_source_sha256'],h_mm=p.h,
                    material=dict(E_MPa=1300.,nu=.38),native_nr=p.nr,native_nt=p.nt,K=target['K'],M=target['M'],
                    source_angles=list(sh.angles),frozen_W=raw(W),physical_A=raw(A),source_rule=high.stream.rule,
                    contact_grid=[p.contact_radial,p.contact_angular],weights=[raw(b.weights) for b in cp.bands],
                    short_axis_skin_width_mm=cp.short_axis_skin_width_mm,rest_centers=cp.rest_centers.tolist(),
                    waist_qmax=min(L,np.ceil(.30*p.nr/L)*L/p.nr),finger_radius=p.radius,
                    gap=p.gap,end=p.end,kp=p.penalty,finger_stiffness=p.finger_stiffness if p.gap=='compliant' else None)
            physical=hashlib.sha256(encoded(identity)).hexdigest()
            hs=History(a.out,physical,a.path_plan_sha256)
            receipt.update(stage='registered-target',physical_model_sha256=physical,operator=identity,
                           imported_modules=modules,initial_pose_sha_matches=raw(A)==target['A_sha256']);flush()
            def ctrl(deg):return LoadedControl(sh,ex,cp,W,p,float(np.deg2rad(deg)),physical)
            point=ctrl(target['theta_deg'])
            if gs is not None:
                fields={k:initial[k] for k in ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')}
                high.bind_signed(x,1000*initial['shell_J'],gs,fields)
            start_eval=point.read(high,x,d)[2]
            for k in ('membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','C_over_C0','amplitude_ratio'):
                check(np.isclose(start_eval[k],initial[k],atol=2.e-10,rtol=2.e-7),'Physical anchor replay differs '+k)
            check(point.allowed(start_eval) and np.allclose(start_eval['finger_N'],initial['finger_N'],rtol=2.e-7,atol=2.e-8)
                  and abs(start_eval['projected_inf']-initial['projected_inf'])<=max(5.e-9,.01*p.gtol),
                  'Signed equilibrium or its complete gradient changed')
            known={}
            if replay_spectrum:
                known[point.operator_identity,raw(x),raw(d)]=dict(classification=spectrum['classification'],dimension=spectrum['dimension'],
                    source_anchor=start['receipt_sha256'],x_sha256=raw(x),d_sha256=raw(d),operator_identity=point.operator_identity)
            actual=dict(actual=start_eval,theta_deg=target['theta_deg'],endpoint='archived:'+start['endpoint_sha256'],
                        sampled_stationary_chain_from_declared_anchor=True,sampled_positive_chain_from_declared_anchor=True)
            signed_x=x.copy();signed_d=d.copy();signed_load=dict(start_eval)
            if start_mode=='verified_natural_zero':
                # This path genuinely starts from the original relaxed model at zero rotation.
                # The signed nonzero-angle parent fixes this model and is an independently saved comparison point.
                x=np.zeros_like(signed_x);d=np.zeros_like(signed_d)
                zero=ctrl(0.);start_eval=zero.read(high,x,d)[2]
                check(zero.allowed(start_eval) and abs(start_eval['total_potential_J'])<=2.e-12 and
                      max(abs(np.asarray(start_eval['finger_N'])))<=2.e-8 and native['states'][0]['theta_deg']==0.,
                      'Natural zero-angle source state is not force-free and independently stationary')
                actual=dict(actual=start_eval,theta_deg=0.,endpoint='natural:'+raw(x)+':'+raw(d),
                            sampled_stationary_chain_from_declared_anchor=True,
                            sampled_positive_chain_from_declared_anchor=True)
                receipt['natural_zero']=dict(actual=start_eval,physical_model=physical,role='Directly checked starting coefficients; stability is computed at node zero.')
            receipt['anchor_replay']=dict(physical=signed_load,source_shell_traversals=high.traversals,
                  spectrum_eligible_for_exact_replay=replay_spectrum,claimed_historical_spectrum=spectrum)
            flush()
            # Restore per-candidate completed spectra from the immutable partial archive.
            for item in hs.doc['candidates'].values():
                if not item['completed']:continue
                entry=json.loads(hs.bytes(item['entry']))
                sp=entry.get('spectrum',{});proof=sp.get('spectrum',sp.get('previous'))
                if proof and entry.get('actual',{}).get('projected_inf',1.)<=p.gtol:
                    key=item['operator_identity'],item['x_sha256'],item['d_sha256']
                    known[key]=dict(classification=proof['classification'],dimension=proof['dimension'],retained_entry=item['entry'],
                                    x_sha256=key[1],d_sha256=key[2],operator_identity=key[0])
            for i in indices:
                guard()
                if str(i) in hs.doc['nodes']:
                    x,d,actual=hs.restore(i)
                else:
                    row=native['states'][i];ang=row['theta_deg']
                    flags=[]
                    if i==indices[0] or i==indices[-1]:flags.append('scope endpoint')
                    if i in (0,72,144):flags.append('original cycle start, turnaround or closure')
                    if ang in method['both_candidates_at_original_H060_fixed_free_angles'] and p.h==.6 and p.gap=='fixed' and p.end=='free':
                        flags.append('original same-angle outward/return discrepancy')
                    if not row['stability_check'].get('converged',False):flags.append('original unresolved spectrum')
                    origin=dict(index=i,theta_deg=ang,direction=row['direction'],raw_x_sha256=raw(nx[i]),
                                raw_d_sha256=raw(nd[i]),archive=native_id['zip'])
                    x,d,record=advance(ctrl(ang),low,high,(x,d,actual),(native_embedded(nx[i]),nd[i],origin),
                                     ang,i,flags,known,hs.record,guard,hs.candidates(i),hs.finish)
                    if not record['stationary_on_fine_rule']:
                        put(a.out/('source_unresolved_'+str(i).zfill(3)+'.json'),encoded(record))
                        receipt.update(stage='unresolved-fine-stationarity',unresolved_index=i,
                           last_actual=record['actual'],retry_source='retained final iterates from both actual candidates');flush();return 2
                    if i==i0 and start_mode=='verified_natural_zero':
                        from contact_F15_ritz_source_correct_4f20805d import compare_values
                        record['same_index_archive_anchor']=dict(archived_x=raw(signed_x),selected_x=raw(x),
                               archived_fingers=raw(signed_d),selected_fingers=raw(d),registered_receipt=start['receipt_sha256'],
                               observables=compare_values(signed_load,record['actual']),
                               shell_coefficient_distance_l2=float(np.linalg.norm(x-signed_x)),
                               finger_distance_mm=float(np.linalg.norm(d-signed_d)))
                    actual=hs.node(record)
                receipt['completed'].append(dict(index=i,theta_deg=actual['theta_deg'],endpoint=actual['endpoint'],
                          projected_inf=actual['actual']['projected_inf'],stationary=actual['stationary_on_fine_rule'],
                          stable=actual['stable_on_fine_rule'],selected=actual['selected_seed']))
                receipt['traversals']=dict(mixed=low.traversals,fine=high.traversals,mixed_cache_uses=low.hits,fine_cache_uses=high.hits)
                receipt['stage']='path-progress';flush()
                if not actual['stationary_on_fine_rule']:
                    receipt['stage']='unresolved-fine-stationarity';flush();return 2
            receipt['stage']='pointwise-physical-readback';flush()
            def probe(lab):
                c=method[lab]
                return ShellRule(stream(lab,0.),'g'+str(c['order'])+'t'+str(c['angular']))
            receipt['unique_independent_face_reads']=audit(hs,indices,sh,ex,cp,ctrl,native['states'],probe,guard)
            work=[hs.restore(i)[2].get('selected_work',{}) for i in indices]
            receipt['discrete_segment_work']=dict(trapezoid_J=sum(y['trapezoidal_control_work_J'] for y in work),
                  delta_energy_J=actual['actual']['total_potential_J']-start_eval['total_potential_J'],
                  scope='Signed work on this sampled segment; candidate restarts and branch ambiguities remain in the node evidence.')
            if plan.get('actual_source_releases',False):
                from contact_source_releases_4f20805d import process
                receipt['stage']='actual releases from source fields';flush()
                info=process(hs,sh,ex,cp,p,physical,low,high,probe,guard)
                receipt['source_release_selection']=info['release_selection']
                receipt['completed_source_releases']=sum(h['complete'] for h in info['states'])
                receipt['available_source_releases']=len(info['states'])
                receipt['source_release_cycle_final_extrema_known']=info['all_145_actual_loading_points_available']
                if any(not h['complete'] for h in info['states']):
                    receipt['stage']='unresolved release';flush();return 2
            receipt['stage']='complete';flush()
        finally:
            low.stream.close();high.stream.close()
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','cache','path-plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--path-plan-sha256',required=True);p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=7600.);p.add_argument('--tile-rings',type=int,default=4)
    p.add_argument('--resume-artifact-id',type=int);p.add_argument('--resume-zip-sha256');p.add_argument('--resume-pointer-sha256')
    a=p.parse_args()
    if (min(a.minutes,a.tile_rings)<=0 or a.kernel_cache_mib<0 or not
            (bool(a.resume_artifact_id)==bool(a.resume_zip_sha256)==bool(a.resume_pointer_sha256))):
        p.error('Wrong continuation parameters')
    try:return run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);frames=traceback.extract_tb(exc.__traceback__)
        put(a.out/'failure_small.json',encoded(dict(type=type(exc).__name__,message=str(exc)[:500],
                 stack=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in frames[-6:]])))
        raise


if __name__=='__main__':sys.exit(main())
