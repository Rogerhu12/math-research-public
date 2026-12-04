"""Resolve one outgoing 45-degree event at C=S=0, starting from its actual stopped field."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import tempfile
import time
from unittest.mock import patch

import numpy as np

import amplitude_archived_native_harmonic_replay_4f20805d as harmonic
import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_fixed_sample_disk_cache_4f20805d as fixed_cache
import amplitude_H060_zero_face_event_tangent_4f20805d as tangent

original = tangent.original
native, history = harmonic.native, original.history
radial, nested, require = history.radial, history.nested, history.require
save = original.scalar_atomic_json
LABELS = ('G3','G5')
FIXED = dict(degree=45., target_mm=0.)
PHASE = dict(degree=45., target_mm=None)
OBS = ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
       'quadrature_interior_abs','min_area_ratio','B_registered_rms_mm','B_rms_roundoff_scale_mm',
       'B_unregistered_rms_mm','B_alignment_rotation_det','B_registration_area_A_mm2')


def actual_parent(a, spec, model, tmp):
    mf_path, mf = history.manifest_for(a,spec['producer'])
    require(radial.sha(mf_path)==spec['manifest_sha256'] and mf['solver_step']=='success' and
            mf['script_sha256']==spec['underlying_entry_sha256'] and
            mf['source_sha']==spec['producer_revision'],'Wrong actual boundary producer')
    named = spec['signed_inputs']
    root,proof = history.pilot.previous.spectrum.fetch_members(a,spec['producer'],list(named),tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and proof['members']==named,
            'Different true outgoing phase-history records')
    doc = json.loads((root/spec['document']).read_bytes())
    progress = json.loads((root/spec['progress']).read_bytes())
    before = json.loads((root/spec['prior']).read_bytes())
    require(doc['actual_previous_parent']==progress['actual_previous_parent'] and
            before['index']==8 and before['degree']==40 and before['source_stationarity_both'] and
            before['node_contract']==doc['actual_previous_parent']['node_contract'] and
            before['field']==doc['actual_previous_parent']['field'] and
            named[spec['prior']]==doc['actual_previous_parent']['document_sha256'] and
            doc['index']==9 and doc['control']==PHASE and doc['h_mm']==.6 and doc['size']=='H150' and
            doc['material_ring_q']==model.grid.q[model.rings].tolist() and doc['C0_mm']==model.natural_C and
            doc['n_coeff']==model.size==3009 and doc['field']==progress['field'] and
            doc['node_contract']==progress['contract'] and not doc['source_stationarity_both'] and
            doc['G3_status']==progress['status']=='G3_line_search_stalled',
            'Incoming point is not the signed stopped child of the accepted 40 degree state')
    field=doc['field']
    require(field['x_sha256']==spec['x_sha256'] and named[field['member']]==field['npz_sha256'] and
            named[progress['sample_witness']['file']]==progress['sample_witness']['sha256'],
            'Different incoming field or six-jet witness')
    x=nested.checked_x(root/field['member'],field['x_sha256'],doc['node_contract'])
    history.corrector.verify_witness(type('WitnessRoot',(),{'out':root})(),progress,model,PHASE,x)
    gradients,force_proof=original.accepted_forces(a,dict(first_point=spec),doc,x,tmp)
    return doc,x,gradients,dict(stopped_point=spec,accepted_previous=doc['actual_previous_parent'],
        original_witness=progress['sample_witness'],verified_sixjet_relative=progress['resume_six_jet_relative'],
        source_forces=force_proof['members'])


def restore(a,node,tmp):
    if not a.resume:
        return None
    path,mf=history.manifest_for(a,a.resume)
    require(mf['script_sha256']==radial.sha(Path(__file__)) and 'boundary_identity.json' in mf['outputs'],
            'The resume producer did not run this boundary event')
    fetch=history.pilot.previous.spectrum.fetch_members
    root,proof=fetch(a,a.resume,['boundary_identity.json'],tmp)
    require(json.loads((root/'boundary_identity.json').read_bytes())==node and
            proof['receipt_sha256']==radial.sha(path),'Different event task or incoming physical field')
    names=[n for n in mf['outputs'] if n.startswith(('event/','source_fine/','tangents/')) and
           n.endswith(('.json','.npz','.npy'))]
    if names:
        root,proof=fetch(a,a.resume,names,tmp)
        for n in names:
            history.copy_member(root,a,n,proof['members'][n])
    return dict(producer=a.resume,manifest_sha256=radial.sha(path),restored=len(names))


@contextmanager
def source_rules(a,model,contract):
    try:
        cache=fixed_cache.FrozenSampleCache(model,dict(event=contract,h_mm=model.h,
            natural_reference_sha256=radial.digest(model._reference)),parent=a.grid_dir,
            audit_path=a.out/'fixed_sample_transport.json',reserve_bytes=1024**3)
    except OSError as exc:
        save(a.out/'cache_unavailable.json',dict(reason=str(exc),ordinary_sampler=True))
        yield
        return
    base=radial.SplitQuadrature
    class CachedRule(base):
        def blocks(self):
            if self.shell is model and self.cached is None:
                yield from cache.source_blocks(self)
            else:
                yield from super().blocks()
    try:
        with patch.object(radial,'SplitQuadrature',CachedRule):
            yield
    finally:
        cache.close()


def readings(shell,solver,lower,row,x,raw):
    obs,ok=history.shared.row_status(shell,lower,solver,dict(row=row),x,raw)
    return obs,bool(ok)


def raw_from_signed(doc,g,x):
    obs={k:doc[k] for k in OBS if k in doc}
    obs['maximum_surface_abs']=max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
    return dict(identity=radial.digest(x),observables=obs,gradient=g)


def solve(a,p,tmp,model,solver,lower,rules,source,doc,x0,grad,contract,ancestry):
    folder=a.out/'event'
    folder.mkdir(exist_ok=True)
    a.current_G3_layout=nested.signature(dict(rule=rules[0].meta,layout=history.sweeps.bank.layout(model),h=.6))
    pre=raw_from_signed(doc['G3'],grad['G3'],x0)
    for label in LABELS:
        obs,_=readings(model,solver,lower,PHASE,x0,raw_from_signed(doc[label],grad[label],x0))
        require(max(abs(obs['C_mm']),abs(obs['S_mm']),obs['pose_error'])<1e-8 and
                abs(obs['projected_inf']-doc[label]['projected_inf'])<1e-8 and
                abs(obs['C_reaction_N']-doc[label]['C_reaction_N'])<1e-8 and
                abs(obs['S_constraint_reaction_N']-doc[label]['S_constraint_reaction_N'])<1e-7,
                'Original source controls, normalized force or physical reaction failed replay')
    rec=dict(contract=contract,original=dict(event='outward45_fixed_zero',incoming=doc['node_contract'],
        control=FIXED,source_field=doc['field'],material_ring_q=doc['material_ring_q']),
        actual_previous_parent=doc['actual_previous_parent'],initial_projected_start_sha256=radial.digest(x0),history=[])
    native_path=a.out/'reference_cache/native_preconditioner/reference.json'
    require(native_path.is_file(),'The accepted native preconditioner is missing')
    Hnative=history.first.native_preconditioner(a,model,source['contract'])
    adapter,adapter_proof=numeric.adapted_corrector(
        dict(execution_entry_sha256=radial.sha(Path(__file__)),execution_parameter_sha256=a.plan_sha),
        dict(adapter_sha256=p['operators'][Path(numeric.__file__).name],
             original_corrector_sha256=numeric.ORIGINAL_SHA256,only_actual_same_state_resume=True,reserve_free_GiB=1))
    q=history.pilot.RememberedMaterialRule(radial.SplitQuadrature(model,rules[0],False),model)
    x,rec=adapter.correct(a,folder,rec,x0,FIXED,solver,lower,q,Hnative,pre)
    del Hnative
    state=radial.digest(x)
    low_g=history.first.saved_force(a,folder,'G3',x,contract)
    if low_g is None:
        if state==pre['identity']:
            low_g=grad['G3']
        elif getattr(q,'last',(None,None))[0]==state:
            low_g=q.last[1]
        else:
            _,low_g,_=q.evaluate(x)
    raw_low=raw_from_signed(rec['G3'],low_g,x)
    raw_fine=(raw_from_signed(doc['G5'],grad['G5'],x) if state==pre['identity'] else
              history.fields.physical(a,a.out/'source_fine',model,rules[1],contract,
                                     dict(event=dict(x=x,h=.6)))['event'])
    report=dict(schema='q151-canonical-boundary-event-v1',event_contract=contract,
        old_path_contract=doc['contract'],incoming_stopped_field=doc['field'],source_ancestry=ancestry,
        corrected_field=rec['field'],corrected_witness=rec['sample_witness'],correction_status=rec['status'],
        correction_steps=rec['field']['iteration'],correction_numeric_cache=adapter_proof,
        prior_iterate_used_without_seed_projection=True,body_size='H150',h_mm=.6,degree=45.,
        material_ring_q=doc['material_ring_q'],natural_C0_mm=model.natural_C,
        constraint=FIXED,released_phase_constraint=PHASE,physical_coefficients=model.size,
        full_and_retained_dimensions=[model.size,lower.s.size],complete_history_advanced=False,
        source={},tangents={},processing_complete=False)
    forces={}
    for label,raw in zip(LABELS,(raw_low,raw_fine),strict=True):
        g=raw['gradient']
        obs,face_ok=readings(model,solver,lower,FIXED,x,raw)
        phase,phase_ok=readings(model,solver,lower,PHASE,x,raw)
        slope=tangent.radial_slope(model,solver,PHASE,x,g)
        _,_,_,_,_,_,loD,lo_norm=lower.control(45.,False)
        low_p=loD[:,0] @ g[model.parent_indices]
        slope.update(retained_normalized_radial_derivative=float(low_p),
                     retained_radial_force_N=float(low_p/lo_norm))
        forces[label]=g
        report['source'][label]=dict(fixed=obs,phase_only=phase,face_pass=face_ok,
            one_sided_KKT_pass=phase_ok,radial=slope,
            gradient=history.first.force_record(a,folder,label,x,g,contract))
    out=report['source']
    report['source_quadrature_fixed']=history.paths.separate(out['G3']['fixed'],out['G5']['fixed'],FIXED)
    report['source_quadrature_phase']=history.paths.separate(out['G3']['phase_only'],out['G5']['phase_only'],PHASE)
    dest=a.out/'boundary_event.json'
    save(dest,report)
    if not all(v['face_pass'] for v in out.values()):
        report.update(status='fixed_CS_source_unresolved',processing_complete=rec['status']!='G3_iteration_budget')
        save(dest,report)
        if rec['status']=='G3_iteration_budget':
            raise TimeoutError('Saved the current fixed-face correction')
        return
    derivatives=[v['radial']['normalized_radial_derivative'] for v in out.values()]
    if all(d < -radial.GATE for d in derivatives):
        report.update(status='C_increase_descends_at_fixed_face_on_both_sources',
                      observed='negative normalized first variation on both source rules',
                      directly_measured_finite_step=False,processing_complete=True)
        save(dest,report)
        return
    if not all(v['one_sided_KKT_pass'] for v in out.values()):
        report.update(status='one_sided_stationarity_unresolved',processing_complete=True)
        save(dest,report)
        return
    free_c=not all(min(v['radial']['normalized_radial_derivative'],
                       v['radial']['retained_normalized_radial_derivative'])>radial.GATE for v in out.values())
    for label,rule in zip(LABELS,rules,strict=True):
        sig=nested.signature(dict(event=contract,x=state,rule=rule.meta,free_C=free_c,
                                  actual_natural_reference=radial.digest(model._reference)))
        actual=tangent.inspect(a,a.out/'tangents'/label,model,solver,x,out[label]['fixed'],
                               forces[label],rule,sig,free_c)
        report['tangents'][label]=dict(document='tangents/'+label+'/tangent.json',
                sha256=radial.sha(a.out/'tangents'/label/'tangent.json'),
                classification=actual['inertia_class'],lambda_min=actual['lambda_min'],
                released_C=actual.get('released_C'),dimension=actual['dimension'])
        save(dest,report)
    both_positive=all(v['classification']=='positive' for v in report['tangents'].values())
    status='complete_source_tangent_inertia_unresolved_or_negative'
    if both_positive:
        status=('positive_fixed_S_at_normalized_boundary_resolution' if free_c else
                'positive_fixed_CS_with_resolved_positive_inward_slope')
    report.update(status=status,processing_complete=True,
        both_source_sections_positive=both_positive,
        exact_location_at_boundary_certified=False,
        adjacent_phase_evolution_or_hysteresis_inferred=False)
    save(dest,report)


def work(a,p,tmp):
    require(radial.sha(a.plan)==a.plan_sha and p['degree']==45 and p['h_mm']==.6 and
            p['stationarity_gate']==radial.GATE and p['spectral_sign_gate']==tangent.section.SIGN_GATE,
            'Different event request')
    for name,sha in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==sha,'Changed event operator '+name)
    history_plan=history.geom.load_signed(a.base,*p['original_history_plan'])
    native.install(a,p['archived_frame'],tmp,history_plan['first_point'])
    plan,docs,_,_,_=history.incoming(a,history_plan,tmp)
    model,solver,lower,rules,chart,_,_=harmonic.prepare(a,plan,docs,tmp,.6)
    source=docs['source.json']
    require(model.h==.6 and model.scale==1. and chart==source['fixed_dictionary_chart'] and
            [v.meta for v in rules]==source['physical_rules'] and
            np.array_equal(model.parent_indices,np.arange(2985)), 'Different canonical source or retained coordinates')
    doc,x,grad,ancestry=actual_parent(a,p['stopped'],model,tmp)
    node=dict(parameter_sha256=a.plan_sha,entry_sha256=radial.sha(Path(__file__)),
              input_field=doc['field'],parent_node=doc['node_contract'],face=FIXED,
              rules=[r.meta for r in rules],natural_reference_sha256=radial.digest(model._reference))
    restored=restore(a,node,tmp)
    save(a.out/'boundary_identity.json',node)
    save(a.out/'event_source.json',dict(identity=node,restored=restored,ancestry=ancestry,
        original_historical_parent_preserved=True,reintegrated_parent_fields=0,
        reused_natural_reference=True,reused_natural_eigendecomposition=True))
    contract=nested.signature(node)
    with source_rules(a,model,contract):
        solve(a,p,tmp,model,solver,lower,rules,source,doc,x,grad,contract,ancestry)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('out','cache','grid-dir','plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=265.)
    parser.add_argument('--max-steps',type=int,default=65)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='zero-face-') as tmp:
            work(a,json.loads(a.plan.read_bytes()),Path(tmp))
    except TimeoutError as exc:
        save(a.out/'boundary_budget.json',dict(status='time_or_iteration_budget',
             retained_current_field_and_stage=True,reason=str(exc),parameter_sha256=a.plan_sha))
    except Exception as exc:
        save(a.out/'incomplete.json',dict(reason=str(exc),exception=type(exc).__name__,parameter_sha256=a.plan_sha))
        raise


if __name__=='__main__':
    main()
