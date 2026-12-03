"""Measure the saved 90-degree K33 fold on the 256-point azimuthal union, without moving the field."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as sources
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_checkpoint_4f20805d as cp
import fold_source_center_4f20805d as fold
import fold_theta256_half_section_4f20805d as section
import fold_theta256_saved_arrays_4f20805d as recovery

require=fold.require


def previous_diagnostics(a,d,tmp,m,x):
    run,attempt,tag,_,_=d['producer'].split('/')
    receipt=a.base/'results/runs'/run/f'extension-{attempt}-{tag}'/'run.json'
    require(radial.sha(receipt)==d['receipt_sha256'],'Different original K33 meridian job')
    member='recovered_physical_directions.npz'
    folder,proof=sources.fetch_members(a,d['producer'],['thin_fold_meridian.json',member],tmp)
    doc=json.loads((folder/'thin_fold_meridian.json').read_bytes())
    require(proof['members']['thin_fold_meridian.json']==d['document_sha256'] and
            proof['members'][member]==d['npz_sha256']==doc['recovered_vector_sha256'] and doc['complete'] and
            doc['parent']['x_sha256']==radial.digest(x) and doc['h_mm']==m['h_mm'] and doc['C_mm']==m['C_mm'],
            'Different diagnosed field or directions')
    with np.load(folder/member,allow_pickle=False) as z:
        w=z['radial_direction'].copy()
        require(radial.digest(w)==d['w_sha256'] and np.array_equal(z['x'],x) and w.shape==x.shape,
                'Different real physical radial tangent')
    traces=doc['two_sided_equator_and_original_ring']
    require(len(traces)==2 and all(len(a)==4 and {v['angular_points'] for v in a}=={num}
            and {(v['trace'],v['side']) for v in a}=={(t,s) for t in ('equator','original_ring') for s in (-1,1)}
            for a,num in zip(traces,(128,256),strict=True)),'Original two-sided traces incomplete')
    return w,dict(proof=proof,original_equator_and_ring_128_and_256=traces,
        old_w_equator_and_ring_128_and_256=doc['radial_direction_equator_and_original_ring'],
        old_w_signed_block_sum_N_per_mm=doc['signed_critical_tangent']['sum_of_556_independent_HVP_blocks_N_per_mm'],
        old_w_absolute_block_sum_N_per_mm=doc['signed_critical_tangent']['absolute_sum_N_per_mm'])


def resume(a,tmp,sig):
    if not a.resume:
        return
    run,attempt,tag,_,_=a.resume.split('/')
    mf=a.base/'results/runs'/run/f'extension-{attempt}-{tag}'/'run.json'
    doc=json.loads(mf.read_bytes())
    require(doc['script_sha256']==radial.sha(Path(__file__)),'Different saved angular-assembly code')
    folder,_=sources.fetch_members(a,a.resume,['paired_axes.json'],tmp)
    require(json.loads((folder/'paired_axes.json').read_bytes())['source_contract']==sig,'Different saved angular pair')
    needed=[n for n in doc['outputs'] if n.startswith(('odd128/states/blocks/','even_checks/states/blocks/'))]
    if not needed:
        return
    folder,_=sources.fetch_members(a,a.resume,needed,tmp)
    for n in needed:
        dst=a.out/n
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,dst)


def at_rule(template,axis,out,sig):
    q=radial.SplitQuadrature(template.shell,axis,False)
    q.fold_source_contract=dict(template.fold_source_contract,paired_angular_source=sig)
    q.fold_external={}
    q.fold_coverage={}
    q.fold_skipped_indices=[]
    q.fold_cost_log=[]
    q.fold_output=out
    out.mkdir(exist_ok=True)
    return q


def save_arrays(out,data):
    folder=out/'states'/'combined256'
    folder.mkdir(parents=True,exist_ok=True)
    members={}
    for name,values in data.items():
        flat=np.ascontiguousarray(values,dtype='<f8').ravel()
        parts=[]
        for i in range(0,len(flat),145000):
            part=flat[i:i+145000]
            target=folder/f'{name}-{i:08d}.npz'
            tmp=target.with_suffix('.tmp')
            with tmp.open('wb') as f:
                np.savez_compressed(f,values=part)
            tmp.replace(target)
            parts.append(dict(member=str(target.relative_to(out)),start=i,stop=i+len(part),sha256=radial.sha(target)))
        members[name]=dict(shape=list(np.shape(values)),raw_sha256=radial.digest(values),shards=parts)
    idx=out/'union_arrays.json'
    radial.save(idx,dict(schema='q151-combined-angular-numerical-arrays-v1',members=members))
    return radial.sha(idx)


def run(a,tmp,request):
    old,lift,model,template,off,rows,D,x,replayed_w,_,m,proof=recovery.restore(a,request,tmp)
    radial.save(a.out/'original_128_restoration.json',proof)
    signed_w,previous=previous_diagnostics(a,request['direction_diagnostic'],tmp,m,x)
    radial.save(a.out/'existing_128_256_traces.json',previous)
    even,odd,axis_receipt=recovery.angular_pair(model,template.rule,m['axes'])
    require(abs(model.h-m['h_mm'])<1e-18 and max(abs(off+rows@x-[m['C_mm'],0.]))<=1e-8 and
            max(abs(rows@signed_w-[1.,0.]))<=1e-8 and max(abs(model.gauge@signed_w))<=1e-8 and
            max(abs(D.T@(old['H']@signed_w)))<=1e-8,'Source field, control, frame or old physical tangent changed')
    h=model.h
    ops={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in (recovery,section,fold)}
    sig=nested.signature(dict(physical=m['x_sha256'],request=a.request_sha,operators=ops,source=m['source_sha256'],
                               old_section=proof['matrix_sha256'],angular=axis_receipt))
    resume(a,tmp,sig)
    radial.save(a.out/'paired_axes.json',dict(source_contract=sig,source=m['source_sha256'],old=m['axes'],
        origin_rule=axis_receipt,old_fixed_D=m['fixed_section_D_sha256'],current_D=radial.digest(D),
        old_lift=m['one_mm_radial_lift_sha256'],current_lift=radial.digest(lift),old_w_sha256=radial.digest(signed_w),
        old_w_new_recovery_relative=float(np.linalg.norm(signed_w-replayed_w)/max(1.,np.linalg.norm(signed_w))),
        registered_ring_q=m['original_ring_q'],control_rows_sha256=radial.digest(rows),h_mm=h,C_mm=m['C_mm']))
    q0=at_rule(template,even,a.out/'even_checks',sig)
    q1=at_rule(template,odd,a.out/'odd128',sig)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Stopped at a recoverable source-block boundary')
    Z=section.probes_for(D)
    physical=D@Z
    half,n=section.half_section(q1,x,D,lift,signed_w,guard)
    require(n==556 and template.rule.meta['order']==5,'Incomplete odd G5 angular coverage')
    half_check=section.validate(half,D,Z)
    H0=old['H']
    h0=(H0+H0.T)*.5
    old_work=float(signed_w@h0@signed_w)
    oldref=previous['old_w_signed_block_sum_N_per_mm']
    halfH=.5*(half['H']+half['H'].T)
    independent=float(signed_w@half['old_w_action'])
    half_work=float(signed_w@halfH@signed_w)
    hvrel=float(np.linalg.norm(halfH@signed_w-half['old_w_action'])/max(1.,np.linalg.norm(half['old_w_action'])))
    half_check.update(old_w_matrix_work_N_per_mm=half_work,old_w_direct_work_N_per_mm=independent,
        old_w_action_relative=hvrel,old_w_positive_negative_absolute_works_N_per_mm=half['old_w_works'].tolist(),
        signed_even_work_N_per_mm=old_work,previous_even_block_work_N_per_mm=oldref,
        exact_same_source_nodes=True,new_odd_azimuth_blocks=n)
    radial.save(a.out/'odd128_operator.json',half_check)
    # The preceding runner stored centered differences along its own two
    # whitened coordinates. Reuse them only if these coordinates are bitwise identical.
    compatible=m['fixed_section_D_sha256']==radial.digest(D)
    if compatible:
        old_fd=old['probe_fd']
    else:
        measured=section.directional_probes(q0,x,physical,[1.e-4],'line',guard,False)
        old_fd=measured['values'][:,:,0]
    both={k:.5*(old[k]+half[k]) for k in ('H','force','force_bend')}
    both['totals']=np.array([.5*(old['totals'][0]+half['totals'][0]),.5*(old['totals'][1]+half['totals'][1]),
        min(old['totals'][2],half['totals'][2]),max(old['totals'][3],half['totals'][3])])
    both['strain']=np.maximum(old['strain'],half['strain'])
    both['probe_fd']=.5*(old_fd+half['probe_fd'])
    check=section.validate(both,D,Z)
    def lowest(v):
        vals=[]
        for quad in (q0,q1):
            z=section.directional_probes(quad,x,v[:,None],[1e-4,5e-5],'lowest_mode',guard,True)
            vals.append(np.column_stack((z['analytic'][:,0],z['values'][:,0,:])))
        return .5*(vals[0]+vals[1])
    rec,eigen,w=section.spectrum(both,D,lift,signed_w,h,lowest)
    extra=dict(eigenvalues=eigen,x=x,radial_lift=lift,old_w=signed_w,fd_probe_directions=physical,
               old_w_projected_H=D.T@(both['H']@signed_w))
    if w is not None:
        extra['new_w']=w
    main_arrays=save_arrays(a.out,dict(both,**extra))
    old_rec=m['latest_observation']
    comparison={}
    for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','maximum_surface_abs',
              'fixed_section_lambda_min','fixed_section_lambda_max'):
        lo=max(old_rec['exterior_abs'],old_rec['interior_abs']) if k=='maximum_surface_abs' else old_rec[k]
        hi=rec[k]
        delta=abs(lo-hi)
        comparison[k]=dict(old=lo,new=hi,absolute_difference=delta,relative_to_abs_fine=delta/abs(hi) if hi else None,
                           pass_2pct=bool(delta<=.02*abs(hi)) if hi else None)
    tol=m['solver_tolerances']
    fixed=bool(rec['projected_inf']<=tol['inner'] and rec['min_area_ratio']>0 and
               model.strains(x)['registration_min_eigen_mm2']>0 and max(abs(model.gauge@x))<1e-8)
    force=bool(abs(rec['force_N'])<=tol['force'] and w is not None and
        abs(rec['relaxed_radial_force_N'])<=tol['force'] and abs(rec['finite_section_force_correction_N'])<=tol['force'])
    curvature=bool(w is not None and abs(rec['k_N_per_mm'])<=tol['curvature'] and
        abs(rec['direct_schur_N_per_mm'])<=tol['curvature'] and
        abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm'])<=.1*tol['curvature'])
    ops_pass=bool(check['operator_pass'] and half_check['operator_pass'] and hvrel<=2e-8 and
                    abs(half_work-independent)<=1e-9 and abs(old_work-oldref)<=1e-9)
    result=dict(schema='q151-K33-G5-same-field-native-128-to-angular-union-256-v1',complete=True,
        source_contract=sig,parent=request['parent'],source_diagnostic=request['direction_diagnostic'],
        x_sha256=radial.digest(x),angular_grid_points=256,source_gauss_order=5,source_shoulder_spans=855,
        K=33,M=5,degree=90.,h_mm=h,C_mm=m['C_mm'],C_over_C0=m['C_over_C0'],
        original_material_ring_q=m['original_ring_q'],actual_C_S_mm=(off+rows@x).tolist(),
        gauge_inf=float(np.max(abs(model.gauge@x))),native_registration_min_eigen_mm2=model.strains(x)['registration_min_eigen_mm2'],
        original_tolerances=tol,original_128_complete_H_reassembled=False,
        original_128_centered_probe_FD_reused=compatible,odd128_operator=half_check,combined_operator=check,
        old_w_projected_odd_H_inf=float(np.max(abs(D.T@(halfH@signed_w)))),
        saved_128_observations={k:old_rec[k] for k in ('projected_inf','force_N','relaxed_radial_force_N','k_N_per_mm',
            'direct_schur_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max')},
        true_256_observations=rec,comparisons_128_to_256=comparison,numerical_arrays_index_sha256=main_arrays,
        trace_receipt_sha256=radial.sha(a.out/'existing_128_256_traces.json'),
        signed_operator_checks_pass=ops_pass,fixed_field_stationarity_pass=fixed,fixed_section_spectral_gate=rec['fixed_section_minimum_resolved'],
        center_force_gate=force,center_curvature_gate=curvature,same_field_center_equations_and_section_pass=bool(
            ops_pass and fixed and force and curvature and rec['fixed_section_minimum_resolved']),
        new_equilibrium=False,theta256_fold_transversality_or_sides_assessed=False,
        scope='The official G5 K33 90-degree field is held fixed. The odd grid is newly integrated, the paired sum supplies the complete 256-point fixed-section spectrum. Physical stability of nearby released fields, new-rule fold location, nondegeneracy and side brackets require separate evidence.')
    radial.save(a.out/'fold_theta256_fixed_field.json',result)
    if not ops_pass:
        raise ValueError('An angular half-section or union operator check failed; raw fields and matrix retained')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','request'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--resume')
    p.add_argument('--minutes',type=float,default=245.)
    a=p.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,'Different request or invalid budget')
    request=json.loads(a.request.read_bytes())
    a.plan_sha=request['fold_plan_sha256']
    require(radial.sha(a.base/request['fold_plan'])==a.plan_sha,'Different original fold model')
    a.fold_plan=json.loads((a.base/request['fold_plan']).read_bytes())
    a.angle,a.K,a.order,a.mode=90,33,5,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            tmp=Path(temp)
            a.fresh_native_grid=tmp/'native'
            a.fresh_native_grid.mkdir()
            run(a,tmp,request)
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
