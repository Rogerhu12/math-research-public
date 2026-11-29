#!/usr/bin/env python3
"""Literal complete inlet results for an original mode-lift execution only.

The two producers run the actual full LiftBVP.initial in separate processes.
This module does not approximate an inlet or authorize a BVP. The consumer
restores the full original unlifted initial state at one byte-identical p,
reconstructs the physical core and flow through their original constructors,
and lets the original exact-lift wrapper and finite six-jet check run.
"""
import datetime
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import sys

for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
ORIGINAL_LIFT_SHA = 'c1f7741ee1882bd8413a04f280df759da4165792291f5419b243b7deed2882fe'
ORIGINAL_INITIAL_FILE_SHA = 'eb70e36397ea47638e042e7f2ef465ccef30cd853342adf049c2e3718261ac70'
CORE_ADAPTER_SHA = 'eef095afe2bf520158455c05806c123d633c64cebdc057634182934f8c38c5d8'
DEAD_ARRAY_SHA = 'c56e365b163e2e8fe8c0f2ae9aacbee1b9f187cd17796fab1fd42f110458cd3f'
TRIM_SHA = '12c18e96f333b588c9e8ac8db423976d2210f36c705b40c467f144d9a06994eb'
METRIC_KEYS = ('position', 'first', 'second', 'metric_l1')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(name, path, expected=None):
    path = Path(path).resolve()
    if expected is not None and sha(path) != expected:
        raise ValueError('A frozen source changed: '+str(path))
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def save(path, record):
    path = Path(path)
    temporary = path.with_name(path.name+'.tmp')
    with temporary.open('w') as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def array_record(value):
    value = np.asarray(value)
    return dict(shape=list(value.shape), dtype=value.dtype.str,
                values_sha256=hashlib.sha256(value.tobytes(order='C')).hexdigest())


def identical(left, right):
    left, right = np.asarray(left), np.asarray(right)
    return (left.shape == right.shape and left.dtype == right.dtype
            and left.tobytes(order='C') == right.tobytes(order='C'))


def source_context(source_path, port_path, target_modes, target_angular,
                   execution_path):
    source_path, port_path = Path(source_path).resolve(), Path(port_path).resolve()
    execution_path = Path(execution_path).resolve()
    record = json.loads(source_path.read_text())
    execution = json.loads(execution_path.read_text())
    bindings = dict(execution['source_hashes'])
    bindings.update(record['source_hashes'])
    bindings.update(record['inputs'])
    for path, expected in bindings.items():
        if sha(path) != expected:
            raise ValueError('A complete inlet execution binding changed: '+path)
    sys.path.insert(0, str(SCRIPTS/'resume_20261126'))
    gates = module('_complete_inlet_original_source_gates',
        SCRIPTS/'resume_20261126/material_design_lifted_secant_continue.py')
    checks = gates.original_finite_checks(record)
    metric = record['prefix_audit']['metric_l1']
    command = record['command']
    requested_tol = float(command[command.index('--tol')+1])
    if (not checks['solver_and_boundary_pass']
            or not gates.complete_initializer(source_path, record)
            or record.get('fixed_metric_refinement') is not False
            or record.get('actual_tail_requested') is not False
            or not np.isfinite(metric) or metric <= 1.e-6
            or not np.isfinite(requested_tol)
            or record['raw_return']['rms'] > requested_tol):
        raise ValueError('Require the real complete metric-only failed strict design')
    raw = source_path.parent/record['raw_return']['file']
    physical = source_path.parent/'physical.npz'
    if sha(raw) != record['raw_return']['sha256']:
        raise ValueError('The original complete raw changed')
    if sha(physical) != record['physical_sha256']:
        raise ValueError('The complete physical quintic is required')
    target_modes, target_angular = int(target_modes), int(target_angular)
    if target_modes <= int(record['modes']) or target_angular < 1:
        raise ValueError('This cache only supports a complete original mode increase')
    port = json.loads(port_path.read_text())
    if len(port['linearSlope']) < target_modes:
        raise ValueError('The actual complete enlarged port is required')
    profile_path = Path(command[command.index('--profile')+1]).resolve()
    chart_path = Path(command[command.index('--chart')+1]).resolve()
    core_path = Path(command[command.index('--core-module')+1]).resolve()
    settings_path = Path(command[command.index('--core-config')+1]).resolve()
    short_path = Path(command[command.index('--short-bridge')+1]).resolve()
    port['cut']['_prefix_bridge'] = record['physical_profile']['prefix_bridge']
    if (port['parameters'] != record['physical_tail_parameters']
            or port['cut'] != record['physical_tail_cut']
            or json.loads(profile_path.read_text()) != record['physical_profile']
            or json.loads(chart_path.read_text()) != record['angular_chart']
            or json.loads(settings_path.read_text()) != record['core_settings']):
        raise ValueError('The complete physical lift definition changed')
    scientific_files = {str(path): sha(path) for path in
        (source_path, raw, physical, port_path, profile_path, chart_path,
         core_path, settings_path, short_path)}
    scientific_files.update(record['source_hashes'])
    scientific_files.update(record['inputs'])
    return dict(kind='literal_original_complete_mode_lift_initial_context_v1',
        source_run=str(source_path), source_run_sha256=sha(source_path),
        raw_source=str(raw), raw_source_sha256=sha(raw),
        physical_source=str(physical), physical_source_sha256=sha(physical),
        enlarged_target_port=str(port_path), enlarged_target_port_sha256=sha(port_path),
        old_modes=int(record['modes']), old_angular=int(record['angular']),
        new_modes=target_modes, new_angular=target_angular,
        gauge_q=record['gauge_q'], warp_reference=record['warp_reference'],
        fixed_metric=False, base_mode=3, scientific_files=scientific_files,
        source_role='original_converged_BVP_but_metric_gate_failed',
        source_accepted=False, output_accepted=False), record, bindings


def original_unlifted_initial(Base):
    for cls in Base.__mro__:
        method = cls.__dict__.get('initial')
        if method is None or not inspect.isfunction(method):
            continue
        file = Path(inspect.getsourcefile(method)).resolve()
        if sha(file) == ORIGINAL_INITIAL_FILE_SHA:
            closure = inspect.getclosurevars(method)
            factory = closure.nonlocals.get('PlanarSupportCore')
            if factory is None:
                raise ValueError('The actual initial core factory closure is missing')
            return method, factory, dict(path=str(file), sha256=sha(file),
                function_source_sha256=hashlib.sha256(
                    inspect.getsource(method).encode()).hexdigest())
    raise ValueError('The original unlifted initial function was not found')


def object_signature(obj, p, context):
    if obj.fixed or obj.base_mode != 3:
        raise ValueError('The staged inlet is only for the original design parameter')
    if obj.M == context['old_modes']:
        angular = context['old_angular']
    elif obj.M == context['new_modes']:
        angular = context['new_angular']
    else:
        raise ValueError('Unexpected mode count in a staged inlet')
    if (obj.nt != angular or obj.q != context['gauge_q']
            or obj.seed_support_amplitude != context['gauge_q']
            or obj.warp_q != context['warp_reference']
            or obj.port.get('_sha256') != context['enlarged_target_port_sha256']):
        raise ValueError('The literal complete inlet physical definition changed')
    return dict(modes=int(obj.M), angular=int(obj.nt), state_count=int(obj.n),
        fixed_metric=bool(obj.fixed), base_mode=int(obj.base_mode),
        q_hex=float(obj.q).hex(), seed_support_amplitude_hex=float(obj.seed_support_amplitude).hex(),
        warp_hex=float(obj.warp_q).hex(), literal_p=array_record(p),
        literal_pscale=array_record(obj.pscale),
        complete_cfg_sha256=hashlib.sha256(json.dumps(obj.cfg, sort_keys=True,
            separators=(',', ':'), allow_nan=False).encode()).hexdigest(),
        complete_port_sha256=hashlib.sha256(json.dumps(obj.port, sort_keys=True,
            separators=(',', ':'), allow_nan=False).encode()).hexdigest(),
        target_port_sha256=context['enlarged_target_port_sha256'])


def write_complete_initial(obj, p, context, stage, outdir, source_bindings,
                           original_initial_record):
    """Call the complete original Lift.initial, then persist all inlet outputs."""
    signature = object_signature(obj, p, context)
    initial = obj.initial(p)
    if initial is not obj._initial:
        raise ValueError('The original complete initial did not return its actual state')
    I, J = np.asarray(obj._initial), np.asarray(obj._initial_jac)
    if I.shape != (obj.n,) or J.shape != (obj.n, obj.M):
        raise ValueError('An original complete inlet array is missing')
    metrics = dict(obj.unlifted_projection)
    if set(metrics) != set(METRIC_KEYS) or not all(np.isfinite(metrics[key]) for key in METRIC_KEYS):
        raise ValueError('The real unlifted four-field diagnostics are required')
    key = tuple(np.asarray(p[1:], float))
    if obj._core_key != key or obj._lift_inlet_key != key:
        raise ValueError('The complete original exact-lift inlet did not bind this p')
    flow = obj.flow(p[0])
    if (flow.exact_lift_core is not obj._core or flow.exact_lift_key != key
            or not identical(flow.exact_lift_initial, I)):
        raise ValueError('The complete original exact-lift flow binding did not return')
    dest = Path(outdir)/'complete-initial.npz'
    temporary = dest.with_name(dest.name+'.tmp')
    with temporary.open('xb') as stream:
        np.savez_compressed(stream, initial=I, initial_jac=J,
                            p=np.asarray(p), pscale=obj.pscale)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(dest)
    record = dict(kind='actual_complete_original_lift_initial_stage',
        status='original_complete_initial_returned',
        returned_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        stage=stage, context=context, signature=signature,
        complete_initial=dict(path=str(dest.resolve()), sha256=sha(dest),
            arrays={name: array_record(value) for name, value in
                (('initial', I), ('initial_jac', J), ('p', p), ('pscale', obj.pscale))}),
        unlifted_projection=metrics, support_amplitude_hex=float(obj.support_amplitude).hex(),
        original_core_key=[float(value).hex() for value in key],
        original_unlifted_initial=original_initial_record,
        scientific_sources=source_bindings,
        original_full_Lift_initial_returned=True,
        original_parameter_columns_complete=True,
        original_target_port_used_by_both_modes=True,
        physical_core_and_flow_are_reconstructed_not_serialized=True,
        original_full_mean_and_finite_six_jet_gate_paid=False,
        output_accepted=False, new_BVP_or_Jacobian=False)
    save(Path(outdir)/'complete-initial.json', record)
    return record


def read_joined_cache(record_path, terminal_path, context, expected_stage):
    record_path, terminal_path = Path(record_path).resolve(), Path(terminal_path).resolve()
    record = json.loads(record_path.read_text())
    terminal = json.loads(terminal_path.read_text())
    cleanup = terminal.get('owned_session_cleanup', {})
    if (terminal.get('event') != 'actual_original_command_joined'
            or terminal.get('actual_returncode') != 0
            or cleanup.get('remaining_live_members') != 0
            or cleanup.get('returncode') != 0
            or not terminal.get('one_numerical_leader_launched')):
        raise ValueError('The inlet producer must have a real clean owned join0')
    first_path = terminal_path.parent/'first-original-command-started.json'
    first = json.loads(first_path.read_text())
    command_path = Path(first['command_record'])
    if sha(command_path) != first['command_record_sha256']:
        raise ValueError('The actual joined producer command changed')
    command_record = json.loads(command_path.read_text())
    command = command_record['command']
    if first['command'] != command or command.count('--outdir') != 1:
        raise ValueError('The joined producer argv is not the actual command')
    if Path(command[command.index('--outdir')+1]).resolve() != record_path.parent:
        raise ValueError('The terminal does not identify this exact produced inlet')
    if (record.get('kind') != 'actual_complete_original_lift_initial_stage'
            or record.get('status') != 'original_complete_initial_returned'
            or record.get('stage') != expected_stage
            or record.get('context') != context
            or not record.get('original_full_Lift_initial_returned')
            or record.get('output_accepted') is not False):
        raise ValueError('The complete inlet stage role or physical context differs')
    for path, expected in record['scientific_sources'].items():
        if sha(path) != expected:
            raise ValueError('A real produced inlet source changed: '+path)
    array_path = Path(record['complete_initial']['path'])
    if array_path.parent != record_path.parent or sha(array_path) != record['complete_initial']['sha256']:
        raise ValueError('The actual full inlet array package changed')
    with np.load(array_path, allow_pickle=False) as package:
        arrays = {key: package[key].copy() for key in package.files}
    if set(arrays) != {'initial', 'initial_jac', 'p', 'pscale'}:
        raise ValueError('The full inlet array schema changed')
    for key, value in arrays.items():
        if array_record(value) != record['complete_initial']['arrays'][key]:
            raise ValueError('A complete inlet array differs: '+key)
    return dict(record=record, arrays=arrays,
        actual_joined_stage=dict(record=str(record_path), record_sha256=sha(record_path),
            terminal=str(terminal_path), terminal_sha256=sha(terminal_path),
            first_start=str(first_path), first_start_sha256=sha(first_path),
            actual_command=str(command_path), actual_command_sha256=sha(command_path)))


def install_literal_initials(Base, context, caches, phase, restorers):
    original, factory, original_record = original_unlifted_initial(Base)
    if Base.initial is not original:
        raise ValueError('Install only before the original unlifted initial is wrapped')
    own = 'initial' in Base.__dict__
    descriptor = Base.__dict__.get('initial')

    def initial(self, p):
        if int(self.M) not in caches:
            raise ValueError('An unprepared mode requested a staged inlet')
        package = caches[int(self.M)]
        record, arrays = package['record'], package['arrays']
        if (object_signature(self, p, context) != record['signature']
                or original_record != record['original_unlifted_initial']
                or not identical(p, arrays['p'])
                or not identical(self.pscale, arrays['pscale'])):
            raise ValueError('A literal complete staged inlet key changed')
        key = tuple(np.asarray(p[1:], float))
        if self._core_key == key:
            return original(self, p)
        phase('literal_complete_initial_core_reconstruction_enter', modes=self.M)
        q = self.seed_support_amplitude
        if not 1.e-7 < q < .124:
            raise FloatingPointError('Support amplitude left positive search domain')
        core = factory(q, np.asarray(p[1:])*self.pscale, 3)
        self.flow(p[0])
        self._initial = arrays['initial'].copy()
        self._initial_jac = arrays['initial_jac'].copy()
        self._inlet_metrics = dict(record['unlifted_projection'])
        self._core = core
        self._core_key = key
        self.support_amplitude = q
        if (float(q).hex() != record['support_amplitude_hex']
                or [float(value).hex() for value in key] != record['original_core_key']):
            raise ValueError('The original complete reconstructed core key changed')
        phase('literal_complete_unlifted_initial_restored', modes=self.M,
            actual_joined_stage=package['actual_joined_stage'],
            complete_initial=array_record(self._initial),
            complete_initial_jac=array_record(self._initial_jac),
            original_full_core_and_flow_constructors_retained=True,
            original_outer_exact_lift_and_six_jets_still_required=True)
        return self._initial

    Base.initial = initial

    def restore():
        if Base.initial is not initial:
            raise RuntimeError('The staged-inlet hook changed before restoration')
        if own:
            Base.initial = descriptor
        else:
            delattr(Base, 'initial')
    restorers.append(restore)
    return original_record
