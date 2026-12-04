"""Restore the signed native grid, then resume the unchanged physical history.

The exact runtime selector still checks all thirteen native grid arrays, the
canonical columns and the gauge. Its existing survey-owned installer transports
the accepted grid archive instead of requiring another CPU to regenerate its
bits. No physical identity, producer receipt or acceptance rule is rewritten.
"""
import argparse
import importlib
import json
import math
from pathlib import Path
import tempfile
import time

import amplitude_cached_canonical_history_resume_4f20805d as cached


def compatible_restore(history, installed_restore, driver):
    """Accept an actual previous version of the explicitly signed cache runner."""
    def restore(a, contract, temporary, identity):
        if not a.resume:
            return installed_restore(a, contract, temporary, identity)
        _, mf = history.manifest_for(a, a.resume)
        actual_entry = mf['script_sha256']
        if actual_entry != driver['previous_cache_entry_sha256']:
            return installed_restore(a, contract, temporary, identity)
        cached.require('cache_driver.json' in mf['outputs'] and 'history_identity.json' in mf['outputs'],
                       'The previous cache producer omitted its actual execution or physical identity')
        top = {'history_identity.json', 'source.json', 'path_summary.json',
               'phase_history.csv', 'D150_homothety.json'}
        prefixes = ('points/cycle_', 'source_fields/', 'reference_cache/native_preconditioner/',
                    'thickness_reference_cache/', 'target_thickness_native/', 'D150_native/')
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
    parser.add_argument('--resume', required=True)
    a = parser.parse_args()
    if not a.plan.is_absolute():
        a.plan = a.base / a.plan
    cached.require(cached.sha(a.plan) == a.plan_sha and math.isfinite(a.minutes) and
                   a.minutes > 0 and a.max_steps > 0, 'Invalid signed restored-grid continuation')
    p = json.loads(a.plan.read_bytes())
    spec = p['underlying_history']
    cached.require(spec['entry'] in cached.SUPPORTED, 'Unsupported original physical history')
    cached.require(cached.sha(a.base / 'scripts' / spec['entry']) == spec['entry_sha256'],
                   'Changed original physical history implementation')
    original = cached.read_signed(a.base, spec['plan'], spec['plan_sha256'])
    metadata = {'underlying_history', 'fixed_sample_transport', 'captured_native_grid', 'native_grid_restore'}
    physical_copy = {k: v for k, v in p.items() if k not in metadata}
    helpers = p['fixed_sample_transport']
    additions = helpers['additional_operators']
    physical_copy['operators'] = {k: v for k, v in p['operators'].items() if k not in additions}
    for name in additions:
        if name in original['operators']:
            physical_copy['operators'][name] = p['operators'][name]
    cached.require(physical_copy == original, 'Native-grid transport changed the original physical request')
    for name, checksum in p['operators'].items():
        cached.require(cached.sha(a.base / 'scripts' / name) == checksum, 'Changed signed dependency ' + name)
    cached.require(all(math.isfinite(float(helpers[k])) for k in ('max_cache_GiB', 'reserve_free_GiB')) and
                   helpers['max_cache_GiB'] > 0 and helpers['reserve_free_GiB'] >= 0,
                   'Invalid disposable source-geometry storage budget')
    selected = json.loads((a.out / 'native_runtime_selection.json').read_bytes())
    cached.require(selected['entry_sha256'] == cached.sha(__file__) and
                   selected['parameter_sha256'] == a.plan_sha and
                   selected['exact_frame_restored'] is True and
                   Path(selected['grid_directory']) == a.grid_dir,
                   'The selected exact grid/runtime was not retained by the physical continuation')
    survey = json.loads((a.out / 'survey_native_grid.json').read_bytes())
    cached.require(survey['grid_sha256'] == p['captured_native_grid']['sha256'] and
                   survey['sources'] == p['captured_native_grid']['producers'] and
                   survey['exact_selector_still_required'] is True,
                   'Changed original native-grid transport provenance')
    a.out.mkdir(parents=True, exist_ok=True)
    driver = dict(schema='q151-lossless-canonical-history-execution-v1',
        execution_entry_sha256=cached.sha(__file__), execution_parameter_sha256=a.plan_sha,
        previous_cache_entry_sha256=p['operators'][Path(cached.__file__).name],
        cache_operator_sha256=helpers['cache_operator_sha256'],
        underlying_entry=dict(file=spec['entry'], sha256=spec['entry_sha256']),
        underlying_parameter=dict(file=spec['plan'], sha256=spec['plan_sha256']),
        actual_resume_producer=a.resume, original_physical_program_source_bytes_unmodified=True,
        runtime_wrappers=['existing signed-grid installer and exact runtime selector',
                          'prepared_model: register the exact fixed sampler owner',
                          'restore: verify actual execution and complete physical ancestry',
                          'save_summary: flush disposable array-transport statistics'],
        physical_corrector_or_control_methods_replaced=False, physical_acceptance_gates_changed=False,
        original_history_and_parent_contract_preserved=True, original_signed_source_manifests_rewritten=False,
        completed_equilibria_recomputed=0, cache_geometry_only=True,
        cache_max_GiB=helpers['max_cache_GiB'], reserve_free_GiB=helpers['reserve_free_GiB'],
        native_grid_installation=survey, exact_runtime_selection_sha256=cached.sha(a.out / 'native_runtime_selection.json'))
    history = importlib.import_module(spec['entry'][:-3])
    history.radial.save(a.out / 'cache_driver.json', driver)
    a.plan = a.base / spec['plan']
    a.plan_sha = spec['plan_sha256']
    a.deadline = time.monotonic() + 60. * a.minutes
    finish = cached.install_transport(history, a, p, driver)
    history.restore = compatible_restore(history, history.restore, driver)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
            history.work(a, original, Path(temporary))
    except TimeoutError as exc:
        history.radial.save(a.out / 'incomplete.json', dict(status='time_budget', reason=str(exc)))
    except Exception as exc:
        history.radial.save(a.out / 'incomplete.json',
                           dict(status='failed', exception=type(exc).__name__, reason=str(exc)))
        raise
    finally:
        finish()


if __name__ == '__main__':
    # Both imported modules above use the standard library only. The existing
    # installer selects/re-execs the numerical runtime before history imports.
    import amplitude_half_field_signed_grid_4f20805d as signed_grid
    signed_grid.install(__file__)
    main()
