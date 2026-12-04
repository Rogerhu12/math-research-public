"""Resume the five measured joint-material half sections using exact-stride fixed geometry."""
import json
from pathlib import Path

import amplitude_H060_joint_half_from_measured_natural_cross_4f20805d as original
import amplitude_stride_preserving_samples_4f20805d as transport


def run(a, execution, tmp):
    require = original.require
    sha = original.radial.sha
    entry = Path(original.__file__)
    this_entry = Path(__file__)
    require(a.resume and execution['schema'] == 'five-joint-half-stride-resume-v1' and
            all(sha(a.base / name) == value for name, value in execution['operators'].items()) and
            execution['physical_entry'] == entry.name, 'Changed source or missing physical checkpoint')
    plan_path = a.base / execution['physical_plan']
    require(sha(plan_path) == execution['physical_plan_sha256'], 'Changed original five-field plan')
    run_id, attempt, case, _, _ = a.resume.split('/')
    folder = a.base / 'results' / 'runs' / run_id / ('extension-' + attempt + '-' + case)
    manifest = json.loads((folder / 'run.json').read_bytes())
    require((str(manifest['run_id']), str(manifest['attempt']), manifest['case'], manifest['solver_step']) ==
            (run_id, attempt, case, 'success'), 'Unexpected numerical checkpoint')
    outputs = manifest['outputs']
    if a.resume == execution['first_producer']:
        require(sha(folder / 'run.json') == execution['first_manifest_sha256'] and
                manifest['script_sha256'] == sha(entry) and manifest['job']['script'] == entry.name and
                all(outputs[key]['sha256'] == digest for key, digest in execution['first_members'].items()),
                'Changed measured material-space or actual field prefix')
    else:
        require(manifest['script_sha256'] == sha(this_entry) and
                manifest['job']['script'] == this_entry.name and 'layout_execution.json' in outputs,
                'Different continuation or missing execution identity')
        local, proof = original.native.archive.fetch_members(a, a.resume, ['layout_execution.json'], tmp)
        previous = json.loads((local / 'layout_execution.json').read_bytes())
        require(proof['members']['layout_execution.json'] == outputs['layout_execution.json']['sha256'] and
                previous['execution_plan_sha256'] == a.plan_sha and
                previous['physical_plan_sha256'] == execution['physical_plan_sha256'] and
                previous['physical_entry_sha256'] == sha(entry), 'Changed physical continuation identity')

    physical_plan = json.loads(plan_path.read_bytes())
    label = dict(execution_plan_sha256=a.plan_sha, execution_entry_sha256=sha(this_entry),
                 physical_plan_sha256=execution['physical_plan_sha256'], physical_entry_sha256=sha(entry),
                 original_five_field_producer=execution['first_producer'], resume_producer=a.resume,
                 actual_parent_manifest_sha256=sha(folder / 'run.json'),
                 stride_cache_source_sha256=sha(Path(transport.__file__)),
                 cache_scope='Process-local fixed sampler for the same owner, material, controls and rule.')
    original.radial.save(a.out / 'layout_execution.json', label)
    a.plan, a.plan_sha = plan_path, execution['physical_plan_sha256']
    # The original run builds its own union/metric scope around joint.run. Bind
    # the cache at this innermost run; its restore, point and sources stay intact.
    joint_run = original.native.bind(original.joint.run, FrozenSampleCache=transport.StridePreservingSampleCache)
    joint = original.native.proxy(original.joint, run=joint_run)
    original.native.bind(original.run, joint=joint)(a, physical_plan, tmp)


if __name__ == '__main__':
    import py_compile
    py_compile.compile(__file__, doraise=True)
    original.native.bind(original.joint.main, run=run)()
