"""Resume a real canonical history with lossless fixed-source geometry transport.

The original signed history program supplies all controls, iteration rules,
physical operators, source gates and accepted point ancestry. Its identity is
retained as the physical/history contract, while this distinct execution entry
and its cache implementation are recorded explicitly. Neither an incoming
workflow manifest nor an original producer SHA is rewritten or impersonated.
"""
import argparse
import ast
import hashlib
import importlib
import json
import math
from pathlib import Path
import tempfile
import time


SUPPORTED = {
    'amplitude_canonical_F5_thickness_history_4f20805d.py',
    'amplitude_canonical_F5_recovered_history_4f20805d.py',
    'amplitude_canonical_D150_F5_history_4f20805d.py',
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_signed(base, name, checksum):
    path = Path(base) / name
    require(sha(path) == checksum, 'Changed signed input ' + name)
    return json.loads(path.read_bytes())


def source_blocks_ast(path):
    node = next(n for n in ast.parse(Path(path).read_bytes()).body
                if isinstance(n, ast.ClassDef) and n.name == 'OriginalSpans')
    method = next(n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == 'blocks')
    return hashlib.sha256(ast.dump(method, include_attributes=False).encode()).hexdigest()


def install_transport(history, a, p, driver):
    """Route only streamed rules for the exact prepared shell through the cache."""
    import amplitude_fixed_sample_disk_cache_4f20805d as storage
    radial = history.radial
    original_rule = radial.SplitQuadrature
    original_prepare = history.prepared_model
    original_restore = history.restore
    original_summary = history.save_summary
    active = []
    transport_directory = None
    try:
        transport_directory = tempfile.TemporaryDirectory(prefix='q151-canonical-source-transport-')
    except OSError as exc:
        radial.save(a.out / 'fixed_sample_transport_unavailable.json',
            dict(status='original_sampler_kept', exception=type(exc).__name__, reason=str(exc),
                 equilibrium_or_acceptance_rule_changes=0))
    helper = p['fixed_sample_transport']
    require(sha(Path(storage.__file__)) == helper['cache_operator_sha256'] and
            source_blocks_ast(a.base / 'scripts' / 'amplitude_source_section_4f20805d.py') ==
            helper['original_source_blocks_ast_sha256'], 'Changed source transport or original block algebra')

    class CachedSourceRule(original_rule):
        def blocks(self):
            for cache in active:
                if self.shell is cache.model and self.cached is None:
                    yield from cache.source_blocks(self)
                    return
            yield from super().blocks()

    def prepared(*args, **kwargs):
        result = original_prepare(*args, **kwargs)
        model, rules = result[0], result[3]
        require(len(result) == 7 and len(rules) == 2 and model.size == 3009,
                'Unexpected original canonical history preparation')
        if transport_directory is None:
            return result
        # These hashes identify the already restored arrays. They neither
        # regenerate the source geometry nor repeat any natural integration.
        identity = dict(underlying_entry=driver['underlying_entry'],
            underlying_parameter=driver['underlying_parameter'],
            n_coeff=model.size, h_mm=model.h, scale=model.scale,
            gauge_sha256=radial.digest(model.gauge),
            material_observables_sha256=radial.digest(model.observables),
            native_q_sha256=radial.digest(model.grid.q), native_u_sha256=radial.digest(model.grid.u),
            native_y0_sha256=radial.digest(model.grid.y0),
            native_extra_sha256=[radial.digest(v) for v in model.basis.extra],
            physical_rules=[r.meta for r in rules],
            source_operator_sha256=p['operators']['amplitude_source_section_4f20805d.py'])
        try:
            cache = storage.FrozenSampleCache(model, identity,
                audit_path=a.out / 'fixed_sample_transport.json', parent=transport_directory.name,
                max_bytes=int(helper['max_cache_GiB'] * 1024**3),
                reserve_bytes=int(helper['reserve_free_GiB'] * 1024**3))
        except OSError as exc:
            # The unchanged original streamed calculation remains possible.
            radial.save(a.out / 'fixed_sample_transport_unavailable.json',
                dict(status='original_sampler_kept', exception=type(exc).__name__, reason=str(exc),
                     equilibrium_or_acceptance_rule_changes=0))
        else:
            active.append(cache)
        return result

    def restore(arguments, contract, temporary, identity):
        if not arguments.resume:
            return original_restore(arguments, contract, temporary, identity)
        _, manifest = history.manifest_for(arguments, arguments.resume)
        actual_entry = manifest['script_sha256']
        if actual_entry == driver['underlying_entry']['sha256']:
            # Use the existing original verifier without modifying its receipt.
            return original_restore(arguments, contract, temporary, identity)
        require(actual_entry == driver['execution_entry_sha256'],
                'Resume producer is neither the original history nor this identified cache runner')
        require('cache_driver.json' in manifest['outputs'] and
                'history_identity.json' in manifest['outputs'], 'Missing wrapper or physical identity')
        top = {'history_identity.json', 'source.json', 'path_summary.json',
               'phase_history.csv', 'D150_homothety.json'}
        prefixes = ('points/cycle_', 'source_fields/', 'reference_cache/native_preconditioner/',
                    'thickness_reference_cache/', 'target_thickness_native/', 'D150_native/')
        names = [n for n in manifest['outputs'] if n in top or
                 (n.startswith(prefixes) and n.endswith(('.json', '.npz')))]
        root, proof = history.pilot.previous.spectrum.fetch_members(arguments, arguments.resume,
                                                                   ['cache_driver.json', *names], temporary)
        earlier = json.loads((root / 'cache_driver.json').read_bytes())
        require(earlier['schema'] == driver['schema'] and
                earlier['execution_entry_sha256'] == actual_entry and
                earlier['underlying_entry'] == driver['underlying_entry'] and
                earlier['underlying_parameter'] == driver['underlying_parameter'] and
                earlier['cache_operator_sha256'] == driver['cache_operator_sha256'] and
                earlier['original_physical_program_source_bytes_unmodified'] is True and
                earlier['physical_acceptance_gates_changed'] is False,
                'Different actual cached-history execution or physical program')
        require(json.loads((root / 'history_identity.json').read_bytes()) == identity and
                identity['contract'] == contract, 'Different complete physical phase-history identity')
        for name in names:
            history.copy_member(root, arguments, name, proof['members'][name])
        radial.save(arguments.out / 'restoration.json', dict(contract=contract, producer=arguments.resume,
            manifest_sha256=proof['receipt_sha256'], restored_members=proof['members'],
            actual_producer_entry_sha256=actual_entry,
            original_physical_entry_sha256=driver['underlying_entry']['sha256'],
            accepted_cached_wrapper_receipt_sha256=proof['members']['cache_driver.json'],
            producer_manifest_rewritten=False))

    def summary(*args, **kwargs):
        result = original_summary(*args, **kwargs)
        for cache in active:
            cache.flush(force=True)
        return result

    radial.SplitQuadrature = CachedSourceRule
    history.prepared_model, history.restore, history.save_summary = prepared, restore, summary

    def finish():
        try:
            for cache in active:
                cache.close()
        finally:
            radial.SplitQuadrature = original_rule
            history.prepared_model = original_prepare
            history.restore, history.save_summary = original_restore, original_summary
            if transport_directory is not None:
                transport_directory.cleanup()
    return finish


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
    require(sha(a.plan) == a.plan_sha and math.isfinite(a.minutes) and a.minutes > 0 and a.max_steps > 0,
            'Invalid signed canonical-history continuation')
    p = json.loads(a.plan.read_bytes())
    spec = p['underlying_history']
    require(spec['entry'] in SUPPORTED, 'Unsupported original history program')
    original_file = a.base / 'scripts' / spec['entry']
    require(sha(original_file) == spec['entry_sha256'], 'Changed original history implementation')
    original = read_signed(a.base, spec['plan'], spec['plan_sha256'])
    # The new envelope adds execution metadata only. It cannot silently change
    # a physical parameter, a loading schedule or an existing source dependency.
    added = {'underlying_history', 'fixed_sample_transport'}
    physical_copy = {k: v for k, v in p.items() if k not in added}
    helpers = p['fixed_sample_transport']
    operator_additions = helpers['additional_operators']
    physical_copy['operators'] = {k: v for k, v in p['operators'].items() if k not in operator_additions}
    for name in operator_additions:
        if name in original['operators']:
            physical_copy['operators'][name] = p['operators'][name]
    require(physical_copy == original, 'The cache envelope changed the original physical request')
    for name, checksum in p['operators'].items():
        require(sha(a.base / 'scripts' / name) == checksum, 'Changed runner dependency ' + name)
    require(all(math.isfinite(float(helpers[k])) for k in ('max_cache_GiB', 'reserve_free_GiB')) and
            helpers['max_cache_GiB'] > 0 and helpers['reserve_free_GiB'] >= 0,
            'Invalid disposable geometry storage budget')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    driver = dict(schema='q151-lossless-canonical-history-execution-v1',
        execution_entry_sha256=sha(__file__), execution_parameter_sha256=a.plan_sha,
        cache_operator_sha256=helpers['cache_operator_sha256'],
        underlying_entry=dict(file=spec['entry'], sha256=spec['entry_sha256']),
        underlying_parameter=dict(file=spec['plan'], sha256=spec['plan_sha256']),
        actual_resume_producer=a.resume, original_physical_program_source_bytes_unmodified=True,
        runtime_wrappers=['prepared_model: register the exact fixed sampler owner',
                          'restore: verify explicit execution-entry provenance',
                          'save_summary: flush disposable array-transport statistics'],
        physical_corrector_or_control_methods_replaced=False,
        physical_acceptance_gates_changed=False, original_history_and_parent_contract_preserved=True,
        original_signed_source_manifests_rewritten=False,
        completed_equilibria_recomputed=0, cache_geometry_only=True,
        cache_max_GiB=helpers['max_cache_GiB'], reserve_free_GiB=helpers['reserve_free_GiB'])
    # Import after the entry's exact-runtime selector has completed. Each
    # original module's __main__ launcher remains inactive under this import.
    history = importlib.import_module(spec['entry'][:-3])
    history.radial.save(a.out / 'cache_driver.json', driver)
    a.plan = a.base / spec['plan']
    a.plan_sha = spec['plan_sha256']
    a.deadline = time.monotonic() + 60. * a.minutes
    finish = install_transport(history, a, p, driver)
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
    # This helper imports no numerical library before selecting the runtime.
    import amplitude_exact_native_runtime_4f20805d as exact_runtime
    exact_runtime.ensure_runtime(__file__)
    main()
