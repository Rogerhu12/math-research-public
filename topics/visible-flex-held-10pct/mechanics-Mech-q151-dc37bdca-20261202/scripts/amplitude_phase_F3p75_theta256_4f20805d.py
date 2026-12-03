"""Independently check physical azimuth integration of the real H010 K41 F3.75 equilibrium."""
import argparse
import gc
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_branch_source_levels_4f20805d as branches
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_radial_refine_4f20805d as metrics
import amplitude_radial_finish_4f20805d as finish
from phase_enrichment_4f20805d import phase_angles,sampler_audit

require=branches.require
PRODUCER='47063973325/1/source-H010-phase5-K41-F7p5-to-F3p75/15699099062/a0384e7cd4c3172c7f91d27c2e8fb02b9cf34d882e01b9959ba193db78255ab4'
DOCUMENT='c7cd9a7615a5ec601b5ff44ed2777c42ecdd31b18e795e635f5c36501461b9ea'
RECEIPT='61969e4235c5e8e737d35d78a93f3a3362edd226e6dec71c53785d953ccaa8b8'
FIELD='bcce828e449ef42f2c6181f1fe33312bd4f4ff43bff39d4299ba6f4ff2229d6d'
NPZ='126733d0c2faaa2c325d9a18c2ab715ca60cdf43e3f551ba6caca889ac6f87b7'
PREVIOUS_SOLVER='a5d4dbb373af46e68a488a106dac45d037474ac212d9c99d2765a2284607a7df'
ORIGINAL_PLAN='d4de1a302f09263de1d4b0891358d37ea15cad59d0b743a629fc8ed5c9ab4e31'


def compare(lo,hi):
    obs,_=metrics.compare_metrics(lo,hi)
    old_max=max(lo['quadrature_exterior_abs'],lo['quadrature_interior_abs'])
    new_max=max(hi['quadrature_exterior_abs'],hi['quadrature_interior_abs'])
    values=[('maximum_surface_abs',old_max,new_max)]
    values.extend((k,lo[k],hi[k]) for k in ('C_mm','torque_Nm','S_constraint_reaction_N'))
    for k,a,b in values:
        gap=abs(a-b)
        rel=gap/abs(b) if b else None
        obs[k]=dict(coarse=float(a),fine=float(b),absolute_difference=float(gap),
                    relative_to_abs_fine=rel,passes_fine_2pct=bool(rel<=.02) if rel is not None else None)
    main=('membrane_J','bending_J','total_J','quadrature_mid_abs','maximum_surface_abs',
          'C_mm','torque_Nm','S_constraint_reaction_N')
    return dict(observables=obs,all_primary_2pct=all(obs[k]['passes_fine_2pct'] is True for k in main))


def usable(r):
    return r['stationarity_pass'] and r['constraint_pose_pass'] and r['min_area_ratio']>0 and r['registration_min_eigen_mm2']>0


def checked_read(a,rule,shell,solver,row,x,label,sig):
    folder=a.out/label
    folder.mkdir(exist_ok=True)
    code=nested.signature(dict(source=sig,field=radial.digest(x),rule=rule.meta,chunk=32))
    obs,g,n,restored=finish.readback(rule,shell,x,SimpleNamespace(out=folder,chunk=32),code)
    record=branches.qualify(shell,solver,row,x,g,obs)
    record.update(source_chunks=n,resumed_chunks=restored)
    return record


def resume(a,tmp,sig):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different angular integration entry')
    root,proof=spectra.fetch_members(a,a.resume,['theta_check.json'],tmp)
    prev=json.loads((root/'theta_check.json').read_bytes())
    require(prev['contract']==sig,'Different source, family or exact angular grid')
    patterns=(r'(before_256_G5|after_256_G3|after_256_G5|after_128_G5)/states/g5_readback_partial\.npz',
              r'states/K41_corrected\.npz',r'K41_progress\.json',r'theta_check\.json')
    names=[n for n in manifest['outputs'] if any(re.fullmatch(p,n) for p in patterns)]
    if 'K41_progress.json' in names:
        folder,_=spectra.fetch_members(a,a.resume,['K41_progress.json'],tmp)
        ptr=json.loads((folder/'K41_progress.json').read_bytes())
        file=f"K41_step{int(ptr['iteration']):03d}.npz"
        require(ptr['state_name']==file and ptr['contract']==sig,'Different solver checkpoint')
        names.append('states/'+file)
    root,_=spectra.fetch_members(a,a.resume,names,tmp)
    for n in names:
        dst=a.out/n
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/n,dst)


class DuringBudget(radial.SplitQuadrature):
    def energy_gradient(self,x):
        if time.monotonic()>=self.deadline:
            raise TimeoutError('Stopped before a further source-gradient pass')
        return super().energy_gradient(x)


def run(a,tmp):
    doc,row,_,_,origin=branches.inputs(a,tmp)
    member='states/K41_corrected.npz'
    root,proof=spectra.fetch_members(a,PRODUCER,['angular_space.json',member],tmp)
    src=json.loads((root/'angular_space.json').read_bytes())
    src_manifest=json.loads((a.base/'results'/'runs'/proof['run']/f"extension-{proof['attempt']}-{proof['case']}"/'run.json').read_bytes())
    require(proof['receipt_sha256']==RECEIPT and proof['members']=={'angular_space.json':DOCUMENT,member:NPZ}
            and src_manifest['script_sha256']==PREVIOUS_SOLVER and src['complete'] and src['level']['radial_pass'] and
            metrics.material_gates(src['level']) and src['x_sha256']==FIELD and src['checkpoint_sha256']==NPZ and
            src['new_snapshot_degrees']==3.75 and src['K']==41 and src['M']==5 and
            src['h_mm']==doc['h_mm']==.1 and src['alpha_deg']==row['degree']==5. and row['target_mm'] is None and
            a.plan_sha==src['plan_sha256']==ORIGINAL_PLAN,'Different actual F3.75 field, operator or controls')
    x=nested.checked_x(root/member,FIELD,src['contract_sha256'])
    shell=radial.FreeShell(a.cache,48,128,41,5,.1,scale=doc['scale'],angles=phase_angles(3.75),grid_dir=a.grid_dir)
    shell._geom=radial.Q151Geometry.from_cache(a.cache)
    audit=sampler_audit(shell)
    require(shell.grid.q[shell.rings].tolist()==src['ring_q'] and shell.size==src['level']['n_coeff']
            and abs(shell.natural_C-doc['C0_mm'])<1e-9,'Different native material rings or source family')
    ang256=[radial.RadialRule(shell._geom,g,256,cap) for g,_,cap in radial.RULES]
    g5_128=radial.RadialRule(shell._geom,5,128,32)
    require(np.array_equal(ang256[1].u[::2],g5_128.u) and ang256[1].meta['axes']==g5_128.meta['axes'],
            'The independent angular rule is not nested on the same material radial nodes')
    solver=radial.PathSolver(shell,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    contract=nested.signature(dict(input=proof,original_plan=a.plan_sha,F=3.75,K=41,M=5,
        rules=[r.meta for r in ang256],script=radial.sha(Path(__file__))))
    resume(a,tmp,contract)
    resultfile=a.out/'theta_check.json'
    if resultfile.is_file():
        report=json.loads(resultfile.read_bytes())
        if report.get('complete'):
            return
    else:
        report=dict(schema='q151-authenticated-F3p75-check-128-to-256-v1',contract=contract,producer=proof,
            source_x_sha256=FIELD,source_checkpoint_sha256=NPZ,original_native_x_sha256=origin['x_sha256'],
            native_ring_q=src['ring_q'],original_source_48_native_frame=True,K=41,M=5,snapshot_spacing_deg=3.75,
            h_mm=.1,degree=5.,G5_theta128_accepted_original=src['level']['fine'],
            G3_theta128_accepted_original=src['level']['coarse'],normalized_carrier_check=audit,
            complete=False,displacement_space_convergence=False,status='reading_original_field_on_theta256')
        radial.save(resultfile,report)
    before=report.get('before_G5_theta256')
    if before is None:
        before=checked_read(a,ang256[1],shell,solver,row,x,'before_256_G5',contract)
        report['before_G5_theta256']=before
        report['original_fixed_field_128_to_256']=compare(src['level']['fine'],before)
        radial.save(resultfile,report)
    require(before['constraint_pose_pass'] and before['min_area_ratio']>0 and before['registration_min_eigen_mm2']>0,
            'Original field lost its physical section or regularity on theta256')
    needs=not before['stationarity_pass']
    if needs and 'correction' not in report:
        report['status']='correcting_on_G5_theta256'
        radial.save(resultfile,report)
        quad=DuringBudget(shell,ang256[1],False)
        quad.deadline=a.deadline
        z,hist,state,cond=branches.feasible_solve(a,shell,solver,row,quad,x,41,contract)
        report['correction']=dict(x_sha256=radial.digest(z),checkpoint_sha256=radial.sha(state),
                                  member='states/K41_corrected.npz',history=hist,conditioning=cond)
        radial.save(resultfile,report)
        del quad
        gc.collect()
    state=a.out/member
    state.parent.mkdir(exist_ok=True)
    if needs:
        rec=report['correction']
        require(radial.sha(state)==rec['checkpoint_sha256'],'Corrected angular state differs')
        z=nested.checked_x(state,rec['x_sha256'],contract)
    else:
        z=x
        shutil.copy2(root/member,state)
    for label,rule,tag in (('G3_theta256',ang256[0],'after_256_G3'),('G5_theta256',ang256[1],'after_256_G5'),
                            ('G5_theta128',g5_128,'after_128_G5')):
        if label in report:
            continue
        if not needs and label in ('G5_theta128','G5_theta256'):
            value=(before if label=='G5_theta256' else src['level']['fine'])
        else:
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Stopped before a further independent rule')
            value=checked_read(a,rule,shell,solver,row,z,tag,contract)
        report[label]=value
        radial.save(resultfile,report)
    rad=compare(report['G3_theta256'],report['G5_theta256'])
    theta=compare(src['level']['fine'],report['G5_theta256'])
    same=compare(report['G5_theta128'],report['G5_theta256'])
    report.update(status='evaluated',complete=True,ran_new_equilibrium=needs,checkpoint_sha256=radial.sha(state),
        x_sha256=radial.digest(z),corrected_state_contract=(contract if needs else src['contract_sha256']),
        radial_256=rad,adjacent_equilibrium_128_to_256=theta,final_same_field_128_to_256=same,
        final_three_stationary=all(usable(report[k]) for k in ('G3_theta256','G5_theta256','G5_theta128')),
        all_primary_radial_and_angular_2pct=all(q['all_primary_2pct'] for q in (rad,theta,same)),
        scope='One interior phase-controlled 5-degree state. The displacement space, native material rings and registered gauge are unchanged. Source-rule qualification, adjacent K and adjacent phase spaces remain separate.')
    radial.save(resultfile,report)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for opt in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+opt,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--archive',type=Path)
    p.add_argument('--resume')
    p.add_argument('--max-steps',type=int,default=45)
    p.add_argument('--minutes',type=float,default=250.)
    p.add_argument('--reception-plan',type=Path)
    p.add_argument('--reception-plan-sha')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    a=p.parse_args()
    require(a.max_steps>0 and np.isfinite(a.minutes) and a.minutes>0,'Invalid step or time budget')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    failed=False
    if a.reception_plan:
        require(a.reception_plan_sha,'Signed auxiliary plan is required')
        tool=Path(__file__).with_name('returned_H040_K25_and_A30_K21_4f20805d.py')
        stage=subprocess.run([sys.executable,str(tool),'--out',str(a.out/'originals'),'--plan',str(a.reception_plan),
                              '--plan-sha',a.reception_plan_sha])
        radial.save(a.out/'originals_stage.json',dict(exit_code=stage.returncode,worker_sha256=radial.sha(tool)))
        failed=stage.returncode!=0
    a.deadline=time.monotonic()+a.minutes*60.
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
            run(a,Path(scratch))
    except TimeoutError as exc:
        radial.save(a.out/'angular_time_budget.json',dict(finished=False,message=str(exc)))
    if failed:
        raise SystemExit(1)


if __name__=='__main__':
    main()
