#!/usr/bin/env python3
"""Import literal true lambda-one files, then delegate frozen fifth DN entry.

This is a path/provenance bridge, not a numerical provider or a relocated run.
Original run, raw, physical, terminal summary and exact baseline bytes are
copied unchanged into one fresh owned import under an already bootstrapped
outside-repository work.  The original command and absolute input references
inside run.json are never rewritten.  The terminal summary remains evidence
and is not relabelled with a different result.run.  The frozen coordinator is
called directly with the copied run/baseline, retaining its kind and gates.
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
COORDINATOR = HERE/'continue_original_actual_dn_integral_memory_qr.py'
READER = HERE/'integral_memory_qr_actual_coupled_prefix.py'
PREFIX = HERE/'prefix_actual_dn_integral_qr_driver_v2.py'
SCHEMA = 'literal-byte-import-for-frozen-integral64-native-memory-DN-v1'
EXPECTED = {
    COORDINATOR: 'be1436fa1fee8e774fa5091ef913316fa71f4560cf8bc5d4f1e25e8ae751881a',
    READER: 'e1c0b75b55d78f97254ed7b05392f2046ee3be2ffbcd453f5d4daf46dc34c813',
    PREFIX: '87fcbc52f7c148abf1517bf91eaa94f033cba7d79fd3914e65eba88161c2c0cd',
    HERE/'run_lambda_one_actual_dn_integral_memory_qr.py':
        '652482163cb4475d69dd412c645a4f1548558eb80979642af1030cba214723c5',
}
COPY_SPARE = 32*2**20


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def old_ref(path):
    row = ref(path)
    return dict(path=row['path'], sha256=row['sha256'])


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    path = Path(path)
    temporary = path.with_name(path.name+'.tmp')
    if temporary.exists():
        raise FileExistsError(temporary)
    with temporary.open('x') as stream:
        stream.write(json.dumps(value, indent=2, allow_nan=False)+'\n')
        stream.flush()
    temporary.replace(path)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def ordinary(path, *, exists=True):
    path = Path(path).absolute()
    if '..' in path.parts:
        raise ValueError('A literal ordinary path without parent traversal is required')
    for p in (path, *path.parents):
        try:
            info = p.lstat()
        except FileNotFoundError:
            if p == path and exists:
                raise
            continue
        if stat.S_ISLNK(info.st_mode):
            raise ValueError('This import never uses a symlink to satisfy work ancestry')
    return path


def contract():
    for path, expected in EXPECTED.items():
        if sha(path) != expected:
            raise ValueError('The frozen fifth execution source changed: '+str(path))
    return dict(schema=SCHEMA, source=ref(__file__),
        frozen_sources=[ref(path) for path in EXPECTED],
        frozen_coordinator_schema=(
            'original-lambda-one-native4-chord3-outer8-integral64-prefix-full-jacobian-qr-native-memory-v1'),
        unchanged_source_kind=(
            'actual_lambda_one_integral64_full_jacobian_qr_native_memory_final_physical_height'),
        current_copy_is_not_an_original_execution=True,
        original_summary_result_run_not_rewritten=True,
        original_inputs_and_numerical_formulas_not_changed=True,
        mathematical_source_gate_still_required=True)


def true_frontier(path):
    """Reject before any import/native action unless the real frontier says 1."""
    path = ordinary(path)
    before = ref(path)
    frontier = read(path)
    result = frontier.get('result', {})
    lam = result.get('accepted_lambda')
    if (frontier.get('status') != 'declared_finite_design_stages_passed'
            or type(lam) not in (int, float) or not math.isfinite(lam) or lam != 1
            or not isinstance(result.get('run'), str)):
        raise ValueError('No actual complete accepted lambda-one design frontier; no files imported or DN requested')
    run = ordinary(result['run'])
    record = read(run)
    if (record.get('model_kind') is not None
            or record.get('core_settings', {}).get('homotopy') != 1
            or record.get('core_settings', {}).get('curvature_blend') != 1
            or type(record.get('modes')) is not int or not 1 <= record['modes'] <= 64):
        raise ValueError('Only the real original R53 lambda-one full-mode source is allowed')
    if ref(path) != before:
        raise ValueError('The terminal frontier changed during resolution')
    return before, ref(run), record


def check_bootstrap(repo, work, coordinator):
    """Read existing source/binary provenance only; no installer is executed."""
    setup_path = work/'recovery-setup.json'
    bootstrap_path = work/'native-tail24/native-manifest.json'
    executable = work/'frozen_flow_batch'
    setup, native = read(setup_path), read(bootstrap_path)
    if (sha(executable) != setup['generated']['frozen_flow_batch']
            or sha(bootstrap_path) != setup['generated']['native-tail24/native-manifest.json']):
        raise ValueError('The existing work has no matching original bootstrap bytes')
    coordinator.verify_references(native)
    native_code = SCRIPTS/'resume_n4_tail/native_extended'
    for key, path in (('executable', executable),
                      ('cpp', native_code/'frozen_flow_production.cpp'),
                      ('header', native_code/'frozen_flow.h')):
        if native['native_files'][key] != old_ref(path):
            raise ValueError('The original bootstrap points outside this actual work/source binding')
    chord_path = work/'chord-install.json'
    chord = read(chord_path)
    target = work/'chord-source'
    if (Path(chord['destination']).resolve() != target
            or chord['status'] != 'installed_and_syntax_checked'
            or chord['installer_sha256'] != sha(SCRIPTS/'resume_m3/install_bounded_chord_tail.py')
            or chord['patched_stage_source_sha256'] != sha(target/'scripts/950f-tail-stage-core.mjs')
            or chord['original_stage_source_sha256'] != sha(
                Path(chord['source_topic'])/'scripts/950f-tail-stage-core.mjs')
            or chord['final_accepted_stage_jacobians'] != 'fresh original full evaluation'):
        raise ValueError('The original existing chord installation binding changed')
    return dict(recovery_setup=ref(setup_path), bootstrap_manifest=ref(bootstrap_path),
        executable=ref(executable), chord_install=ref(chord_path),
        actual_installer_or_native_or_BVP_calls=0,
        coordinator_repeats_its_complete_original_source_and_native_gates=True)


def copy_exact(source_ref, destination, root):
    source = ordinary(source_ref['path'])
    destination = ordinary(destination, exists=False)
    if root not in destination.parents or destination.exists():
        raise ValueError('Every copied file must be a fresh ordinary child of this import')
    if ref(source) != source_ref:
        raise ValueError('The original scientific bytes changed before copying')
    destination.parent.mkdir(parents=True, exist_ok=True)
    with source.open('rb') as reader, destination.open('xb') as writer:
        shutil.copyfileobj(reader, writer, length=1024*1024)
        writer.flush()
        os.fsync(writer.fileno())
    copied = ref(destination)
    if (copied['sha256'] != source_ref['sha256'] or copied['bytes'] != source_ref['bytes']
            or ref(source) != source_ref):
        raise ValueError('The literal copied file does not preserve the full original bytes')
    return dict(original=source_ref, copied=copied, full_byte_length_and_SHA256_equal=True,
        reencoded_or_relabelled=False, original_removed_or_modified=False)


def prepare(repo, work, frontier_path, baseline_path, outdir):
    binding = contract()
    repo, work = ordinary(repo), ordinary(work)
    out = ordinary(outdir, exists=False)
    if (repo != REPO or work == repo or repo in work.parents
            or work not in out.parents or out.exists()):
        raise ValueError('Use the current repository and a fresh import in an existing outside-repo work')
    frontier_ref, run_ref, preliminary = true_frontier(frontier_path)
    run = Path(run_ref['path'])
    gate_path = SCRIPTS/'resume_20261126/material_design_secant_predictor.py'
    gate = module('_literal_lambda_one_import_original_gate', gate_path)
    record, arrays = gate.accepted_original(run, repo)
    del arrays
    if record != preliminary or ref(run) != run_ref:
        raise ValueError('The actual original design changed while its complete gate was read')
    raw_name = Path(record['raw_return']['file'])
    if raw_name.is_absolute() or '..' in raw_name.parts:
        raise ValueError('The complete original raw return must be relative to its actual run')
    raw = ordinary(run.parent/raw_name)
    physical = ordinary(run.parent/'physical.npz')
    baseline = ordinary(baseline_path)
    port_path = Path(gate.option(record, '--port')).resolve(strict=True)
    port, config = read(port_path), read(baseline)
    if (sha(baseline) != port['source']['config_sha256']
            or config.get('modes') != record['modes']
            or any(key in config for key in ('chordMaxCorrections', 'traceFile', 'initialCheckpoint'))):
        raise ValueError('Require the exact original port-bound baseline without runtime additions')
    coordinator = module('_literal_lambda_one_import_frozen_coordinator', COORDINATOR)
    bootstrap = check_bootstrap(repo, work, coordinator)
    original_refs = [frontier_ref, run_ref, ref(raw), ref(physical), ref(baseline)]
    total = sum(row['bytes'] for row in original_refs)
    free = shutil.disk_usage(work).free
    if free < total+COPY_SPARE:
        raise MemoryError('The exact import plus its separate 32MiB copy spare does not fit')
    original_dependencies = {
        group: dict(record[group]) for group in ('source_hashes', 'inputs')}
    out.mkdir(parents=True, exist_ok=False)
    field = out/'literal-design'
    pairs = ((frontier_ref, out/'original-terminal-summary.json'),
             (run_ref, field/run.name), (ref(raw), field/raw_name),
             (ref(physical), field/'physical.npz'),
             (ref(baseline), out/'literal-baseline-tail-settings.json'))
    rows = []
    for before, destination in pairs:
        remaining = sum(item['bytes'] for item, _ in pairs[len(rows):])
        if shutil.disk_usage(work).free < remaining+COPY_SPARE:
            raise MemoryError('Shared disk changed before the next exact scientific copy')
        rows.append(copy_exact(before, destination, out))
    for original_ref in original_refs:
        if ref(original_ref['path']) != original_ref:
            raise ValueError('An actual terminal input changed during this import')
    for group in original_dependencies.values():
        for path, expected in group.items():
            if sha(path) != expected:
                raise ValueError('A real absolute original source/input dependency changed')
    copied_run, copied_baseline = field/run.name, out/'literal-baseline-tail-settings.json'
    if read(copied_run) != record or read(out/'original-terminal-summary.json') != read(frontier_path):
        raise ValueError('The untouched original report structures differ after exact copying')
    mapping = dict(schema=SCHEMA, status='literal_actual_lambda_one_import_completed',
        source_binding=binding, created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        original_frontier=frontier_ref, original_actual_design=run_ref,
        complete_original_gate_source=ref(gate_path), original_bootstrap=bootstrap,
        work=str(work), actual_import_root=str(out), literal_files=rows,
        total_copied_bytes=total, observed_free_before_copy_bytes=free,
        copy_only_spare_bytes=COPY_SPARE, copy_spare_not_a_native_or_prefix_budget=True,
        copied_source_run=ref(copied_run), copied_baseline=ref(copied_baseline),
        actual_port=ref(port_path), original_absolute_dependencies=original_dependencies,
        original_command_preserved_in_copied_run=True,
        copied_run_does_not_claim_execution_at_copy_location=True,
        original_terminal_summary_result_run_preserved=True,
        original_inputs_still_required_at_their_actual_absolute_paths=True,
        sources_profiles_coefficients_or_PPoly_not_reserialized=True,
        mathematical_equations_or_native_scope_changed=False,
        original_field_or_input_deleted=False, actual_DN_requested=False,
        accepted_actual_DN=False, complete_surface=False)
    write(out/'literal-import.json', mapping)
    return mapping


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('describe', 'prepare', 'run'))
    for key in ('repo', 'work', 'design-summary', 'tail-config', 'outdir'):
        parser.add_argument('--'+key, type=Path)
    parser.add_argument('--tail-warmup', type=float, nargs='*', default=[.25, .5, .75, .9])
    args = parser.parse_args()
    if args.action == 'describe':
        print(json.dumps(contract(), indent=2, allow_nan=False), flush=True)
        return 0
    if any(getattr(args, key) is None for key in ('repo','work','design_summary','tail_config','outdir')):
        parser.error('The actual repo/work/design-summary/exact tail-config/fresh outdir are required')
    if (any(not math.isfinite(x) or not 0 < x < 1 for x in args.tail_warmup)
            or args.tail_warmup != sorted(set(args.tail_warmup))):
        raise ValueError('Retain the original strictly increasing warm factors inside (0,1)')
    mapping = prepare(args.repo, args.work, args.design_summary, args.tail_config, args.outdir)
    out = Path(mapping['actual_import_root'])
    if args.action == 'prepare':
        print(json.dumps(dict(schema=SCHEMA, status=mapping['status'],
            import_manifest=ref(out/'literal-import.json'), actual_DN_requested=False)), flush=True)
        return 0
    command = [sys.executable, '-u', str(COORDINATOR), '--repo', str(args.repo.resolve()),
        '--work', str(args.work.resolve()), '--source-run', mapping['copied_source_run']['path'],
        '--tail-config', mapping['copied_baseline']['path'], '--streamed-rhs-block', '8',
        '--outdir', str(out/'actual-dn'), '--tail-warmup', *map(str, args.tail_warmup)]
    state = dict(schema=SCHEMA, source=ref(__file__),
        actual_outer_command=[sys.executable, *sys.argv], literal_import=ref(out/'literal-import.json'),
        actual_child_command=command, actual_child_source=ref(COORDINATOR),
        status='delegating_frozen_fifth_original_DN', actual_DN_requested=True,
        accepted_actual_DN=False, complete_surface=False,
        original_complete_native_and_prefix_resource_gates_retained=True,
        tmpfs_prefix_resource_route_inferred_from_import=False)
    write(out/'execution.json', state)
    started = time.monotonic()
    with (out/'actual-dn.log').open('x') as stream:
        process = subprocess.Popen(command, cwd=args.repo.resolve(),
            stdout=stream, stderr=subprocess.STDOUT)
        state['actual_child_pid'] = process.pid
        write(out/'execution.json', state)
        code = process.wait()
    state.update(status='actual_frozen_coordinator_returned', actual_child_returncode=code,
                 actual_child_seconds=time.monotonic()-started)
    summary = out/'actual-dn/summary.json'
    if summary.is_file():
        state['actual_child_summary'] = ref(summary)
    write(out/'execution.json', state)
    if code:
        return code if code > 0 else 3
    reader = module('_literal_lambda_one_import_final_reader', READER)
    child = read(summary)
    record, physical, binding, provenance = reader.accepted_coupled(child['result']['run'], summary)
    del record, physical, binding
    state.update(status='frozen_fifth_actual_DN_gates_passed_from_literal_import',
        accepted_actual_DN=True, unchanged_actual_source_kind=provenance['source_kind'],
        actual_coupled_provenance=provenance)
    write(out/'execution.json', state)
    print(json.dumps(dict(status=state['status'], execution=ref(out/'execution.json'))), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
