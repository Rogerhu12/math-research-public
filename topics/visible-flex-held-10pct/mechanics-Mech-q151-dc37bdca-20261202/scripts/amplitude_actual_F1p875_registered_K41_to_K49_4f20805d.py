"""Check meridian K41 to K49 at the actual registered 1.875-degree H010 / five-degree equilibrium."""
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


def original(a,s,tmp):
    run,att,case,_,_=s['producer'].split('/')
    mf=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mf)==s['receipt_sha256'],'Different actual F1.875 source manifest')
    names=[s['document'],s['member']]
    folder,proof=spectra.fetch_members(a,s['producer'],names,tmp)
    doc=json.loads((folder/names[0]).read_bytes())
    signed=json.loads(mf.read_bytes())['outputs'][names[1]]
    require(proof['members']==dict(zip(names,[s['document_sha256'],s['npz_sha256']],strict=True)) and
        signed['npy_raw_payload_sha256']['x.npy']==s['x_sha256'] and doc['correction']['x_sha256']==s['x_sha256']
        and doc['contract']==s['contract'] and doc['phase_density_qualified'] and doc['complete']
        and doc['three_full_stationarity_and_pose_gates'] and doc['new_spacing_deg']==1.875 and
        [doc[k] for k in ('K','M','degree','h_mm','theta')]==[41,5,5,.1,256],
        'Different actual state, material control, or parent source assessment')
    x=nested.checked_x(folder/names[1],s['x_sha256'],s['contract'])
    return x,doc,proof


def recover(a,tmp,contract):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different radial continuation')
    out=mf['outputs']
    names=[n for n in ['K49_result.json','K49_progress.json','states/K49_corrected.npz',
        'G5/states/g5_readback_partial.npz','G5_half/states/g5_readback_partial.npz'] if n in out]
    require('K49_result.json' in names,'Missing signed source identity')
    folder,_=spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'K49_result.json').read_bytes())['contract']==contract,'Different parent or target')
    if 'K49_progress.json' in names:
        pr=json.loads((folder/'K49_progress.json').read_bytes())
        require(pr['contract']==contract and pr['state_name']==f"K49_step{int(pr['iteration']):03d}.npz",
                'Different physical K49 partial state')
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
    out['retained_K41_projected_inf']=float(max(abs(p)))
    return out


def register_transfer_probes(material_table):
    """Add only the four chart witness latitudes; never regroup a physical integration row."""
    before=dict(material_table.lookup)
    proofs={}
    for side in (1,-1):
        for chart,radius in (('shoulder',cp.L),('cap',cp.R)):
            q=radius*np.array([.0133,.217,.683,.981])
            missing=[v for v in q if (chart,side,float(v)) not in material_table.lookup]
            if missing:
                group=1+max(key[2] for key in material_table.batches if key[:2]==(chart,side))
                key=(chart,side,group)
                material_table.batches[key]=np.asarray(missing,dtype=float)
                for j,val in enumerate(missing):
                    material_table.lookup[chart,side,float(val)]=(key,j)
            require(all((chart,side,float(v)) in material_table.lookup for v in q),
                    'An independent transfer latitude was not registered')
            proofs[f'{chart}/{side}']=dict(coordinates=q.tolist(),q_sha256=radial.digest(q),
                                           newly_registered=len(missing))
    require(all(material_table.lookup[key]==value for key,value in before.items()),
            'Existing physical quadrature or polar marker material grouping changed')
    return dict(charts=proofs,retained_source_lookups=len(before),original_batches_preserved=True)


def run(a,plan,tmp):
    x,accepted,proof=original(a,plan['actual'],tmp)
    native=radial.FreeShell(a.cache,48,128,41,5,.1,angles=previous.phase_angles(3.75),grid_dir=a.grid_dir)
    native._geom=radial.Q151Geometry.from_cache(a.cache)
    rules=[radial.RadialRule(native._geom,g,256,c) for g,_,c in radial.RULES]
    half=copy(rules[1])
    half.u=rules[1].u+np.pi/256
    half.meta=dict(rules[1].meta,u_sha256=radial.digest(half.u),angular_offset_radian=float(np.pi/256))
    old,rep=family.build(native,rules,tmp/'physical-carriers')
    require(old is not None and len(x)==old.size==1452 and old.grid.q[old.rings].tolist()==accepted['native_ring_q'],
            'Different measured phase or material ring')
    embed,representation=family.audit_family(old,x[:native.size])
    require(representation['passed'] and np.array_equal(embed,x) and radial.digest(x[:native.size])==
        accepted['parent_x_sha256'],'Actual signed parent no longer equals the embedded F3.75 physical field')
    raw49=nested.nested_shell(native,49)
    target=nested.nested_shell(old,49)
    target.parent=raw49
    target.whitening=None
    idx=cp.indices_for_parent(target,41)
    y=np.zeros(target.size)
    y[idx]=x
    require(target.size==1716 and len(idx)==1452 and target.size-len(idx)==264 and
        np.array_equal(y[idx],x) and np.count_nonzero(np.delete(y,idx))==0 and
        all(l is r for l,r in zip(target.basis.extra,old.basis.extra,strict=True)) and
        raw49.size+48==target.size and target.material_table is old.material_table and
        target.long_masks is old.long_masks,'A signed source carrier or retained physical direction changed')
    probe_registration=register_transfer_probes(old.material_table)
    radial.save(a.out/'transfer_probe_coordinates.json',probe_registration)
    lhs,rhs=cp.sampled_jets(old,x),cp.sampled_jets(target,y)
    errors=[cp.max_relative(p,q) for p,q in zip(lhs,rhs,strict=True)]
    gauges=cp.max_relative(target.gauge[:,idx],old.gauge)
    markers=cp.max_relative(target.observables[:,idx],old.observables)
    require(max(errors)<=1e-9 and gauges<=1e-9 and markers<=1e-10 and
        max(abs(old.natural_observables-target.natural_observables))<=1e-10 and
        previous.sampler_audit(target,require=False)['passed'],'Different six jets, body gauge, sampler, or controls')
    same_transform=rep['change_of_coordinates_sha256']==accepted['representation']['change_of_coordinates_sha256']
    if not same_transform:
        # All 48 coefficients of this actual field are exactly zero. The complete
        # regenerated raw shift family has to pass the producer's independent audit.
        independent=family.independent_gauss(target,rules)
        require(independent['all_normalized_sources_resolved'] and rep['representation_rank']==48 and
            not np.any(x[native.size:]),'Unresolved normalization on the actual physical parent')
    contract=nested.signature(dict(plan=a.plan_sha,script=radial.sha(Path(__file__)),producer=proof,
        actual=radial.digest(x),target_K=49,carrier=rep['change_of_coordinates_sha256'],
        operators={Path(t.__file__).name:radial.sha(Path(t.__file__)) for t in (previous,family,rank,branches,nested)},
        rules=[s.meta for s in [*rules,half]]))
    recover(a,tmp,contract)
    fp=a.out/'K49_result.json'
    if fp.exists():
        doc=json.loads(fp.read_bytes())
        require(doc['contract']==contract,'Different resumed K49 contract')
        if doc.get('complete'):
            return
    else:
        doc=dict(schema='q151-actual-H010-alpha5-F1p875-K41-to-K49-v1',contract=contract,parent=proof,
            actual_parent_x_sha256=radial.digest(x),actual_parent_npz_sha256=plan['actual']['npz_sha256'],
            source_physical_frame=[48,128],h_mm=.1,degree=5.,M=5,fixed_phase_spacing_deg=1.875,
            actual_parent_K=41,target_K=49,retained_coordinates=len(idx),added_zero_coordinates=264,
            transfer_probe_coordinates=probe_registration,six_jet_relative=errors,whitening_gauge_rows_relative=gauges,two_material_rows_relative=markers,
            same_carrier_transform=same_transform,physical_parent_had_exactly_zero_new_phase_coefficients=True,
            through_original_member=accepted['correction']['member'],complete=False)
        radial.save(fp,doc)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('K49 stage budget')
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
    raw49._reference=target._reference[:raw49.size,:raw49.size].copy()
    native._reference=old._reference[:native.size,:native.size].copy()
    base49,base41=radial.PathSolver(raw49,opts),radial.PathSolver(native,opts)
    parent_rank=rank.check(old,base41,None,guard)
    require(parent_rank['identified'],'Cannot reconstruct the accepted old coordinate normalization')
    oldsolver=radial.PathSolver(old,opts)
    doc['target_native_rank']=rank.check(target,base49,None,guard)
    doc['new_natural_tangent_HVP_relative']=probed
    cache=tmp/'G3-tiles'
    cache.mkdir(exist_ok=True)
    safe=set()
    for chart,(qs,_) in rules[0].axes.items():
        for side in (1,-1):
            for i in range(0,len(qs),8):
                safe.add((chart,side,radial.digest(qs[i:i+8]),radial.digest(rules[0].u)))
    target.coarse_sample_cache=dict(safe=safe,path=cache,bytes=0,
        budget=min(18*1024**3,max(0,shutil.disk_usage(cache).free-3*1024**3)))
    offset=copy(rules[0])
    offset.u=rules[0].u+np.pi/256
    offset.meta=dict(rules[0].meta,u_sha256=radial.digest(offset.u),angular_offset_radian=float(np.pi/256))
    for name,rule in [('target_G3_rank',rules[0]),('target_G3_half_rank',offset)]:
        if name not in doc:
            doc[name]=rank.check(target,base49,rule,guard)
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
        require(all(abs(obs[k]-accepted['G3'][k])<=1e-12+1e-8*abs(obs[k]) for k in keys) and
            embedded['retained_K41_projected_inf']<=radial.GATE,'New axis did not replay the signed K41 field')
        doc['embedded_G3']=embedded
        radial.save(fp,doc)
    usable=lambda r:theta.usable(r) and r['retained_K41_projected_inf']<=radial.GATE
    if 'correction' not in doc:
        if usable(doc['embedded_G3']):
            z=y
            hist=[]
            coarse=doc['embedded_G3']
        else:
            progress=a.out/'K49_progress.json'
            start=json.loads(progress.read_bytes())['iteration'] if progress.is_file() else 0
            z,hist,measured,_=branches.feasible_solve(a,target,solver,row,q,y,49,contract)
            obs,g,_=q.evaluate(z)
            coarse=qualify(target,solver,oldsolver,idx,z,row,g,obs)
            if not usable(coarse):
                last=hist[-1]
                stop=last.get('stop')
                evidence=dict(iteration=int(last['i']),starting_iteration=int(start),steps_per_budget=a.max_steps,
                    full_source_projected_inf=coarse['projected_inf'],
                    retained_K41_projected_inf=coarse['retained_K41_projected_inf'],gate=radial.GATE,
                    x_sha256=radial.digest(z),candidate_member=str(measured.relative_to(a.out)),
                    candidate_npz_sha256=radial.sha(measured),actual_line_search_stop=stop)
                if stop is None and last['i']==start+a.max_steps:
                    saved=json.loads(progress.read_bytes())
                    require(saved['contract']==contract and saved['x_sha256']==evidence['x_sha256'] and
                        saved['iteration']==last['i'],'Budget has no matching resumable true field')
                    doc.update(complete=False,status='G3_iteration_budget',latest_unqualified_G3=coarse,
                        partial_evidence=evidence,radial_space_qualified=False)
                    radial.save(fp,doc)
                    raise TimeoutError('K49 source correction needs more iterations at the saved K49_progress state')
                doc['correction_stop']=dict(evidence,kind='line_search_stalled' if stop else
                    'retained_residual_or_physical_checks_unresolved_at_full_residual_stop')
        field=a.out/'states/K49_corrected.npz'
        nested.write_x(field,z,contract,len(hist))
        doc.update(correction=dict(member='states/K49_corrected.npz',npz_sha256=radial.sha(field),
            x_sha256=radial.digest(z),accepted_steps=sum('accepted_step' in item for item in hist)),G3=coarse)
        radial.save(fp,doc)
    doc['temporary_G3_cache_bytes']=target.coarse_sample_cache['bytes']
    del target.coarse_sample_cache
    shutil.rmtree(cache)
    del q
    gc.collect()
    field=doc['correction']
    checked=a.out/field['member']
    require(radial.sha(checked)==field['npz_sha256'],'Different K49 coefficients')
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
    doc.update(status=doc.get('correction_stop',{}).get('kind','evaluated'),complete=True,K41_to_K49=space,G3_to_G5=integration,G5_to_half_step=azimuth,
        source_stationarity_all_three=all_g,radial_space_qualified=bool(all_g and all(k['all_primary_2pct'] for k in (space,integration,azimuth))),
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
            'Wrong actual K49 source request')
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
