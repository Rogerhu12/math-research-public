"""Continue the original 0.005 mm wall solver with exact-layout local geometry storage."""
import json
from pathlib import Path
from types import SimpleNamespace

import amplitude_stride_preserving_samples_4f20805d as transport
import fold_actual_h005_common_material_roots_4f20805d as physical


HERE = Path(__file__).resolve()
require = physical.require
sha = physical.radial.sha


def run(a, execution, tmp):
    execution_sha = a.request_sha
    original_entry = Path(physical.__file__).resolve()
    require(execution['schema'] == 'original-wall-fixed-geometry-resume-v1' and
            all(sha(a.base/name) == signature for name, signature in execution['operators'].items()) and
            original_entry.name == execution['original_entry'] and
            sha(original_entry) == execution['original_entry_sha256'], 'Changed original wall or cache operator')
    original_plan = a.base/execution['original_request']
    require(sha(original_plan) == execution['original_request_sha256'] and a.resume,
            'Changed original request or missing actual wall checkpoint')
    run_id, attempt, case, _, _ = a.resume.split('/')
    manifest_file = a.base/'results'/'runs'/run_id/f'extension-{attempt}-{case}'/'run.json'
    manifest = json.loads(manifest_file.read_bytes())
    require((str(manifest['run_id']), str(manifest['attempt']), manifest['case']) == (run_id, attempt, case) and
            manifest['solver_step'] == 'success', 'Different actual checkpoint producer')
    if a.resume == execution['first_producer']:
        require(sha(manifest_file) == execution['first_manifest_sha256'] and
                manifest['script_sha256'] == execution['original_entry_sha256'] and
                manifest['job']['script'] == original_entry.name, 'Different first actual wall producer')
        producer_entry = original_entry
    else:
        require(manifest['script_sha256'] == sha(HERE) and manifest['job']['script'] == HERE.name and
                'layout_execution.json' in manifest['outputs'], 'Different layout-resume producer')
        location, proof = physical.signed.fetch(a, a.resume, ['layout_execution.json'], tmp)
        previous = json.loads((location/'layout_execution.json').read_bytes())
        require(proof['members']['layout_execution.json'] == manifest['outputs']['layout_execution.json']['sha256'] and
                previous['execution_request_sha256'] == execution_sha and
                previous['original_request_sha256'] == execution['original_request_sha256'] and
                previous['original_entry_sha256'] == execution['original_entry_sha256'] and
                previous['cache_source_sha256'] == sha(Path(transport.__file__)), 'Changed original physical execution')
        producer_entry = HERE

    a.request = original_plan
    a.request_sha = execution['original_request_sha256']
    original_restore = physical.branch.restore
    def restore(checkpoint_args, contract, directory):
        # The original restorer checks the true producer entry of its own ZIP.
        # Its physical contract remains the original solve's entry + plan + h.
        transport.bound(original_restore, __file__=str(producer_entry))(checkpoint_args, contract, directory)

    physical.radial.save(a.out/'layout_execution.json', dict(
        execution_entry_sha256=sha(HERE), execution_request_sha256=execution_sha,
        original_entry_sha256=execution['original_entry_sha256'], original_request_sha256=a.request_sha,
        resume_producer=a.resume, actual_producer_entry_sha256=manifest['script_sha256'],
        cache_source_sha256=sha(Path(transport.__file__)),
        cached_scope='Process-local, exact-owner geometry arrays; unchanged original sampler on a miss.',
        original_force_tangent_spectrum_and_step_gates_unchanged=True))
    scoped_branch = SimpleNamespace(**{**vars(physical.branch), 'restore':restore})
    # The frozen function retains its own __file__, so its state contract has
    # the actual original solver SHA. Report both source files independently.
    execute = transport.bound(physical.run, branch=scoped_branch,
                              FrozenSampleCache=transport.StridePreservingSampleCache)
    execute(a, json.loads(original_plan.read_bytes()), tmp)


if __name__ == '__main__':
    transport.bound(physical.branch.main, __file__=str(HERE), run=run)()
