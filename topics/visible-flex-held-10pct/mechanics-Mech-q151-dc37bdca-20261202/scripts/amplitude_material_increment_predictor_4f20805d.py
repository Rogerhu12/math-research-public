"""Predict only unstarted phase controls by a measured-amplitude material increment.

The original controls, corrector, physical source checks and accepted histories
are untouched. A saved predictor has its own actual arrays and execution record.
"""
import ast
from copy import deepcopy
import hashlib
import inspect
import json
from pathlib import Path

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ast_sha(node):
    return hashlib.sha256(ast.dump(node, include_attributes=False).encode()).hexdigest()


def original_start(model, solver, row, index, step, degree, parent_x, seed):
    candidate = model.phase_seed(degree) if index == 1 and step == 5. else parent_x
    return candidate, seed(model, solver, row, candidate)


def choose_start(a, model, solver, row, index, step, degree, parent_x, parent,
                 folder, node, contract, seed, rule, source_signature, source_geometry, execution):
    """A progress file always wins over a new numerical predictor."""
    owner = dict(physical_contract=contract, node_contract=node, index=index,
                 degree=degree, phase_step_degrees=step, actual_previous_parent=parent,
                 parent_x_sha256=radial.digest(parent_x), physical_parameter_sha256=a.plan_sha,
                 h_mm=model.h, scale=model.scale, n_coeff=model.size,
                 adapter_sha256=execution['adapter_sha256'])
    record_file = folder / 'material_increment_predictor.json'
    if record_file.exists():
        doc = json.loads(record_file.read_bytes())
        stable_execution = ('adapter_sha256', 'underlying_entry',
                            'original_work_ast_sha256', 'adapted_work_ast_sha256',
                            'replaced_statements', 'controls_corrector_source_gates_unchanged')
        require(doc['owner'] == owner and
                all(doc['execution'][key] == execution[key] for key in stable_execution),
                'Changed owner or numerical method of the saved predictor')
        data = folder / doc['array']['name']
        require(data.name == 'material_increment_predictor.npz' and
                radial.sha(data) == doc['array']['sha256'],
                'Changed saved numerical predictor array')
        with np.load(data, allow_pickle=False) as packet:
            predictor = packet['predictor'].copy()
            start = packet['projected_start'].copy()
        require(predictor.shape == start.shape == (model.size,) and
                np.isfinite(predictor).all() and np.isfinite(start).all() and
                radial.digest(predictor) == doc['array']['predictor_sha256'] and
                radial.digest(start) == doc['array']['projected_start_sha256'],
                'Saved predictor payload changed')
        return predictor, start
    if (folder / 'progress.json').exists():
        # Its original corrector restores the actual iterate and its own history.
        # Neither that record nor its initial-predictor identity is replaced.
        return original_start(model, solver, row, index, step, degree, parent_x, seed)

    # The original work loop can have a signed G3 accumulation before it writes
    # progress.json. Reconstruct its exact state/rule/layout key before treating
    # the point as unstarted; the original source reader validates its payload.
    legacy_predictor, legacy_start = original_start(
        model, solver, row, index, step, degree, parent_x, seed)
    layout = source_signature(dict(contract=contract, rule=rule.meta,
                                   geometry=source_geometry(model)))
    source_id = source_signature(dict(layout=layout, x=radial.digest(legacy_start), h=model.h))
    cursor_file = a.out / 'source_fields' / 'G3' / source_id / 'cursor.json'
    if cursor_file.exists():
        cursor = json.loads(cursor_file.read_bytes())
        expected_blocks = 328 if rule.meta['order'] == 3 else 556
        payload = cursor_file.parent / cursor['file']
        require(cursor['contract'] == source_id and
                0 < cursor['blocks'] <= expected_blocks and
                payload.name == 'source_block_' + str(cursor['blocks']) + '.npz' and
                radial.sha(payload) == cursor['sha256'],
                'Invalid source prefix for the already-started original predictor')
        radial.save(folder / 'material_increment_preserved_source.json',
            dict(owner=owner, original_projected_start_sha256=radial.digest(legacy_start),
                 source_contract=source_id, source_cursor=str(cursor_file.relative_to(a.out)),
                 source_cursor_sha256=radial.sha(cursor_file), completed_blocks=cursor['blocks'],
                 new_predictor_used=False, existing_source_integrals_repeated=0))
        return legacy_predictor, legacy_start

    previous_degree = parent['degree']
    offset, observable = model.projected_equator(np.deg2rad(previous_degree))
    parent_cs = np.asarray(offset + observable @ parent_x)
    require(parent_cs.shape == (2,) and np.isfinite(parent_cs).all() and
            np.isfinite(model.natural_C) and model.natural_C > 0,
            'Invalid measured parent amplitude')
    ratio = float(parent_cs[0] / model.natural_C)
    prior_seed = model.phase_seed(previous_degree)
    next_seed = model.phase_seed(degree)
    require(prior_seed.shape == next_seed.shape == parent_x.shape == (model.size,) and
            np.isfinite(prior_seed).all() and np.isfinite(next_seed).all(),
            'Invalid material phase prediction')
    if index == 1 and step == 5.:
        predictor = next_seed
        kind = 'original_first_five_degree_family_seed'
    elif ratio <= 0:
        # A collapsed parent uses the original control projection. This changes
        # no physical amplitude constraint and introduces no positive cutoff.
        predictor = parent_x
        kind = 'original_projection_at_nonpositive_signed_amplitude'
    else:
        predictor = parent_x + ratio * (next_seed - prior_seed)
        kind = 'measured_amplitude_times_material_seed_increment'
    start = seed(model, solver, row, predictor)
    require(start.shape == (model.size,) and np.isfinite(start).all(),
            'Nonfinite projected predictor')
    arrays = folder / 'material_increment_predictor.npz'
    np.savez_compressed(arrays, predictor=predictor, projected_start=start)
    document = dict(schema='q151-unstarted-control-material-increment-v1',
        owner=owner, execution=execution, method=kind,
        parent_C_S_mm=parent_cs.tolist(), parent_C_over_C0=ratio,
        previous_degree=previous_degree, next_degree=degree,
        prior_model_seed_sha256=radial.digest(prior_seed),
        next_model_seed_sha256=radial.digest(next_seed),
        array=dict(name=arrays.name, sha256=radial.sha(arrays),
                   predictor_sha256=radial.digest(predictor),
                   projected_start_sha256=radial.digest(start)),
        original_corrector_and_physical_gates_unchanged=True,
        newly_evaluated_source_integrals=0, newly_solved_equilibria=0,
        source_energy_and_residual_record='progress.json:projected_predictor_G3',
        degree_history_not_reduced_modulo_period=True,
        phase_seed_is_an_initial_prediction_not_an_equilibrium=True)
    radial.save(record_file, document)
    return predictor, start


def adapted_work(history, driver, spec):
    """Change exactly the two initial-guess statements in the signed work loop."""
    require(spec['applies_only_to_unstarted_nodes'] is True and
            spec['preserve_existing_progress'] is True and
            spec['adapter_sha256'] == radial.sha(Path(__file__)),
            'Different numerical-predictor execution')
    source = inspect.getsource(history.work)
    tree = ast.parse(source)
    require(len(tree.body) == 1 and isinstance(tree.body[0], ast.FunctionDef) and
            tree.body[0].name == 'work', 'Unexpected original work function')
    original = deepcopy(tree)
    old_pair = ast.parse(
        'predictor = model.phase_seed(degree) if index == 1 and step == 5. else parent_x\n'
        'start = corrector.seed(model, solver, row, predictor)\n').body
    replacement = ast.parse(
        'predictor, start = _material_increment_start(a, model, solver, row, index, '
        'step, degree, parent_x, parent, folder, node, contract, corrector.seed, rules[0])\n').body[0]
    count = 0
    for item in ast.walk(tree):
        for key, value in ast.iter_fields(item):
            if not isinstance(value, list):
                continue
            for i in range(len(value)-1):
                if all(isinstance(value[i+j], ast.AST) and
                       ast.dump(value[i+j], include_attributes=False) ==
                       ast.dump(old_pair[j], include_attributes=False) for j in (0,1)):
                    value[i:i+2] = [ast.copy_location(deepcopy(replacement), value[i])]
                    count += 1
                    break
    require(count == 1, 'The original initial-guess statements changed')
    restored = deepcopy(tree)
    n = 0
    for item in ast.walk(restored):
        for key, value in ast.iter_fields(item):
            if not isinstance(value, list):
                continue
            for i, child in enumerate(value):
                if isinstance(child, ast.AST) and ast.dump(child, include_attributes=False) == \
                        ast.dump(replacement, include_attributes=False):
                    value[i:i+1] = deepcopy(old_pair)
                    n += 1
                    break
    require(n == 1 and ast_sha(restored) == ast_sha(original),
            'The numerical adapter changed more than the initial guess')
    execution = dict(adapter_sha256=radial.sha(Path(__file__)),
        execution_entry_sha256=driver['execution_entry_sha256'],
        execution_parameter_sha256=driver['execution_parameter_sha256'],
        underlying_entry=driver['underlying_entry'],
        original_work_ast_sha256=ast_sha(original),
        adapted_work_ast_sha256=ast_sha(tree),
        replaced_statements=2, controls_corrector_source_gates_unchanged=True)
    environment = dict(history.work.__globals__)
    environment['_material_increment_start'] = lambda *args: choose_start(
        *args, source_signature=history.nested.signature,
        source_geometry=history.sweeps.bank.layout, execution=execution)
    code = compile(ast.fix_missing_locations(tree),
                   history.__file__ + '::material_increment_initial_guess', 'exec')
    exec(code, environment)
    return environment['work'], execution
