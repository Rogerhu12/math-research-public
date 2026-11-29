#!/usr/bin/env python3
"""Prepare one original material stage from actual accepted complete fields.

This is a same-M command/initializer bridge, not a solver or an acceptance
override. It uses the original accepted_original and full-state predictor.
One actual accepted source uses its complete raw file unchanged, as in the
original controller's no-previous branch. Two actual same-M sources use the
original saved-cubic full-state secant. The complete tmpfs numerical entry,
all resource checks and all original scientific gates still have to run.
"""
import argparse
import datetime
import hashlib
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
sys.path[:0] = [str(SCRIPTS/'resume_20261126')]
import material_design_secant_predictor as original

EXPECTED_ENTRY = '469f271cb36fa10b2d33940a961f6b925d58378b21495a7fa194e87fbfc0e179'
EXPECTED_HELPER = 'ebbf5cd325dd73692f8534869a187adc920f01c16117bbdba5dc454a3db6b8ce'


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def reference(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def read(path):
    return json.loads(Path(path).read_text())


def option(command, name):
    if command.count(name) != 1:
        raise ValueError('Exactly one complete original option is required: '+name)
    return command[command.index(name)+1]


def replace(command, name, value):
    option(command, name)
    command[command.index(name)+1] = str(value)


def write_new(path, value):
    with Path(path).open('x') as stream:
        json.dump(value, stream, indent=2, allow_nan=False)
        stream.write('\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('repo', 'source-run', 'source-owner-terminal', 'template-command',
                 'records-outdir', 'tmpfs-root'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--previous-run', type=Path)
    parser.add_argument('--target-lambda', type=float, required=True)
    args = parser.parse_args()
    repo = args.repo.resolve(strict=True)
    if repo/'topics/visible-flex-held-10pct/scripts' != SCRIPTS:
        raise ValueError('The actual source repository differs')
    record_dir = args.records_outdir.resolve()
    tmpfs_root = args.tmpfs_root.resolve()
    if (repo == record_dir or repo in record_dir.parents or record_dir.exists()
            or tmpfs_root.exists() or Path('/tmp') not in tmpfs_root.parents
            or record_dir == tmpfs_root or tmpfs_root in record_dir.parents):
        raise ValueError('Use distinct fresh scratch records and a fresh tmpfs numerical root')
    source_path = args.source_run.resolve(strict=True)
    source, raw = original.accepted_original(source_path, repo)
    current_lambda = float(source['core_settings']['homotopy'])
    if not math.isfinite(args.target_lambda) or not current_lambda < args.target_lambda <= 1:
        raise ValueError('The next material target must be strictly later and at most one')
    terminal = read(args.source_owner_terminal)
    if (terminal.get('event') != 'actual_original_command_joined'
            or terminal.get('actual_returncode') != 0
            or terminal.get('owned_session_cleanup', {}).get('remaining_live_members') != 0):
        raise ValueError('The actual source owner must have truly joined with no live descendants')
    first_start = read(args.source_owner_terminal.parent/'first-original-command-started.json')
    owned_command_path = Path(first_start['command_record']).resolve(strict=True)
    if sha(owned_command_path) != first_start['command_record_sha256']:
        raise ValueError('The actual source owner command record changed')
    owned_record = read(owned_command_path)
    if (first_start.get('event') != 'actual_original_command_started'
            or first_start['command'] != owned_record['command']
            or Path(option(first_start['command'], '--outdir')).resolve() != source_path.parent):
        raise ValueError('The true joined owner does not identify this accepted source output')
    template = read(args.template_command)
    command = list(template['command'])
    entry = HERE.parent/'tail/prefix_tmpfs_complete_jacobian_driver.py'
    helper = HERE.parent/'tail/tmpfs_complete_prefix_budget.py'
    if (sha(entry) != EXPECTED_ENTRY or sha(helper) != EXPECTED_HELPER
            or len(command) < 7 or command[1] != '-u'
            or Path(command[2]).resolve() != entry or command[5] != '--'):
        raise ValueError('The prepared complete tmpfs original entry is not the frozen actual one')
    if command[3] != '--tmpfs-root':
        raise ValueError('The explicit original tmpfs root argument is required')
    for path, expected in template['source_hashes'].items():
        if sha(path) != expected:
            raise ValueError('A bound template source or input changed: '+path)
    for flag in ('--source-topic', '--short-bridge', '--profile', '--chart', '--port',
                 '--core-module', '--audit-angular', '--modes', '--angular',
                 '--amplitude', '--warp-reference', '--tol', '--bc-tol',
                 '--physical-bc-tol', '--max-nodes'):
        if option(command, flag) != original.option(source, flag):
            raise ValueError('The explicit next-stage template changes the original contract: '+flag)
    if (float(option(command, '--tol')) != 2e-7
            or option(command, '--rhs-block') != '8'
            or float(option(command, '--memory-external-margin-mib')) < 512
            or float(option(command, '--storage-disk-margin-mib')) < 128
            or float(option(command, '--mmap-disk-margin-mib')) < 128):
        raise ValueError('Retain this actual strict complete-original resource/scientific contract')
    earlier = None
    if args.previous_run is not None:
        earlier_path = args.previous_run.resolve(strict=True)
        earlier, earlier_raw = original.accepted_original(earlier_path, repo)
        original.same_design_contract(earlier, source)
        if not float(earlier['core_settings']['homotopy']) < current_lambda:
            raise ValueError('The optional earlier source must be genuinely accepted at a lower lambda')
        # These actual same-M continuation grids are nested. Requiring this
        # observed identity avoids reintroducing a nearly duplicate union knot;
        # no source knot is moved or dropped and no mathematical gate changes.
        import numpy as np
        if not np.all(np.isin(earlier_raw['x'], raw['x'])):
            raise ValueError('This narrow bridge requires the actual same-M nested original grids')
        del earlier_raw
    record_dir.mkdir(parents=True, exist_ok=False)
    if earlier is None:
        initial_path = source_path.parent/source['raw_return']['file']
        initializer = dict(kind='original_complete_raw_no_previous_source_branch',
            source_run=reference(source_path), raw=reference(initial_path),
            initial_is_accepted_at_target_lambda=False)
    else:
        prediction = original.predict(repo, args.previous_run, source_path,
                                      args.target_lambda, record_dir/'secant')
        initial_path = Path(prediction['result']['initial_raw'])
        initializer = dict(kind='original_same_M_complete_saved_cubic_secant',
            left_run=reference(args.previous_run), right_run=reference(source_path),
            predictor=reference(record_dir/'secant/predictor.json'),
            raw=reference(initial_path), initial_is_accepted_at_target_lambda=False)
    config = dict(source['core_settings'], homotopy=args.target_lambda)
    config_path = record_dir/'core-config.json'
    write_new(config_path, config)
    output = tmpfs_root/'original-prefix'
    for flag, value in (('--tmpfs-root', tmpfs_root), ('--outdir', output),
                        ('--raw-restart', initial_path), ('--literal-nodal-restart', initial_path),
                        ('--core-config', config_path)):
        replace(command, flag, value)
    source_hashes = dict(template['source_hashes'])
    for path in (Path(__file__), Path(original.__file__), args.template_command,
                 source_path, args.source_owner_terminal, owned_command_path,
                 source_path.parent/source['raw_return']['file'],
                 source_path.parent/'physical.npz', initial_path, config_path):
        source_hashes[str(Path(path).resolve())] = sha(path)
    if args.previous_run is not None:
        source_hashes[str(args.previous_run.resolve())] = sha(args.previous_run)
        source_hashes[str(record_dir/'secant/predictor.json')] = sha(record_dir/'secant/predictor.json')
    prepared = dict(kind='one_original_same_mode_complete_material_stage_prepared',
        prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        command=command, source_hashes=source_hashes,
        true_accepted_source=reference(source_path), actual_source_owner_terminal=reference(args.source_owner_terminal),
        target_lambda=args.target_lambda, source_lambda=current_lambda,
        modes=source['modes'], angular=source['angular'], initializer=initializer,
        original_all_nodes_parameters_reference_mean_and_gates_retained=True,
        actual_numerical_child_outdir=str(output), new_tmpfs_root=str(tmpfs_root),
        same_mode_only=True, no_changed_raw_PPoly_fitting_or_physical_field_reconstruction=True,
        no_core_or_BVP_or_Jacobian_called_by_preparation=True,
        new_BVP_started=False, new_BVP_accepted=False,
        actual_owned_launch_and_all_original_gates_still_required=True,
        metric_only_failure_requires_separate_complete_mode_lift_not_accepted_anchor=True)
    destination = record_dir/'command.json'
    write_new(destination, prepared)
    print(json.dumps(dict(status='unaccepted_original_next_stage_command_ready',
                         command_record=reference(destination)), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
