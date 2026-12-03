"""Re-equilibrate the real H010 alpha5 state only when one additional true F5 direction is physically resolved."""
import argparse
import gc
import json
import shutil
import tempfile
import time
from copy import copy
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_branch_source_levels_4f20805d as branches
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_phase_F3p75_theta256_4f20805d as theta
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_finish_4f20805d as finish
import single_F5_material_direction_4f20805d as family
import single_F5_natural_rank_4f20805d as rank
import phase_fixed_marker_bounds_4f20805d as markers
from phase_enrichment_4f20805d import phase_angles,sampler_audit

require=family.require


def capture(a,spec,tmp):
    doc='theta_check.json'
    member=spec['member']
    folder,proof=spectra.fetch_members(a,spec['source'],[doc,member],tmp)
    source=json.loads((folder/doc).read_bytes())
    mf=a.base/'results/runs'/proof['run']/('extension-'+proof['attempt']+'-'+proof['case'])/'run.json'
    manifest=json.loads(mf.read_bytes())
    require(proof['receipt_sha256']==spec['source_receipt_sha256'] and manifest['solver_step']=='success'
            and manifest['script_sha256']==spec['source_script_sha256'] and
            proof['members']=={doc:spec['source_theta_sha256'],member:spec['npz_sha256']} and
            source['complete'] and source['final_three_stationary'] and source['all_primary_radial_and_angular_2pct']
            and source['x_sha256']==spec['x_sha256'] and source['checkpoint_sha256']==spec['npz_sha256'] and
            source['corrected_state_contract']==spec['contract'] and
            [source['K'],source['M'],source['degree'],source['h_mm'],source['snapshot_spacing_deg']]==[41,5,5.,.1,3.75],
            'Different actual theta-qualified H010 free-phase parent')
    require(all(radial.sha(a.cache/k)==v for k,v in spec['material'].items())
            and radial.sha(Path(__file__).with_name('q151_geometry.py'))==spec['geometry_sha256'],
            'Original material geometry differs')
    return nested.checked_x(folder/member,spec['x_sha256'],spec['contract']),source,proof


def recover(a,tmp,sig):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results/runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different phase family driver')
    root,_=spectra.fetch_members(a,a.resume,['one_F5.json'],tmp)
    report=json.loads((root/'one_F5.json').read_bytes())
    require(report['contract']==sig,'Changed original phase space, source, or analytic dictionary')
    keep=['one_F5.json']
    if 'K41_progress.json' in mf['outputs']:
        part,_=spectra.fetch_members(a,a.resume,['K41_progress.json'],tmp)
        ptr=json.loads((part/'K41_progress.json').read_bytes())
        require(ptr['contract']==sig and ptr['state_name']==f"K41_step{int(ptr['iteration']):03d}.npz",
                'Changed nearest saved correction state')
        keep+=['K41_progress.json','states/'+ptr['state_name']]
    if 'states/K41_corrected.npz' in mf['outputs']:
        keep.append('states/K41_corrected.npz')
    for name in ('states/verified_seed_G3.npz','states/verified_seed_G3_half.npz'):
        if name in mf['outputs']:
            keep.append(name)
    for phase in ('G5','G5_half'):
        name=phase+'/states/g5_readback_partial.npz'
        if name in mf['outputs']:
            keep.append(name)
    folder,_=spectra.fetch_members(a,a.resume,keep,tmp)
    for name in keep:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/name,dest)


def retained(oldsolver,newsolver,row,x,g):
    old=oldsolver.s
    _,_,_,_,_,_,D,norm=oldsolver.control(row['degree'],False)
    p=D.T@g[:old.size]
    off,A=newsolver.s.projected_equator(np.deg2rad(row['degree']))
    C=float((off+A@x)[0])
    if C<=1e-7:
        p[0]=min(0.,p[0])
    return float(max(abs(p)))


def read(a,rule,oldsolver,solver,row,x,label,sig):
    dest=a.out/label
    dest.mkdir(exist_ok=True)
    stamp=nested.signature(dict(contract=sig,field=radial.digest(x),rule=rule.meta,chunk=32))
    obs,g,n,k=finish.readback(rule,solver.s,x,SimpleNamespace(out=dest,chunk=32),stamp)
    r=branches.qualify(solver.s,solver,row,x,g,obs)
    r.update(original_F3p75_projected_inf=retained(oldsolver,solver,row,x,g),radial_chunks=n,resumed_chunks=k)
    return r


def run(a,tmp,s):
    x,accepted,proof=capture(a,s,tmp)
    require(s['native']==[48,128,41,5] and s['added_angle']==5 and s['degree']==5 and s['scale']==1
            and s['h_mm']==.1 and s['spacing']==3.75,'Unexpected physical parent or trial space')
    old=radial.FreeShell(a.cache,*s['native'],s['h_mm'],angles=phase_angles(s['spacing']),grid_dir=a.grid_dir)
    old._geom=radial.Q151Geometry.from_cache(a.cache)
    require(old.grid.q[old.rings].tolist()==accepted['native_ring_q'] and abs(old.natural_C-s['C0_mm'])<1e-9 and
            x.shape==(old.size,),'Original material rings, physical frame or coefficient count differ')
    original_check=sampler_audit(old)
    unit=markers.bounds(150/old._geom.height,.1,accepted['G5_theta256'])
    radial.save(a.out/'fixed_marker_unit_bounds.json',unit)
    model=family.build(old)
    y,true,fidelity=family.audit(model,x)
    new_check=sampler_audit(model,require=False)
    radial.save(a.out/'single_F5_transfer.json',dict(fidelity=fidelity,old_sampler=original_check,new_sampler=new_check))
    require(new_check['passed'],'F5 carrier failed the unchanged 1e-7 independent chart transfer')
    rules=[radial.RadialRule(old._geom,g,256,cap) for g,_,cap in radial.RULES]
    halves=[]
    for rule in rules:
        other=copy(rule)
        other.u=rule.u+np.pi/256
        other.meta=dict(rule.meta,u_sha256=radial.digest(other.u),angular_offset_radian=float(np.pi/256))
        halves.append(other)
    signature=nested.signature(dict(origin=proof,plan=a.plan_sha,script=radial.sha(Path(__file__)),
        basis=radial.sha(Path(family.__file__)),rank=radial.sha(Path(rank.__file__)),marker=radial.sha(Path(markers.__file__)),
        norm=model.fixed_F5_norm,sampler_limit=1.e-7,rules=[r.meta for r in (*rules,*halves)]))
    recover(a,tmp,signature)
    path=a.out/'one_F5.json'
    if path.exists():
        report=json.loads(path.read_bytes())
        if report.get('complete'):
            return
    else:
        report=dict(schema='q151-H010-K41-single-analytic-F5-source-probe-v1',contract=signature,producer=proof,
            source_x_sha256=s['x_sha256'],original_npz_sha256=s['npz_sha256'],original_F3p75_size=old.size,
            new_size=model.size,embedded_x_sha256=radial.digest(y),true_F5_x_sha256=radial.digest(true),
            registered_ring_q=accepted['native_ring_q'],K=41,M=5,h_mm=.1,control_degree=5.,
            original_F3p75_all_retained=True,additional_fixed_analytic_degrees=[5.],
            unit_marker_file='fixed_marker_unit_bounds.json',transfer_document_sha256=radial.sha(a.out/'single_F5_transfer.json'),
            actual_seed_marker_coefficients=family.marker_coefficients(model,y),
            complete=False,displacement_or_phase_convergence=False)
        radial.save(path,report)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Reached time budget at a saved source stage')
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    oldsolver=radial.PathSolver(old,opts)
    zeta,native_rank=family.natural_column(model,oldsolver)
    report['native_natural_column']=native_rank
    radial.save(path,report)
    row=dict(degree=5.,target_mm=None)
    cache=tmp/'g3-tiles'
    cache.mkdir(exist_ok=True)
    safe=set()
    for chart in ('shoulder','cap'):
        q=rules[0].axes[chart][0]
        for side in (1,-1):
            for i in range(0,len(q),8):
                safe.add((chart,side,radial.digest(q[i:i+8]),radial.digest(rules[0].u)))
    model.coarse_sample_cache=dict(safe=safe,path=cache,bytes=0,budget=min(14*1024**3,max(0,shutil.disk_usage(cache).free-3*1024**3)))
    for label,rule in [('G3',rules[0]),('G3_half',halves[0])]:
        key=label+'_identifiability'
        if key not in report:
            report[key]=rank.threshold(model,oldsolver,rule,zeta,guard)
            radial.save(path,report)
        key=label+'_seed_force'
        if key not in report:
            guard()
            quadrature=radial.SplitQuadrature(model,rule,False)
            obs,force,_=quadrature.evaluate(y)
            field=a.out/'states'/('verified_seed_'+label+'.npz')
            with field.with_suffix('.tmp').open('wb') as f:
                np.savez_compressed(f,gradient=force,signature=signature,field=radial.digest(y))
            field.with_suffix('.tmp').replace(field)
            old_qualification=radial.assess(old,oldsolver,row,x,force[:-1])
            require(old_qualification['constraint_pose_pass'],'Parent left the original feasible section')
            report[key]=dict(observations=obs,gradient_checkpoint_sha256=radial.sha(field),derivative_toward_feasible_exact_F5_Nmm=float(force@(true-y)),
                direction_norm=float(np.linalg.norm(true-y)),old_projected_inf=old_qualification['projected_inf'],
                normalized_added_coordinate_derivative_Nmm=float(force[-1]),full_gradient_sha256=radial.digest(force))
            radial.save(path,report)
    if not all(t['identified'] for t in (native_rank,report['G3_identifiability'],report['G3_half_identifiability'])):
        report.update(status='single_added_natural_direction_unresolved',ran_new_equilibrium=False,
            source_stationarity_claimed=False,scope='Both angular samplings and the original frame must resolve the added physical direction before correction.')
        radial.save(path,report)
        return
    solver=radial.PathSolver(model,opts)
    # Only one explicitly verified new direction is added to the existing native natural metric.
    q=theta.DuringBudget(model,rules[0],False)
    q.deadline=a.deadline
    if 'embedded_G3' not in report:
        guard()
        f=a.out/'states/verified_seed_G3.npz'
        saved=report['G3_seed_force']
        require(radial.sha(f)==saved['gradient_checkpoint_sha256'],'Different complete source gradient')
        with np.load(f,allow_pickle=False) as recovered:
            g=recovered['gradient']
            require(str(recovered['signature'])==signature and str(recovered['field'])==radial.digest(y)
                    and radial.digest(g)==saved['full_gradient_sha256'],'Different saved nonlinear source field')
        obs=saved['observations']
        embedded=branches.qualify(model,solver,row,y,g,obs)
        embedded['original_F3p75_projected_inf']=retained(oldsolver,solver,row,y,g)
        keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
        require(all(abs(obs[k]-accepted['G3_theta256'][k])<=1e-12+1e-8*abs(obs[k]) for k in keys)
                and embedded['original_F3p75_projected_inf']<=radial.GATE,'Old physical section did not replay in the expanded space')
        report.update(embedded_G3=embedded)
        radial.save(path,report)
    if 'correction' not in report:
        if not theta.usable(report['embedded_G3']):
            z,history,state,preconditioner=branches.feasible_solve(a,model,solver,row,q,y,41,signature)
            obs,g,_=q.evaluate(z)
            coarse=branches.qualify(model,solver,row,z,g,obs)
            coarse['original_F3p75_projected_inf']=retained(oldsolver,solver,row,z,g)
        else:
            z=y
            history=[]
            preconditioner=None
            state=a.out/'states/K41_corrected.npz'
            nested.write_x(state,z,signature,0)
            coarse=report['embedded_G3']
        report.update(correction=dict(ran_new_equilibrium=bool(history),x_sha256=radial.digest(z),
            npz_sha256=radial.sha(state),member='states/K41_corrected.npz',history=history,
            native_preconditioner_eigen_range=preconditioner),G3=coarse,
            temporary_bytes_cached=model.coarse_sample_cache['bytes'])
        radial.save(path,report)
    rec=report['correction']
    require(radial.sha(a.out/rec['member'])==rec['npz_sha256'],'Corrected state differs')
    z=nested.checked_x(a.out/rec['member'],rec['x_sha256'],signature)
    del model.coarse_sample_cache
    shutil.rmtree(cache)
    del q
    gc.collect()
    for label,rule in [('G5',rules[1]),('G5_half',halves[1])]:
        if label not in report:
            guard()
            report[label]=read(a,rule,oldsolver,solver,row,z,label,signature)
            radial.save(path,report)
    report.update(status='evaluated_single_direction',complete=True,
        F3p75_to_F3p75_plus_exactF5=theta.compare(accepted['G5_theta256'],report['G5']),
        source_G3_to_G5=theta.compare(report['G3'],report['G5']),
        same_field_G5_half_step=theta.compare(report['G5'],report['G5_half']),
        three_complete_gradient_gates=all(theta.usable(report[k]) and
            report[k]['original_F3p75_projected_inf']<=radial.GATE for k in ('G3','G5','G5_half')),
        final_marker_coefficients=family.marker_coefficients(model,z),
        scope='One new fixed F5 material direction at one H150/h=.1/alpha=5 state in K41/M5. Report the actual membrane, bending, middle and both face peaks, amplitude and torque separately. Complete phase convergence, station-wide local stability and radial displacement convergence remain open.')
    radial.save(path,report)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--max-steps',type=int,default=55)
    p.add_argument('--minutes',type=float,default=265.)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    require(a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Invalid source budget')
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha,'The signed original source field and fixed family differ')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,Path(tmp),json.loads(a.plan.read_bytes()))
    except TimeoutError as e:
        radial.save(a.out/'time_budget.json',dict(complete=False,reason=str(e)))
    except Exception as e:
        radial.save(a.out/'single_F5_failure.json',dict(complete=False,exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
