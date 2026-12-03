"""Compare the actual K49 and new K57 equilibria in the same full 48-direction material phase family."""
import argparse
from copy import copy
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
import traceback
from types import SimpleNamespace

import numpy as np

import phase_carrier_archive_and_chart_4f20805d as chart
import amplitude_actual_F1p875_registered_K41_to_K49_4f20805d as parent49
import amplitude_phase_F1p875_extended_source_4f20805d as previous
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_branch_source_levels_4f20805d as branches
import fold_source_checkpoint_4f20805d as cp
import amplitude_radial_finish_4f20805d as finish
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

family,rank,theta=previous.family,previous.rank,previous.theta
require=previous.require


def original(a,plan,tmp):
    s=plan['actual']
    run,att,case,_,_=s['producer'].split('/')
    mf=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mf)==s['receipt_sha256'],'Changed actual K49 source manifest')
    names=[s['document'],s['member']]
    folder,proof=spectra.fetch_members(a,s['producer'],names,tmp)
    doc=json.loads((folder/s['document']).read_bytes())
    out=json.loads(mf.read_bytes())['outputs']
    require(proof['members']==dict(zip(names,[s['document_sha256'],s['npz_sha256']],strict=True)) and
            out[s['member']]['npy_raw_payload_sha256']['x.npy']==s['x_sha256'] and
            doc['correction']['x_sha256']==s['x_sha256'] and doc['contract']==s['contract'] and
            doc['complete'] and doc['source_stationarity_all_three'] and doc['G3_to_G5']['all_primary_2pct'] and
            doc['G5_to_half_step']['all_primary_2pct'] and doc['same_carrier_transform'] and
            [doc[k] for k in ('target_K','M','h_mm','degree','fixed_phase_spacing_deg')]==[49,5,.1,5,1.875],
            'Changed signed source K49 equilibrium or carrier')
    ref=plan['phase_carrier']
    f=a.base/ref['path']
    require(radial.sha(f)==ref['sha256'],'Different original accepted carrier')
    carrier=json.loads(f.read_bytes())
    require(carrier['contract']==ref['contract'] and carrier['correction']['x_sha256']==doc['actual_parent_x_sha256']
            and carrier['complete'] and carrier['phase_density_qualified'],'Wrong original signed phase representation')
    return nested.checked_x(folder/s['member'],s['x_sha256'],s['contract']),doc,carrier,proof


def recover(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different radial continuation')
    out=mf['outputs']
    names=[n for n in ['K57_result.json','K57_progress.json','states/K57_corrected.npz',
        'G5/states/g5_readback_partial.npz','G5_half/states/g5_readback_partial.npz'] if n in out]
    if 'K57_result.json' not in names:
        require('physical_phase_chart/selected.json' in out and not any(n.startswith('states/K57') for n in out),
                'Partial physical state lacks its signed identity')
        return
    folder,_=spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'K57_result.json').read_bytes())['contract']==contract,'Different parent or target')
    if 'K57_progress.json' in names:
        pr=json.loads((folder/'K57_progress.json').read_bytes())
        require(pr['contract']==contract and pr['state_name']==f"K57_step{int(pr['iteration']):03d}.npz",
                'Different physical K57 partial state')
        extra='states/'+pr['state_name']
        folder,_=spectra.fetch_members(a,a.resume,[extra],tmp)
        names.append(extra)
    for n in names:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/n,dest)


def qualify(shell,solver,oldsolver,idx,x,row,g,obs):
    out=branches.qualify(shell,solver,row,x,g,obs)
    D=oldsolver.control(row['degree'],False)[6]
    p=D.T@g[idx]
    if out['active_C_nonnegative']:
        p[0]=min(0.,p[0])
    out['retained_K49_projected_inf']=float(max(abs(p)))
    return out


def run(a,plan,tmp):
    original_plan=a.base/plan['original_K57_request']
    failed=a.base/plan['prior_identity_failure']
    require(radial.sha(original_plan)==plan['original_K57_request_sha256'] and
            radial.sha(failed)==plan['prior_identity_failure_sha256'] and radial.sha(Path(chart.__file__))==plan['carrier_reader_sha256'],
            'Different source K57 request, observed failure or phase restoration module')
    signed=json.loads(original_plan.read_bytes())
    require(all(signed[k]==plan[k] for k in ('actual','phase_carrier','fixed_control')) and
            json.loads(failed.read_bytes())['complete_new_states']==0,'A prior physical result is being replaced')
    x,accepted,carrier,proof=original(a,plan,tmp)
    base41=radial.FreeShell(a.cache,48,128,41,5,.1,angles=previous.phase_angles(3.75),grid_dir=a.grid_dir)
    base41._geom=radial.Q151Geometry.from_cache(a.cache)
    rules=[radial.RadialRule(base41._geom,g,256,c) for g,_,c in radial.RULES]
    half=copy(rules[1])
    half.u=rules[1].u+np.pi/256
    half.meta=dict(rules[1].meta,u_sha256=radial.digest(half.u),angular_offset_radian=float(np.pi/256))
    payload,selection=chart.select(a,plan,carrier,tmp)
    direct=selection['signed_K49_phase_chart_exact']
    family41,rep=chart.apply(base41,rules,tmp/'physical-carriers',payload,selection)
    require(family41.size==1452 and base41.grid.q[base41.rings].tolist()==carrier['native_ring_q'],
            'Different native material ring or physical K41 family')
    x49=x
    actual41,report41,evidence41=parent49.original(a,plan['actual_zero_tail_K41'],tmp)
    require(report41['contract']==carrier['contract'] and len(actual41)==1452 and not np.any(actual41[-48:]) and
            radial.digest(actual41[:-48])==report41['parent_x_sha256'],'Original F1.875 K41 state is not its true zero-tail field')
    zero41,independent=family.audit_family(family41,actual41[:-48])
    require(independent['passed'] and np.array_equal(zero41,actual41),'Retained K41 physical representation changed')
    all_native={k:v['original_sha256'] for k,v in family41.material_table.native_proof.items()}
    require(len(all_native)==4 and all(v['same'] for v in family41.material_table.native_proof.values()),
            'Changed official four native charts on the selected physical dictionary')
    native_match=all(v==carrier['rebuilt_native_source'][k]['original_sha256'] for k,v in all_native.items())
    scope='direct_signed_K49_after_exact_transform_recovery' if direct else 'independent_K57_from_signed_zero_tail_K41'
    native=nested.nested_shell(base41,49)
    old=nested.nested_shell(family41,49)
    old.parent=native
    old.whitening=None
    raw57=nested.nested_shell(base41,57)
    target=nested.nested_shell(old,57)
    target.parent=raw57
    target.whitening=None
    idx=cp.indices_for_parent(target,49)
    y=np.zeros(target.size)
    ids41=cp.indices_for_parent(old,41)
    source=old if direct else family41
    source_indices=idx if direct else idx[ids41]
    seed_x=x49 if direct else actual41
    y[source_indices]=seed_x
    require(len(x49)==old.size==len(idx)==1716 and target.size==1980 and target.size-len(idx)==264 and
            np.array_equal(y[source_indices],seed_x) and np.count_nonzero(np.delete(y,source_indices))==0 and
            all(l is r for l,r in zip(target.basis.extra,old.basis.extra,strict=True)) and
            raw57.size+48==target.size and target.material_table is old.material_table and
            target.long_masks is old.long_masks,'Signed phase vectors or radial nesting changed')
    probe_registration=parent49.register_transfer_probes(old.material_table)
    radial.save(a.out/'transfer_probe_coordinates.json',probe_registration)
    errors=[cp.max_relative(l,r) for l,r in zip(cp.sampled_jets(source,seed_x),cp.sampled_jets(target,y),strict=True)]
    gauges=cp.max_relative(target.gauge[:,source_indices],source.gauge)
    markers=cp.max_relative(target.observables[:,source_indices],source.observables)
    require(max(errors)<=1e-9 and gauges<=1e-9 and markers<=1e-10 and
            max(abs(source.natural_observables-target.natural_observables))<=1e-10 and
            previous.sampler_audit(target,require=False)['passed'],'Physical field, original gauge or sampler changed')
    contract=nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),producer=proof,
        actual_K49=radial.digest(x49),initial_physical_source=radial.digest(seed_x),scope=scope,target_K=57,carrier=rep['change_of_coordinates_sha256'],
        original_mask=rep['frequency_mask_sha256_complex'],selection_module=radial.sha(Path(chart.__file__)),
        operators={Path(t.__file__).name:radial.sha(Path(t.__file__)) for t in (previous,parent49,family,rank,branches,nested)},
        rules=[s.meta for s in [*rules,half]]))
    recover(a,tmp,contract)
    fp=a.out/'K57_result.json'
    if fp.exists():
        doc=json.loads(fp.read_bytes())
        require(doc['contract']==contract,'Different resumed K57 contract')
        if doc.get('complete'):
            return
    else:
        doc=dict(schema='q151-h010-alpha5-real-source-K57-portable-phase-chart-v2',contract=contract,parent=proof,
            comparison_K49_x_sha256=radial.digest(x49),seed_x_sha256=radial.digest(seed_x),
            seed_npz_sha256=plan['actual']['npz_sha256'] if direct else plan['actual_zero_tail_K41']['npz_sha256'],
            actual_seed_proof=proof if direct else evidence41,route=scope,original_native_samples_exact=native_match,
            historical_source_normalization_recovered=direct,source_carrier_representation=rep,original_zero_tail_transfer=independent,
            source_physical_frame=[48,128],h_mm=.1,degree=5.,M=5,fixed_phase_spacing_deg=1.875,
            actual_seed_K=49 if direct else 41,comparison_K=49,target_K=57,retained_K49_dimension=len(idx),added_to_K49=264,
            source_seed_retained_dimension=len(source_indices),source_seed_zero_added_coordinates=target.size-len(source_indices),
            transfer_probe_coordinates=probe_registration,six_jet_relative=errors,whitening_gauge_rows_relative=gauges,two_material_rows_relative=markers,
            same_carrier_transform=direct,comparison_K49_phase_coefficients_max_abs=float(max(abs(x49[-48:]))),
            current_seed_phase_coefficients_max_abs=float(max(abs(seed_x[-48:]))),
            through_original_member=accepted['correction']['member'] if direct else report41['correction']['member'],complete=False)
        radial.save(fp,doc)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('K57 stage budget')
    if 'selected_phase_Gauss_checks' not in doc:
        newcheck=family.independent_gauss(family41,rules)
        doc['selected_phase_Gauss_checks']=newcheck
        radial.save(fp,doc)
    require(doc['selected_phase_Gauss_checks']['all_normalized_sources_resolved'],'The selected physical carriers fail independent six-jet checks')
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    zero=np.zeros(target.size)
    H=cartesian_tangent(target,zero)
    skew=np.linalg.norm(H-H.T)/max(1.,np.linalg.norm(H))
    require(skew<=1.e-7,'Asymmetric target natural tangent')
    target._reference=(H+H.T)/2
    del H
    action=target.hessian_action(zero)
    expected=cp.reference_probes(target.size)
    probed=[cp.max_relative(target._reference@q,action(q)) for q in expected.T]
    require(max(probed)<=2e-8,'New complete native natural tangent differs from physical HVP')
    old._reference=target._reference[np.ix_(idx,idx)].copy()
    raw57._reference=target._reference[:raw57.size,:raw57.size].copy()
    native._reference=old._reference[:native.size,:native.size].copy()
    base57,base49=radial.PathSolver(raw57,opts),radial.PathSolver(native,opts)
    parent_rank=rank.check(old,base49,None,guard)
    require(parent_rank['identified'],'Cannot reconstruct the accepted old coordinate normalization')
    oldsolver=radial.PathSolver(old,opts)
    seed_solver=oldsolver
    if not direct:
        family41._reference=old._reference[np.ix_(ids41,ids41)].copy()
        base41._reference=family41._reference[:base41.size,:base41.size].copy()
        check41=rank.check(family41,radial.PathSolver(base41,opts),None,guard)
        require(check41['identified'],'The actual K41 subspace lost natural rank')
        seed_solver=radial.PathSolver(family41,opts)
        doc['true_seed_K41_current_natural_rank']=check41
    doc['target_native_rank']=rank.check(target,base57,None,guard)
    doc['new_natural_tangent_HVP_relative']=probed
    cache=tmp/'G3-tiles'
    cache.mkdir(exist_ok=True)
    safe=set()
    for chart_name,(qs,_) in rules[0].axes.items():
        for side in (1,-1):
            for i in range(0,len(qs),8):
                safe.add((chart_name,side,radial.digest(qs[i:i+8]),radial.digest(rules[0].u)))
    target.coarse_sample_cache=dict(safe=safe,path=cache,bytes=0,
        budget=min(18*1024**3,max(0,shutil.disk_usage(cache).free-3*1024**3)))
    offset=copy(rules[0])
    offset.u=rules[0].u+np.pi/256
    offset.meta=dict(rules[0].meta,u_sha256=radial.digest(offset.u),angular_offset_radian=float(np.pi/256))
    for name,rule in [('target_G3_rank',rules[0]),('target_G3_half_rank',offset)]:
        if name not in doc:
            doc[name]=rank.check(target,base57,rule,guard)
            radial.save(fp,doc)
    if not all(doc[k]['identified'] for k in ('target_native_rank','target_G3_rank','target_G3_half_rank')):
        doc.update(complete=True,status='actual_new_space_rank_unresolved',radial_space_qualified=False)
        radial.save(fp,doc)
        return
    solver=radial.PathSolver(target,opts)
    row=dict(degree=5.,target_mm=None)
    q=theta.DuringBudget(target,rules[0],False)
    q.deadline=a.deadline
    if 'embedded_G3' not in doc:
        obs,g,_=q.evaluate(y)
        embedded=qualify(target,solver,oldsolver,idx,y,row,g,obs)
        keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
        signed=accepted['G3'] if direct else report41['G3']
        own=seed_solver.control(row['degree'],False)[6].T@g[source_indices]
        if embedded['active_C_nonnegative']:own[0]=min(0.,own[0])
        require(all(abs(obs[k]-signed[k])<=1e-12+1e-8*abs(obs[k]) for k in keys) and max(abs(own))<=radial.GATE and
            abs(embedded['C_mm']-signed['C_mm'])<=1e-8 and abs(embedded['S_mm']-signed['S_mm'])<=1e-8,
            'Transferred physical seed failed energy, strain, control or its own original source section replay')
        embedded['actual_seed_subspace_projected_inf']=float(max(abs(own)))
        doc['embedded_G3']=embedded
        radial.save(fp,doc)
    usable=lambda r:theta.usable(r) and r['retained_K49_projected_inf']<=radial.GATE
    if 'correction' not in doc:
        if usable(doc['embedded_G3']):
            z=y
            hist=[]
            coarse=doc['embedded_G3']
        else:
            progress=a.out/'K57_progress.json'
            start=json.loads(progress.read_bytes())['iteration'] if progress.is_file() else 0
            z,hist,measured,_=branches.feasible_solve(a,target,solver,row,q,y,57,contract)
            obs,g,_=q.evaluate(z)
            coarse=qualify(target,solver,oldsolver,idx,z,row,g,obs)
            if not usable(coarse):
                last=hist[-1]
                stop=last.get('stop')
                evidence=dict(iteration=int(last['i']),starting_iteration=int(start),steps_per_budget=a.max_steps,
                    full_source_projected_inf=coarse['projected_inf'],
                    retained_K49_projected_inf=coarse['retained_K49_projected_inf'],gate=radial.GATE,
                    x_sha256=radial.digest(z),candidate_member=str(measured.relative_to(a.out)),
                    candidate_npz_sha256=radial.sha(measured),actual_line_search_stop=stop)
                if stop is None and last['i']==start+a.max_steps:
                    saved=json.loads(progress.read_bytes())
                    require(saved['contract']==contract and saved['x_sha256']==evidence['x_sha256'] and
                        saved['iteration']==last['i'],'Budget has no matching resumable true field')
                    doc.update(complete=False,status='G3_iteration_budget',latest_unqualified_G3=coarse,
                        partial_evidence=evidence,radial_space_qualified=False)
                    radial.save(fp,doc)
                    raise TimeoutError('K57 source correction needs more iterations at the saved K57_progress state')
                doc['correction_stop']=dict(evidence,kind='line_search_stalled' if stop else
                    'retained_residual_or_physical_checks_unresolved_at_full_residual_stop')
        field=a.out/'states/K57_corrected.npz'
        nested.write_x(field,z,contract,len(hist))
        doc.update(correction=dict(member='states/K57_corrected.npz',npz_sha256=radial.sha(field),
            x_sha256=radial.digest(z),accepted_steps=sum('accepted_step' in item for item in hist)),G3=coarse)
        radial.save(fp,doc)
    doc['temporary_G3_cache_bytes']=target.coarse_sample_cache['bytes']
    del target.coarse_sample_cache
    shutil.rmtree(cache)
    del q
    gc.collect()
    field=doc['correction']
    checked=a.out/field['member']
    require(radial.sha(checked)==field['npz_sha256'],'Different K57 coefficients')
    z=nested.checked_x(checked,field['x_sha256'],contract)
    for label,rule in [('G5',rules[1]),('G5_half',half)]:
        if label not in doc:
            guard()
            dest=a.out/label
            dest.mkdir(exist_ok=True)
            sig=nested.signature(dict(state=radial.digest(z),rule=rule.meta,contract=contract))
            obs,g,n,resumed=finish.readback(rule,target,z,SimpleNamespace(out=dest,chunk=32),sig)
            doc[label]=qualify(target,solver,oldsolver,idx,z,row,g,obs)
            doc[label].update(radial_chunks=n,resumed_chunks=resumed)
            radial.save(fp,doc)
    space=theta.compare(accepted['G5'],doc['G5'])
    integration=theta.compare(doc['G3'],doc['G5'])
    azimuth=theta.compare(doc['G5'],doc['G5_half'])
    all_g=all(usable(doc[k]) for k in ('G3','G5','G5_half'))
    doc.update(status=doc.get('correction_stop',{}).get('kind','evaluated'),complete=True,K49_to_K57=space,G3_to_G5=integration,G5_to_half_step=azimuth,
        source_stationarity_all_three=all_g,adjacent_same_control_observables_qualified=bool(all_g and all(k['all_primary_2pct'] for k in (space,integration,azimuth))),
        radial_space_qualified=bool(direct and all_g and all(k['all_primary_2pct'] for k in (space,integration,azimuth))),
        reported_K49_and_K57_share_actual_direct_parent=direct,
        other_angles_and_thicknesses_verified=False)
    radial.save(fp,doc)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=265.)
    parser.add_argument('--max-steps',type=int,default=60)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong actual K57 source request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as work:
            run(a,json.loads(a.plan.read_bytes()),Path(work))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',reason=str(e),exception=type(e).__name__,
            frames=[dict(module=Path(frame.filename).name,line=frame.lineno,method=frame.name)
                    for frame in traceback.extract_tb(e.__traceback__)[-12:]]))
        raise


if __name__=='__main__':
    main()
