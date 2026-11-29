#!/usr/bin/env python3
"""Prepare an ordinary-disk complete stage from genuinely accepted same-M fields.

One accepted source supplies its full original raw state. Two accepted sources
use the original saved-cubic full-state secant. The complete C-order storage
copy changes no node, state, parameter or scale. The original field acceptance,
owner-join, profile, chart, port, mean and complete-state contracts remain.
No model, core, RHS, geometry or Jacobian is evaluated by this preparation.
"""
import argparse
import datetime
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prepare_complete_same_mode_stage as previous
import prepare_complete_same_mode_stage_v2 as storage
import prefix_complete_ext4_stage_driver as ordinary
import complete_streamed_jacobian_memory_budget as budget

original = previous.original
sha, reference, read = previous.sha, previous.reference, previous.read
option, replace, write_new = previous.option, previous.replace, previous.write_new
EXPECTED_PREVIOUS = 'f1eba9813821b989834cf614dd5e00fff5efde43042587a2b9d96151eb6345f0'
EXPECTED_STORAGE = 'dde0e4366634f7b541a47764feb4a703a7b6b7eae77a8699361c920416320a42'
EXPECTED_ORDINARY = 'c9ed631a35985d98184fda4d5448f5eab55e4f1adb82b085612eb8998e5035c4'
EXPECTED_ENTRY = 'ad313e462c1dfe04014656bedc8529d4b83b3dbb33d48d6c00186b6c7a4246f0'
EXPECTED_LAUNCHER = 'e9ba2866e8495433b6de8e30925dfa0ae75cff67bd60e056820e2f42c0fcb92f'
EXPECTED_BUDGET = '650469736ff577aa6aecf89519b1148a0d29f32c9a33450c8173c34ab5f9438a'
CURRENT_RECOVERY_ENTRY = '5672814d00d3076fc1eb7116771ddcde4d669e31acfb0d712ff5f77eccfb517d'
INITIAL_BASELINE_BYTES = 189489152
ADDITIONAL_CAPTURE_DISK_BYTES = 8 * 2**20


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('repo', 'source-run', 'source-owner-terminal', 'template-command',
                 'records-outdir', 'execution-root', 'numerical-root'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--execution-root-owner-sha256', required=True)
    parser.add_argument('--previous-run', type=Path)
    parser.add_argument('--target-lambda', type=float, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve(strict=True)
    if repo / 'topics/visible-flex-held-10pct/scripts' != previous.SCRIPTS:
        raise ValueError('The actual source repository differs')
    entry = HERE / 'prefix_complete_ext4_stage_rhs_driver.py'
    launcher = HERE / 'launch_complete_ext4_stage_when_available.py'
    expected = ((Path(previous.__file__), EXPECTED_PREVIOUS),
        (Path(storage.__file__), EXPECTED_STORAGE), (Path(ordinary.__file__), EXPECTED_ORDINARY),
        (entry, EXPECTED_ENTRY), (launcher, EXPECTED_LAUNCHER),
        (Path(budget.__file__), EXPECTED_BUDGET))
    for path, digest in expected:
        if sha(path) != digest:
            raise ValueError('A frozen complete-stage preparation source changed: ' + str(path))
    execution_root = args.execution_root.resolve(strict=True)
    root, record_dir = args.numerical_root.resolve(), args.records_outdir.resolve()
    owner_path = execution_root / 'execution-root-owner.json'
    if sha(owner_path) != args.execution_root_owner_sha256:
        raise ValueError('The actual ordinary execution-root owner changed')
    owner = read(owner_path)
    if (owner.get('kind') != 'exclusive_local_temporary_execution_root'
            or owner.get('temporary_reproducible_execution_storage') is not True
            or owner.get('exclusive_new_directory') != str(execution_root)
            or execution_root.stat().st_dev != owner.get('mount_device')
            or ordinary.filesystem_magic(execution_root) != 0xEF53
            or root.parent != execution_root or record_dir.parent != execution_root
            or root == record_dir or root.exists() or record_dir.exists()):
        raise ValueError('Use distinct fresh direct records and numerical roots on the owned ext4')

    source_path = args.source_run.resolve(strict=True)
    source, raw = original.accepted_original(source_path, repo)
    current_lambda = float(source['core_settings']['homotopy'])
    if not math.isfinite(args.target_lambda) or not current_lambda < args.target_lambda <= 1:
        raise ValueError('The target must be strictly later than the real accepted lambda and at most one')
    terminal_path = args.source_owner_terminal.resolve(strict=True)
    terminal = read(terminal_path)
    if (terminal.get('event') != 'actual_original_command_joined'
            or terminal.get('actual_returncode') != 0
            or terminal.get('owned_session_cleanup', {}).get('remaining_live_members') != 0):
        raise ValueError('The accepted source owner must actually have joined with no live descendants')
    first_path = terminal_path.parent / 'first-original-command-started.json'
    first_start = read(first_path)
    owned_command_path = Path(first_start['command_record']).resolve(strict=True)
    if sha(owned_command_path) != first_start['command_record_sha256']:
        raise ValueError('The actual joined source command changed')
    owned_record = read(owned_command_path)
    if (first_start.get('event') != 'actual_original_command_started'
            or first_start['command'] != owned_record['command']
            or Path(option(first_start['command'], '--outdir')).resolve() != source_path.parent):
        raise ValueError('The actual joined source owner does not identify this accepted field')
    for key in ('command', 'command_record', 'command_record_sha256'):
        if key in terminal and terminal[key] != first_start.get(key):
            raise ValueError('The joined terminal and actual first-start identities differ: ' + key)

    template_path = args.template_command.resolve(strict=True)
    template = read(template_path)
    template_command = list(template['command'])
    actual_template_entry = Path(template_command[2]).resolve(strict=True)
    allowed_entries = {
        str(HERE / 'prefix_retained_csr_ext4_rhs_tables_driver.py'): CURRENT_RECOVERY_ENTRY,
        str(entry): EXPECTED_ENTRY,
    }
    if (len(template_command) < 7 or template_command[1] != '-u'
            or allowed_entries.get(str(actual_template_entry)) != sha(actual_template_entry)
            or template_command.count('--') != 1):
        raise ValueError('The actual ordinary complete template entry is not one of the explicit sources')
    for path, expected_sha in template['source_hashes'].items():
        if sha(path) != expected_sha:
            raise ValueError('A bound template source or input changed: ' + path)
    scientific = list(template_command[template_command.index('--') + 1:])
    for flag in ('--source-topic', '--short-bridge', '--profile', '--chart', '--port',
                 '--core-module', '--audit-angular', '--modes', '--angular',
                 '--amplitude', '--warp-reference', '--tol', '--bc-tol',
                 '--physical-bc-tol', '--max-nodes'):
        if option(scientific, flag) != original.option(source, flag):
            raise ValueError('The next-stage template changes the original physical contract: ' + flag)
    if (float(option(scientific, '--tol')) != 2e-7
            or option(scientific, '--rhs-block') != '8'
            or float(option(scientific, '--memory-external-margin-mib')) < 512
            or float(option(scientific, '--storage-disk-margin-mib')) < 128
            or float(option(scientific, '--mmap-disk-margin-mib')) < 128):
        raise ValueError('Retain this actual strict complete scientific and resource contract')
    earlier = None
    if args.previous_run is not None:
        earlier_path = args.previous_run.resolve(strict=True)
        earlier, earlier_raw = original.accepted_original(earlier_path, repo)
        original.same_design_contract(earlier, source)
        if not float(earlier['core_settings']['homotopy']) < current_lambda:
            raise ValueError('The earlier same-M anchor must be genuinely accepted at a lower lambda')
        import numpy as np
        if not np.all(np.isin(earlier_raw['x'], raw['x'])):
            raise ValueError('The actual same-M original grids must be nested for this narrow bridge')
        del earlier_raw
    record_dir.mkdir(mode=0o700)
    if earlier is None:
        initial_path = source_path.parent / source['raw_return']['file']
        initializer = dict(kind='original_complete_raw_no_previous_source_branch',
            source_run=reference(source_path), raw=reference(initial_path),
            initial_is_accepted_at_target_lambda=False)
    else:
        prediction = original.predict(repo, args.previous_run, source_path,
            args.target_lambda, record_dir / 'secant')
        initial_path = Path(prediction['result']['initial_raw'])
        initializer = dict(kind='original_same_M_complete_saved_cubic_secant',
            left_run=reference(args.previous_run), right_run=reference(source_path),
            predictor=reference(record_dir / 'secant/predictor.json'),
            raw=reference(initial_path), initial_is_accepted_at_target_lambda=False)
    initial_path, identity = storage.c_order_complete_initializer(
        initial_path, record_dir / 'literal-initial.npz', source['modes'])
    identity_path = record_dir / 'complete-storage-identity.json'
    write_new(identity_path, identity)
    initializer['source_initializer_before_storage_copy'] = initializer['raw']
    initializer['raw'] = reference(initial_path)
    initializer['complete_storage_identity'] = reference(identity_path)
    config_path = record_dir / 'core-config.json'
    write_new(config_path, dict(source['core_settings'], homotopy=args.target_lambda))
    out = root / 'original-prefix'
    for flag, value in (('--outdir', out), ('--raw-restart', initial_path),
                        ('--literal-nodal-restart', initial_path), ('--core-config', config_path)):
        replace(scientific, flag, value)
    command_path = record_dir / 'command.json'
    command = [template_command[0], '-u', str(entry),
        '--core-rule-command-record', str(command_path),
        '--stage-command-record', str(command_path),
        '--execution-root', str(execution_root),
        '--execution-root-owner-sha256', args.execution_root_owner_sha256,
        '--numerical-root', str(root), '--', *scientific]
    header = ordinary.complete_literal_header(initial_path, source['modes'])
    initial_baseline = max(INITIAL_BASELINE_BYTES,
        int(template.get('initial_header_resource_estimate', {}).get('non_J_baseline_bytes', 0)))
    estimate = budget.budget(header['states'], header['nodes'], header['parameters'],
        jacobian_block=8, assembly_block=16, max_nodes=int(option(scientific, '--max-nodes')),
        minimum_disk_reserve_mib=float(option(scientific, '--storage-disk-margin-mib')),
        baseline_mib=initial_baseline / 2**20, misc_mib=64.,
        external_mib=float(option(scientific, '--memory-external-margin-mib')))
    disk_needed = (estimate['disk_backing']['total_backing_and_manifest_upper_bytes']
        + estimate['remaining_disk_write_budget']['actual_dynamic_reserve_bytes']
        + ADDITIONAL_CAPTURE_DISK_BYTES)
    source_hashes = dict(template['source_hashes'])
    current_paths = [Path(__file__), Path(original.__file__), template_path, source_path,
        terminal_path, first_path, owned_command_path, owner_path,
        source_path.parent / source['raw_return']['file'], source_path.parent / 'physical.npz',
        Path(identity['source']['path']), initial_path, identity_path, config_path,
        HERE / 'launch_r87_M40_ext4_one_shot_RHS_when_available_20261129.py']
    current_paths.extend(path for path, digest in expected)
    if args.previous_run is not None:
        current_paths.extend([args.previous_run, record_dir / 'secant/predictor.json',
            args.previous_run.parent / earlier['raw_return']['file'], args.previous_run.parent / 'physical.npz'])
    for path in current_paths:
        source_hashes[str(Path(path).resolve())] = sha(path)
    prepared = dict(kind='one_original_same_mode_complete_ext4_material_stage_prepared',
        prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        command=command, source_hashes=source_hashes,
        true_accepted_source=reference(source_path), actual_source_owner_terminal=reference(terminal_path),
        actual_source_first_start=reference(first_path), source_lambda=current_lambda,
        target_lambda=args.target_lambda, modes=source['modes'], angular=source['angular'],
        initializer=initializer, execution_root_owner=reference(owner_path),
        actual_numerical_child_outdir=str(out), new_numerical_root=str(root),
        initial_header_evidence=header, initial_header_resource_estimate=estimate,
        prelaunch_required_RAM_bytes=estimate['process_peak_estimate_bytes'] + estimate['external_margin_bytes'],
        prelaunch_required_disk_bytes=disk_needed, prelaunch_gate_filesystem_path=str(execution_root),
        header_baseline_is_scheduling_estimate_not_new_runtime_RSS=True,
        every_actual_new_J_recomputes_original_budget_using_actual_pre_J_RSS=True,
        additional_first_RHS_and_table_capture_disk_allowance_bytes=ADDITIONAL_CAPTURE_DISK_BYTES,
        original_all_nodes_parameters_reference_mean_and_gates_retained=True,
        every_J_uses_original_complete_assembly=True, retained_CSR_replay_installed=False,
        logical_mapped_or_mincore_RAM_credit_bytes=0, tmpfs_backing_added_to_RAM_bytes=0,
        inherited_binding_archive=reference(template_path),
        inherited_bindings_are_origin_evidence_not_all_active_modules=True,
        same_mode_only=True, no_changed_raw_PPoly_fitting_or_physical_field_reconstruction=True,
        no_core_or_BVP_or_Jacobian_called_by_preparation=True,
        new_BVP_started=False, new_BVP_accepted=False,
        actual_owned_launch_and_all_original_gates_still_required=True,
        metric_only_failure_requires_separate_complete_mode_lift_not_accepted_anchor=True)
    write_new(command_path, prepared)
    import json
    print(json.dumps(dict(status='unaccepted_original_next_ext4_stage_command_ready',
        command_record=reference(command_path), prelaunch_required_RAM_bytes=prepared['prelaunch_required_RAM_bytes'],
        prelaunch_required_disk_bytes=disk_needed), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
