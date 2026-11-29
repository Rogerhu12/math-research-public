#!/usr/bin/env python3
"""Read one genuinely accepted lambda-one stage and its actual joined owner.

This is a new terminal evidence schema, not an old continuation-controller
summary. No field, command, previous summary or source reference is rewritten.
The original accepted_original gate remains responsible for the whole saved
nodal/cubic/physical field, every parameter, original residuals and metric.
This module additionally binds the actual incremental command, all of its
source/input inventory, first-start leader and real zero-return cleanup.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
SCHEMA = 'actual-original-incremental-stage-lambda-one-terminal-evidence-v1'
STATUS = 'one_actual_original_lambda_one_stage_accepted_and_owner_joined'
ENTRY = BASE/'design/prefix_incremental_complete_ext4_driver.py'
GATE = SCRIPTS/'resume_20261126/material_design_secant_predictor.py'
PORTABLE = SCRIPTS/'resume_m3/portable_prefix_continue.py'
EXPECTED = {
    ENTRY: '15a42bd459b9ba1f445fc5044908827697b6cd5edcf151ea2521fd13e217d603',
    GATE: '60877969b981712f6d8c00219ae9eeb02f1e432b41cda4c96159a5b5a50d63bf',
    PORTABLE: '6dafa9551d5ae4a4f4d59e1b2d4c177efdc6b823e0a7ade826974e4ecdc5c9ea',
    SCRIPTS/'resume_20261126/material_design_continue.py':
        '7f85c3b422416b867a8fd19155583c1e8758fb45729ced1445c290f628360d5d',
    BASE/'design/prepare_incremental_same_mode_ext4_stage.py':
        'ee1db4848f766d44cd5ed945c45c819d01d623da58bfe3b1e816af1ae47007ad',
    BASE/'design/prepare_complete_same_mode_ext4_stage.py':
        '40ab1676aa142e13992658674ad949bde3550cccc0802aadfcdd8474a354e492',
    BASE/'design/launch_complete_ext4_stage_when_available.py':
        'e9ba2866e8495433b6de8e30925dfa0ae75cff67bd60e056820e2f42c0fcb92f',
    BASE/'design/observe_owned_original_command_v4.py':
        '865765c7cc19e3ae0e998eda86fe8cf69a96af47f56164948102c37301d86f9f',
    BASE/'design/observe_owned_original_command_v3.py':
        'b1e97f98bd3a67cda169d9d4609b04f608a28daf21e61ddc716ce607731bb436',
    BASE/'design/owned_process_session.py':
        '690b0f0cb313b319e20a721ce861803e3dd3288afda3e09419190b1aeb19c96f',
    BASE/'design/actual_process_memory_limits.py':
        '1e208cfbcf58ff9c9dd9e794b4426eb8c1767d707bcfc0fcf6e78cc734071114',
}
PREPARATION_KIND = 'one_original_same_mode_incremental_complete_ext4_material_stage_prepared'
RESOURCE_VALUE_OPTIONS = (
    '--base-driver', '--rhs-block', '--memory-external-margin-mib',
    '--storage-disk-margin-mib', '--mmap-disk-margin-mib',
    '--literal-nodal-restart', '--material-integral-adapter',
    '--material-integral-adapter-sha256',
)


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024*1024), b''):
            digest.update(block)
    return digest.hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def read(path):
    return json.loads(Path(path).read_text())


def checked(item):
    if not isinstance(item, dict) or not isinstance(item.get('path'), str):
        raise ValueError('An actual immutable reference is missing')
    actual = ref(item['path'])
    if (actual['sha256'] != item.get('sha256')
            or ('bytes' in item and actual['bytes'] != item['bytes'])):
        raise ValueError('An actual stage reference changed: '+item['path'])
    return Path(actual['path'])


def option(command, flag):
    if command.count(flag) != 1 or command.index(flag)+1 == len(command):
        raise ValueError('Require the unique actual command option: '+flag)
    return command[command.index(flag)+1]


def source_contract():
    for path, digest in EXPECTED.items():
        if sha(path) != digest:
            raise ValueError('A reviewed actual stage source changed: '+str(path))
    return dict(schema=SCHEMA, source=ref(__file__),
        reviewed_sources=[ref(path) for path in EXPECTED],
        accepted_original_source=ref(GATE), actual_entry=ref(ENTRY),
        legacy_controller_status_or_schema_used=False,
        all_recorded_command_bindings_required=True,
        fixed_source_count_or_mode_count_assumed=False,
        real_lambda_one_full_acceptance_and_owner_join_required=True,
        no_new_core_RHS_native_Jacobian_BVP_or_audit=True)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def owner_binding(command_path, terminal_path, source_run):
    """Match the actual first-start and terminal by full owned leader identity."""
    command_path, terminal_path, source_run = (
        Path(path).resolve(strict=True) for path in (command_path, terminal_path, source_run))
    first_path = terminal_path.parent/'first-original-command-started.json'
    before = [ref(path) for path in (command_path, terminal_path, first_path)]
    command, terminal, first = (read(path) for path in (command_path, terminal_path, first_path))
    argv = command.get('command')
    if (not isinstance(argv, list) or len(argv) < 7
            or any(not isinstance(v, str) for v in argv)
            or argv[1] != '-u' or Path(argv[2]).resolve() != ENTRY
            or argv.count('--') != 1
            or command.get('kind') != PREPARATION_KIND):
        raise ValueError('Require the declared original complete incremental same-mode stage')
    if (first.get('event') != 'actual_original_command_started'
            or first.get('command') != argv
            or Path(first.get('command_record','')).resolve() != command_path
            or first.get('command_record_sha256') != before[0]['sha256']):
        raise ValueError('The actual first-start does not bind this exact prepared command')
    cleanup = terminal.get('owned_session_cleanup', {})
    leader = first.get('actual_leader_identity')
    if (terminal.get('event') != 'actual_original_command_joined'
            or type(terminal.get('actual_returncode')) is not int
            or terminal['actual_returncode'] != 0
            or cleanup.get('returncode') != 0
            or type(cleanup.get('remaining_live_members')) is not int
            or cleanup['remaining_live_members'] != 0
            or not isinstance(leader,dict) or cleanup.get('leader') != leader
            or terminal.get('one_numerical_leader_launched') is not True
            or cleanup.get('leader_observed_with_WNOWAIT') is not True
            or cleanup.get('leader_reaped_only_after_session_cleanup') is not True
            or cleanup.get('all_signals_bound_to_original_owned_session') is not True
            or 'explicit_termination_request' in terminal):
        raise ValueError('No actual complete zero-return owner cleanup for this leader')
    if any(type(leader.get(key)) is not int or leader[key] <= 0
           for key in ('pid','pgid','sid','start_ticks')):
        raise ValueError('The actual owned leader identity is incomplete')
    for key in ('command','command_record','command_record_sha256'):
        if key in terminal and terminal[key] != first.get(key):
            raise ValueError('The actual terminal and first-start disagree: '+key)
    observer_sources = {str(path): EXPECTED[path] for path in (
        BASE/'design/observe_owned_original_command_v4.py',
        BASE/'design/owned_process_session.py',
        BASE/'design/actual_process_memory_limits.py')}
    if first.get('source_hashes') != observer_sources:
        raise ValueError('The terminal is not from the bound actual complete observer')
    if (Path(option(argv,'--stage-command-record')).resolve() != command_path
            or Path(option(argv,'--core-rule-command-record')).resolve() != command_path
            or Path(option(argv,'--outdir')).resolve() != source_run.parent
            or Path(command['actual_numerical_child_outdir']).resolve() != source_run.parent
            or source_run.name != 'run.json'):
        raise ValueError('The actual command/owner identifies another portable return')
    recorded_sources = command.get('source_hashes')
    if not isinstance(recorded_sources,dict) or not recorded_sources:
        raise ValueError('The complete actual command inventory is required')
    for path, digest in recorded_sources.items():
        if not isinstance(path,str) or sha(path) != digest:
            raise ValueError('A complete recorded execution/source input changed: '+str(path))
    required = (ENTRY, BASE/'design/prepare_incremental_same_mode_ext4_stage.py',
                BASE/'design/prepare_complete_same_mode_ext4_stage.py')
    if any(recorded_sources.get(str(path)) != EXPECTED[path] for path in required):
        raise ValueError('The actual command lost its complete accepted-stage preparation source')
    prior = {key:ref(checked(command[key])) for key in (
        'true_accepted_source','actual_source_owner_terminal','actual_source_first_start')}
    if (not isinstance(command.get('source_lambda'),(int,float))
            or isinstance(command['source_lambda'],bool)
            or not 0 < command['source_lambda'] < 1
            or command.get('same_mode_only') is not True):
        raise ValueError('The actual accepted prior-stage identity is incomplete')
    if before != [ref(path) for path in (command_path, terminal_path, first_path)]:
        raise ValueError('An immutable stage/owner record changed during checking')
    return command, dict(command=before[0], owner_terminal=before[1],
        first_started=before[2], actual_leader_identity=leader,
        actual_returncode=0, remaining_live_members=0,
        entire_command_source_hashes=dict(recorded_sources),
        entire_command_source_count=len(recorded_sources),
        prior_stage_evidence=prior, original_owner_sources=observer_sources,
        original_source_inventory_truncated_or_relabelled=False)


def certify(source_run, command_path, terminal_path):
    """Validate the real final field without constructing or solving a model."""
    contract = source_contract()
    path = Path(source_run).resolve(strict=True)
    before, preliminary = ref(path), read(path)
    lam = preliminary.get('core_settings',{}).get('homotopy')
    if (type(lam) not in (int,float) or not math.isfinite(lam) or lam != 1
            or preliminary.get('core_settings',{}).get('curvature_blend') != 1
            or preliminary.get('model_kind') is not None
            or type(preliminary.get('modes')) is not int
            or not 1 <= preliminary['modes'] <= 64):
        raise ValueError('This stage has no real original lambda-one source in the native full-mode scope')
    command, owned = owner_binding(command_path,terminal_path,path)
    if command.get('target_lambda') != 1:
        raise ValueError('The actual complete command was not for lambda one')
    original = module('_actual_single_lambda_one_original_acceptance',GATE)
    record, arrays = original.accepted_original(path,REPO)
    del arrays
    if record != preliminary or ref(path) != before:
        raise ValueError('The complete accepted original return changed')
    helper = sys.modules['material_design_continue']
    expected_helper = SCRIPTS/'resume_20261126/material_design_continue.py'
    if Path(helper.__file__).resolve() != expected_helper or sha(helper.__file__) != EXPECTED[expected_helper]:
        raise ValueError('The original complete acceptance imported another source tree')
    argv = command['command']
    scientific = list(argv[argv.index('--')+1:])
    for flag in RESOURCE_VALUE_OPTIONS:
        if flag in scientific:
            value = option(scientific,flag)
            index = scientific.index(flag)
            del scientific[index:index+2]
    if (record['command'][:2] != [argv[0],str(PORTABLE)]
            or scientific != record['command'][2:]
            or command['modes'] != record['modes']
            or command['angular'] != record['angular']):
        raise ValueError('The actual resource wrapper and saved complete portable argv differ')
    for group in ('source_hashes','inputs'):
        if any(command['source_hashes'].get(path) != digest for path,digest in record[group].items()):
            raise ValueError('The whole actual command omitted a scientific source/input binding')
    raw = path.parent/record['raw_return']['file']
    evidence = dict(schema=SCHEMA,status=STATUS,source=ref(__file__),
        source_contract=contract,actual_source_run=before,
        actual_raw=ref(raw),actual_physical=ref(path.parent/'physical.npz'),
        actual_stage=owned,result=dict(accepted_lambda=1,run=str(path)),
        source_core_settings=record['core_settings'],modes=record['modes'],
        source_mean_nodes=record['prefix_audit']['samples_psi'],
        source_parameter_scales=record['parameter_scales'],
        full_original_accepted_gate=ref(GATE),
        full_scientific_and_execution_argv_identity_checked=True,
        old_controller_summary_created_or_relabelled=False,
        original_records_fields_and_paths_modified=False,
        actual_DN_requested=False,accepted_actual_DN=False,
        core_RHS_Jacobian_native_BVP_or_new_audit_called=False,
        complete_surface_or_fixed_metric_convergence_claimed=False)
    return evidence, record


def true_frontier(path):
    """Consume only this explicit new schema; the legacy resolver is untouched."""
    path = Path(path).resolve(strict=True)
    before, saved = ref(path), read(path)
    if saved.get('schema') != SCHEMA or saved.get('status') != STATUS:
        raise ValueError('This is not a real single-stage lambda-one terminal evidence record')
    if saved.get('source') != ref(__file__):
        raise ValueError('The actual stage-frontier producer changed')
    owned = saved['actual_stage']
    current, record = certify(checked(saved['actual_source_run']),
        checked(owned['command']),checked(owned['owner_terminal']))
    if current != saved or ref(path) != before:
        raise ValueError('The exact real accepted-stage evidence changed')
    return before, saved['actual_source_run'], record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true')
    args = parser.parse_args()
    if not args.describe:
        parser.error('This helper exposes certify/true_frontier; use the stage-specific DN preparer')
    print(json.dumps(source_contract(),indent=2,allow_nan=False))


if __name__ == '__main__':
    main()
