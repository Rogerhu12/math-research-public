"""Read the actual runtime failure and audit transport of the observed grid.

This only hashes existing artifacts and numerical payloads. It does not run a
shell solver or claim that a numerical runtime has restored the canonical frame.
The original exact selector must still establish that in the continuation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from read_H060_canonical_two_actual_prefixes_4f20805d import npy_payloads


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def signed(base, name, expected):
    raw = (base / name).read_bytes()
    require(sha(raw) == expected, 'Changed signed source: ' + name)
    return json.loads(raw)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--plan', type=Path, required=True)
    p.add_argument('--manifest', type=Path, required=True)
    p.add_argument('--failed-archive', type=Path, required=True)
    p.add_argument('--observed-grid', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    plan = json.loads(a.plan.read_bytes())
    failure = plan['native_grid_restore']
    parts = failure['failed_producer'].split('/')
    mr = a.manifest.read_bytes()
    require(sha(mr) == failure['failed_manifest_sha256'], 'Changed actual failed producer manifest')
    mf = json.loads(mr)
    require(mf['run_id'] == parts[0] and mf['attempt'] == parts[1] and mf['case'] == parts[2] and
            mf['solver_step'] == 'failure' and mf['source_sha'] == failure['failed_source_commit'], 'Different failed producer')
    raw = a.failed_archive.read_bytes()
    require(sha(raw) == parts[4] and len(raw) == failure['failed_artifact_bytes'], 'Changed actual failed archive')
    with zipfile.ZipFile(a.failed_archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())) and set(z.namelist()) == set(mf['outputs']),
                'Different actual failed archive members')
        for name, spec in mf['outputs'].items():
            data = z.read(name)
            require(len(data) == spec['bytes'] and sha(data) == spec['sha256'], 'Changed failed output: ' + name)
        incomplete = json.loads(z.read('incomplete.json'))
        require(incomplete['equilibrium_solves'] == 0 and incomplete['natural_tensor_integrations'] == 0,
                'This was not the original pre-solve runtime failure')
        require(not any(n.startswith('points/') or n in ('history_identity.json', 'cache_driver.json') for n in z.namelist()),
                'Unexpected actual physical work in this pre-solve failure')
        attempts = json.loads(z.read('native_runtime_attempts.json'))
        rows = []
        for item in attempts['attempts']:
            require(not item['exact_frame_restored'] and item['returncode'] != 0, 'An original runtime had actually passed')
            observation = json.loads(z.read(item['probe_file'])) if item['probe_file'] else None
            require(observation is not None and sha(z.read(item['probe_file'])) == item['probe_sha256'], 'Missing signed observation')
            rows.append(dict(mode=item['mode'], layout=item['layout'], environment=item['environment'],
                exact_frame_restored=False, probe_file=item['probe_file'], probe_sha256=item['probe_sha256'],
                reason=observation.get('reason'),
                native_grid_matches=observation.get('native_grid_matches'),
                natural_tensor_integrations=observation['natural_tensor_integrations'],
                equilibrium_solves=observation['equilibrium_solves']))
        baseline = json.loads(z.read('native_runtime/mode_00_fresh/native_runtime_probe.json'))
    capture = plan['captured_native_grid']
    grid_raw = a.observed_grid.read_bytes()
    require(len(grid_raw) == capture['bytes'] and sha(grid_raw) == capture['sha256'], 'Changed original observed grid archive')
    payloads = npy_payloads(grid_raw)
    require(payloads == capture['raw_payload_sha256'], 'Changed observed grid numerical payloads')
    first = signed(a.base, plan['first_point_plan'], plan['first_point_plan_sha256'])
    frame = signed(a.base, first['explicit_native_frame']['path'], first['explicit_native_frame']['sha256'])
    expected = frame['native_grid_payload_sha256']
    for name, digest in payloads.items():
        require(name.endswith('.npy') and expected[name[:-4]] == digest, 'The observed grid is not from the accepted physical frame')
    require(set(expected) - {name[:-4] for name in payloads} == {'u'}, 'Unexpected captured grid coverage')
    require(baseline['native_grid_sha256']['u'] == expected['u'], 'The actual failed CPU also changed the angular array')
    result = dict(schema='q151-observed-grid-transport-recovery-audit-v1', reader_sha256=sha(Path(__file__).read_bytes()),
        parameter_sha256=sha(a.plan.read_bytes()), actual_failed_producer=failure,
        original_failed_manifest_sha256=sha(mr), verified_failed_archive_members=len(mf['outputs']),
        original_incomplete=incomplete, actual_runtime_attempts=rows,
        baseline_mismatched_native_arrays=[k for k, value in baseline['native_grid_matches'].items() if not value],
        transported_grid=dict(member=capture['member'], bytes=len(grid_raw), sha256=sha(grid_raw),
            raw_payload_sha256=payloads, original_producers=capture['producers'],
            all_twelve_stored_arrays_equal_original_signed_frame=True,
            u_omitted_by_original_Grid_serialization=True, actual_failed_cpu_u_already_matches=expected['u']),
        original_exact_thirteen_array_selector_still_required=True,
        original_canonical_columns_and_gauge_validation_still_required=True,
        new_runtime_frame_validation_already_completed=False,
        physical_resume_producer=failure['actual_physical_resume_producer'],
        physical_equilibria_or_natural_integrals_computed=0)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(dict(output=str(a.out), sha256=sha(a.out.read_bytes()),
                          failed_attempts=len(rows), stored_grid_arrays=len(payloads), new_physics=0)))


if __name__ == '__main__':
    main()
