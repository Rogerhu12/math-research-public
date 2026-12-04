"""Compare the two 45-degree histories after correcting the field reached from 42.5 degrees."""
import inspect
import json
from pathlib import Path
from types import SimpleNamespace

import amplitude_D150_local_two_step_phase_history_4f20805d as local
import receive_D150_local_42p5_and_stopped45_4f20805d as records

body = local.measured.original
event = body.event
require = body.require


def source_corrector():
    """Use the original D150 source correction and KKT gates, ending before a new spectrum."""
    functions, bindings = body.body_functions()
    original = inspect.getsource(event.solve)
    adapted = original
    for change in bindings['solve']['explicit_replacements']:
        old, new = change['original'], change['adapted']
        require(adapted.count(old)==1, 'D150 source specialization changed')
        adapted = adapted.replace(old,new,1)
    cut = "    free_c=not all("
    require(adapted.count(cut)==1 and
            "if not all(v['one_sided_KKT_pass'] for v in out.values()):" in adapted[:adapted.index(cut)],
            'Original KKT gates changed')
    source = adapted[:adapted.index(cut)] + (
        "    report.update(status='fixed_face_and_phase_KKT_measured', processing_complete=True,\n"
        "                  local_phase_stability_spectrum_computed=False)\n"
        "    save(dest,report)\n")
    ns = dict(functions['solve'].__globals__, __file__=__file__)
    exec(compile(source,__file__,'exec'),ns)
    return ns['solve'],bindings['solve']


def advance(a,p,tmp,model,solver,retained,rules,corrector,predictor):
    del corrector, predictor
    spec = p['fine_source']
    path, mf = local.physical.manifest_for(a,spec['producer'])
    require(body.radial.sha(path)==spec['manifest_sha256'] and mf['source_sha']==spec['source_revision'] and
            mf['solver_step']=='success' and mf['script_sha256']==spec['entry_sha256'] and
            p['fine_history_parameters'][1] in mf['job']['args'] and
            all(mf['outputs'][k]['sha256']==v for k,v in spec['members'].items()),
            'Different local phase-window producer')
    root, proof = local.physical.pilot.previous.spectrum.fetch_members(a,spec['producer'],list(spec['members']),tmp)
    require(proof['members']==spec['members'] and proof['receipt_sha256']==spec['manifest_sha256'],
            'Different original fine fields')
    window, fields = records.read_fields(lambda k:(root/local.physical.safe(k)).read_bytes(),spec,p)
    for point,progress,x,_ in fields:
        require(point['C0_mm']==model.natural_C and point['material_ring_q']==model.grid.q[model.rings].tolist(),
                'Different physical C and S control')
        local.physical.corrector.verify_witness(SimpleNamespace(out=root),progress,model,point['control'],x)
    doc, progress, x, gradients = fields[1]
    source = json.loads((a.out/'D150_parent_source.json').read_bytes())
    node = dict(entry_sha256=a.execution_entry_sha256, parameter_sha256=a.plan_sha,
        actual_parent=doc['actual_previous_parent'], fine_stopped_field=doc['field'], window=window['contract'],
        physical_coarse_contract=source['contract'], fixed=event.FIXED, released=event.PHASE,
        target_reference_contract=model.target_reference_contract,
        natural_reference_sha256=body.radial.digest(model._reference),rules=[r.meta for r in rules])
    restored = body.native.bind(event.restore,__file__=__file__)(a,node,tmp)
    contract = body.nested.signature(node)
    ancestry = dict(stopped_point=spec,accepted_previous=doc['actual_previous_parent'],
        registered_40=p['parent'],original_witness=progress['sample_witness'],
        verified_sixjet_relative=progress['resume_six_jet_relative'])
    body.save(a.out/'boundary_identity.json',node)
    solve, binding = source_corrector()
    body.save(a.out/'local_face_source.json',dict(identity=node,existing_progress_restored=restored,
        D150_body_specialization=binding,source_proof=proof,accepted_40_and_42p5_reused=True,
        coarse_45_used_as_seed=False))
    solve(a,p,tmp,model,solver,retained,rules,source,doc,x,gradients,contract,ancestry)
    measured = json.loads((a.out/'boundary_event.json').read_bytes())
    if measured['status']!='fixed_face_and_phase_KKT_measured':
        return
    pointer = measured['corrected_field']
    fpath = a.out/local.physical.safe(pointer['member'])
    require(body.radial.sha(fpath)==pointer['npz_sha256'], 'Wrong local corrected field')
    y = body.nested.checked_x(fpath,pointer['x_sha256'],contract)
    fine = dict(degree=45.,control=event.PHASE,field=pointer,
                **{tag:measured['source'][tag]['phase_only'] for tag in ('G3','G5')})
    comparison = local.transition.compare_at_45(a,p,model,y,fine,tmp)
    comparison.update(accepted_42p5=doc['actual_previous_parent'],fine_45_stopped_input=doc['field'],
        fine_source_checks={k:measured['source'][k] for k in ('G3','G5')},
        fine_source_quadrature=measured['source_quadrature_phase'],
        additional_local_spectrum_computed=False,coarse_spectrum_assigned_to_new_field=False)
    body.save(a.out/'actual_45_same_control.json',comparison)


def run(a,p,tmp):
    old = local.transport.read_signed(a.base,*p['fine_history_parameters'])
    require(all(p[k]==v for k,v in old.items() if k not in ('schema','scope','operators')) and
            all(p['operators'][k]==v for k,v in old['operators'].items()),
            'Original local model, accepted parent or coarse comparator changed')
    entry = body.native.bind(local.run,__file__=__file__,transition=body.native.proxy(local.transition,advance=advance))
    entry(a,p,tmp)


if __name__=='__main__':
    body.native.bind(local.main,run=run,__file__=__file__)()
