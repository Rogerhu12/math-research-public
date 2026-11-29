#!/usr/bin/env python3
"""Strict producer-execution provenance for complete literal inlet consumption.

All cache reconstruction and original numerical functions are the frozen v1
objects. This successor additionally binds the actual producer entry, stage,
source/port/mode argv, returned producer receipt, full result hash and array
shapes. It never produces or recomputes an inlet.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS_SHA = '1e9e2f4967a357b48215f7a58300fefc5a7a6d1e05f48784f45238d9e2f327a5'
PRODUCER_SHA = 'e388564bc3caf95193a8a3e058490cf6e9623fedfa2097c197452dd7ba8d6f07'
previous_path = HERE/'complete_lift_initial_cache.py'
if hashlib.sha256(previous_path.read_bytes()).hexdigest() != PREVIOUS_SHA:
    raise ValueError('The complete original inlet cache functions changed')
spec = importlib.util.spec_from_file_location('_frozen_complete_inlet_cache_v1', previous_path)
previous = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = previous
spec.loader.exec_module(previous)
for _name in ('np', 'SCRIPTS', 'sha', 'module', 'save', 'source_context',
              'array_record', 'identical', 'install_literal_initials'):
    globals()[_name] = getattr(previous, _name)


def read_joined_cache(record_path, terminal_path, context, expected_stage):
    package = previous.read_joined_cache(record_path, terminal_path, context, expected_stage)
    record_path = Path(record_path).resolve()
    refs = package['actual_joined_stage']
    command_record_path = Path(refs['actual_command'])
    command_record = json.loads(command_record_path.read_text())
    command = command_record['command']
    producer = (HERE/'produce_complete_lift_initial.py').resolve()
    if (len(command) < 4 or command[1] != '-u'
            or Path(command[2]).resolve() != producer or sha(producer) != PRODUCER_SHA
            or Path(command[0]).resolve() != Path(sys.executable).resolve()):
        raise ValueError('The real joined command is not the frozen complete inlet producer')
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--stage', choices=('old', 'new'), required=True)
    parser.add_argument('--execution-command', type=Path, required=True)
    parser.add_argument('--source-run', type=Path, required=True)
    parser.add_argument('--port', type=Path, required=True)
    parser.add_argument('--modes', type=int, required=True)
    parser.add_argument('--angular', type=int, required=True)
    parser.add_argument('--outdir', type=Path, required=True)
    options = parser.parse_args(command[3:])
    for name in ('--stage', '--execution-command', '--source-run', '--port',
                 '--modes', '--angular', '--outdir'):
        if command.count(name) != 1:
            raise ValueError('A real producer option is repeated: '+name)
    if (options.stage != expected_stage
            or options.source_run.resolve() != Path(context['source_run'])
            or options.port.resolve() != Path(context['enlarged_target_port'])
            or options.modes != context['new_modes']
            or options.angular != context['new_angular']
            or options.outdir.resolve() != record_path.parent):
        raise ValueError('The actual producer argv does not identify this physical inlet')
    execution_path = record_path.parent.with_name(record_path.parent.name+'-stage-execution.json')
    actual = json.loads(execution_path.read_text())
    if (actual.get('kind') != 'separate_original_complete_initial_execution'
            or actual.get('status') != 'original_complete_initial_stage_returned'
            or actual.get('stage') != expected_stage
            or actual.get('command') != command[2:]
            or actual.get('context') != context
            or actual.get('complete_initial_record') != dict(
                path=str(record_path), sha256=sha(record_path))
            or actual.get('actual_execution_command') != dict(
                path=str(options.execution_command.resolve()),
                sha256=sha(options.execution_command))
            or actual.get('source_accepted') is not False
            or actual.get('output_accepted') is not False):
        raise ValueError('The actual returned producer execution does not bind this complete result')
    if (actual['source_hashes'].get(str(producer)) != PRODUCER_SHA
            or actual['source_hashes'].get(str(previous_path)) != PREVIOUS_SHA):
        raise ValueError('The actual producer did not bind the original complete cache implementation')
    for path, expected in actual['source_hashes'].items():
        if sha(path) != expected:
            raise ValueError('A source from the actual producer execution changed: '+path)
    m = context['old_modes'] if expected_stage == 'old' else context['new_modes']
    nt = context['old_angular'] if expected_stage == 'old' else context['new_angular']
    n = 3*m+1
    arrays, result = package['arrays'], package['record']
    shapes = dict(initial=(n,), initial_jac=(n, m), p=(m,), pscale=(m-1,))
    for key, shape in shapes.items():
        value = arrays[key]
        if value.shape != shape or value.dtype.kind != 'f' or not np.isfinite(value).all():
            raise ValueError('A full actual inlet array has an invalid shape or value: '+key)
    if (result['signature']['modes'] != m or result['signature']['angular'] != nt
            or result['signature']['state_count'] != n
            or result['signature']['literal_p'] != array_record(arrays['p'])
            or result['signature']['literal_pscale'] != array_record(arrays['pscale'])
            or len(result['original_core_key']) != m-1):
        raise ValueError('The complete array and real producer signature disagree')
    if set(result['unlifted_projection']) != set(previous.METRIC_KEYS):
        raise ValueError('The four actual unlifted diagnostics are required')
    if not all(np.isfinite(v) and v >= 0 for v in result['unlifted_projection'].values()):
        raise ValueError('The actual unlifted diagnostics must be finite nonnegative errors')
    refs.update(actual_producer_execution=str(execution_path),
        actual_producer_execution_sha256=sha(execution_path),
        exact_producer_source=str(producer), exact_producer_source_sha256=PRODUCER_SHA,
        complete_producer_argv_role_shape_and_finite_checks_passed=True)
    return package
