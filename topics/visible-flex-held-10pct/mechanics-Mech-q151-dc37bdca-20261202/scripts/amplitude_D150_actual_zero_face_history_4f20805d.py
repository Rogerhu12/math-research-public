"""Continue the actual D150 history after its own qualified zero-face event.

Keep the archived material frame, original controls, corrector and source gates.
Each new predictor and its actual arrays have a distinct execution record.
Accepted and already-started states keep their original physical ancestry.
"""
import argparse
import importlib
import json
import math
from pathlib import Path
import tempfile
import time

import amplitude_cached_canonical_history_resume_4f20805d as cached
import amplitude_material_increment_predictor_4f20805d as increment
import amplitude_actual_corrector_numeric_resume_4f20805d as numerical
import amplitude_D150_actual_boundary_history_import_4f20805d as zero_face
import amplitude_D150_complete_material_control_replay_4f20805d as material_rows


def compatible_restore(history, installed_restore, driver):
    """Accept an actual previous version of the explicitly signed cache runner."""
    def restore(a, contract, temporary, identity):
        if not a.resume:
            return installed_restore(a, contract, temporary, identity)
        _, mf = history.manifest_for(a, a.resume)
        actual_entry = mf['script_sha256']
        if actual_entry not in driver['accepted_previous_cache_entries']:
            return installed_restore(a, contract, temporary, identity)
        cached.require('cache_driver.json' in mf['outputs'] and 'history_identity.json' in mf['outputs'],
                       'The previous cache producer omitted its actual execution or physical identity')
        top = {'history_identity.json', 'source.json', 'path_summary.json',
               'phase_history.csv', 'D150_homothety.json'}
        prefixes = ('points/cycle_', 'source_fields/', 'reference_cache/native_preconditioner/',
                    'thickness_reference_cache/', 'target_thickness_native/', 'D150_native/', 'boundary_replay/')
        names = [n for n in mf['outputs'] if n in top or
                 (n.startswith(prefixes) and n.endswith(('.json', '.npz')))]
        root, proof = history.pilot.previous.spectrum.fetch_members(
            a, a.resume, ['cache_driver.json', *names], temporary)
        previous = json.loads((root / 'cache_driver.json').read_bytes())
        cached.require(previous['schema'] == driver['schema'] and
            previous['execution_entry_sha256'] == actual_entry and
            previous['underlying_entry'] == driver['underlying_entry'] and
            previous['underlying_parameter'] == driver['underlying_parameter'] and
            previous['cache_operator_sha256'] == driver['cache_operator_sha256'] and
            previous['original_physical_program_source_bytes_unmodified'] is True and
            previous['physical_corrector_or_control_methods_replaced'] is False and
            previous['physical_acceptance_gates_changed'] is False,
            'The previous cache producer has a different physical or execution contract')
        cached.require(json.loads((root / 'history_identity.json').read_bytes()) == identity and
                       identity['contract'] == contract, 'Changed complete physical history identity')
        for name in names:
            history.copy_member(root, a, name, proof['members'][name])
        history.radial.save(a.out / 'restoration.json', dict(contract=contract, producer=a.resume,
            manifest_sha256=proof['receipt_sha256'], restored_members=proof['members'],
            actual_producer_entry_sha256=actual_entry,
            original_physical_entry_sha256=driver['underlying_entry']['sha256'],
            accepted_previous_cache_driver_sha256=proof['members']['cache_driver.json'],
            producer_manifest_rewritten=False))
    return restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache', 'grid-dir', 'out', 'plan'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--plan-sha', required=True)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--max-steps', type=int, default=65)
    parser.add_argument('--resume')
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    cached.require(cached.sha(a.plan) == a.plan_sha and math.isfinite(a.minutes) and
                   a.minutes > 0 and a.max_steps > 0, 'Invalid archived-frame history execution')
    execution_parameter_sha = a.plan_sha
    p = json.loads(a.plan.read_bytes())
    spec = p['underlying_history']
    supported = {'amplitude_canonical_F5_recovered_history_4f20805d.py',
                 'amplitude_canonical_D150_F5_history_4f20805d.py',
                 'amplitude_canonical_F5_thickness_history_4f20805d.py'}
    cached.require(spec['entry'] in supported, 'Unsupported original physical history')
    cached.require(cached.sha(a.base / 'scripts' / spec['entry']) == spec['entry_sha256'],
                   'Changed original physical history implementation')
    original = cached.read_signed(a.base, spec['plan'], spec['plan_sha256'])
    cached.require(spec['entry'] == 'amplitude_canonical_D150_F5_history_4f20805d.py' and
                   original['size'] == 'D150' and original['h_mm'] == .6,
                   'This reader retains the original actual D150 physical history')
    metadata = {'underlying_history', 'fixed_sample_transport', 'archived_material_frame',
                'material_increment_predictor', 'corrector_numeric_resume', 'zero_face_event'}
    physical_copy = {k: v for k, v in p.items() if k not in metadata}
    helpers = p['fixed_sample_transport']
    additions = helpers['additional_operators']
    physical_copy['operators'] = {k: v for k, v in p['operators'].items() if k not in additions}
    for name in additions:
        if name in original['operators']:
            physical_copy['operators'][name] = p['operators'][name]
    cached.require(physical_copy == original, 'Frame transport changed the original physical request')
    for name, checksum in p['operators'].items():
        cached.require(cached.sha(a.base / 'scripts' / name) == checksum, 'Changed signed dependency ' + name)
    cached.require(all(math.isfinite(float(helpers[k])) for k in ('max_cache_GiB', 'reserve_free_GiB')) and
                   helpers['max_cache_GiB'] > 0 and helpers['reserve_free_GiB'] >= 0,
                   'Invalid disposable source-geometry storage budget')
    frame = p['archived_material_frame']
    observed = cached.read_signed(a.base, frame['parameter'], frame['parameter_sha256'])
    cached.require(observed['accepted_point'] == original['first_point'] and
                   frame['independently_regenerate_archive_bits'] is False and
                   frame['repeat_accepted_natural_integrals'] is False,
                   'Different physical coordinate archive or execution scope')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.deadline = time.monotonic() + 60. * a.minutes
    import amplitude_archived_canonical_material_frame_4f20805d as native
    import amplitude_archived_native_harmonic_replay_4f20805d as harmonic
    history = importlib.import_module(spec['entry'][:-3])
    # Capture the original prepare function before either execution wrapper is
    # installed. native.prepare otherwise sees the mutated module and recurses.
    restored_prepare = native.bind(native.prepare, history=native.proxy(native.history))
    def observed_prepare(*args, **kwargs):
        result = restored_prepare(*args, **kwargs)
        harmonic.observe(args[0], args[2], result[0])
        return result
    old_prepare = history.prepared_model
    old_inherited = getattr(history, 'inherited', None)
    driver = dict(schema='q151-lossless-canonical-history-execution-v1',
        execution_entry_sha256=cached.sha(__file__), execution_parameter_sha256=execution_parameter_sha,
        accepted_previous_cache_entries=[
            p['operators'][name] for name in (
                'amplitude_cached_canonical_history_resume_4f20805d.py',
                'amplitude_restored_grid_cached_history_4f20805d.py',
                'amplitude_archived_frame_cached_history_4f20805d.py',
                'amplitude_archived_increment_cached_history_4f20805d.py',
                'amplitude_actual_iteration_cached_history_4f20805d.py',
                'amplitude_D150_actual_zero_face_history_4f20805d.py') if name in p['operators']],
        cache_operator_sha256=helpers['cache_operator_sha256'],
        underlying_entry=dict(file=spec['entry'], sha256=spec['entry_sha256']),
        underlying_parameter=dict(file=spec['plan'], sha256=spec['plan_sha256']),
        actual_resume_producer=a.resume, original_physical_program_source_bytes_unmodified=True,
        runtime_wrappers=['prepare: use the signed native arrays with independent analytic replay',
                          'prepare: measure original material control examples and first loaded field',
                          'prepared_model: replay the D150 material mapping and original 40/45-degree controls',
                          'prepared_model: register the fixed source sampler for lossless disk transport',
                          'restore: verify actual execution and complete physical ancestry',
                          'save_summary: flush disposable array-transport statistics',
                          'work: change only the initial prediction of an unstarted control',
                          'corrector: preserve actual source gradients and BFGS inverses at numerical stops'],
        physical_corrector_or_control_methods_replaced=False, physical_acceptance_gates_changed=False,
        original_history_and_parent_contract_preserved=True, original_signed_source_manifests_rewritten=False,
        completed_equilibria_recomputed=0, cache_geometry_only=False,
        cache_contains_only_fixed_geometry_and_actual_iteration_state=True,
        cache_max_GiB=helpers['max_cache_GiB'], reserve_free_GiB=helpers['reserve_free_GiB'],
        archive_parameter=frame, original_D150_homothety_preserved=True,
        current_control_rows_are_measurements_not_archived_payloads=True,
        numerical_initial_guess_changed=True,
        requested_numerical_predictor=p['material_increment_predictor'],
        requested_corrector_numeric_resume=p['corrector_numeric_resume'],
        actual_boundary_event=p['zero_face_event'])
    a.plan = a.base / spec['plan']
    a.plan_sha = spec['plan_sha256']
    finish = None
    try:
        # Both the source-grid hard link and the loaded archive live until all
        # original history work and its dependent source sampling have returned.
        with tempfile.TemporaryDirectory(prefix='q151-archived-frame-', dir=a.grid_dir) as temporary:
            tmp = Path(temporary)
            native.install(a, [frame['parameter'], frame['parameter_sha256']], tmp, original['first_point'])
            driver['native_coordinate_delivery'] = a.archived_material[2]
            driver['runtime_selection_record_sha256'] = cached.sha(a.out / 'native_runtime_selection.json')
            history.radial.save(a.out / 'cache_driver.json', driver)
            # Keep the original D150 prepare and its target-thickness matrices. Its
            # mapping guard replays the complete material rows against the two
            # original signed S rows, as in the qualified D150 event.
            event_plan = cached.read_signed(a.base, *p['zero_face_event']['execution_parameter'])
            a.D150_control_replay = event_plan['complete_control_replay']
            history.inherited = native.proxy(old_inherited, prepared_model=observed_prepare)

            def prepare_target(*args, **kwargs):
                return material_rows.prepare(*args, **kwargs, module=history, implementation=old_prepare)

            history.prepared_model = prepare_target
            finish = cached.install_transport(history, a, p, driver)
            history.restore = compatible_restore(history, history.restore, driver)
            cached.require(spec['entry'] == 'amplitude_canonical_D150_F5_history_4f20805d.py' and
                original['h_mm'] == .6 and original['phase_step_degrees'] == 5.,
                'The imported event must retain its actual original 5-degree D150 history')
            # adapted_work copies the function's global namespace. Install the
            # event reader first so the copied prepare call contains this wrapper.
            history.prepared_model = zero_face.prepared_wrapper(
                history, history.prepared_model, p['zero_face_event'])
            work, predictor_execution = increment.adapted_work(
                history, driver, p['material_increment_predictor'])
            cached.require(work.__globals__['prepared_model'] is history.prepared_model,
                           'The actual work loop did not retain the boundary-event reader')
            driver['material_increment_predictor'] = predictor_execution
            numerical_corrector, numerical_execution = numerical.adapted_corrector(
                driver, p['corrector_numeric_resume'])
            cached.require(work.__globals__['corrector'].__file__ == numerical.original.__file__,
                           'Different physical corrector in the actual history')
            work.__globals__['corrector'] = numerical_corrector
            driver['corrector_numeric_resume'] = numerical_execution
            driver['runtime_wrappers'].append(
                'prepared_model: import a measured boundary event and evaluate each next original KKT control')
            history.radial.save(a.out / 'cache_driver.json', driver)
            work(a, original, tmp)
    except TimeoutError as exc:
        history.radial.save(a.out / 'incomplete.json', dict(status='time_budget', reason=str(exc)))
    except Exception as exc:
        history.radial.save(a.out / 'incomplete.json',
                           dict(status='failed', exception=type(exc).__name__, reason=str(exc)))
        raise
    finally:
        if finish is not None:
            finish()
        history.prepared_model = old_prepare
        if old_inherited is not None:
            history.inherited = old_inherited


if __name__ == '__main__':
    main()
