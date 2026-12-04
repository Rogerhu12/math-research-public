"""Examine legacy and fixed-material virtual displacements at five original half-amplitude shells."""
import amplitude_half_field_signed_grid_4f20805d as bootstrap
if __name__ == '__main__':
    bootstrap.install(__file__)

import argparse
from copy import copy
import gc
import json
import os
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_canonical_F5_recovered_history_4f20805d as history
import amplitude_H060_five_half_amplitude_L3_inputs_4f20805d as half
import amplitude_same_field_two_dictionary_work_4f20805d as bank

radial, nested, require = history.radial, history.nested, history.require
ANGLES = (0,30,45,60,90)


def physical_rows(base, candidate):
    """Read candidate variations in the base shell's original gauge and two material harmonics."""
    g=base.grid
    gauge=candidate.pose_rows(base.registration_weights,g.yr[0])
    u=g.u
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    fixed=[]
    for trig in (np.cos,np.sin):
        v=np.zeros_like(g.y0[0])
        v[base.rings]=er*(2*trig(2*u)/(len(u)*len(base.rings)))[:,None]
        fixed.append(candidate.position_adjoint(v))
    rows=np.vstack((gauge,fixed))
    reported=np.vstack((candidate.gauge,candidate.observables))
    require(np.max(abs(rows-reported))<1e-8, 'Canonical directions use a different physical gauge or ring')
    return rows


def minpose(base, position):
    cov=np.einsum('ruc,rud,ru->cd',base.registration_template,position,base.registration_weights)
    return float(np.linalg.eigvalsh((cov+cov.T)/2)[0])


def held_field(a, p, tmp):
    legacy_plan=half.signed(a.base,p['legacy_plan'],p['legacy_plan_sha256'])
    original_args=copy(a)
    original_args.grid_dir=tmp/'original_field_grid'
    original_args.grid_dir.mkdir()
    native=json.loads((a.out/'survey_native_grid.json').read_bytes())
    source=Path(native['captured_grid_path'])
    require(radial.sha(source)==p['captured_native_grid']['sha256'],'Changed archived native source')
    os.link(source,original_args.grid_dir/source.name)
    old,larger,items,proof=half.recover(original_args,legacy_plan,tmp)
    versions=[items[f'fixed_a{v}_down_i12'] for v in ANGLES]
    xs=[z['x'][larger.parent_indices].copy() for z in versions]
    require(all(radial.digest(x)==z['source']['field']['x_sha256'] for x,z in zip(xs,versions,strict=True)),
            'Original sampled field did not restore')
    del larger
    proof['old_reference_sha256']=radial.digest(old._reference)
    return old,versions,xs,proof


def spaces(a,p,tmp):
    original, versions, fields, proof=held_field(a,p,tmp)
    first,docs,point,unused_five_degree,signed=history.incoming(a,p,tmp)
    canonical,solver,_,rules,chart,_,_=history.prepared_model(a,first,docs,tmp,.6)
    del unused_five_degree
    require(original.size==2985 and canonical.size==3009 and original.scale==canonical.scale==1. and
            original.h==canonical.h==.6 and np.array_equal(original.grid.q,canonical.grid.q) and
            np.array_equal(original.grid.u,canonical.grid.u) and np.array_equal(original.rings,canonical.rings)
            and abs(original.natural_C-canonical.natural_C)<1e-8, 'Different material control space')
    for r, spec in zip(rules,radial.RULES,strict=True):
        other=radial.RadialRule(original._geom,*spec)
        require(other.meta==r.meta,'The original and canonical source nodes or weights differ')
    canonical_rows=physical_rows(original,canonical)
    old_rows=physical_rows(original,original)
    old_solver=radial.PathSolver(original,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    obs=dict(original=proof,canonical_parent=signed,canonical_component_contract=point['natural_component_contract'],
             canonical_reference_sha256=radial.digest(canonical._reference),
             original_native_physical_rows_sha256=radial.digest(old_rows),
             canonical_native_physical_rows_sha256=radial.digest(canonical_rows),
             dictionary_sha256=chart['chart_sha256'])
    return original,old_solver,canonical,solver,canonical_rows,rules,versions,fields,obs


def assess(a, state, read, old, osolver, new, solver, rows, xs, docs, probes, label):
    data={}
    selected=[]
    for i,degree in enumerate(ANGLES):
        item=docs[i]
        x=xs[i]
        source=item['original'][label]
        g=state['old_gradient'][i]
        gnew=state['canonical_gradient'][i]
        observation=radial.assess(old,osolver,item['row'],x,g)
        require(observation['constraint_pose_pass'] and observation['stationarity_pass'] and
                abs(observation['C_reaction_N']-source['C_reaction_N'])<1e-7 and
                abs(observation['torque_Nm']-source['torque_Nm'])<1e-8 and
                all(abs(e/1000-source[k])<=max(1e-12,1e-8*abs(source[k])) for e,k in
                    zip(state['energy'][i],('membrane_J','bending_J'),strict=True)) and
                state['minarea'][i]>0,'Original physical field did not replay its control, force or energy')
        Dold=osolver.control(degree,True)[6]
        gD=Dold.T@g
        gram=Dold.T@(old._reference@Dold)
        natural_g=cho_solve(cho_factor((gram+gram.T)/2),gD)
        old_norm=float(np.sqrt(max(0.,gD@natural_g)))
        D=solver.control(degree,True)[6]
        require(D.shape==(3009,3001) and Dold.shape==(2985,2977) and
                np.max(abs(rows@D))<1e-8, 'Wrong number of fixed directions or physical rows')
        projected=D.T@gnew
        idx=int(np.argmax(abs(projected)))
        v=D[:,idx].copy()
        natural_norm=float(np.sqrt(v@(new._reference@v)))
        require(natural_norm>0 and np.isfinite(natural_norm),'Unresolved natural direction')
        v/=natural_norm
        selected.append(v)
        tested=probes[i]
        measured=state['direct'][i]
        adj=float(tested@gnew)
        energy=state['fd_energies'][i]
        step=np.asarray(read['trial_steps'])
        fd=(energy[::2]-energy[1::2])/(2*step[::2])
        dbase=old.jets(x)[0]
        delta=new.basis.apply(tested)[0]
        pose=[minpose(old,dbase+t*delta) for t in step]
        control=np.max(abs(rows@tested))
        feasible=bool(min(pose)>0 and min(state['test_minarea'][i])>0 and control<1e-8)
        noise=float(abs(adj-measured)+max(abs(fd[1]-measured),abs(fd[0]-fd[1]))+
            32*np.finfo(float).eps*read['total_blocks']*(state['absolute_work'][i]+abs(tested)@abs(gnew)))
        probe_norm=float(np.sqrt(tested@(new._reference@tested)))
        require(abs(probe_norm-1)<1e-7,'Direct test lost its physical normalization')
        data[str(degree)]=dict(legacy_field=item['source'],control=item['row'],old_assessment=observation,
            original_observed_legacy_projected_inf=source.get('projected_inf'),old_dual_norm=old_norm,
            membrane_J=state['energy'][i,0]/1000,bending_J=state['energy'][i,1]/1000,
            source_min_area_ratio=float(state['minarea'][i]),old_gradient_sha256=radial.digest(g),
            canonical_gradient_at_original_field_sha256=radial.digest(gnew),
            canonical_fixed_projection_inf=float(np.max(abs(projected))),
            strongest_candidate_coordinate=idx,strongest_candidate_natural_norm=natural_norm,
            strongest_normalized_virtual_work=float(v@gnew),new_feasible_candidate_sha256=radial.digest(v),
            tested_probe_sha256=radial.digest(tested),tested_probe_natural_norm=probe_norm,
            tested_work_direct=float(measured),tested_work_adjoint=adj,centered_halfstep_work=fd.tolist(),
            tested_changes_J=(energy/1000).tolist(),minimum_registrations_mm2=pose,
            maximum_directional_constraint=float(control),tested_step_areas=state['test_minarea'][i].tolist(),
            tested_feasible=feasible,tested_work_error_estimate=noise,
            tested_excess_over_old_dual=float(abs(measured)-noise-old_norm),
            tested_direction_rejects_joint_stationarity=bool(feasible and abs(measured)-noise-old_norm>radial.GATE))
    return data,selected


def restore(a,identity,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
    names=[k for k in manifest['outputs'] if k.startswith('source_work/') and k.endswith('.npz')]
    src,_=half.spectra.fetch_members(a,a.resume,['survey_identity.json',*names],tmp)
    require(json.loads((src/'survey_identity.json').read_bytes())['contract']==identity,'Changed joint work resume')
    import shutil
    for name in names:
        path=a.out/history.safe(name)
        path.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src/name,path)


def run(a,p,tmp):
    for name,sha in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==sha,'Changed source operator '+name)
    old,osolver,new,solver,rows,rules,docs,xs,inputs=spaces(a,p,tmp)
    contract=nested.signature(dict(plan=a.plan_sha,old_x=[radial.digest(x) for x in xs],
        old_H=inputs['original']['old_reference_sha256'],new_H=inputs['canonical_reference_sha256'],
        chart=inputs['dictionary_sha256'],old_rows=inputs['original_native_physical_rows_sha256'],
        new_rows=inputs['canonical_native_physical_rows_sha256'],rules=[v.meta for v in rules]))
    restore(a,contract,tmp)
    radial.save(a.out/'survey_identity.json',dict(contract=contract,inputs=inputs))
    # A reproducible control-feasible probe verifies the first source rule.
    # Its largest actual projected work then supplies the direct G5 trial.
    base=solver.control(0,True)[6][:,0].copy()
    base/=np.sqrt(base@(new._reference@base))
    probes=[base for _ in ANGLES]
    reports={}
    receipts={}
    for rule in rules:
        label=f'G{rule.meta["order"]}'
        sig=nested.signature(dict(contract=contract,rule=rule.meta))
        state,read=bank.read(a,a.out/'source_work',rule,old,new,xs,probes,sig)
        reports[label],tested=assess(a,state,read,old,osolver,new,solver,rows,xs,docs,probes,label)
        receipts[label]=read
        radial.save(a.out/(label+'_five_field_work.json'),dict(source=read,fields=reports[label],
            common_sixjet_area_weight_relative=state['reference_relative'].tolist()))
        if label=='G3':
            probes=tested
        del state
        gc.collect()
    status={}
    for degree in ANGLES:
        lo=reports['G3'][str(degree)];hi=reports['G5'][str(degree)]
        same=lo['new_feasible_candidate_sha256']==hi['tested_probe_sha256']
        require(same,'The G5 trial did not use the same physical direction')
        evidence=(hi['tested_direction_rejects_joint_stationarity'] and
            np.sign(hi['tested_work_direct'])==np.sign(lo['strongest_normalized_virtual_work']) and
            abs(lo['strongest_normalized_virtual_work'])-lo['old_dual_norm']>radial.GATE)
        status[str(degree)]=dict(same_normalized_source_direction=True,two_rule_rejection=bool(evidence),
            G3_work=lo['strongest_normalized_virtual_work'],G5_work=hi['tested_work_direct'],
            G3_old_dual=lo['old_dual_norm'],G5_old_dual=hi['old_dual_norm'],
            G5_direct_error=hi['tested_work_error_estimate'],C_mm=hi['old_assessment']['C_mm'],
            G5_minimum_measured_trial_delta_J=min(hi['tested_changes_J']),
            feasible_finite_step_measured_decrease=bool(hi['tested_feasible'] and min(hi['tested_changes_J'])<0),
            conclusion=('The first variation identifies a feasible descent direction at the original field.' if evidence else
                        'Joint-space stationarity is unresolved.'))
    radial.save(a.out/'half_amplitude_phase_work_summary.json',dict(contract=contract,fields=status,
        legacy_total=2985,legacy_fixed_tangent=2977,canonical_total=3009,canonical_fixed_tangent=3001,
        original_legacy_field_unchanged=True,source_rules=receipts,new_equilibrium_solves=0,
        complete_joint_metric_or_spectrum=False,established_canonical_or_joint_equilibrium=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('grid-dir','cache','plan','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=272)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute(): a.plan=a.base/a.plan
    p=half.signed(a.base,a.plan,a.plan_sha)
    a.out.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='two-material-dictionaries-') as t:
            run(a,p,Path(t))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(exception=type(exc).__name__,reason=str(exc),
                    new_equilibrium_solves=0,plan_sha256=a.plan_sha))
        raise

if __name__=='__main__':
    main()
