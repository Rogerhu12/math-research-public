"""Evaluate the shared zero-amplitude field in the joined space and rotate its two measured reactions."""
import csv
import inspect
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_H060_fixed30_full_curve_material_corrections_4f20805d as curve
import amplitude_H060_fixed_zero_meeting_fields_4f20805d as zero

joint, radial, require = curve.joint, curve.radial, curve.require
DEGREES = (0, 30, 45, 60, 90)


def frame(a, plan, tmp):
    root, point, original, x, _, witness = curve.source.checked_source(a, plan, tmp)
    model, solver, rules, _, identity = curve.source.original_model(a, plan, tmp, root, point, original, x, witness)
    require(model.size == model.canonical.size == 3009 and model.legacy.size == 2985 and
            model.h == .6 and model.scale == 1. and np.array_equal(model.canonical_indices, np.arange(15, 39)),
            'Different joined displacement space or specimen')
    replay = json.loads((a.out / 'archived_frame_replay.json').read_bytes())
    native = json.loads((a.out / 'explicit_native_coordinate_frame.json').read_bytes())
    require(replay['target_h_mm'] == .6 and replay['all_original_natural_component_and_whitening_gates_returned']
            and replay['independent_native_and_source_audit']['passed'] and
            replay['transport']['archive_raw_members_checked'] == 53 and
            native['complete_raw_labels_deg'] == list(range(0, 181, 5)), 'Different original material frame')
    audit = {}
    for name, shell in [('joined', model), ('canonical', model.canonical)]:
        rows, off = curve.ring.physical_rows(shell)
        err = max(np.max(abs(rows-shell.observables)), np.max(abs(off-shell.natural_observables)))
        require(err < 1.e-8, 'Different controls on the two physical equator rings')
        audit[name] = dict(rows=radial.digest(rows), offset=radial.digest(off), row_error=float(err))
    errors = []
    for seed in native['actual_native_seed_controls']:
        angle = seed['degree']
        t = np.deg2rad(2*angle)
        rot = np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
        cs = rot @ (off + rows @ model.canonical.phase_seed(angle))
        errors.append(np.max(abs(cs-np.asarray(seed['C_S_mm']))))
    require(len(errors) == 37 and max(errors) < 1.e-8, 'Different original phase seed controls')
    audit['seed_error_mm'] = float(max(errors))
    return model, solver, rules, identity, audit


def old_source(model, solver, row, x, gradient, observed):
    return joint.corrector.local.branches.qualify(model.legacy, solver, row, x, gradient, dict(observed))


def zero_point(corrected):
    # The positive-amplitude driver already reads physical forces on an unchanged field and
    # calls the registered fixed-C,S solver. Replace its explicit target with the common origin.
    code = inspect.getsource(curve.real_fixed_point)
    old = "row['target_mm']==records['original']['target_mm'] and row['target_mm']>0"
    require(code.count(old) == 1, 'Changed fixed-amplitude point adapter')
    env = dict(curve.real_fixed_point.__globals__)
    exec(compile(code.replace(old, "row['target_mm']==records['original']['target_mm']==0"),
                 curve.__file__+'::common_zero', 'exec'), env)
    return env['real_fixed_point'](corrected)


def on_final_field(a, doc, label, initial, final, old_data, rule):
    g, can, info = old_data
    registered = doc['source'][label]['archive']
    if doc['same_original_x']:
        require(registered['inherited_original_field'] and np.array_equal(initial, final)
                and registered['field_sha256'] == radial.digest(final), 'Wrong inherited zero field')
        full = np.r_[g, can[2985:3009]]
        require(radial.digest(full) == registered['joined_gradient_sha256'] and
                radial.digest(can) == registered['canonical_gradient_sha256'], 'Different common-zero forces')
        obs = info['constraint_and_strain_observables']
    else:
        path = a.out / registered['file']
        sig = joint.nested.signature(dict(physical=doc['contract'], field=radial.digest(final), rule=rule.meta))
        require(registered['field_sha256'] == radial.digest(final) and registered['source_sha256'] == sig
                and radial.sha(path) == registered['sha256'], 'Different corrected zero-field forces')
        with np.load(path, allow_pickle=False) as z:
            require(str(z['signature']) == sig and int(z['done']) == (328 if label == 'G3' else 556),
                    'Incomplete corrected source coverage')
            full, can = z['gradient'].copy(), z['canonical'].copy()
        require(full.shape == can.shape == (3009,) and radial.digest(full) == registered['joined_gradient_sha256']
                and radial.digest(can) == registered['canonical_gradient_sha256'], 'Wrong corrected source arrays')
        obs = {k:doc['source'][label][k] for k in (
            'total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs',
            'quadrature_interior_abs','maximum_surface_abs','min_area_ratio')}
    return obs, dict(gradient=full, canonical=can, record=registered)


def run(a, p, tmp):
    for name, sha in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name) == sha, 'Different source or solver '+name)
    read = lambda spec: json.loads(curve.parent.bound(a, spec).read_bytes())
    original_plan = read(p['original_zero_plan'])
    frame_plan = read(p['joined_model_reference'])
    ends = read(p['five_actual_connections'])['terminal_connections']
    with curve.parent.bound(a, p['original_curve']).open(newline='') as file:
        schedule = {int(v['angle_deg']):v for v in csv.DictReader(file) if int(v['i_from_full']) == 24}
    receipt = p['original_zero_manifest']
    path = a.base / receipt['path']
    if not path.is_file():
        restored = subprocess.run(['git','-C',str(a.base),'show',receipt['ref']+':./'+receipt['path']],
                                  check=True,stdout=subprocess.PIPE).stdout
        require(len(restored)==receipt['bytes'] and curve.hashlib.sha256(restored).hexdigest()==
                original_plan['zero']['receipt_sha256'], 'Different immutable original zero source')
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(restored)
    require(path.stat().st_size==receipt['bytes'] and radial.sha(path)==original_plan['zero']['receipt_sha256'],
            'Original zero manifest changed')
    x, g5, original = zero.common(a, original_plan, tmp)
    key = radial.digest(x)
    require(original['field']['x_sha256'] == key == p['x_sha256'] and
            tuple(sorted(schedule)) == DEGREES == tuple(t['degree'] for t in ends) and
            all(t['sampled_meeting'] and t['accepted_common'] == original['field'] and
                schedule[t['degree']]['x_sha256'] == key and float(schedule[t['degree']]['target_C_mm']) == 0
                for t in ends), 'Different physical endpoints or original connecting parents')
    model, solver, rules, frame_id, audit = frame(a, frame_plan, tmp)
    opts = SimpleNamespace(stationarity=radial.GATE, maxiter=0)
    oldsolver = radial.PathSolver(model.legacy, opts)
    csolver = radial.PathSolver(model.canonical, opts)
    identity = dict(plan=a.plan_sha, h_mm=.6, original=original['field'], connected_degrees=DEGREES,
                    material=frame_id['contract'], original_H=frame_id['inputs']['old_H'],
                    canonical_H=frame_id['inputs']['canonical_H'], joined_H=radial.digest(model._reference),
                    source_rules=[r.meta for r in rules], fixed_directions=3001, physical_coefficients=3009)
    contract = joint.nested.signature(identity)
    curve.source.native.bind(curve.resume, __file__=__file__)(a, contract, tmp)
    radial.save(a.out/'curve_identity.json', dict(contract=contract, inputs=identity, measured_equator=audit))
    original['target_mm'] = 0.
    row = dict(degree=90, target_mm=0.)
    sources = dict(field=original['field'], archive=original_plan['zero']['producer'],
                   source_result_sha256=original_plan['zero']['documents']['zero90_local_result.json'])
    records = {24:dict(row=row, original=original, source=sources)}
    three = {}
    g5_owner = dict(member='states/fine_read.npz',sha256=original_plan['zero']['documents']['states/fine_read.npz'],
                    archive=original_plan['zero']['producer'],x_sha256=key,gradient_sha256=radial.digest(g5),
                    energies_J=[original['G5'][k] for k in ('membrane_J','bending_J')])
    bank = {'G3':{}, 'G5':{key:(g5,g5_owner)}}
    for rule in rules:
        label = 'G'+str(rule.meta['order'])
        three[label] = curve.work.evaluate(a,model,rule,{24:x},records,bank[label],contract)
        g,_,info = three[label][24]
        old = old_source(model,oldsolver,row,x,g,info['constraint_and_strain_observables'])
        require(old['stationarity_pass'] and old['constraint_pose_pass'] and old['registration_min_eigen_mm2']>0
                and max(abs(np.asarray(old['canonical_two_reactions_N'])-
                            np.asarray(original[label]['canonical_two_reactions_N']))) < 1.e-7,
                'Original full force cannot replay the measured common-zero control reactions')
    adapter, finish = curve.krylov.adapter(a)
    spec = dict(original_corrector_sha256=curve.transport.numeric.ORIGINAL_SHA256,
                adapter_sha256=radial.sha(Path(curve.transport.numeric.__file__)),
                only_actual_same_state_resume=True,reserve_free_GiB=.6)
    try:
        corrected,_ = adapter.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),
                                                    execution_parameter_sha256=a.plan_sha),spec)
        corrected.correct = curve.transport.retain_last_trial(corrected.correct)
        solve = zero_point(corrected)
        folder = a.out/'fields'/'i24'
        doc = solve(a,folder,24,90,contract,model,solver,oldsolver,csolver,rules,records[24],x,three)
    finally:
        finish()
    z = joint.corrector.base.saved(a,doc)
    require(z.shape == (3009,) and radial.digest(z) == doc['field']['x_sha256'], 'Wrong physically measured zero field')
    y = np.r_[x,np.zeros(24)]
    true = {lab:on_final_field(a,doc,lab,y,z,three[lab][24],rule) for rule,lab in zip(rules,('G3','G5'),strict=True)}
    result = dict(contract=contract,parent=sources,field=doc['field'],unchanged=doc['same_original_x'],
                  same_fixed_CS_field_for_all_five_material_orientations=True,
                  source_result=str((folder/'result.json').relative_to(a.out)),sources={},rows={})
    for lab,(obs,data) in true.items():
        result['sources'][lab]=dict(field=radial.digest(z),full_g=radial.digest(data['gradient']),
                                    canonical_g=radial.digest(data['canonical']),source=data['record'])
    face0, A0 = model.projected_equator(0.)
    for degree, end in zip(DEGREES,ends,strict=True):
        row = dict(degree=degree,target_mm=0.)
        t = np.deg2rad(2*degree)
        rot = np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
        off,A = model.projected_equator(np.deg2rad(degree))
        err = max(np.max(abs(off-rot@face0)),np.max(abs(A-rot@A0)))
        require(err<1.e-8 and solver.control(degree,True)[6].shape==(3009,3001), 'Different two-control tangent')
        measured = {lab:joint.source_at(None,solver,oldsolver,csolver,row,z,previous=data) for lab,data in true.items()}
        old = old_source(model,oldsolver,row,x,g5,three['G5'][24][2]['constraint_and_strain_observables'])
        require(old['stationarity_pass'] and old['constraint_pose_pass'] and
                abs(old['C_reaction_N']-float(schedule[degree]['C_reaction_N']))<1e-7 and
                abs(old['S_constraint_reaction_N']-float(schedule[degree]['S_constraint_reaction_N']))<1e-7,
                'Different original path source or rotated control reaction')
        space = joint.comparisons(old,measured['G5'])
        order = joint.comparisons(measured['G3'],measured['G5'])
        require(len(space)==len(order)==12,'Incomplete comparisons at the common zero field')
        result['rows'][degree]=dict(source=measured,relative_to_original_G5=space,G3_to_G5=order,
            stationary=all(v['all_three_stationarity_pass'] for v in measured.values()),
            control_equivalence_error=float(err),original_connecting_i23=end['i23'],
            measured_original_terminal=end['corrected_terminal_field'])
    radial.save(a.out/'H060_common_zero_joined_field_and_five_rotated_controls.json',result)


if __name__=='__main__':
    curve.source.native.bind(joint.main,run=run)()
