"""Classify the already accepted 0.2 mm outgoing 45-degree zero field on its own source tangents."""
import hashlib
import json
from pathlib import Path

import numpy as np

import amplitude_H060_outgoing45_actual_zero_face_4f20805d as event

history, native, radial = event.history, event.native, event.radial
require, save = event.require, event.save


def read_parent(a, spec, tmp):
    path, manifest = history.manifest_for(a, spec['producer'])
    raw = path.read_bytes()
    git_oid = hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\0' + raw).hexdigest()
    require(len(raw) == spec['manifest_git']['bytes'] and git_oid == spec['manifest_git']['sha1']
            and manifest['solver_step'] == 'success' and manifest['source_sha'] == spec['source_commit']
            and manifest['script_sha256'] == spec['entry_sha256'], 'Different accepted history producer')
    expected = dict(spec['members'])
    for label in ('full_F5', 'retained_canonical_F15'):
        for part in ('reference.json', 'whitening.npz'):
            name = 'thickness_reference_cache/' + label + '/' + part
            require(name in manifest['outputs'], 'Missing actual target reference ' + name)
            expected[name] = manifest['outputs'][name]['sha256']
    require(all(manifest['outputs'][k]['sha256'] == value for k, value in expected.items()),
            'Changed source member in history')
    root, proof = history.pilot.previous.spectrum.fetch_members(a, spec['producer'], list(expected), tmp)
    require(proof['members'] == expected and proof['receipt_sha256'] == radial.sha(path),
            'Changed source or reference members')
    for name, digest in expected.items():
        if name.startswith('thickness_reference_cache/'):
            history.copy_member(root, a, name, digest)
    source = json.loads((root/'source.json').read_bytes())
    identity = json.loads((root/'history_identity.json').read_bytes())
    point = json.loads((root/spec['point']).read_bytes())
    progress = json.loads((root/spec['progress']).read_bytes())
    previous = json.loads((root/spec['previous']).read_bytes())
    require(source['contract'] == identity['contract'] == point['contract'] == spec['history_contract']
            and source['parameter_sha256'] == identity['parameter_sha256'] == spec['physical_plan'][1]
            and source['size'] == 'H150' and source['h_mm'] == identity['h_mm'] == .2
            and point['size'] == 'H150' and point['scale'] == source['scale'] == 1.
            and point['h_mm'] == .2 and point['n_coeff'] == 3009
            and point['control'] == event.PHASE and point['index'] == 9 and point['source_stationarity_both']
            and point['same_fixed_material_dictionary_for_every_control']
            and not point['complete_deformed_stability_classification']
            and point['G3_status'] == progress['status'] == 'G3_assessed', 'Different stationary phase point')
    parent = point['actual_previous_parent']
    require(progress['actual_previous_parent'] == parent and previous['degree'] == 40
            and previous['index'] == parent['index'] == 8 and previous['source_stationarity_both']
            and previous['field'] == parent['field'] and parent['node_contract'] == previous['node_contract']
            and parent['document_sha256'] == expected[spec['previous']], 'Different actual predecessor')
    field = point['field']
    witness = progress['sample_witness']
    require(field == progress['field'] and field['x_sha256'] == witness['x_sha256'] == spec['x_sha256']
            and field['npz_sha256'] == expected[field['member']] and witness['sha256'] == expected[witness['file']]
            and point['node_contract'] == progress['contract'], 'Different actual field or witness')
    return root, proof, point, progress, source


def work(a, config, tmp):
    require(radial.sha(a.plan) == a.plan_sha and config['stationarity_gate'] == radial.GATE
            and config['tangent_sign_gate'] == event.tangent.section.SIGN_GATE, 'Changed classification parameters')
    for name, digest in config['operators'].items():
        require(radial.sha(a.base/'scripts'/name) == digest, 'Changed source operator ' + name)
    spec = config['history_point']
    hp = history.geom.load_signed(a.base, *spec['physical_plan'])
    require(hp['size'] == 'H150' and hp['h_mm'] == .2, 'Different physical wall')
    native.install(a, config['archived_frame'], tmp, hp['first_point'])
    plan, donor, _, _, _ = history.incoming(a, hp, tmp)
    root, proof, point, progress, source = read_parent(a, spec, tmp)
    model, solver, lower, rules, chart, _, _ = event.harmonic.prepare(a, plan, donor, tmp, .2)
    require(model.h == model.parent.h == .2 and model.scale == 1. and model.size == 3009
            and chart == source['fixed_dictionary_chart'] and [r.meta for r in rules] == source['physical_rules']
            and model.target_thickness_references == source['target_thickness_references']
            and point['material_ring_q'] == model.grid.q[model.rings].tolist()
            and point['C0_mm'] == model.natural_C, 'Different fixed dictionary or wall reference')
    x = event.nested.checked_x(root/point['field']['member'], spec['x_sha256'], point['node_contract'])
    history.corrector.verify_witness(type('WitnessRoot', (), {'out': root})(), progress, model, event.PHASE, x)
    field_source = dict(producer=spec['producer'], manifest_sha256=proof['receipt_sha256'])
    gradients, recovered = event.original.accepted_forces(a, dict(first_point=field_source), point, x, tmp)
    node = dict(parameter_sha256=a.plan_sha, entry_sha256=radial.sha(Path(__file__)),
                original_point_sha256=spec['members'][spec['point']], node_contract=point['node_contract'],
                original_field=point['field'], rule=[r.meta for r in rules],
                force_payloads={label:radial.digest(g) for label,g in gradients.items()},
                target_natural_reference_sha256=radial.digest(model._reference))
    restored = native.bind(event.restore, __file__=__file__)(a, node, tmp)
    save(a.out/'boundary_identity.json', node)
    report = dict(schema='q151-measured-H020-out45-static-source-section-v1',
        body_size='H150', h_mm=.2, degree=45, constraint=event.FIXED, corrected_field=point['field'],
        ancestry=point['actual_previous_parent'], original_historical_contract=source['contract'],
        source_gradient_members=recovered['members'], history_manifest_sha256=proof['receipt_sha256'],
        retained_reference_members={k:v for k,v in proof['members'].items() if k.startswith('thickness_reference_cache/')},
        sixjet_source_replay=progress['resume_six_jet_relative'], restored=restored,
        new_equilibrium_solves=0, projected_or_updated_coefficients=False, repeated_natural_factorizations=0,
        processing_complete=False, source={}, tangents={}, direction_readback={})
    dest = a.out/'boundary_event.json'
    for label,g in gradients.items():
        raw = event.raw_from_signed(point[label], g, x)
        phase, ok = event.readings(model, solver, lower, event.PHASE, x, raw)
        fixed, face_ok = event.readings(model, solver, lower, event.FIXED, x, raw)
        require(ok and phase['active_C_nonnegative'] and max(abs(phase[k]-point[label][k])
                for k in ('C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','projected_l2')) < 1e-7,
                'Source replay differs from its original zero-amplitude phase observation')
        r = event.tangent.radial_slope(model, solver, event.PHASE, x, g)
        _,_,_,_,_,_,D,norm = lower.control(45., False)
        projected = float(D[:,0] @ g[model.parent_indices])
        r.update(retained_normalized_radial_derivative=projected, retained_radial_force_N=projected/norm)
        report['source'][label] = dict(fixed=fixed, phase_only=phase, face_pass=face_ok,
            radial=r, one_sided_KKT_pass=ok, gradient=point[label+'_force'])
    for degree in (0,30,45,60,90):
        row = dict(degree=degree, target_mm=None)
        report['direction_readback'][str(degree)] = {
            label:event.tangent.radial_slope(model,solver,row,x,g) for label,g in gradients.items()}
    save(dest,report)
    values = [v['radial'] for v in report['source'].values()]
    if all(max(v['normalized_radial_derivative'], v['retained_normalized_radial_derivative'])
            < -radial.GATE for v in values):
        report.update(status='measured_C_increase_descends', processing_complete=True)
        save(dest,report)
        return
    free_c = not all(min(v['normalized_radial_derivative'], v['retained_normalized_radial_derivative'])
                     > radial.GATE for v in values)
    with event.source_rules(a, model, event.nested.signature(node)):
        for label, rule in zip(event.LABELS, rules, strict=True):
            directory = a.out/'tangents'/label
            contract = event.nested.signature(dict(node=node,rule=rule.meta,free_C=free_c))
            rec = event.tangent.inspect(a,directory,model,solver,x,report['source'][label]['fixed'],
                                        gradients[label],rule,contract,free_c)
            report['tangents'][label] = dict(document='tangents/'+label+'/tangent.json',
                sha256=radial.sha(directory/'tangent.json'),classification=rec['inertia_class'],
                dimension=rec['dimension'],lambda_min=rec['lambda_min'],released_C=rec.get('released_C'))
            save(dest,report)
    positive = all(v['classification']=='positive' for v in report['tangents'].values())
    face_pass = all(v['face_pass'] for v in report['source'].values())
    report.update(processing_complete=True, both_source_sections_positive=positive,
        both_source_fixed_face_stationary=face_pass, exact_location_at_boundary_certified=False,
        status=('positive_fixed_S_at_weak_reaction_resolution' if free_c else 'positive_inward_and_fixed_CS')
               if positive and face_pass else 'inspect_fixed_face_stationarity_and_measured_inertia')
    save(dest,report)


if __name__ == '__main__':
    native.bind(event.main, work=work, __file__=__file__)()
