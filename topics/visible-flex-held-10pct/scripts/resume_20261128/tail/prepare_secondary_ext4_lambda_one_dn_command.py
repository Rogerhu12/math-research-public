#!/usr/bin/env python3
"""Prepare one real lambda-one import and its direct fifth-DN owner command.

This entry never launches, waits for, or polls a numerical process. It resolves
the terminal controller's genuine accepted run, preserves all original R53
source gates, locates the port-bound baseline, and calls the frozen literal
byte importer. Its result is an immutable command for the existing owned
observer to run the unchanged fifth coordinator on ordinary disk.

The sole baseline-resolver change permits the genuine source baseline to be
outside the destination work before the exact copy. The coordinator still
requires the actual copied run, raw, baseline and output inside its work.
No lambda, mode count, profile, gauge, field, mean or physical height is made
up here. There is no command record or import without a real lambda-one input.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import inspect
import json
import math
import os
from pathlib import Path
import sys
import textwrap
import uuid

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
sys.path.insert(0, str(HERE))
import import_literal_lambda_one_for_dn as literal
import run_lambda_one_actual_dn_integral_memory_qr as frontier
import continue_original_actual_dn_integral_memory_qr as coordinator

SCHEMA = 'real-lambda-one-ordinary-ext4-fifth-DN-owner-command-preparation-v1'
OBSERVER = BASE/'design/observe_owned_original_command_v4.py'
PREPARER = HERE/'prepare_secondary_ext4_dn_work.py'
EXPECTED = {
    Path(literal.__file__).resolve(): '07397fe60f6ae5b2f6c583a0a1d0b101384534cb82c03cfccdd69882ac02e9ef',
    Path(frontier.__file__).resolve(): '652482163cb4475d69dd412c645a4f1548558eb80979642af1030cba214723c5',
    PREPARER: 'd8928fe483713fa3038e2bc477363892808e1a15b5153c66cdb0d176a1d01588',
    OBSERVER: '865765c7cc19e3ae0e998eda86fe8cf69a96af47f56164948102c37301d86f9f',
    BASE/'design/observe_owned_original_command_v3.py': 'b1e97f98bd3a67cda169d9d4609b04f608a28daf21e61ddc716ce607731bb436',
    BASE/'design/owned_process_session.py': '690b0f0cb313b319e20a721ce861803e3dd3288afda3e09419190b1aeb19c96f',
    BASE/'design/actual_process_memory_limits.py': '1e208cfbcf58ff9c9dd9e794b4426eb8c1767d707bcfc0fcf6e78cc734071114',
}


def sha(path):
    return literal.sha(path)


def ref(path):
    return literal.ref(path)


def checked(value):
    path = literal.ordinary(value['path'])
    actual = ref(path)
    if (actual['sha256'] != value['sha256']
            or ('bytes' in value and actual['bytes'] != value['bytes'])):
        raise ValueError('An actual immutable source/input changed: '+str(path))
    return path


def read(path):
    return json.loads(Path(path).read_text())


def write_new(path, value):
    path = Path(path)
    with path.open('x') as stream:
        stream.write(json.dumps(value, indent=2, allow_nan=False)+'\n')
        stream.flush()
        os.fsync(stream.fileno())
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def baseline_resolver():
    """Remove only the pre-copy destination-work ancestry test, explicitly."""
    original = textwrap.dedent(inspect.getsource(frontier.resolve_tail_config))
    before = "    if (work not in config.parents or sha(config) != port['source']['config_sha256']\n"
    after = "    if (sha(config) != port['source']['config_sha256']\n"
    if original.count(before) != 1:
        raise ValueError('The frozen exact port/config resolver anchor changed')
    derived = original.replace(before, after, 1)
    if derived.count(after) != 1 or derived.replace(after, before, 1) != original:
        raise ValueError('The location-only resolver change is not exactly reversible')
    namespace = dict(frontier.resolve_tail_config.__globals__)
    exec(compile(derived, str(Path(__file__).resolve())+'::precopy_baseline_location', 'exec'), namespace)
    return namespace['resolve_tail_config'], dict(
        original_source=ref(frontier.__file__),
        original_function_sha256=hashlib.sha256(original.encode()).hexdigest(),
        executed_function_sha256=hashlib.sha256(derived.encode()).hexdigest(),
        exact_location_edit=dict(before=before, after=after),
        inverse_recovers_complete_original_function=True,
        all_port_receipt_source_config_SHA_and_mode_checks_preserved=True,
        actual_baseline_copied_inside_work_before_coordinator=True,
        original_work_ancestry_not_claimed=True)


def contract():
    for path, expected in EXPECTED.items():
        if sha(path) != expected:
            raise ValueError('A frozen execution/source bridge changed: '+str(path))
    old = literal.contract()
    _, transform = baseline_resolver()
    return dict(schema=SCHEMA, source=ref(__file__),
        exact_sources=[ref(path) for path in EXPECTED],
        original_literal_import_contract=old,
        actual_baseline_location_transform=transform,
        final_coordinator_schema=coordinator.SCHEMA,
        final_source_kind=old['unchanged_source_kind'],
        whole_original_native4_chord3_eight_outer_and_physical_H_gates_retained=True,
        original_full_prefix_RAM_disk_and_native_request_gates_retained=True,
        actual_numerical_process_started=False,
        resource_waiter_started=False, example_or_unaccepted_field_constructed=False)


def bootstrap(work):
    """Read the actual successful ordinary staging; never recreate it."""
    path = work/'source-preparation.json'
    receipt = read(path)
    if (receipt.get('status') != 'actual_complete_source_and_native_bootstrap_preparation_returned'
            or receipt.get('actual_owned_work') != str(work)
            or receipt.get('source', {}).get('sha256') != EXPECTED[PREPARER]
            or receipt.get('source', {}).get('path') != str(PREPARER)):
        raise ValueError('Use the actually staged ordinary fifth-DN work')
    checked(receipt['source'])
    owner_path = checked(receipt['execution_root'])
    owner = read(owner_path)
    if (owner_path.name != 'execution-root-owner.json'
            or work.parent != owner_path.parent
            or owner.get('kind') != 'exclusive_local_temporary_execution_root'
            or owner.get('exclusive_new_directory') != str(work.parent)
            or work.stat().st_dev != owner.get('mount_device')
            or owner.get('temporary_reproducible_execution_storage') is not True):
        raise ValueError('The literal ordinary work lost its actual exclusive owner')
    return dict(preparation=ref(path), owner=ref(owner_path),
        actual_frozen_bootstrap_gate=literal.check_bootstrap(REPO, work, coordinator))


def bind_files(paths, existing=None):
    result = dict(existing or {})
    for value in paths:
        path = literal.ordinary(value)
        digest = sha(path)
        if str(path) in result and result[str(path)] != digest:
            raise ValueError('A previously bound input/source changed: '+str(path))
        result[str(path)] = digest
    return result


def prepare(work, design_summary, outdir, explicit_tail_config=None,
            tail_warmup=(.25, .5, .75, .9)):
    source_contract = contract()
    work = literal.ordinary(work)
    out = literal.ordinary(outdir, exists=False)
    if (work == REPO or REPO in work.parents or out.parent != work or out.exists()):
        raise ValueError('Use one fresh direct preparation directory in the staged outside-repo work')
    warm = list(tail_warmup)
    if (any(not math.isfinite(x) or not 0 < x < 1 for x in warm)
            or warm != sorted(set(warm))):
        raise ValueError('Retain the original increasing warm factors inside (0,1)')

    # This is deliberately before any mkdir/copy. It does not wait for lambda1.
    terminal_ref, run_ref, preliminary = literal.true_frontier(design_summary)
    gate_path = SCRIPTS/'resume_20261126/material_design_secant_predictor.py'
    gate = literal.module('_ordinary_fifth_DN_command_complete_original_gate', gate_path)
    record, arrays = gate.accepted_original(Path(run_ref['path']), REPO)
    del arrays
    if record != preliminary or ref(run_ref['path']) != run_ref:
        raise ValueError('The complete original accepted field changed while resolving it')
    port_path = literal.ordinary(gate.option(record, '--port'))
    port = read(port_path)
    resolve, transform = baseline_resolver()
    baseline, baseline_resolution = resolve(work, port_path, port, explicit_tail_config)
    baseline = literal.ordinary(baseline)
    if any(key in read(baseline) for key in coordinator.RUNTIME_KEYS):
        raise ValueError('The exact source baseline contains runtime execution additions')
    staged = bootstrap(work)

    # Original complete gates repeat inside the byte importer. The source run,
    # its absolute inputs, original summary result.run and all bytes stay fixed.
    mapping = literal.prepare(REPO, work, design_summary, baseline, out/'literal-import')
    imported = out/'literal-import/literal-import.json'
    actual = out/'actual-dn'
    observer = out/'observer'
    request = out/'termination-request.json'
    nonce = uuid.uuid4().hex
    command_path = out/'actual-command.json'
    command = [sys.executable, '-u', str(literal.COORDINATOR),
        '--repo', str(REPO), '--work', str(work),
        '--source-run', mapping['copied_source_run']['path'],
        '--tail-config', mapping['copied_baseline']['path'],
        '--streamed-rhs-block', '8', '--outdir', str(actual),
        '--tail-warmup', *map(str, warm)]

    # These are real files only. There is no guessed final attempt, copied
    # terminal result.run rewrite, synthetic field, or pending-output hash.
    sources = dict(record['source_hashes'])
    for path, digest in record['inputs'].items():
        if path in sources and sources[path] != digest:
            raise ValueError('The original complete input/source inventories disagree')
        sources[path] = digest
    sources = bind_files([Path(__file__).resolve(), gate_path, *EXPECTED,
        *literal.EXPECTED, *coordinator.qr_execution.source_files(),
        *coordinator.native_memory.source_files(), imported,
        terminal_ref['path'], run_ref['path'], port_path, baseline,
        staged['preparation']['path'], staged['owner']['path'],
        work/'recovery-setup.json', work/'chord-install.json',
        work/'frozen_flow_batch', work/'native-tail24/native-manifest.json',
        work/'native-tail24/native-complete-memory.json'], sources)
    for pair in mapping['literal_files']:
        sources = bind_files([pair['original']['path'], pair['copied']['path']], sources)
    native = read(work/'native-tail24/native-manifest.json')
    for value in (list(native['owned_sources'])+list(native['native_files'].values())
                  +native.get('runtime_libraries', [])+[native['installer']]):
        sources = bind_files([checked(value)], sources)
    if ref(design_summary) != terminal_ref or ref(run_ref['path']) != run_ref:
        raise ValueError('The actual accepted input changed before command preparation')

    command_record = dict(kind=SCHEMA, status='real_lambda_one_direct_fifth_DN_command_prepared',
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        source=ref(__file__), command=command, source_hashes=sources,
        literal_import=ref(imported), actual_terminal_frontier=terminal_ref,
        actual_original_design=run_ref, actual_bootstrap=staged,
        actual_baseline_resolution=baseline_resolution,
        baseline_location_transform=transform,
        accepted_original_source_gate=ref(gate_path),
        modes=record['modes'], gauge_q=record['gauge_q'],
        warp_reference=record['warp_reference'], source_mean_nodes=record['prefix_audit']['samples_psi'],
        original_source_fields_or_commands_rewritten=False,
        final_coordinator_schema=coordinator.SCHEMA,
        final_source_kind=source_contract['final_source_kind'],
        existing_owned_observer=ref(OBSERVER), numerical_outdir=str(actual),
        observer_outdir=str(observer), termination_request=str(request), control_nonce=nonce,
        original_whole_prefix_RAM_disk_and_native_exact_write_gates_retained=True,
        native_active_peak_RAM_bound_claimed=False,
        tmpfs_backing_reserve_or_borrowed_matrix_credit_applied=False,
        actual_numerical_process_started=False, accepted_actual_DN=False, complete_surface=False)
    write_new(command_path, command_record)
    owner_command = [sys.executable, '-u', str(OBSERVER),
        '--command-record', str(command_path), '--outdir', str(observer),
        '--termination-request', str(request), '--control-nonce', nonce]
    summary = dict(schema=SCHEMA, status=command_record['status'],
        source=ref(__file__), actual_command_record=ref(command_path),
        actual_owner_command=owner_command, literal_import=ref(imported),
        original_terminal_frontier=terminal_ref, original_actual_design=run_ref,
        expected_fifth_summary=str(actual/'summary.json'),
        expected_actual_owner_terminal=str(observer/'actual-original-command-terminal.json'),
        final_acceptance_reader=ref(literal.READER),
        final_acceptance_API='accepted_coupled(actual_summary.result.run, actual_summary_path)',
        prepared_control_request=dict(scope='held10-owned-original-command-control-v1',
            outdir=str(observer), nonce=nonce, action='terminate_owned_command'),
        control_request_file_created=False, owner_invoked=False,
        core_client_or_native_constructed=False, new_J_BVP_or_audit_called=False,
        accepted_actual_DN=False, complete_surface=False)
    write_new(out/'owner-command-preparation.json', summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('describe', 'prepare'))
    for name in ('work', 'design-summary', 'outdir', 'tail-config'):
        parser.add_argument('--'+name, type=Path)
    parser.add_argument('--tail-warmup', type=float, nargs='*', default=[.25, .5, .75, .9])
    args = parser.parse_args()
    if args.action == 'describe':
        print(json.dumps(contract(), indent=2, allow_nan=False), flush=True)
        return 0
    if any(getattr(args, name) is None for name in ('work', 'design_summary', 'outdir')):
        parser.error('The genuinely accepted design summary and actual staged work/new outdir are required')
    result = prepare(args.work, args.design_summary, args.outdir, args.tail_config, args.tail_warmup)
    print(json.dumps(dict(status=result['status'],
        preparation=ref(args.outdir/'owner-command-preparation.json'),
        owner_invoked=False, accepted_actual_DN=False), indent=2), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
