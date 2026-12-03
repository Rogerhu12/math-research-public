"""Correct one actual alpha=90 K25 fold or side state on one signed source-aligned integration rule."""
import argparse
import hashlib
import inspect
import json
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_nested_equilibria_4f20805d import nested_shell,transfer
from amplitude_paths_4f20805d import PathSolver
from amplitude_radial_equilibrium_4f20805d import RadialRule,SplitQuadrature,digest,save,sha
from fold_source_blocks_4f20805d import external_blocks,save_block_manifest,section_line,source_gradient
from fold_source_derivatives_4f20805d import curvature_derivatives,full_section,wall
from fold_source_checkpoint_4f20805d import (check_parent,geometry_evidence,grid_identity,load_state,
                                              sampled_jets,save_state)
from free_shell_4f20805d import FreeShell
from q151_geometry import Q151Geometry


SCHEMA='q151-source-K25-fold-continuation-v2'
PLANS={90:('fold_source_center_4f20805d.json','218a997fcb4f6640b2cf177f9af524de2f585f1955b975254f780488020792d8')}


def require(value,msg):
    if not value:
        raise ValueError(msg)


def native_state(path,idn):
    require(sha(path)==idn['npz_sha256'],'The native coefficient NPZ differs from its signed member')
    with np.load(path,allow_pickle=False) as f:
        hashes={k+'.npy':hashlib.sha256(f[k].tobytes()).hexdigest() for k in f.files}
        rec=json.loads(str(f['record']))
        require(hashes==idn['raw_npy_sha256'] and int(f['order'])==idn['order'] and
                json.loads(str(f['key']))==idn['key'],'Coefficient payload, native state record or order differs')
        x=f['x'].copy()
    return x,idn['key'][0],float(rec['C_mm']),rec


def archived_center(a,plan):
    source=plan['source_archive']
    receipt=a.base/'results'/'runs'/str(source['run'])/('extension-1-'+source['case'])/'run.json'
    require(sha(receipt)==source['receipt_sha256'],'Original Actions output manifest differs')
    info=plan['initial_states']['center']
    member=json.loads(receipt.read_bytes())['outputs'][info['path']]
    require(member['sha256']==info['npz_sha256'] and member['npy_raw_payload_sha256']==info['raw_npy_sha256'],
            'The center member is not in its signed original Actions receipt')
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        tmp=Path(temp)
        arc=a.original_archive
        if a.fetch_original:
            subprocess.run([sys.executable,str(a.base.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(tmp),str(source['artifact_id'])],check=True)
            arc=tmp/(str(source['artifact_id'])+'.zip')
        require(sha(arc)==source['sha256'],'Original archived fold run digest differs')
        with ZipFile(arc) as z:
            state=tmp/'center.npz'
            state.write_bytes(z.read(info['path']))
        return native_state(state,info)


def source_id(a,plan):
    root=a.base.resolve().parents[2]
    for name,want in plan['frozen_geometry_and_shell'].items():
        require(sha(root/name)==want,'Original geometry/operator source differs: '+name)
    for name,want in plan['material'].items():
        require(sha(a.cache/name)==want,'Original material geometry differs: '+name)
    require(hashlib.sha256(inspect.getsource(PathSolver).encode()).hexdigest()==plan['original_PathSolver_class_sha256'],
            'Original PathSolver constraints and normalization changed')
    require(Path(inspect.getfile(FreeShell)).resolve()==(a.base/'scripts/free_shell_4f20805d.py').resolve()
            and Path(inspect.getfile(Q151Geometry)).resolve()==(a.base/'scripts/q151_geometry.py').resolve(),
            'The imported shell or geometry differs from the verified source location')
    files=(Path(__file__).name,'fold_source_blocks_4f20805d.py','fold_source_derivatives_4f20805d.py','fold_source_checkpoint_4f20805d.py','koiter_block_tangent_kernel_4f20805d.py',
           'amplitude_nested_equilibria_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
           'amplitude_radial_finish_4f20805d.py',
           'amplitude_source_section_4f20805d.py')
    return {k:sha(Path(__file__).with_name(k)) for k in files}


def trusted_parent(m):
    rec=m.get('latest_observation') or {}
    gate=m.get('solver_tolerances') or {}
    required=('projected_inf','fixed_section_lambda_min','gauge_inf','registration_min_eigen_mm2',
              'force_N','relaxed_radial_force_N','finite_section_force_correction_N','k_N_per_mm','direct_schur_N_per_mm')
    require(m.get('status')=='solved' and all(np.isfinite(rec.get(k,float('nan'))) for k in required)
            and rec.get('x_sha256')==m['x_sha256'],'Parent is not the evaluated and solved signed field')
    require(0<gate['inner']<=2e-5 and 0<gate['force']<=1e-7 and 0<gate['curvature']<=3e-6 and
            rec['projected_inf']<=gate['inner'] and rec['fixed_section_lambda_min']>1e-7
            and rec.get('fixed_section_minimum_resolved') is True and rec['registration_min_eigen_mm2']>0 and rec['gauge_inf']<1e-8 and
            np.max(abs(np.asarray(rec['actual_C_S_mm'])-[m['C_mm'],0.]))<1e-8,
            'Parent failed its signed section stationarity, frame or control contract')
    require(abs(rec['finite_section_force_correction_N'])<=gate['force'] and
            abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm'])<=.1*gate['curvature'],
            'Parent force or Schur complement is not resolved on its fixed section')
    if m['mode'] in ('fold','reaction_root'):
        require(max(abs(rec['force_N']),abs(rec['relaxed_radial_force_N']))<=gate['force'],
                'Parent radial force was not resolved')
    if m['mode']=='reaction_root':
        k,direct=rec['k_N_per_mm'],rec['direct_schur_N_per_mm']
        require(np.sign(k)==np.sign(direct) and min(abs(k),abs(direct))>abs(k-direct)
                and rec.get('radial_type')==('minimum' if k>0 else 'saddle'),'Parent radial root type is unresolved')
    if m['mode'] in ('fold','reaction_minimum'):
        require(abs(rec['k_N_per_mm'])<=gate['curvature'],'Parent curvature was not resolved')
        details=rec['directional_condition']
        require(details['transverse_dk_dC'] and (m['mode']!='fold' or details['fold_rank_resolved']),
                'Parent directional derivatives do not resolve the claimed root type')
        if m['mode']=='reaction_minimum':
            require(rec['directional_hessian_derivatives']['richardson'][0]>0,'Parent force extremum is not a minimum')


def directional_condition(rec,detail,h,C0):
    coarse,half,fine=(np.asarray(detail[k]) for k in ('coarse','half','richardson'))
    rh=rec['dr_dh_N_per_mm']
    sec=np.asarray(detail['relaxed_dr_dh_secants'])
    rherr=float(max(abs(sec-rh)))
    dk=np.maximum(abs(half-coarse),abs(fine-half))
    matrix=np.array([[rh,rec['k_N_per_mm']],[fine[1],fine[0]]])
    dA=np.array([[rherr,abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm'])],[dk[1],dk[0]]])
    # Both residual rows now have force units and both columns refer to a
    # fractional wall/amplitude change. Elementwise errors bound the 2-norm
    # of the observed step and half-step disagreement (Frobenius bound).
    scale=np.array([[h,C0],[C0*h,C0*C0]])
    A=matrix*scale
    bounds=np.linalg.norm(dA*scale)+16*np.finfo(float).eps*np.linalg.norm(A)
    ss=np.linalg.svd(A,compute_uv=False)
    resolved_h=bool(np.all(np.sign(sec)==np.sign(rh)) and abs(rh)>rherr)
    resolved_C=bool(np.sign(coarse[0])==np.sign(half[0])==np.sign(fine[0]) and abs(fine[0])>dk[0])
    return dict(analytic_dr_dh=rh,dr_dh_secants=sec.tolist(),dr_dh_observed_error=rherr,
         transverse_dr_dh=resolved_h,transverse_dk_dC=resolved_C,scaled_J_N=A.tolist(),
         scaled_singular_values_N=ss.tolist(),scaled_condition=float(ss[0]/ss[-1]) if ss[-1]>0 else None,
         scaled_observed_derivative_error_bound_N=float(bounds),
         fold_rank_resolved=bool(resolved_h and resolved_C and ss[-1]>bounds))


def adjust_amplitude(x,initial_C,requested_C,lift,off,rows):
    if requested_C is None or abs(requested_C-initial_C)<=16*np.finfo(float).eps*max(1.,abs(initial_C)):
        return x,float(initial_C)
    return x+lift@([requested_C,0.]-off-rows@x),float(requested_C)


def verify_one_ulp_replay():
    # A signed field can satisfy tolerance while differing from its constraint
    # by one ULP. Restoring it must preserve a previously accumulated integral.
    x=np.array([np.nextafter(1.,2.),0.])
    eye=np.eye(2)
    original=digest(x)
    same,_=adjust_amplitude(x,1.,1.,eye,np.zeros(2),eye)
    moved,C=adjust_amplitude(x,1.,1.125,eye,np.zeros(2),eye)
    require(x[0]!=1. and digest(same)==original and moved[0]==C==1.125,'ULP replay or real retarget calibration failed')


def prepare(a,plan):
    sources=source_id(a,plan)
    model=FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    require(len(model.enrichment)==15 and abs(model.natural_C-plan['C0_mm'])<1.e-10,
            'Native 64x128 normalization or enrichment differs')
    parent={}
    raw_grid=grid_identity(model)
    if a.from_state:
        x,m,prior_geometry=load_state(a.from_state,a.from_sha,SCHEMA,a.plan_sha)
        old=m['K']
        require(m['source_sha256']==sources and m['M']==5 and
                (a.K==old or (old,a.K) in ((25,33),(33,49))),'Unverified source or non-nested parent')
        changed_controls=((a.h_mm is not None and a.h_mm!=m['h_mm']) or
                          (a.c_fraction is not None and abs(a.c_fraction-m['C_over_C0'])>1e-14))
        if a.K>old or a.order!=m['order'] or a.mode!=m['mode'] or changed_controls:
            trusted_parent(m)
        if old!=25:
            model=nested_shell(model,old)
        h,C=m['h_mm'],m['C_mm']
        parent=dict(checkpoint_sha256=a.from_sha,x_sha256=digest(x),prior_status=m['status'],
                    prior_mode=m['mode'],prior_order=m['order'],prior_K=old,prior_h=h,prior_C=C)
        if a.K>old:
            new=nested_shell(model,a.K)
            x,parent['six_jet_transfer']=transfer(model,new,x,{'degree':plan['angle_deg']})
            model=new
    else:
        require(a.K==25,'A richer level requires a signed corrected preceding physical space')
        state=plan['initial_states'][a.native_label]
        if a.native_member:
            x,h,C,native_record=native_state(a.native_member,state)
        else:
            require(a.native_label=='center','Only the center belongs to the originally published 1261-state ZIP')
            x,h,C,native_record=archived_center(a,plan)
        parent=dict(native_label=a.native_label,order=state['order'],npz_sha256=state['npz_sha256'],x_sha256=digest(x))
    require(x.shape==(model.size,),'Coefficient count differs')
    # Construct and freeze the original metric at h=.024 before changing the physical wall.
    wall(model,plan['seed_h_mm'])
    solver=PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2.e-5))
    off,rows,_,_,_,lift,D,_=solver.control(plan['angle_deg'],True)
    if a.from_state:
        parent['original_physical_controls']=check_parent(model,x,off,rows,prior_geometry,m,raw_grid)
    else:
        wall(model,h)
        energy,g=model.energy_gradient(x)
        obs=model.strains(x)
        ginf=float(np.max(abs(D.T@g)))
        force=float(lift[:,0]@g)
        err={k:float(obs[k]-native_record[k]) for k in ('total_J','membrane_J','bending_J','mid_abs','surface_abs')}
        require(all(abs(err[k])<=1e-7*max(abs(native_record[k]),1e-12) for k in err) and
                abs(energy/1000-native_record['total_J'])<=1e-7*max(abs(native_record['total_J']),1e-12) and
                abs(force-native_record['amplitude_reaction_N'])<=1e-8 and
                abs(ginf-native_record['projected_gradient'])<=1e-8,'Native single-point replay of signed member differs')
        parent['native_replay']=dict(energy_J=float(energy/1000),energy_strain_differences=err,
            force_N=force,projected_inf=ginf,original_complete_tangent_min=native_record['hessian_min'],
            original_radial_stiffness_N_per_mm=native_record['radial_stiffness_N_per_mm'],
            recomputed_native_hessian=False,new_native_optimization=False)
        save(a.out/'native_seed_replay.json',parent)
        wall(model,plan['seed_h_mm'])
    require(max(abs(off+rows@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,
            'Initial physical field or preserved material ring differs')
    model._geom=Q151Geometry.from_cache(a.cache)
    spec=next(r for r in plan['rules'] if r['order']==a.order)
    rule=RadialRule(model._geom,a.order,spec['angular'],spec['cap_panels'])
    require(rule.meta['axes']['shoulder']['panels']==855,'Original shoulder partition differs')
    q=SplitQuadrature(model,rule,False)
    q.fold_output=a.out
    q.fold_external=external_blocks(a.from_block_index,a.from_block_sha)
    q.fold_coverage={}
    q.fold_skipped_indices=[]
    q.fold_cost_log=[]
    q.fold_source_contract=dict(manifest=a.plan_sha,source=sources,K=a.K,M=5,physical_grid=raw_grid,
                                fixed_section_D=digest(D),lift=digest(lift[:,0]))
    if a.h_mm is not None:
        h=a.h_mm
    initial_digest=digest(x)
    initial_C=float(C)
    requested_C=a.c_fraction*model.natural_C if a.c_fraction is not None else None
    x,C=adjust_amplitude(x,initial_C,requested_C,lift,off,rows)
    if C==initial_C:
        require(digest(x)==initial_digest,'Verified stored iterate changed during an unchanged-control replay')
        if a.from_state and m['K']==a.K:
            require(digest(x)==m['x_sha256'],'Exact space/rule replay changed the partial-integral field payload')
    metadata=dict(schema=SCHEMA,K=a.K,M=5,order=a.order,mode=a.mode,source_sha256=sources,plan_sha256=a.plan_sha,
         parent=parent,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
         fixed_section_D_sha256=digest(D),one_mm_radial_lift_sha256=digest(lift[:,0]),axes=rule.meta,
         input_pre_projection_x_sha256=initial_digest,initial_x_sha256=digest(x),
         unchanged_control_preserved_exact_bytes=bool(C==initial_C and digest(x)==initial_digest))
    metadata.update(native_grid=raw_grid,solver_tolerances=dict(inner=a.inner_target,force=a.force_target_N,
                    curvature=a.curvature_target),reference_seed_h_mm=plan['seed_h_mm'],angle_deg=plan['angle_deg'])
    selector=dict(K=a.K,order=a.order,mode=a.mode,origin=parent,requested_h=a.h_mm,requested_C_fraction=a.c_fraction,
                  plan=a.plan_sha,tolerances=metadata['solver_tolerances'],source=sources)
    metadata['run_identity']=hashlib.sha256(json.dumps(selector,sort_keys=True).encode()).hexdigest()
    return model,q,off,rows,lift,D,x,float(h),float(C),metadata


def run(a,plan):
    model,q,off,rows,lift,D,x,h,C,meta=prepare(a,plan)
    meta.update(complete_physical_fold_certificate=False,local_bracket_verified=False,
                radial_rule_convergence_verified=False,displacement_space_convergence_verified=False)
    C0=model.natural_C
    log=[]
    geometry=geometry_evidence(model,off,rows)
    last_jet_hash=None
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget ended; continue from the last stored field')
    def snapshot(stage,observation=None):
        state=dict(meta,h_mm=float(h),C_mm=float(C),C_over_C0=float(C/C0),status=stage,
                   trace=log,latest_observation=observation,source_block_coverage=dict(q.fold_coverage),
                   incompatible_block_index_count=len(q.fold_skipped_indices),
                   last_incompatible_block_index=(q.fold_skipped_indices[-1] if q.fold_skipped_indices else None))
        nonlocal last_jet_hash
        x_hash=digest(x)
        if last_jet_hash!=x_hash:
            geometry['jets']=sampled_jets(model,x)
            last_jet_hash=x_hash
        return save_state(a.out,x,state,geometry)
    def valid():
        require(.001<=h<=1.3 and .38<=C/C0<=1.03,'Fold continuation left the original parameter bounds')
        require(max(abs(off+rows@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,
                'Iterate left the original registered fixed-C section')
        require(model.strains(x)['registration_min_eigen_mm2']>0,'Proper registered pose is unavailable')
    for outer in range(a.outer_steps+1):
        guard()
        valid()
        wall(model,h)
        for inner in range(a.inner_steps+1):
            valid()
            snapshot('assembling_source_section')
            begin=time.monotonic()
            sample_offset=len(q.fold_cost_log)
            rec,dx,sens=full_section(q,x,D,lift[:,0],guard)
            rec['full_section_wall_seconds_including_dense_spectrum']=time.monotonic()-begin
            rec['full_section_passes']=q.fold_cost_log[sample_offset:]
            observed=off+rows@x
            rec.update(outer=outer,inner=inner,h_mm=h,C_mm=C,x_sha256=digest(x),
                       actual_C_S_mm=observed.tolist(),gauge_inf=float(max(abs(model.gauge@x))),
                       registration_min_eigen_mm2=float(model.strains(x)['registration_min_eigen_mm2']))
            log.append(rec)
            snapshot('assessed_source_section',rec)
            force_resolved=(sens is None or abs(rec['finite_section_force_correction_N'])<=a.force_target_N)
            schur_resolved=(sens is None or abs(rec['k_N_per_mm']-rec['direct_schur_N_per_mm'])<=.1*a.curvature_target)
            if rec['projected_inf']<=a.inner_target and force_resolved and schur_resolved:
                break
            require(inner<a.inner_steps,'Requested section Newton budget exhausted; use the saved field')
            steps=np.power(.5,np.arange(12))
            begin=time.monotonic()
            sample_offset=len(q.fold_cost_log)
            energies,areas=section_line(q,x,dx,steps,guard)
            accepted=None
            for j,t in enumerate(steps):
                if np.isfinite(energies[j]) and areas[j]>0 and energies[j] < 1000*rec['energy_J']:
                    accepted=float(t)
                    break
            if accepted is None:
                # At an energy difference of order rounding, require an actual
                # gradient reduction as in the frozen reference solver.
                band=5e-12*max(1.,abs(1000*rec['energy_J']))
                for j,t in enumerate(steps):
                    if areas[j]<=0 or abs(energies[j]-1000*rec['energy_J'])>band:
                        continue
                    trial_g=source_gradient(q,x+t*dx,guard)
                    if np.max(abs(D.T@trial_g))<rec['projected_inf']:
                        accepted=float(t)
                        rec['roundoff_band_gradient_verified']=True
                        break
            require(accepted is not None,'Section descent failed; the last field and original inertia are preserved')
            rec['line_wall_seconds_including_roundoff_checks']=time.monotonic()-begin
            rec['line_passes']=q.fold_cost_log[sample_offset:]
            rec['newton_step']=accepted
            x=x+accepted*dx
        if sens is None:
            snapshot('fixed_section_inertia_unresolved_or_nonpositive',rec)
            return
        w,vh=sens
        r,k=rec['force_N'],rec['k_N_per_mm']
        if a.mode=='section':
            snapshot('solved',rec)
            return
        if a.mode=='reaction_root':
            direct_k=rec['direct_schur_N_per_mm']
            schur_error=abs(k-direct_k)
            if np.sign(k)!=np.sign(direct_k) or min(abs(k),abs(direct_k))<=schur_error:
                rec['radial_type']='unresolved'
                snapshot('radial_root_stiffness_unresolved',rec)
                return
            dh,dc=0.,-r/k
            hit=max(abs(r),abs(rec['relaxed_radial_force_N']))<a.force_target_N
        else:
            begin=time.monotonic()
            sample_offset=len(q.fold_cost_log)
            deriv,detail=curvature_derivatives(q,x,w,vh,lift[:,0],k,.001*C0,.001*h,guard)
            rec['derivative_wall_seconds']=time.monotonic()-begin
            rec['derivative_passes']=q.fold_cost_log[sample_offset:]
            rec['directional_hessian_derivatives']=detail
            condition=directional_condition(rec,detail,h,C0)
            rec['directional_condition']=condition
            kc,kh=deriv
            if not np.isfinite(deriv).all() or not condition['transverse_dk_dC'] or (
                    a.mode=='fold' and not condition['fold_rank_resolved']):
                snapshot('directional_rank_unresolved',rec)
                return
            if a.mode=='reaction_minimum':
                dh,dc=0.,-k/kc
                hit=abs(k)<a.curvature_target
            else:
                J=np.array([[rec['dr_dh_N_per_mm'],k],[kh,kc]])
                dh,dc=np.linalg.solve(J,-np.array([r,k]))
                hit=(max(abs(r),abs(rec['relaxed_radial_force_N']))<a.force_target_N and abs(k)<a.curvature_target)
            half,coarse=np.asarray(detail['half']),np.asarray(detail['coarse'])
            # The directional truncation diagnostic is retained independently
            # of central-root convergence and the two-sided physical bracket.
            rec['derivative_relative_half_full']=[float(abs(u-v)/abs(u)) if u else None for u,v in zip(half,coarse)]
        rec['predicted_correction_h_C_mm']=[float(dh),float(dc)]
        if hit and abs(dh)<=.001*h and abs(dc)<=.001*C0:
            if a.mode=='reaction_minimum' and min(float(detail['coarse'][0]),float(detail['half'][0]),float(kc))<=0:
                snapshot('force_minimum_curvature_unresolved',rec)
                return
            if a.mode=='reaction_root':
                rec['radial_type']='minimum' if k>0 else 'saddle'
            if a.mode=='fold':
                rec['transversality_observed']=dict(dr_dh_N_per_mm=rec['dr_dh_N_per_mm'],
                    dk_dC_N_per_mm2=float(kc),coarse_dk_dC_N_per_mm2=detail['coarse'][0],
                    half_dk_dC_N_per_mm2=detail['half'][0])

            # A stationary source section plus solved local scalar equations is a
            # candidate. Lower/upper side confirmation and adjacent K remain separate.
            snapshot('solved',rec)
            return
        if outer==a.outer_steps:
            snapshot('outer_iteration_budget',rec)
            return
        scale=min(1.,.03*h/max(abs(dh),1.e-30),.03*C0/max(abs(dc),1.e-30))
        old_h,old_c=h,C
        h=float(h+scale*dh)
        C=float(C+scale*dc)
        x=x+scale*(dh*vh+dc*w)
        x=x+lift@([C,0.]-off-rows@x)
        rec['trial_to_h_C_mm']=[h,C]
        rec['damping']=scale
        require((h,C)!=(old_h,old_c),'Fold corrector made no representable step')
    raise AssertionError('unreachable')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--angle',type=int,choices=tuple(PLANS),default=90)
    p.add_argument('--K',type=int,choices=(25,33,49),required=True)
    p.add_argument('--order',type=int,choices=(3,5),required=True)
    p.add_argument('--mode',choices=('section','fold','reaction_root','reaction_minimum'),default='fold')
    src=p.add_mutually_exclusive_group(required=True)
    src.add_argument('--native-member',type=Path)
    src.add_argument('--original-archive',type=Path)
    src.add_argument('--fetch-original',action='store_true')
    src.add_argument('--from-state',type=Path)
    p.add_argument('--from-sha')
    p.add_argument('--from-block-index',type=Path)
    p.add_argument('--from-block-sha')
    p.add_argument('--native-label',choices=('center','saddle','high_min'),default='center')
    p.add_argument('--h-mm',type=float)
    p.add_argument('--c-fraction',type=float)
    p.add_argument('--inner-target',type=float,default=1e-8)
    p.add_argument('--force-target-N',dest='force_target_N',type=float,default=1e-7)
    p.add_argument('--curvature-target',type=float,default=3e-6)
    p.add_argument('--outer-steps',type=int,default=8)
    p.add_argument('--inner-steps',type=int,default=8)
    p.add_argument('--minutes',type=float,default=260.)
    a=p.parse_args()
    numeric=[a.minutes,a.inner_target,a.force_target_N,a.curvature_target]+[v for v in (a.h_mm,a.c_fraction) if v is not None]
    if (not np.isfinite(numeric).all() or bool(a.from_state)!=bool(a.from_sha)
        or bool(a.from_block_index)!=bool(a.from_block_sha)
        or not 0<a.inner_target<=2e-5 or not 0<a.force_target_N<=1e-7 or not 0<a.curvature_target<=3e-6
        or min(a.outer_steps,a.inner_steps)<0 or a.minutes<=0):
        p.error('A continuation state requires its exact SHA; positive stationarity target and nonnegative limits are required')
    plan_name,a.plan_sha=PLANS[a.angle]
    planpath=a.base/'parameters'/plan_name
    require(sha(planpath)==a.plan_sha and json.loads(planpath.read_bytes())['angle_deg']==a.angle,'Source manifest differs')
    verify_one_ulp_replay()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(prefix='new-source-verified-native-grid-',dir=a.grid_dir) as fresh:
            a.fresh_native_grid=Path(fresh)
            run(a,json.loads(planpath.read_bytes()))
    except TimeoutError as exc:
        save(a.out/'incomplete.json',dict(schema=SCHEMA,mode=a.mode,K=a.K,order=a.order,
             status='time_budget',message=str(exc)))
    except Exception as exc:
        save(a.out/'incomplete.json',dict(schema=SCHEMA,mode=a.mode,K=a.K,order=a.order,
             status='incomplete',exception=type(exc).__name__,message=str(exc)))
        raise
    finally:
        save_block_manifest(a.out)


if __name__=='__main__':
    main()
