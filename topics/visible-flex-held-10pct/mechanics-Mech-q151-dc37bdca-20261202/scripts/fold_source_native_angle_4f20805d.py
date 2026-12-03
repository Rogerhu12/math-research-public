"""Continue an authenticated native-angle fold on the original source Koiter rules.

The original registered material rings, reference thickness, physical bounds,
full source tangent and final scalar tests are retained. Optional source-gradient
pre-relaxation supplies an iterate only; the original complete section remains
the acceptance calculation. No previously accepted native fold is recomputed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
import fold_source_center_4f20805d as core
from fold_source_center_4f20805d import (
    SCHEMA,require,trusted_parent,adjust_amplitude,verify_one_ulp_replay,
    native_state,nested_shell,transfer,PathSolver,RadialRule,SplitQuadrature,
    digest,save,sha,external_blocks,save_block_manifest,section_line,source_gradient,
    curvature_derivatives,full_section,wall,check_parent,geometry_evidence,
    grid_identity,load_state,sampled_jets,save_state,FreeShell,Q151Geometry,
    directional_condition)
from fold_source_inner_relax_4f20805d import relax_section


def source_id(a,plan):
    files=core.source_id(a,plan)
    for name in (Path(__file__).name,'fold_source_inner_relax_4f20805d.py'):
        files[name]=sha(Path(__file__).with_name(name))
    return files


def archived_native(a,plan,label):
    source=plan['source_archive']
    receipt=a.base/'results'/'runs'/str(source['run'])/('extension-1-'+source['case'])/'run.json'
    require(sha(receipt)==source['receipt_sha256'],'The signed original Actions manifest differs')
    manifest=json.loads(receipt.read_bytes())
    require(manifest['source_sha']==plan['original_revision'] and manifest['solver_step']=='success',
            'The source native solve is not the actual completed producer')
    certificate=a.base/plan['native_archive_audit']['path']
    require(sha(certificate)==plan['native_archive_audit']['sha256'],'The first binary reception certificate differs')
    proof=json.loads(certificate.read_bytes())
    require(proof['original_run_sha256']==source['receipt_sha256'] and
            proof['archive_sha256']==source['sha256'] and proof['checked_samples']==plan['native_samples'] and
            proof['new_equilibria']==0 and proof['new_field_integrations']==0,
            'The native fields were not authenticated by the stated original-archive reception')
    physical=a.base/'results'/'runs'/str(source['run'])/('extension-1-'+source['case'])/'output/fold.json'
    require(sha(physical)==source['fold_sha256']==manifest['outputs']['fold.json']['sha256'],
            'The original native fold document differs')
    original=json.loads(physical.read_bytes())
    require(original['grid']==plan['original_grid'] and original['angle_deg']==plan['angle_deg'] and
            original['parameters']['seed_h']==plan['seed_h_mm'] and
            abs(original['C0_mm']-plan['C0_mm'])<=1e-11 and original['local_section_samples']==plan['native_samples'],
            'The original material rings, reference metric or actual sample count changed')
    declared=plan['initial_states'][label]
    found=proof['selected_actual_fields'][declared['audit_label']]
    require(found['member']==declared['path'] and found['order']==declared['order'] and
            found['npz_sha256']==declared['npz_sha256'] and found['x_sha256']==declared['x_sha256'] and
            [found['h_mm'],found['C_over_C0'],found['tangent']]==declared['key'],
            'A different actual native center or side was selected')
    entry=manifest['outputs'][declared['path']]
    require(entry['sha256']==declared['npz_sha256'] and
            entry['npy_raw_payload_sha256']['x.npy']==declared['x_sha256'],
            'The selected coefficient field is not in the signed original run')
    state=dict(declared,raw_npy_sha256=entry['npy_raw_payload_sha256'])
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
        folder=Path(scratch)
        archive=a.original_archive
        if a.fetch_original:
            subprocess.run([sys.executable,str(a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'),
                            '--out',str(folder),str(source['artifact_id'])],check=True)
            archive=folder/(str(source['artifact_id'])+'.zip')
        require(archive is not None and archive.stat().st_size==source['bytes'] and sha(archive)==source['sha256'],
                'The original native coefficient archive differs')
        target=folder/'actual_native.npz'
        with ZipFile(archive) as z:
            require(z.getinfo(declared['path']).file_size==entry['bytes'],'The native member length differs')
            target.write_bytes(z.read(declared['path']))
        result=native_state(target,state)
        require(digest(result[0])==declared['x_sha256'],'The raw native coefficient array differs')
    return result


def prepare(a,plan):
    sources=source_id(a,plan)
    model=FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    require(len(model.enrichment)==15 and abs(model.natural_C-plan['C0_mm'])<1.e-10,
            'Original registered native normalization or enrichment differs')
    parent={}
    raw_grid=grid_identity(model)
    if a.from_state:
        x,m,prior_geometry=load_state(a.from_state,a.from_sha,SCHEMA,a.plan_sha)
        old=m['K']
        require(m['source_sha256']==sources and m['M']==5 and
                (a.K==old or [old,a.K] in plan['allowed_nested_levels']),'Unverified source or non-nested parent')
        changed_controls=((a.h_mm is not None and a.h_mm!=m['h_mm']) or
                          (a.c_fraction is not None and abs(a.c_fraction-m['C_over_C0'])>1e-14))
        if a.K>old or a.order!=m['order'] or a.mode!=m['mode'] or changed_controls:
            trusted_parent(m)
        if old!=plan['original_grid'][2]:
            model=nested_shell(model,old)
        h,C=m['h_mm'],m['C_mm']
        parent=dict(checkpoint_sha256=a.from_sha,x_sha256=digest(x),prior_status=m['status'],
                    prior_mode=m['mode'],prior_order=m['order'],prior_K=old,prior_h=h,prior_C=C)
        if a.K>old:
            new=nested_shell(model,a.K)
            x,parent['six_jet_transfer']=transfer(model,new,x,{'degree':plan['angle_deg']})
            model=new
    else:
        require(a.K==plan['original_grid'][2],'A richer level requires the signed preceding source space')
        state=plan['initial_states'][a.native_label]
        if a.native_member:
            x,h,C,native_record=native_state(a.native_member,state)
        else:
            x,h,C,native_record=archived_native(a,plan,a.native_label)
        parent=dict(native_label=a.native_label,order=state['order'],npz_sha256=state['npz_sha256'],x_sha256=digest(x))
    require(x.shape==(model.size,),'Coefficient count differs')
    # Preserve the original producer's reference thickness before changing the physical wall.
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
        pre_record=None
        if a.fast_inner_steps:
            def admissible(z):
                return (max(abs(off+rows@z-[C,0.]))<1e-8 and
                        max(abs(model.gauge@z))<1e-8 and
                        model.strains(z)['registration_min_eigen_mm2']>0)
            def keep_relaxed(z,ob):
                nonlocal x
                x=z
                snapshot('pre_relaxing_source_section',ob)
            x,pre_record=relax_section(q,x,D,guard,admissible,target=a.inner_target,
                                      max_steps=a.fast_inner_steps,on_accept=keep_relaxed)
            meta.setdefault('source_gradient_pre_relaxations',[]).append(pre_record)
            snapshot('pre_relaxed_source_section')
        for inner in range(a.inner_steps+1):
            valid()
            snapshot('assembling_source_section')
            begin=time.monotonic()
            sample_offset=len(q.fold_cost_log)
            rec,dx,sens=full_section(q,x,D,lift[:,0],guard)
            rec['full_section_wall_seconds_including_dense_spectrum']=time.monotonic()-begin
            rec['full_section_passes']=q.fold_cost_log[sample_offset:]
            if inner==0 and pre_record is not None:
                require(digest(x)==pre_record['final_x_sha256'],'Pre-relaxed field changed before the full section')
                energy_gap=abs(rec['energy_J']-pre_record['final_energy_J'])
                gradient_gap=abs(rec['projected_inf']-pre_record['final_projected_inf'])
                rec['pre_relax_full_section_replay']=dict(energy_abs_J=energy_gap,
                    projected_inf_abs=gradient_gap,old_source_acceptance_unchanged=True)
                require(energy_gap<=2e-12+2e-7*abs(rec['energy_J']) and gradient_gap<=2e-9,
                        'Pre-relaxation and original full source section disagree')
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
    for name in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--K',type=int)
    p.add_argument('--order',type=int,choices=(3,5),required=True)
    p.add_argument('--mode',choices=('section','fold','reaction_root','reaction_minimum'),default='fold')
    src=p.add_mutually_exclusive_group(required=True)
    src.add_argument('--fetch-original',action='store_true')
    src.add_argument('--original-archive',type=Path)
    src.add_argument('--from-state',type=Path)
    p.add_argument('--from-sha')
    p.add_argument('--from-block-index',type=Path)
    p.add_argument('--from-block-sha')
    p.add_argument('--native-label',default='center')
    p.add_argument('--h-mm',type=float)
    p.add_argument('--c-fraction',type=float)
    p.add_argument('--inner-target',type=float,default=1e-8)
    p.add_argument('--force-target-N',dest='force_target_N',type=float,default=1e-7)
    p.add_argument('--curvature-target',type=float,default=3e-6)
    p.add_argument('--outer-steps',type=int,default=8)
    p.add_argument('--inner-steps',type=int,default=8)
    p.add_argument('--fast-inner-steps',type=int,default=24)
    p.add_argument('--pair-rules',action='store_true')
    p.add_argument('--native-paths-plan',type=Path)
    p.add_argument('--native-paths-plan-sha')
    p.add_argument('--held-archive-plan',type=Path)
    p.add_argument('--held-archive-plan-sha')
    p.add_argument('--minutes',type=float,default=255.)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(sha(a.plan)==a.plan_sha,'The exact native source and physical plan differ')
    plan=json.loads(a.plan.read_bytes())
    a.angle=plan['angle_deg']
    a.K=plan['original_grid'][2] if a.K is None else a.K
    allowed={plan['original_grid'][2]}|{k for pair in plan['allowed_nested_levels'] for k in pair}
    require(a.angle in (30,45,60) and plan['original_grid'][:2]==[48,128] and
            plan['original_grid'][2] in (21,25) and plan['original_grid'][3]==5 and plan['seed_h_mm']>0 and
            a.K in allowed and a.native_label in plan['initial_states'],'Unverified native frame or trial space')
    a.native_member=None
    require(not a.pair_rules or (a.order==3 and a.mode=='fold'),'A source pair must begin with the G3 fold center')
    numeric=[a.minutes,a.inner_target,a.force_target_N,a.curvature_target]+[
        v for v in (a.h_mm,a.c_fraction) if v is not None]
    require(np.isfinite(numeric).all() and bool(a.from_state)==bool(a.from_sha) and
            bool(a.from_block_index)==bool(a.from_block_sha) and
            0<a.inner_target<=2e-5 and 0<a.force_target_N<=1e-7 and 0<a.curvature_target<=3e-6 and
            min(a.outer_steps,a.inner_steps,a.fast_inner_steps)>=0 and a.minutes>0,
            'A signed source state and the unchanged original physical tolerances are required')
    verify_one_ulp_replay()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(bool(a.native_paths_plan)==bool(a.native_paths_plan_sha) and
            bool(a.held_archive_plan)==bool(a.held_archive_plan_sha),'Auxiliary archives require exact parameter hashes')
    auxiliary={}
    for label,path,checksum,script,script_sha in (
        ('native_h020_h080',a.native_paths_plan,a.native_paths_plan_sha,
         'returned_H150_K25_selected_cases_4f20805d.py','a1cb983360fd750107286587bf5b7370ea7fb71440df56361b2a17b06a142a48'),
        ('held_h040_compliant_free',a.held_archive_plan,a.held_archive_plan_sha,
         'contact_held_physical_readback_received_4f20805d.py','e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb')):
        if path is None:
            continue
        tool=Path(__file__).with_name(script)
        require(sha(tool)==script_sha,'The archive-only companion worker differs')
        command=[sys.executable,str(tool),'--out',str(a.out/'originals'/label),'--plan',str(path)]
        if label=='native_h020_h080':
            command+=['--plan-sha',checksum]
        else:
            command+=['--plan-sha256',checksum,'--grid-dir',str(a.grid_dir),'--include-original-compact']
        outcome=subprocess.run(command)
        auxiliary[label]=dict(exit_code=outcome.returncode,worker_sha256=script_sha,plan_sha256=checksum,
                              new_equilibria=0,new_field_integrations=0)
        save(a.out/'auxiliary_receptions.json',auxiliary)
    a.deadline=time.monotonic()+a.minutes*60.
    save(a.out/'actual_source_contract.json',dict(plan_sha256=a.plan_sha,driver_sha256=sha(Path(__file__)),
         original_native_replayed_only=True,optional_gradient_pre_relax_steps=a.fast_inner_steps,
         original_full_source_tangent_required=True))
    try:
        with tempfile.TemporaryDirectory(prefix='verified-native-angle-grid-',dir=a.grid_dir) as scratch:
            a.fresh_native_grid=Path(scratch)
            if not a.pair_rules:
                run(a,plan)
            else:
                root=a.out
                pair=dict(schema='q151-authenticated-native-angle-source-rule-pair-v1',
                          plan_sha256=a.plan_sha,K=a.K,angle_deg=a.angle,
                          original_native_solve_recomputed=False,centers={},
                          spatial_convergence_verified=False,source_side_brackets_verified=False)
                for order in (3,5):
                    a.order=order
                    a.out=root/('G'+str(order))
                    a.out.mkdir(parents=True,exist_ok=True)
                    try:
                        run(a,plan)
                    finally:
                        save_block_manifest(a.out)
                    progress=a.out/'progress.json'
                    require(progress.is_file(),'The source stage returned no signed physical state')
                    pt=json.loads(progress.read_bytes())
                    entry=dict(status=pt['status'],progress_sha256=sha(progress),
                               checkpoint_sha256=pt['checkpoint_sha256'],
                               checkpoint_file=str((a.out/pt['checkpoint_file']).relative_to(root)),
                               x_sha256=pt['x_sha256'],h_mm=pt['h_mm'],C_mm=pt['C_mm'],
                               observation=pt.get('latest_observation'))
                    pair['centers']['G'+str(order)]=entry
                    save(root/'rule_pair.json',pair)
                    if pt['status']!='solved':
                        break
                    trusted_parent(pt)
                    if order==3:
                        a.from_state=a.out/pt['checkpoint_file']
                        a.from_sha=pt['checkpoint_sha256']
                        a.from_block_index=a.from_block_sha=None
                        a.h_mm=a.c_fraction=None
                if len(pair['centers'])==2:
                    first,second=pair['centers']['G3'],pair['centers']['G5']
                    pair['same_physical_field']=first['x_sha256']==second['x_sha256']
                    pair['relative_h_to_G5']=abs(first['h_mm']-second['h_mm'])/abs(second['h_mm'])
                    pair['relative_C_to_G5']=abs(first['C_mm']-second['C_mm'])/abs(second['C_mm'])
                    pair['both_center_equations_solved']=all(v['status']=='solved' for v in pair['centers'].values())
                    save(root/'rule_pair.json',pair)
    except TimeoutError as exc:
        save(a.out/'incomplete.json',dict(status='time_budget',message=str(exc)))
    except Exception as exc:
        save(a.out/'incomplete.json',dict(status='incomplete',exception=type(exc).__name__,message=str(exc)))
        raise
    finally:
        save_block_manifest(a.out)


if __name__=='__main__':
    main()
