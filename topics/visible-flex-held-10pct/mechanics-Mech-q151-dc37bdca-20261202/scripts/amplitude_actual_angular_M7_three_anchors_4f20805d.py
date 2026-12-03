"""Independently check M5/M7 at three signed H060 states, sharing the maximal source natural matrix."""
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

import amplitude_actual_angular_M7_inputs_4f20805d as inputs
import amplitude_angular_M7_corrector_4f20805d as correction
import amplitude_angular_source_reference_4f20805d as reference
import amplitude_H060_signed_L2_path_segments_4f20805d as paths
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

l4=inputs.l4
nested=inputs.nested
radial=inputs.radial
require=inputs.require


def resume(a,sig,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different angular source runner')
    names=[name for name in mf['outputs'] if name=='source.json' or
           name.startswith(('states/','points/','reference_matrices/','natural_partial/')) or name=='summary.json']
    folder,proof=inputs.spectra.fetch_members(a,a.resume,names,tmp)
    require(json.loads((folder/'source.json').read_bytes())['contract']==sig,'Different material, hierarchy, or actual parent')
    for name in names:
        dest=a.out/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(folder/name,dest)
    radial.save(a.out/'resume.json',dict(receipt_sha256=proof['receipt_sha256'],members=len(names),contract=sig))


class Restriction:
    """Evaluate in the common max physical bank; restrict both the vector and its dual exactly."""
    def __init__(self,shared,model):
        self.shared=shared
        self.ids=None if model is shared.shell else shared.shell.parent_indices
        require(self.ids is None or model is shared.shell.parent,'The shared grid has a different meridian parent')
        self.distance=None

    def full(self,x):
        if self.ids is None:
            return x
        z=np.zeros(self.shared.shell.size)
        z[self.ids]=x
        return z

    def gradient(self,g):
        return g if self.ids is None else g[self.ids]

    def energy_gradient(self,x):
        E,g=self.shared.energy_gradient(self.full(x))
        return E,self.gradient(g)

    def evaluate(self,x):
        z=self.full(x)
        r,g,_=self.shared.evaluate(z)
        key,b=self.shared.good_registration
        require(key==radial.digest(z),'Different field in G3 registration')
        self.distance=(radial.digest(x),b)
        return r,self.gradient(g),[]


def rules_identity(rules):
    return [dict(meta=r.meta,axes={k:[radial.digest(x) for x in pair] for k,pair in r.axes.items()},
                 angles=radial.digest(r.u)) for r in rules]


def get_reference(a,bank,big,cases,H3,sig):
    H,audit=reference.accumulate(a,bank,big,sig)
    require(radial.digest(H)==audit['physical_matrix_sha256'] and audit['source_blocks']==328 and
            audit['maximum_native_HVP_relative']<=2e-8,'Incomplete M7 matrix or source HVP validation')
    small=big.parent
    big._reference=H
    small._reference=H[np.ix_(big.parent_indices,big.parent_indices)]
    old4=cases['full90']['old']
    old4._reference=H[np.ix_(big.angular_parent_indices,big.angular_parent_indices)]
    ind=small.angular_parent_indices
    sub=small._reference[np.ix_(ind,ind)]
    error=float(np.linalg.norm(sub-H3)/np.linalg.norm(H3))
    require(error<=2e-8,'The M7 metric on the whole old L3 subspace failed original matrix replay')
    cases['well30']['old']._reference=H3
    return dict(maximal=audit,L3_M7_principal_SHA256=radial.digest(small._reference),
        retained_L4_M5_SHA256=radial.digest(old4._reference),retained_L3_M5_archived_SHA256=radial.digest(H3),
        retained_full_L3_M5_matrix_relative=error,complete_deformed_Hessian_computed=False)


def peak_scope(a,model,x,rule,obs,sig,bands):
    global_previous=l4.peaks.original(dict(G5=obs))
    local=l4.local_peaks(model,[x],rule,bands,128)[0]
    lower=l4.combined(global_previous,local)
    for N in (256,512):
        glob=l4.target_odd(a,model,x,rule,global_previous,N,sig)
        traced=l4.local_peaks(model,[x],rule,bands,N)[0]
        upper=l4.combined(glob,traced)
        comp=l4.peaks.compare(lower,upper)
        if l4.all_pass(comp) or N==512:
            return dict(peaks=upper,angular_points=N,adjacent=comp,passed=l4.all_pass(comp),
                        extra_shoulder_bands=bands,whole_G5=True,exact_q0_and_control_ring=True)
        lower,global_previous=upper,glob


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
    retained=radial.PathSolver(old,opts)
    solver=radial.PathSolver(model,opts)
    row={k:spec[k] for k in ('degree','target_mm')}
    fixed=row['target_mm'] is not None
    _,_,_,_,_,Lold,Dold,_=retained.control(row['degree'],fixed)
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
                retained_values['retained_M5_projected_inf']<=radial.GATE,'Embedded M5 source field failed same-rule replay')
        pnew=D.T@g
        pold=Dold.T@g[model.angular_parent_indices]
        e=float(model.local_reference_audit['measured_whitening_identity_infinity_norm'])
        eold=float(old.local_reference_audit['measured_whitening_identity_infinity_norm'])
        total,part=float(pnew@pnew),float(pold@pold)
        tau=128*np.finfo(float).eps*len(pnew)*max(1e-24,total,part)
        interval=[max(0.,total/(1+e)-part/(1-eold)-tau),max(0.,total/(1-e)-part/(1+eold)+tau)]
        radial.save(seed_proof,dict(contract=sig,**entry['transfer'],M5_same_field_G3_relative=delta,
            added_dimension=D.shape[1]-Dold.shape[1],complete_and_retained_linear_dual_l2=[np.sqrt(total),np.sqrt(part)],
            added_linear_dual_l2_estimate_range=np.sqrt(interval).tolist(),
            estimate_uses_each_levels_measured_whitening_defect=True,
            common_metric_restriction_error_bounded_in_whitened_norm=False,
            estimate_used_for_stationarity_or_acceptance=False,
            free_C_linear_tangent_interior=bool(not fixed and expanded['C_mm']>1e-7),
            retained=retained_values,expanded=expanded,complete_feasible_dimension=D.shape[1],
            raw_extra_dual_inf=float(np.max(abs(g[missing]))),M7_allowed_space_gates_include_new_directions=True))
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
        M5_raw=old.size,M7_raw=model.size,reference_after_body_gauge=model.local_reference_audit,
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
                 high['retained_M5_projected_inf']<=radial.GATE and high['min_area_ratio']>0 and
                 high['registration_min_eigen_mm2']>0)
    order=paths.separate(g3,high,row)
    space=paths.separate(entry['doc']['G5'],high,row)
    out.update(G5=high,G5_source_pass=station,G3_G5=order,M5_M7_G5=space)
    out['material_B_registration']['G5']=B5[key]
    out['M5_B_registration']=entry['doc']['material_B_registration'][spec['field']['x_sha256']]
    del solver,retained,Dold,Lold,g,q
    gc.collect()
    coverage=bands if spec['level']=='L4' else []
    if np.array_equal(x,y):
        # Both source gradients include the new M7 directions. Only scalar peaks of this identical
        # material field in the same meridian and angular scope come from its signed M5 parent.
        limits={k:abs(high[k]-entry['doc']['G5'][k])/max(1e-12,abs(entry['doc']['G5'][k])) for k in
                ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')}
        require(max(limits.values())<=1e-7,'The unchanged physical field failed independent G5 scalar replay')
        pk=dict(peaks=entry['peaks'],angular_points=entry['parent_peak_points'],adjacent=entry['parent_peak_adjacent'],
                passed=l4.all_pass(entry['parent_peak_adjacent']),extra_shoulder_bands=coverage,whole_G5=True,
                exact_q0_and_control_ring=True,reused_signed_parent_peak_sha256=spec['peaks_sha256'],
                same_embedded_x=True,independent_M7_G5_scalar_replay=limits)
    else:
        pk=peak_scope(sub,model,x,rules[1],high,fine_sig,coverage)
    pspace=l4.peaks.compare(entry['peaks'],pk['peaks'])
    radial.save(folder/'peaks.json',dict(contract=sig,field=key,target=pk,source=entry['peaks'],M5_M7=pspace))
    source_good=bool(station and order['energy_force_amplitude_2pct'] and order['membrane_and_cross_surface_peak_2pct']
                     and all(order['each_physical_face_2pct'].values()))
    displacement_g5_samples=bool(space['membrane_and_cross_surface_peak_2pct'] and all(space['each_physical_face_2pct'].values()))
    out.update(complete=True,displacement_G5_sampled_strain_2pct=displacement_g5_samples,angular_peak_2pct=pk['passed'],physical_peak_spatial_2pct=pspace,
        engineering_peak_and_energy_force_pass=bool(source_good and space['energy_force_amplitude_2pct'] and pk['passed'] and l4.all_pass(pspace)),
        physical_pass=bool(source_good and space['energy_force_amplitude_2pct'] and displacement_g5_samples and pk['passed'] and l4.all_pass(pspace)),
        peak_file_sha256=radial.sha(folder/'peaks.json'),M5_fields_resolved_again=0)
    radial.save(result,out)
    return out


def work(a,p,tmp):
    require(p['G']==radial.GATE and p['relative']==.02 and p['rules']==[list(t) for t in radial.RULES],
            'Different source or relative gate')
    big,cases,H3,source,bands=inputs.restore_parents(a,p,tmp)
    rules=[radial.RadialRule(big._geom,*t) for t in radial.RULES]
    axes=rules_identity(rules)
    ops={Path(m.__file__).name:radial.sha(Path(m.__file__)) for m in
         (inputs,inputs.angular,correction,correction.parent,paths,l4,l4.reading,sweeps,reference)}
    sig=nested.signature(dict(request=a.plan_sha,script=radial.sha(Path(__file__)),operators=ops,
        inputs=[r['field'] for r in p['cases']],rules=axes,structure=source['hierarchy']))
    resume(a,sig,tmp)
    source.update(contract=sig,axes=axes,operators=ops,plan_sha256=a.plan_sha)
    radial.save(a.out/'source.json',source)
    bank=radial.SplitQuadrature(big,rules[0],not a.stream)
    source['reference']=get_reference(a,bank,big,cases,H3,sig)
    radial.save(a.out/'source.json',source)
    del H3
    gc.collect()
    native=cartesian_tangent(big,np.zeros(big.size))
    native=(native+native.T)/2
    small_native=native[np.ix_(big.parent_indices,big.parent_indices)]
    shared=sweeps.MaterialRule(bank,big)
    a.current_G3_layout=nested.signature(axes[0])
    summary=dict(contract=sig,points={},complete=False,complete_deformed_spectrum_computed=False)
    for name,entry in cases.items():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Independent source point awaits its recorded time budget')
        res=read_anchor(a,entry,shared,native if entry['new'] is big else small_native,rules,sig,bands)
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
