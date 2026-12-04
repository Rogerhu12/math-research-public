"""Continue the actual D150 45-degree stop on its own zero-amplitude face.

The H150 event program supplies the unchanged correction and tangent algorithms.
The model, natural maps, preconditioner, stopped field, source gradients and
actual 40-degree parent are exclusively the signed D150 quantities. The H150
donor field is read for its coordinate checks; it supplies no D150 initial state
or deformed tangent.
"""
import argparse
import ast
from copy import copy
import hashlib
import inspect
import json
from pathlib import Path
import tempfile
import textwrap
import time

import numpy as np

import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event
import amplitude_canonical_D150_F5_history_4f20805d as physical

radial, nested, require = event.radial, event.nested, event.require
save, native, harmonic = event.save, event.native, event.harmonic


def body_functions():
    """Bind only the physical body label and its already accepted preconditioner."""
    changes = {
        'actual_parent': [("doc['size']=='H150'", "doc['size']=='D150'")],
        'solve': [
            ("a.out/'reference_cache/native_preconditioner/reference.json'",
             "a.out/'D150_native/reference_cache/native_preconditioner/reference.json'"),
            ("Hnative=history.first.native_preconditioner(a,model,source['contract'])",
             "native_args=copy(a)\n    native_args.out=a.out/'D150_native'\n    Hnative=history.first.native_preconditioner(native_args,model,model.target_reference_contract)"),
            ("body_size='H150'", "body_size='D150'")],
        'restore': [],
    }
    namespace = dict(event.__dict__, __file__=__file__, copy=copy)
    proofs = {}
    for name, replacements in changes.items():
        before = textwrap.dedent(inspect.getsource(getattr(event, name)))
        after = before
        for old, new in replacements:
            require(after.count(old) == 1, 'Changed original body binding: '+name)
            after = after.replace(old, new, 1)
        reversed_source = after
        for old, new in reversed(replacements):
            require(reversed_source.count(new) == 1, 'Ambiguous body binding: '+name)
            reversed_source = reversed_source.replace(new, old, 1)
        require(reversed_source == before, 'Body specialization changed an unrelated source byte')
        exec(compile(after, __file__, 'exec'), namespace)
        digest = lambda source: hashlib.sha256(ast.dump(ast.parse(source),
            include_attributes=False).encode()).hexdigest()
        proofs[name] = dict(original_ast_sha256=digest(before),
            adapted_ast_sha256=digest(after), exact_original_source_recovered=True,
            explicit_replacements=[dict(original=x, adapted=y) for x,y in replacements])
    return {name: namespace[name] for name in changes}, proofs


def own_reference(a, p, history_plan, temporary):
    """Restore the actual target maps before preparing the D150 geometry."""
    spec = p['stopped']
    manifest_path, manifest = physical.manifest_for(a, spec['producer'])
    require(radial.sha(manifest_path) == spec['manifest_sha256'] and
            manifest['source_sha'] == spec['producer_revision'] and
            manifest['script_sha256'] == spec['underlying_entry_sha256'] and
            manifest['solver_step'] == 'success', 'Different D150 source archive')
    names = p['accepted_D150_references']
    require(all(manifest['outputs'][name]['sha256'] == checksum
                for name,checksum in names.items()), 'Changed target-reference members')
    root, proof = physical.pilot.previous.spectrum.fetch_members(
        a, spec['producer'], list(names), temporary)
    require(proof['receipt_sha256'] == spec['manifest_sha256'] and
            proof['members'] == names, 'Changed restored D150 references')
    source = json.loads((root/'source.json').read_bytes())
    require(source['size'] == 'D150' and source['h_mm'] == history_plan['h_mm'] == .6 and
            source['scale'] == history_plan['scale'] and source['own_D150_natural_A_ancestry'] and
            source['parameter_sha256'] == p['original_history_plan'][1] and
            source['contract'] == p['physical_history_contract'] and
            source['target_reference_contract'] == p['target_reference_contract'] and
            all(v['assessment']['identified'] for v in source['target_thickness_references'].values()),
            'The target maps do not belong to the original D150 history')
    for name, checksum in names.items():
        if name != 'source.json':
            physical.copy_member(root, a, name, checksum)
    save(a.out/'D150_parent_source.json', source)
    return source, dict(producer=spec['producer'], manifest_sha256=spec['manifest_sha256'],
        source_members=names, repeated_natural_integrations=0, repeated_natural_factorizations=0)


def work(a, p, temporary):
    require(radial.sha(a.plan) == a.plan_sha and p['size'] == 'D150' and
            p['degree'] == 45 and p['h_mm'] == .6 and
            p['stationarity_gate'] == radial.GATE and
            p['spectral_sign_gate'] == event.tangent.section.SIGN_GATE, 'Different D150 event request')
    for name, checksum in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name) == checksum, 'Changed event dependency '+name)
    history_plan = physical.geom.load_signed(a.base, *p['original_history_plan'])
    require(history_plan['size'] == 'D150' and history_plan['scale'] == p['scale'],
            'Changed dimensional geometry')
    parameters = physical.geom.load_signed(a.base, history_plan['geometry_parameters'],
        history_plan['geometry_parameters_sha256'])
    require(p['scale'] == parameters['D150_over_H150'] and
            parameters['material'] == dict(E_MPa=1300, nu=.38), 'Changed geometry or material')
    a.D150_parameters = history_plan
    native.install(a, p['archived_frame'], temporary, history_plan['first_point'])
    plan, docs, _, _, _ = physical.incoming(a, history_plan, temporary)
    source, reference_proof = own_reference(a, p, history_plan, temporary)
    inherited = physical.inherited
    try:
        physical.inherited = native.proxy(inherited, prepared_model=harmonic.prepare)
        model, solver, lower, rules, chart, _, _ = physical.prepared_model(
            a, plan, docs, temporary, .6)
    finally:
        physical.inherited = inherited
    require(model.scale == p['scale'] and model.h == .6 and model.size == 3009 and
            model.target_reference_contract == source['target_reference_contract'] and
            model.target_thickness_references == source['target_thickness_references'] and
            model.D150_phase_coordinate_map == source['D150_phase_coordinate_map'] and
            chart == source['fixed_dictionary_chart'] and
            [rule.meta for rule in rules] == source['physical_rules'] and
            np.array_equal(model.parent_indices, np.arange(2985)),
            'Different restored D150 coordinates, target maps or physical source rules')
    functions, adapter = body_functions()
    doc, x, gradient, ancestry = functions['actual_parent'](a, p['stopped'], model, temporary)
    require(doc['size'] == 'D150' and doc['scale'] == model.scale and
            doc['contract'] == source['contract'], 'Wrong stopped D150 history')
    node = dict(parameter_sha256=a.plan_sha, entry_sha256=radial.sha(Path(__file__)),
        input_field=doc['field'], parent_node=doc['node_contract'], face=event.FIXED,
        size='D150', scale=model.scale, h_mm=model.h, rules=[rule.meta for rule in rules],
        natural_reference_sha256=radial.digest(model._reference),
        target_reference_contract=model.target_reference_contract)
    restored = functions['restore'](a, node, temporary)
    save(a.out/'boundary_identity.json', node)
    save(a.out/'event_source.json', dict(identity=node, restored=restored, ancestry=ancestry,
        D150_reference_restoration=reference_proof, body_binding=adapter,
        original_H150_event_algorithm_sha256=p['operators'][Path(event.__file__).name],
        original_historical_parent_preserved=True, reintegrated_parent_fields=0,
        reused_natural_reference=True, reused_natural_eigendecomposition=True,
        H150_equilibrium_used_as_D150_seed=False, H150_deformed_tangent_used_for_D150=False))
    contract = nested.signature(node)
    with event.source_rules(a, model, contract):
        functions['solve'](a, p, temporary, model, solver, lower, rules, source,
                           doc, x, gradient, contract, ancestry)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    for name in ('out', 'cache', 'grid-dir', 'plan'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--max-steps', type=int, default=80)
    parser.add_argument('--resume')
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base/a.plan
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic()+a.minutes*60
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir, prefix='D150-zero-face-') as temporary:
            work(a, json.loads(a.plan.read_bytes()), Path(temporary))
    except TimeoutError as exc:
        save(a.out/'boundary_budget.json', dict(status='time_or_iteration_budget',
            retained_current_field_and_stage=True, reason=str(exc), parameter_sha256=a.plan_sha))
    except Exception as exc:
        save(a.out/'incomplete.json', dict(reason=str(exc), exception=type(exc).__name__,
                                         parameter_sha256=a.plan_sha))
        raise


if __name__ == '__main__':
    main()
