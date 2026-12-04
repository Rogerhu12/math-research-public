"""Resolve the H150, 0.8 mm outward 45-degree stop on its own two-control face."""
import json
from pathlib import Path

import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event
from amplitude_H040_outgoing45_actual_zero_face_4f20805d import event_operations

history, radial, native = event.history, event.radial, event.native
require, save = event.require, event.save


def previous_history(a, p, temporary):
    stop = p['stopped']
    path, manifest = history.manifest_for(a, stop['producer'])
    require(radial.sha(path) == stop['manifest_sha256'] and manifest['source_sha'] == stop['producer_revision']
            and manifest['script_sha256'] == stop['underlying_entry_sha256'] and manifest['solver_step'] == 'success',
            'Different H150 0.8 mm path producer')
    refs = p['target_source_members']
    require(all(manifest['outputs'][name]['sha256'] == value for name, value in refs.items()),
            'Different accepted target reference or stopped history')
    root, proof = history.pilot.previous.spectrum.fetch_members(a, stop['producer'], list(refs), temporary)
    require(proof['members'] == refs and proof['receipt_sha256'] == stop['manifest_sha256'],
            'The recovered source members have changed')
    source = json.loads((root/'source.json').read_bytes())
    identity = json.loads((root/'history_identity.json').read_bytes())
    native_map = json.loads((root/'target_thickness_native/reference_cache/native_preconditioner/reference.json').read_bytes())
    require(source['size'] == p['size'] == 'H150' and source['h_mm'] == identity['h_mm'] == p['h_mm'] == .8 and
            source['scale'] == 1 and source['parameter_sha256'] == identity['parameter_sha256'] == p['original_history_plan'][1]
            and source['contract'] == identity['contract'] == native_map['contract'] == p['historical_contract']
            and all(v['assessment']['identified'] for v in source['target_thickness_references'].values()),
            'These natural and native matrices do not belong to the original 0.8 mm material')
    for name, checksum in refs.items():
        if name.startswith(('thickness_reference_cache/', 'target_thickness_native/')):
            history.copy_member(root, a, name, checksum)
    return source, proof


def work(a, p, temporary):
    require(radial.sha(a.plan) == a.plan_sha and p['degree'] == 45 and p['h_mm'] == .8 and
            p['stationarity_gate'] == radial.GATE and p['spectral_sign_gate'] == event.tangent.section.SIGN_GATE,
            'Different target event or qualification scales')
    for name, checksum in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name) == checksum, 'Different event operator ' + name)
    hp = history.geom.load_signed(a.base, *p['original_history_plan'])
    require(hp['size'] == p['size'] and hp['h_mm'] == p['h_mm'], 'Different material in physical history')
    native.install(a, p['archived_frame'], temporary, hp['first_point'])
    plan, donor, _, _, _ = history.incoming(a, hp, temporary)
    source, proof = previous_history(a, p, temporary)
    model, solver, lower, rules, chart, _, _ = event.harmonic.prepare(a, plan, donor, temporary, p['h_mm'])
    require(model.h == model.parent.h == p['h_mm'] and model.scale == 1. and model.size == 3009
            and chart == source['fixed_dictionary_chart'] and [rule.meta for rule in rules] == source['physical_rules']
            and model.target_thickness_references == source['target_thickness_references'],
            'Different target shell, G3/G5 sources or whitening maps')
    parent, solve, bindings = event_operations()
    doc, x, gradients, ancestry = parent(a, p['stopped'], model, temporary)
    require(doc['contract'] == source['contract'] and doc['scale'] == model.scale,
            'Different history for the actual 45-degree iterate')
    node = dict(parameter_sha256=a.plan_sha, entry_sha256=radial.sha(Path(__file__)), size=p['size'], h_mm=model.h,
                history_contract=source['contract'], signed_target_references=p['target_source_members'],
                input_field=doc['field'], parent_node=doc['node_contract'], face=event.FIXED,
                rules=[v.meta for v in rules], natural_reference_sha256=radial.digest(model._reference))
    restored = native.bind(event.restore, __file__=__file__)(a, node, temporary)
    save(a.out/'boundary_identity.json', node)
    save(a.out/'event_source.json', dict(identity=node, restored=restored, ancestry=ancestry,
         reference_source=proof, material_bindings=bindings, repeated_natural_factorizations=0,
         source_field_from_same_thickness=True, earlier_history_recomputed=False))
    contract = event.nested.signature(node)
    with event.source_rules(a, model, contract):
        solve(a, p, temporary, model, solver, lower, rules, source, doc, x, gradients, contract, ancestry)


if __name__ == '__main__':
    native.bind(event.main, work=work, __file__=__file__)()
