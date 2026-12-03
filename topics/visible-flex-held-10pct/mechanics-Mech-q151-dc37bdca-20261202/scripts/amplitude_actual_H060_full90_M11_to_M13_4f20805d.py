"""Test the unresolved angular membrane-strain peak at the actual full-amplitude M11 field in the nested M13 space."""
import argparse
from copy import copy
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_actual_angular_M7_three_anchors_4f20805d as previous
import amplitude_actual_full90_angular_M13_inputs_4f20805d as inputs
import amplitude_fixed_angular_source_corrector_4f20805d as correction
import amplitude_two_mode_reference_border_4f20805d as reference
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from fold_K65_angular_saved_inputs_4f20805d import polynomial

l4,nested,radial,require=inputs.l4,inputs.nested,inputs.radial,inputs.require
Restriction,rules_identity,peak_scope=previous.Restriction,previous.rules_identity,previous.peak_scope
paths,sweeps=previous.paths,previous.sweeps


def resume(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different angular source runner')
    names=[name for name in mf['outputs'] if name=='source.json' or
           name.startswith(('states/','points/','reference_matrices/','natural_partial/','natural_border/')) or name=='summary.json']
    folder,proof=inputs.spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,'Different material, hierarchy, or actual parent')
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(folder/name,dest)
    radial.save(a.out/'resume.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(names),contract=sig))


class FixedSectionSolver(radial.PathSolver):
    """A fixed-section correction uses the original lift and tangent, without a dense seed projector."""
    def __init__(self,model,options):
        self.s,self.options=model,options
        self.W=model.whitener(model.gauge)
        self.whitened_natural_min=model.last_whitened_min
        self._last_control=None


def read_anchor(a,entry,shared,native0,rules,sig,bands):
    spec=entry['spec']
    name=spec['name']
    folder=a.out/'points'/name
    (folder/'states').mkdir(parents=True,exist_ok=True)
    sub=copy(a)
    sub.out=folder
    result=folder/'result.json'
    fp=folder/'progress.json'
    if result.is_file() and fp.is_file():
        final=json.loads(result.read_bytes())
        last=json.loads(fp.read_bytes())
        require(final['contract']==sig and final['field']==last['field'],'Different completed angular field')
        if final['complete'] and final['correction_status']!='G3_iteration_budget':
            xlast=correction.base.saved(a,last)
            correction.verify_witness(a,last,entry['new'],entry['spec'],xlast)
            return final
    model,old,y=entry['new'],entry['old'],entry['y']
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    row={k:spec[k] for k in ('degree','target_mm')}
    fixed=row['target_mm'] is not None
    require(fixed and row['degree']==90.,'Expected the measured fixed full-amplitude section')
    retained=FixedSectionSolver(old,opts)
    _,_,_,_,_,Lold,Dold,_=retained.control(row['degree'],fixed)
    # All later retained checks use the cached controls on this one section.
    old._reference=None
    retained.W=None
    solver=FixedSectionSolver(model,opts)
    q=Restriction(shared,model)
    pre=None
    seed_proof=folder/'embedding.json'
    if not fp.exists() or not seed_proof.exists():
        obs,g,_=q.evaluate(y)
        oldvals=entry['doc']['G3']
        delta={k:abs(float(obs[k]-oldvals[k]))/max(1e-12,abs(float(oldvals[k]))) for k in
               ('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')}
        retained_values=correction.retained_projection(Dold,Lold,model,row,y,g)
        expanded=radial.assess(model,solver,row,y,g)
        _,_,_,_,_,_,D,_=solver.control(row['degree'],fixed)
        missing=np.setdiff1d(np.arange(model.size),model.angular_parent_indices)
        require(max(delta.values())<=1e-7 and expanded['constraint_pose_pass'] and
                retained_values['retained_angular_projected_inf']<=radial.GATE,'Embedded M11 source field failed same-rule replay')
        pnew=D.T@g
        pold=Dold.T@g[model.angular_parent_indices]
        e=float(model.local_reference_audit['measured_whitening_identity_infinity_norm'])
        eold=float(old.local_reference_audit['measured_whitening_identity_infinity_norm'])
        total,part=float(pnew@pnew),float(pold@pold)
        tau=128*np.finfo(float).eps*len(pnew)*max(1e-24,total,part)
        interval=[max(0.,total/(1+e)-part/(1-eold)-tau),max(0.,total/(1-e)-part/(1+eold)+tau)]
        radial.save(seed_proof,dict(contract=sig,**entry['transfer'],M11_same_field_G3_relative=delta,
            added_dimension=D.shape[1]-Dold.shape[1],complete_and_retained_linear_dual_l2=[np.sqrt(total),np.sqrt(part)],
            added_linear_dual_l2_estimate_range=np.sqrt(interval).tolist(),
            estimate_uses_each_levels_measured_whitening_defect=True,
            common_metric_restriction_error_bounded_in_whitened_norm=False,
            estimate_used_for_stationarity_or_acceptance=False,
            free_C_linear_tangent_interior=bool(not fixed and expanded['C_mm']>1e-7),
            retained=retained_values,expanded=expanded,complete_feasible_dimension=D.shape[1],
            raw_extra_dual_inf=float(np.max(abs(g[missing]))),M13_allowed_space_gates_include_new_directions=True))
        pre=dict(identity=radial.digest(y),observables=obs,gradient=g)
    identity=dict(contract=sig,original=spec['field'],actual_previous_parent=spec['field'],history=[])
    x,rec=correction.correct(a,folder,identity,y,row,solver,retained,q,native0,pre)
    key=radial.digest(x)
    if q.distance is None or q.distance[0]!=key:
        # Registration is tied to the complete converged source field; reuse it on restore.
        bfile=folder/'G3_registration.json'
        if bfile.is_file() and json.loads(bfile.read_bytes())['x_sha256']==key:
            B3=json.loads(bfile.read_bytes())['moments']
        else:
            q.evaluate(x)
            B3=q.distance[1]
    else:
        B3=q.distance[1]
    radial.save(folder/'G3_registration.json',dict(x_sha256=key,moments=B3))
    g3=rec['G3']
    out=dict(contract=sig,name=name,source_parent=spec['field'],parent_source_contract=spec['contract'],
        field=rec['field'],correction_status=rec['status'],G3=g3,G3_source_pass=rec['G3_valid'],
        M11_raw=old.size,M13_raw=model.size,reference_after_body_gauge=model.local_reference_audit,
        original_ring_q=model.grid.q[model.rings].tolist(),material_B_registration={'G3':B3},
        new_six_jets_file='source.json',actual_deformed_spectrum_computed=False)
    if not rec['G3_valid']:
        out.update(complete=rec['status']!='G3_iteration_budget',physical_pass=False)
        radial.save(result,out)
        return out
    fine_sig=nested.signature(dict(origin=sig,name=name,x=key))
    obs,g,B5=l4.reading.fine(sub,model,rules[1],x,{},fine_sig)
    high=correction.assess(model,solver,Dold,Lold,row,x,g,obs)
    station=bool(high['stationarity_pass'] and high['constraint_pose_pass'] and
                 high['retained_angular_projected_inf']<=radial.GATE and high['min_area_ratio']>0 and
                 high['registration_min_eigen_mm2']>0)
    order=paths.separate(g3,high,row)
    space=paths.separate(entry['doc']['G5'],high,row)
    out.update(G5=high,G5_source_pass=station,G3_G5=order,M11_M13_G5=space)
    out['material_B_registration']['G5']=B5[key]
    out['M11_B_registration']=entry['doc']['material_B_registration']
    del solver,retained,Dold,Lold,g,q
    gc.collect()
    coverage=bands if spec['level']=='L4' else []
    if np.array_equal(x,y):
        # Both source gradients include the new M13 directions. Only scalar peaks of this identical
        # material field in the same meridian and angular scope come from its signed M11 parent.
        limits={k:abs(high[k]-entry['doc']['G5'][k])/max(1e-12,abs(entry['doc']['G5'][k])) for k in
                ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')}
        require(max(limits.values())<=1e-7,'The unchanged physical field failed independent G5 scalar replay')
        pk=dict(peaks=entry['peaks'],angular_points=entry['parent_peak_points'],adjacent=entry['parent_peak_adjacent'],
                passed=l4.all_pass(entry['parent_peak_adjacent']),extra_shoulder_bands=coverage,whole_G5=True,
                exact_q0_and_control_ring=True,reused_signed_parent_peak_sha256=spec['peaks_sha256'],
                same_embedded_x=True,independent_M13_G5_scalar_replay=limits)
    else:
        pk=peak_scope(sub,model,x,rules[1],high,fine_sig,coverage)
    pspace=l4.peaks.compare(entry['peaks'],pk['peaks'])
    radial.save(folder/'peaks.json',dict(contract=sig,field=key,target=pk,source=entry['peaks'],M11_M13=pspace))
    source_good=bool(station and order['energy_force_amplitude_2pct'] and order['membrane_and_cross_surface_peak_2pct']
                     and all(order['each_physical_face_2pct'].values()))
    displacement_g5_samples=bool(space['membrane_and_cross_surface_peak_2pct'] and all(space['each_physical_face_2pct'].values()))
    out.update(complete=True,displacement_G5_sampled_strain_2pct=displacement_g5_samples,angular_peak_2pct=pk['passed'],physical_peak_spatial_2pct=pspace,
        engineering_peak_and_energy_force_pass=bool(source_good and space['energy_force_amplitude_2pct'] and pk['passed'] and l4.all_pass(pspace)),
        physical_pass=bool(source_good and space['energy_force_amplitude_2pct'] and displacement_g5_samples and pk['passed'] and l4.all_pass(pspace)),
        peak_file_sha256=radial.sha(folder/'peaks.json'),M11_fields_resolved_again=0)
    radial.save(result,out)
    return out


def work(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Different declared angular source implementation')
    require(p['G']==radial.GATE and p['relative']==.02 and p['rules']==[list(t) for t in radial.RULES],
            'Different source or relative gate')
    big,cases,old_H,source,bands=inputs.restore_parents(a,p,tmp)
    rules=[radial.RadialRule(big._geom,*t) for t in radial.RULES]
    recovered=[polynomial(rule,big._geom,old['meta']) for rule,old in zip(rules,source['source_axes'],strict=True)]
    rules=[v[0] for v in recovered]
    source['signed_source_rule_reproduction']=[v[1] for v in recovered]
    axes=rules_identity(rules)
    require(axes==source['source_axes'],'Different G3/G5 physical coefficients from the signed M11 source')
    ops={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in
         (inputs,inputs.angular,correction,correction.parent,previous,paths,l4,l4.reading,sweeps,reference)}
    sig=nested.signature(dict(request=a.plan_sha,script=radial.sha(Path(__file__)),operators=ops,
        inputs=[r['field'] for r in p['cases']],rules=axes,structure=source['hierarchy']))
    resume(a,sig,tmp)
    source.update(contract=sig,axes=axes,operators=ops,plan_sha256=a.plan_sha)
    radial.save(a.out/'source.json',source)
    bank=radial.SplitQuadrature(big,rules[0],not a.stream)
    H,audit=reference.border(a,bank,big,old_H,source['source_axes'][0],axes[0],sig)
    require(audit['source_blocks']==328 and audit['maximum_native_HVP_relative']<=2e-8 and
            radial.digest(H)==audit['physical_matrix_sha256'],'Unverified M13 source reference')
    big._reference=H
    ids=big.angular_parent_indices
    same=all(np.array_equal(H[np.ix_(ids[at:at+64],ids)],old_H[at:at+64]) for at in range(0,len(ids),64))
    require(same,'Retained M11 natural-matrix entries changed in the M13 metric')
    source['reference']=dict(maximal=audit,original_full_L4_M11_SHA256=source['parent_reference_sha256'],
        retained_matrix_entries_unchanged=bool(same),deformed_tangent_constructed=False)
    radial.save(a.out/'source.json',source)
    del old_H,H
    gc.collect()
    native=cartesian_tangent(big,np.zeros(big.size))
    correction.symmetrize(native)
    shared=sweeps.MaterialRule(bank,big)
    a.current_G3_layout=nested.signature(axes[0])
    summary=dict(contract=sig,points={},complete=False,complete_deformed_spectrum_computed=False)
    for name,entry in cases.items():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Independent source point awaits its recorded time budget')
        res=read_anchor(a,entry,shared,native,rules,sig,bands)
        summary['points'][name]=dict(status=res['correction_status'],field=res['field'],
            G3_source_pass=res['G3_source_pass'],G5_source_pass=res.get('G5_source_pass'),complete=res['complete'],
            checked_quantities_pass=res['physical_pass'],result_sha256=radial.sha(a.out/'points'/name/'result.json'))
        radial.save(a.out/'summary.json',summary)
        gc.collect()
    summary['complete']=all(v['complete'] for v in summary['points'].values())
    radial.save(a.out/'summary.json',summary)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--minutes',type=float,default=270.)
    ap.add_argument('--max-steps',type=int,default=65)
    ap.add_argument('--resume')
    ap.add_argument('--stream',action='store_true')
    a=ap.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong signed source request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
            work(a,json.loads(a.plan.read_bytes()),Path(scratch))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
