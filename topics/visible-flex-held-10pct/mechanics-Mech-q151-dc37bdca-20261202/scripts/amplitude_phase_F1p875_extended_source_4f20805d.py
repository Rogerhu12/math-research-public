"""Test one true F3.75 to F1.875 phase-density refinement at the saved H010 alpha5 equilibrium."""
import argparse
from copy import copy
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_branch_source_levels_4f20805d as branches
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_one_true_F5_4f20805d as previous
import amplitude_phase_F3p75_theta256_4f20805d as theta
import amplitude_radial_equilibrium_4f20805d as radial
import phase_density_extended_production_4f20805d as family
import phase_density_natural_rank_4f20805d as rank
from phase_enrichment_4f20805d import phase_angles,sampler_audit

require=family.require


def recover(a,tmp,sig):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results/runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different phase family driver')
    root,_=spectra.fetch_members(a,a.resume,['phase_F1p875.json'],tmp)
    report=json.loads((root/'phase_F1p875.json').read_bytes())
    require(report['contract']==sig,'Changed original phase space, source, or analytic dictionary')
    keep=['phase_F1p875.json']
    if 'K41_progress.json' in mf['outputs']:
        part,_=spectra.fetch_members(a,a.resume,['K41_progress.json'],tmp)
        ptr=json.loads((part/'K41_progress.json').read_bytes())
        require(ptr['contract']==sig and ptr['state_name']==f"K41_step{int(ptr['iteration']):03d}.npz",
                'Changed nearest saved correction state')
        keep+=['K41_progress.json','states/'+ptr['state_name']]
    if 'states/K41_corrected.npz' in mf['outputs']:
        keep.append('states/K41_corrected.npz')
    for phase in ('G5','G5_half'):
        name=phase+'/states/g5_readback_partial.npz'
        if name in mf['outputs']:
            keep.append(name)
    folder,_=spectra.fetch_members(a,a.resume,keep,tmp)
    for name in keep:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/name,dest)



def run(a,tmp,request):
    fp=a.base/request['original_density_plan']
    observed=a.base/request['verified_precision_result']
    require(radial.sha(fp)==request['original_density_plan_sha256'] and
            radial.sha(observed)==request['verified_precision_sha256'],'Changed physical family or arithmetic evidence')
    previous_result=a.base/request['actual_registered_result']
    require(radial.sha(previous_result)==request['actual_registered_result_sha256'], 'Changed production Gauss sampling receipt')
    previous_check=json.loads(previous_result.read_bytes())
    require(previous_check['status']=='changed_source_batch_or_independent_angular_sums_unresolved_at_Gauss_rows' and
            not previous_check['new_equilibrium_claimed'] and
            all(not v['passed'] and v['worst_column']==47 for v in previous_check['changed_batch_source_check']['checks'].values()),
            'Different preceding F1.875 source precision case')
    s=json.loads(fp.read_bytes())
    require(previous_check['parent_x_sha256']==s['x_sha256'], 'Different signed alpha5 parent')
    numeric=json.loads(observed.read_bytes())
    require(numeric['complete'] and not numeric['phase_density_converged'] and
            numeric['source_sampling']['full_native_chart_original_order']['all_native_source_bytes_equal'] and
            numeric['parent_x_sha256']==s['x_sha256'],'Wrong signed precision incident')
    x,accepted,proof=previous.capture(a,s,tmp)
    one=a.base/s['single_probe_receipt']
    require(radial.sha(one)==s['single_probe_sha256'] and
            json.loads(one.read_bytes())['source_x_sha256']==s['x_sha256'],'Different previous fixed-F5 probe')
    require(s['native']==[48,128,41,5] and s['degree']==5 and s['scale']==1 and
            s['h_mm']==.1 and s['spacing']==3.75 and s['new_spacing']==1.875,'Different phase density case')
    old=radial.FreeShell(a.cache,*s['native'],s['h_mm'],angles=phase_angles(s['spacing']),grid_dir=a.grid_dir)
    old._geom=radial.Q151Geometry.from_cache(a.cache)
    require(old.grid.q[old.rings].tolist()==accepted['native_ring_q'] and abs(old.natural_C-s['C0_mm'])<1e-9 and
            x.shape==(old.size,),'Original material rings, frame or coefficient count differ')
    rules=[radial.RadialRule(old._geom,g,256,cap) for g,_,cap in radial.RULES]
    halves=[]
    for rule in rules:
        other=copy(rule)
        other.u=rule.u+np.pi/256
        other.meta=dict(rule.meta,u_sha256=radial.digest(other.u),angular_offset_radian=float(np.pi/256))
        halves.append(other)
    signature=nested.signature(dict(original=proof,plan=a.plan_sha,driver=radial.sha(Path(__file__)),
        dependencies={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in (family,family.registered,family.legacy,family.precision,family.geometry,rank,previous,theta,branches)},
        rules=[r.meta for r in (*rules,*halves)]))
    model,rep=family.build(old,rules,tmp/'material-source')
    signature=nested.signature(dict(physical_source=signature,
        carrier=rep.get('change_of_coordinates_sha256'),rank=rep['representation_rank']))
    recover(a,tmp,signature)
    path=a.out/'phase_F1p875.json'
    if path.exists():
        report=json.loads(path.read_bytes())
        require(report['contract']==signature,'Different physical checkpoint')
        if report.get('complete'):
            return
    else:
        report=dict(schema='q151-H010-alpha5-phase-density-F1p875-extended-material-v1',contract=signature,
            source=proof,parent_x_sha256=s['x_sha256'],parent_npz_sha256=s['npz_sha256'],h_mm=.1,
            degree=5.,K=41,M=5,theta=256,embedded_parent_spacing_deg=3.75,new_spacing_deg=1.875,
            native_ring_q=accepted['native_ring_q'],original_size=old.size,expected_additional_directions=48,
            previous_single_exact_F5_reception_sha256=s['single_probe_sha256'],
            previous_ordinary_source_failure_sha256=request['actual_registered_result_sha256'],status='loaded_real_parent',
            phase_density_qualified=False,complete=False)
        radial.save(path,report)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Reached the stage budget')
    def unresolved(reason):
        report.update(complete=True,status=reason,phase_density_qualified=False,
                      new_equilibrium_claimed=False)
        radial.save(path,report)
    guard()
    report.update(representation=rep,source_precision_result_sha256=request['verified_precision_sha256'],
        previous_mode_transform_equal=rep.get('change_of_coordinates_sha256')==
            numeric['current_mask_normalization']['change_of_coordinates_sha256'])
    radial.save(path,report)
    if model is None:
        return unresolved('unresolved_original_physical_phase_difference_rank')
    y,fidelity=family.audit_family(model,x)
    oldcheck=sampler_audit(old,require=False)
    newcheck=sampler_audit(model,require=False)
    report.update(physical_transfer=fidelity,old_sampler=oldcheck,new_sampler=newcheck,
        embedded_parent_sha256=radial.digest(y),physical_unknowns=model.size)
    radial.save(path,report)
    if not all(t['passed'] for t in (fidelity,oldcheck,newcheck)):
        return unresolved('unresolved_original_sixjet_sampler')
    report['rebuilt_native_source']=model.material_table.native_proof
    require(len(model.material_table.native_proof)==4 and
            all(t['same'] for t in model.material_table.native_proof.values()),'Incomplete native source replay')
    if 'changed_batch_source_check' not in report:
        guard()
        report['changed_batch_source_check']=family.independent_gauss(model,rules)
        radial.save(path,report)
    if not report['changed_batch_source_check']['all_normalized_sources_resolved']:
        return unresolved('changed_source_batch_or_independent_angular_sums_unresolved_at_Gauss_rows')
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    oldsolver=radial.PathSolver(old,opts)
    report['native_rank']=rank.check(model,oldsolver,None,guard)
    radial.save(path,report)
    cache=tmp/'g3-tiles'
    cache.mkdir(exist_ok=True)
    safe=set()
    for chart,(qs,ws) in rules[0].axes.items():
        for side in (1,-1):
            for i in range(0,len(qs),8):
                safe.add((chart,side,radial.digest(qs[i:i+8]),radial.digest(rules[0].u)))
    model.coarse_sample_cache=dict(safe=safe,path=cache,bytes=0,
        budget=min(18*1024**3,max(0,shutil.disk_usage(cache).free-3*1024**3)))
    for key,axis in [('G3_rank',rules[0]),('G3_half_rank',halves[0])]:
        if key not in report:
            report[key]=rank.check(model,oldsolver,axis,guard)
            radial.save(path,report)
    if not all(report[k]['identified'] for k in ('native_rank','G3_rank','G3_half_rank')):
        return unresolved('complete_natural_complement_unresolved_on_one_or_more_measured_rules')
    solver=radial.PathSolver(model,opts)
    row=dict(degree=5.,target_mm=None)
    q=theta.DuringBudget(model,rules[0],False)
    q.deadline=a.deadline
    if 'embedded_G3' not in report:
        guard()
        obs,g,_=q.evaluate(y)
        embedded=branches.qualify(model,solver,row,y,g,obs)
        embedded['original_F3p75_projected_inf']=previous.retained(oldsolver,solver,row,y,g)
        keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
        require(all(abs(obs[k]-accepted['G3_theta256'][k])<=1e-12+1e-8*abs(obs[k]) for k in keys)
                and embedded['original_F3p75_projected_inf']<=radial.GATE,'Identical parent field did not replay')
        report['embedded_G3']=embedded
        radial.save(path,report)
    if 'correction' not in report:
        if not theta.usable(report['embedded_G3']):
            z,history,state,conditioning=branches.feasible_solve(a,model,solver,row,q,y,41,signature)
            obs,g,_=q.evaluate(z)
            coarse=branches.qualify(model,solver,row,z,g,obs)
            coarse['original_F3p75_projected_inf']=previous.retained(oldsolver,solver,row,z,g)
        else:
            z=y
            history=[]
            conditioning=None
            state=a.out/'states/K41_corrected.npz'
            nested.write_x(state,z,signature,0)
            coarse=report['embedded_G3']
        report.update(correction=dict(accepted_steps=sum('accepted_step' in h for h in history),
            x_sha256=radial.digest(z),npz_sha256=radial.sha(state),member='states/K41_corrected.npz',
            history=history,native_preconditioner_eigen_range=conditioning),G3=coarse,
            temporary_g3_cache_bytes=model.coarse_sample_cache['bytes'])
        radial.save(path,report)
    rec=report['correction']
    require(radial.sha(a.out/rec['member'])==rec['npz_sha256'],'Different corrected numerical checkpoint')
    z=nested.checked_x(a.out/rec['member'],rec['x_sha256'],signature)
    del model.coarse_sample_cache
    shutil.rmtree(cache)
    del q
    gc.collect()
    for label,rule in [('G5',rules[1]),('G5_half',halves[1])]:
        if label not in report:
            guard()
            report[label]=previous.read(a,rule,oldsolver,solver,row,z,label,signature)
            radial.save(path,report)
    density=theta.compare(accepted['G5_theta256'],report['G5'])
    integration=theta.compare(report['G3'],report['G5'])
    azimuth=theta.compare(report['G5'],report['G5_half'])
    gates=all(theta.usable(report[k]) and report[k]['original_F3p75_projected_inf']<=radial.GATE for k in ('G3','G5','G5_half'))
    report.update(status='evaluated',complete=True,F3p75_to_F1p875=density,source_G3_to_G5=integration,
        G5_to_half_step=azimuth,three_full_stationarity_and_pose_gates=bool(gates),
        phase_density_qualified=bool(gates and all(r['all_primary_2pct'] for r in (density,integration,azimuth))),
        scope='Actual registered alpha5 free-amplitude state at H150/.1/K41/M5 only. The two individual physical face peaks are included alongside their maximum; the meridional displacement and independent harmonic orders remain open.')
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
        radial.save(a.out/'phase_density_failure.json',dict(complete=False,exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
