#!/usr/bin/env python3
"""Continue the original accepted design with the actual complete-storage entry.

The frozen formal stage controller keeps its original continuation, acceptance,
mode raises, completed-stage stops and engineering-return rules. Its portable
children use the actual producer-preserving complete-J/lifetime/QR entry.
Only original cross-mode predictor subprocesses are redirected to the separate
complete-reference adapter. An explicitly supplied old receipt is offered only
for its own unchanged left source and target resolution/port; otherwise the
adapter performs every original finite reference sample in batches of two.
New nodal values always come from the original saved cubic and complete lift.
No accepted run or future raw field is fabricated by this entry.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_design_stage_control_v4 as original

FILES = {
    HERE / 'run_design_stage_control_v4.py':
        'a0cb7e4042bfae7b785d1f6b3747f335a80fc41a29d7c9319f402861d6e34caa',
    HERE.parent / 'analytic/cross_mode_secant_reuse_complete_reference.py':
        '22d27a58236eb60d20d3c52e80d619c62337becf6026028b9369825ff4ab40c6',
    HERE / 'prefix_complete_jacobian_event_driver.py':
        'b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a',
    HERE / 'prefix_mapped_chord_metric_driver.py':
        '61d4d605393e89f5047b5095f316c0fd6c5ad3ded3af3ed25e6ca3d39fffa375',
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def option(command, flag):
    if command.count(flag) != 1:
        raise ValueError('Expected one original command option: ' + flag)
    return command[command.index(flag) + 1]


def selected_arguments(arguments):
    actual = list(arguments)
    selections = (
        ('--controller', 'lifted-secant'),
        ('--qr-min-modes', '1'),
        ('--qr-rhs-block', '8'),
        ('--qr-driver', str(HERE / 'prefix_complete_jacobian_event_driver.py')),
        ('--resource-driver', str(HERE / 'prefix_mapped_chord_metric_driver.py')),
    )
    for flag, value in selections:
        if flag in actual:
            given = option(actual, flag)
            equal = (Path(given).resolve() == Path(value).resolve()
                     if flag.endswith('-driver') else given == value)
            if not equal:
                raise ValueError('This explicit storage continuation requires ' + flag + ' ' + value)
        else:
            actual += [flag, value]
    if '--two-source-mode-lifts' not in actual:
        actual.append('--two-source-mode-lifts')
    return actual


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--completed-cross-reference', type=Path)
    options, rest = parser.parse_known_args()
    for path, expected in FILES.items():
        if sha(path) != expected:
            raise ValueError('A frozen execution source changed: ' + str(path))
    actual_arguments = selected_arguments(rest)
    if '--help' in rest or '-h' in rest:
        parser.print_help()
        sys.argv = [str(Path(original.__file__)), *actual_arguments]
        return original.main()
    repo = Path(option(rest, '--repo')).resolve()
    out = Path(option(rest, '--outdir')).resolve()
    if out.exists() or repo == out or repo in out.parents:
        raise FileExistsError('A fresh numerical output outside the repository is required')
    original_cross = repo / 'topics/visible-flex-held-10pct/scripts/resume_20261126/material_design_cross_mode_secant_predictor.py'
    adapter = HERE.parent / 'analytic/cross_mode_secant_reuse_complete_reference.py'
    receipt_path = options.completed_cross_reference.resolve() if options.completed_cross_reference else None
    receipt = json.loads(receipt_path.read_text()) if receipt_path else None
    receipt_sha = sha(receipt_path) if receipt_path else None
    trace = out.with_name(out.name + '-complete-storage-control.jsonl')
    if trace.exists():
        raise FileExistsError(trace)

    def event(event_name, **fields):
        with trace.open('a') as stream:
            stream.write(json.dumps(dict(event=event_name,
                utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                **fields), allow_nan=False) + '\n')

    event('actual_original_controller_storage_selection', actual_command=list(sys.argv),
        delegated_arguments=actual_arguments, source_sha256=sha(__file__),
        source_hashes={str(path): value for path, value in FILES.items()},
        explicit_completed_cross_reference=str(receipt_path) if receipt_path else None,
        explicit_completed_cross_reference_sha256=receipt_sha,
        original_acceptance_or_continuation_rules_changed=False,
        future_accepted_field_claimed=False)
    original_popen = subprocess.Popen

    def execute(command, *positional, **keywords):
        actual = list(map(str, command))
        index = 2 if len(actual) > 2 and actual[1] == '-u' else 1
        if len(actual) > index and Path(actual[index]).resolve() == original_cross:
            requested = list(actual)
            actual[index] = str(adapter)
            reuse = False
            reason = 'No completed reference was supplied; all original finite samples remain.'
            if receipt is not None:
                if sha(receipt_path) != receipt_sha:
                    raise ValueError('The explicitly selected completed reference changed')
                left_path = Path(option(actual, '--left-run')).resolve()
                right_path = Path(option(actual, '--right-run')).resolve()
                if left_path == Path(receipt['source_run']).resolve():
                    if sha(left_path) != receipt['source_run_sha256']:
                        raise ValueError('The explicitly referenced actual accepted left source changed')
                    right = json.loads(right_path.read_text())
                    port = Path(option(right['command'], '--port')).resolve()
                    reuse = (right['modes'] == receipt['modes']
                             and right['angular'] == receipt['angular']
                             and sha(port) == receipt['target_port_sha256'])
                    reason = ('Exact source/target candidate; adapter must verify the entire original receipt.'
                              if reuse else 'Different target resolution/port requires the full finite check.')
                else:
                    reason = 'A new left source requires the full original finite reference check.'
            if reuse:
                actual += ['--validated-left-lift', str(receipt_path)]
            event('actual_cross_mode_predictor_subprocess_selection', requested=requested,
                executed=actual, completed_reference_offered=reuse, decision=reason,
                actual_adapter_sha256=sha(adapter),
                original_saved_cubic_and_full_lift_on_new_grid_retained=True,
                predicted_field_is_not_accepted=True)
        return original_popen(actual, *positional, **keywords)

    subprocess.Popen = execute
    sys.argv = [str(Path(original.__file__)), *actual_arguments]
    try:
        return original.main()
    finally:
        subprocess.Popen = original_popen


if __name__ == '__main__':
    sys.exit(main())
