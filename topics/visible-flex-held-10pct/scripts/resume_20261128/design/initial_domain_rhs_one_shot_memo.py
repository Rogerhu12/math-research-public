"""Reuse only this instance's already returned domain RHS at its first solve.

The original domain evaluation and every one of its radial groups still run.
Only the very first complete solver RHS is eligible, before its first BC/J.
Unknown state, changed bytes, changed providers or any other call sequence
discards the entry and invokes the original function. No exception is cached.
The private result is read-only; a hit returns an independent writable copy.
The original physical-call diagnostic counter is not artificially incremented.
"""
import datetime
import hashlib
import inspect
import json
import linecache
import os
from pathlib import Path
import struct
import types
import weakref

import numpy as np


HERE = Path(__file__).resolve().parent
PORTABLE = HERE.parents[1] / 'resume_m3/portable_prefix_continue.py'
EXPECTED_PORTABLE = '6dafa9551d5ae4a4f4d59e1b2d4c177efdc6b823e0a7ade826974e4ecdc5c9ea'
EXPECTED_LIFETIME = '898f87f9001d932a30ed67156af58b15bb08074e380a6a78179d196f387fa50c'
MAXIMUM_STATE_ARRAY_BYTES = 256 * 2**20


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path = Path(path).resolve(strict=True)
    return dict(path=str(path), sha256=sha(path), bytes=path.stat().st_size)


def array_identity(value):
    if not isinstance(value, np.ndarray) or value.dtype.hasobject:
        raise TypeError('Only actual numerical ndarray inputs may match')
    return (value.dtype.str, tuple(value.shape), tuple(value.strides),
            value.tobytes(order='C'))


def small_identity(identity):
    dtype, shape, strides, data = identity
    return dict(dtype=dtype, shape=shape, strides=strides, C_bytes=len(data),
                C_bytes_sha256=hashlib.sha256(data).hexdigest())


def _closure(function):
    if not isinstance(function, types.FunctionType):
        raise TypeError('The actual original wrapper must be a Python function')
    return dict(zip(function.__code__.co_freevars,
                    (cell.cell_contents for cell in function.__closure__ or ())))


def original_bound_rhs(complete_function):
    """Recognize the actual lifetime -> radial8 -> portable tracer chain."""
    lifetime = HERE / 'prefix_complete_jacobian_lifetime_driver.py'
    batches = HERE / 'exception_safe_radial_batches.py'
    if (sha(lifetime) != EXPECTED_LIFETIME
            or Path(complete_function.__code__.co_filename).resolve() != lifetime
            or complete_function.__qualname__ != 'main.<locals>.rhs_factory.<locals>.rhs'):
        raise ValueError('The actual full-call lifetime wrapper differs')
    radial = _closure(complete_function)['evaluate']
    if (Path(radial.__code__.co_filename).resolve() != batches
            or radial.__qualname__ != 'split_rhs.<locals>.evaluate'):
        raise ValueError('The actual complete original radial wrapper differs')
    radial_cells = _closure(radial)
    if radial_cells['block'] != 8:
        raise ValueError('The original complete radial grouping is not eight')
    traced = radial_cells['fun']
    if traced.__qualname__ != 'main.<locals>.traced_fun':
        raise ValueError('The original portable exception tracer differs')
    original = _closure(traced)['original_fun']
    if not isinstance(original, types.MethodType):
        raise ValueError('The traced original RHS is not the same bound method')
    return original


def model_identity(obj):
    """Read the complete reachable numerical state and provider identities.

    The sole excluded attribute is BVP.fun, which the audited portable code
    replaces by its exception tracer. Its original bound method is checked
    separately. All query-cache contents and the diagnostic calls counter are
    included; changing either conservatively prevents reuse. Spline slots,
    callable-object state, closures and actual provider code identities are
    included. Unsupported types/capacity cause an ordinary-call fallback.
    """
    if obj.fixed or getattr(obj, 'tail', None) is not None:
        raise ValueError('Only this original non-tail finite design is covered')
    core, flow = obj._core, obj._flow
    if core is None or flow is None:
        raise ValueError('The original domain call must already establish core and Flow')
    digest = hashlib.sha256()
    active = {}
    array_bytes = 0

    def feed(value):
        nonlocal array_bytes
        if value is None:
            digest.update(b'N;')
        elif isinstance(value, bool):
            digest.update(b'T;' if value else b'F;')
        elif isinstance(value, int):
            digest.update(b'I' + str(value).encode() + b';')
        elif isinstance(value, float):
            digest.update(b'R' + struct.pack('!d', value))
        elif isinstance(value, complex):
            digest.update(b'C' + struct.pack('!dd', value.real, value.imag))
        elif isinstance(value, (str, bytes)):
            data = value.encode() if isinstance(value, str) else value
            digest.update((b'S' if isinstance(value, str) else b'B')
                          + str(len(data)).encode() + b':' + data)
        elif isinstance(value, np.ndarray):
            if value.dtype.hasobject:
                raise TypeError('Object arrays are not a known numerical definition')
            array_bytes += value.nbytes
            if array_bytes > MAXIMUM_STATE_ARRAY_BYTES:
                raise ValueError('The bounded full-state fingerprint capacity was exceeded')
            feed(('array', value.dtype.str, tuple(value.shape), tuple(value.strides)))
            digest.update(value.tobytes(order='C'))
        elif isinstance(value, np.generic):
            feed(np.asarray(value))
        elif isinstance(value, (types.BuiltinFunctionType, types.BuiltinMethodType, np.ufunc)):
            feed(('builtin_provider', type(value).__module__, type(value).__qualname__,
                  getattr(value, '__name__', None), id(value)))
        elif isinstance(value, types.ModuleType):
            feed(('loaded_module', value.__name__, getattr(value, '__file__', None), id(value)))
        elif isinstance(value, type):
            feed(('actual_class', value.__module__, value.__qualname__, id(value)))
        elif isinstance(value, types.MethodType):
            feed(('bound_provider', id(value.__self__)))
            feed(value.__func__)
        else:
            identifier = id(value)
            if identifier in active:
                digest.update(b'cycle:')
                feed(active[identifier])
                return
            active[identifier] = len(active)
            try:
                if isinstance(value, types.FunctionType):
                    feed(('actual_function', value.__module__, value.__qualname__,
                          id(value), id(value.__code__), value.__defaults__, value.__kwdefaults__))
                    feed(_closure(value))
                elif isinstance(value, dict):
                    digest.update(b'D;')
                    feed(len(value))
                    for key in sorted(value, key=repr):
                        feed(key)
                        feed(value[key])
                elif isinstance(value, (tuple, list)):
                    digest.update(b'Q;' if isinstance(value, tuple) else b'L;')
                    feed(len(value))
                    for item in value:
                        feed(item)
                elif isinstance(value, (set, frozenset)):
                    digest.update(b'Set;')
                    feed(len(value))
                    for item in sorted(value, key=repr):
                        feed(item)
                else:
                    state = dict(vars(value)) if hasattr(value, '__dict__') else {}
                    slots = {}
                    for cls in type(value).__mro__:
                        names = vars(cls).get('__slots__', ())
                        names = (names,) if isinstance(names, str) else names
                        for name in names:
                            if name not in ('__dict__', '__weakref__') and hasattr(value, name):
                                slots[name] = getattr(value, name)
                    if not state and not slots:
                        raise TypeError('Unknown state object: ' + type(value).__qualname__)
                    if value is obj:
                        state.pop('fun', None)
                    feed(('actual_object', type(value).__module__, type(value).__qualname__, id(value)))
                    feed(state)
                    feed(slots)
            finally:
                active.pop(identifier)

    feed(obj)
    # Class implementations used by the RHS may close over chart/window data.
    for instance in (obj, flow, core):
        for name in ('initial', 'fun', 'flow', 'chart', 'geo', 'frame', 'profile',
                     'angular', 'basis', 'project', 'values', 'evaluate'):
            for cls in type(instance).__mro__:
                if name in vars(cls):
                    value = vars(cls)[name]
                    if isinstance(value, (staticmethod, classmethod)):
                        value = value.__func__
                    feed((name, value))
                    break
    return dict(sha256=digest.hexdigest(), full_state_array_bytes=array_bytes,
                object_identity=(id(obj), id(core), id(flow)))


class OneShotInitialRHS:
    def __init__(self, outdir, command_record):
        self.outdir = Path(outdir)
        self.command_record = Path(command_record)
        self.command_ref = ref(self.command_record)
        self.bindings = json.loads(self.command_record.read_text())['source_hashes']
        self.pending = None
        self.armed_once = False
        self.record = dict(kind='same_instance_initial_domain_RHS_to_first_solver_call_only',
            source=ref(__file__), command=self.command_ref, events=[],
            full_original_domain_evaluation_retained=True,
            full_original_radial_grouping=8, cached_hits=0,
            original_physical_call_counter_artificially_incremented=False,
            cross_instance_or_cross_process_reuse=False,
            subsequent_RHS_BC_J_or_parameter_history_cached=False)

    def event(self, name, **values):
        self.record['events'].append(dict(event=name,
            utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), **values))
        try:
            if not self.outdir.is_dir():
                return
            path = self.outdir / 'initial-domain-RHS-one-shot-memo.json'
            temporary = path.with_suffix('.json.tmp')
            temporary.write_text(json.dumps(self.record, indent=2, allow_nan=False) + '\n')
            temporary.replace(path)
        except Exception as error:
            self.record['metadata_write_error'] = type(error).__name__ + ': ' + str(error)

    def definitions(self):
        if sha(self.command_record) != self.command_ref['sha256']:
            raise ValueError('The immutable actual command changed')
        for path, expected in self.bindings.items():
            if sha(path) != expected:
                raise ValueError('A bound source/input changed: ' + path)

    def arm(self, obj, t, y, p, result):
        if self.armed_once:
            self.pending = None
            self.event('additional_arm_bypassed')
            return
        self.armed_once = True
        try:
            if not isinstance(obj.fun, types.MethodType):
                raise TypeError('The original domain RHS must still be the original bound method')
            identities = tuple(array_identity(value) for value in (t, y, p))
            if (not isinstance(result, np.ndarray) or result.shape != y.shape
                    or result.dtype != y.dtype or not np.isfinite(result).all()):
                raise ValueError('The actual full domain RHS must be a finite complete array')
            private = result.copy(order='K')
            private.flags.writeable = False
            result_hash = hashlib.sha256(result.tobytes(order='C')).hexdigest()
            # Preserve the already paid F and its actual input identities. This
            # receipt never authorizes another instance/process to use it.
            try:
                file = self.outdir / 'actual-initial-domain-complete-RHS.npz'
                temporary = file.with_suffix('.npz.tmp')
                if file.exists() or temporary.exists():
                    raise FileExistsError('The actual first domain RHS capture must be new')
                with temporary.open('xb') as stream:
                    np.savez(stream, rhs=result)
                    stream.flush()
                    os.fsync(stream.fileno())
                temporary.replace(file)
                self.record['actual_returned_RHS_capture'] = ref(file)
                self.record['actual_input_identities'] = dict(zip(('t', 'y', 'p'),
                    (small_identity(value) for value in identities)))
                self.record['captured_output_identity'] = small_identity(array_identity(result))
            except Exception as error:
                self.record['capture_error'] = type(error).__name__ + ': ' + str(error)
            self.definitions()
            context = model_identity(obj)
            self.pending = dict(owner=weakref.ref(obj), function=obj.fun.__func__,
                identities=identities, context=context, result=private, result_sha256=result_hash)
            self.event('actual_complete_domain_RHS_armed_once',
                input_identities=dict(zip(('t', 'y', 'p'), map(small_identity, identities))),
                result_C_bytes_sha256=result_hash, result_bytes=result.nbytes,
                complete_model_context=context, private_result_readonly=True)
        except Exception as error:
            self.pending = None
            self.event('one_shot_memo_arm_bypassed', reason=type(error).__name__ + ': ' + str(error))

    def first_complete_call(self, original):
        attempted = False

        def call(t, y, p):
            nonlocal attempted
            if attempted:
                return original(t, y, p)
            attempted = True
            entry, self.pending = self.pending, None
            try:
                if entry is None:
                    raise ValueError('No complete same-instance domain result is armed')
                bound = original_bound_rhs(original)
                obj = entry['owner']()
                if obj is None or bound.__self__ is not obj or bound.__func__ is not entry['function']:
                    raise ValueError('The first solver tracer does not own the exact original model')
                if tuple(array_identity(value) for value in (t, y, p)) != entry['identities']:
                    raise ValueError('The first complete solver input bytes/layout differ')
                self.definitions()
                context = model_identity(obj)
                if context != entry['context']:
                    raise ValueError('The complete same-instance numerical/provider state changed')
                result = entry['result'].copy(order='K')
                if (not result.flags.writeable or np.shares_memory(result, entry['result'])
                        or hashlib.sha256(result.tobytes(order='C')).hexdigest() != entry['result_sha256']):
                    raise ValueError('The complete result was not independently copied byte for byte')
                self.record['cached_hits'] += 1
                self.event('first_complete_solver_RHS_copied_from_same_actual_domain_return',
                    all_input_bytes_layout_and_model_state_matched=True,
                    full_original_domain_errors_already_evaluated=True,
                    independent_writable_result_C_bytes_sha256=entry['result_sha256'],
                    result_bytes=result.nbytes, entry_consumed_and_not_reusable=True,
                    original_physical_call_counter_not_fabricated=True)
                return result
            except Exception as error:
                self.event('first_complete_solver_RHS_fell_back_to_original',
                    reason=type(error).__name__ + ': ' + str(error))
            finally:
                entry = None
            # Original exceptions propagate unchanged, outside the memo guard.
            return original(t, y, p)

        return call


def install(loader_owner, outdir, command_record):
    if sha(PORTABLE) != EXPECTED_PORTABLE:
        raise ValueError('The original portable mathematical source changed')
    memo = OneShotInitialRHS(outdir, command_record)
    original_loader = loader_owner.load_module
    loaded_once = False

    def load(name, filename):
        nonlocal loaded_once
        module = original_loader(name, filename)
        if Path(filename).resolve() != PORTABLE:
            return module
        if loaded_once:
            raise ValueError('Only one actual original portable model is covered')
        loaded_once = True
        source = inspect.getsource(module.main)
        marker = '        if a.probe_only:\n'
        insertion = ('        if not a.probe_only and not a.tail_config:\n'
                     '            _held10_one_shot_initial_RHS.arm(o,x,y,par,rhs)\n')
        if source.count(marker) != 1 or insertion in source:
            raise ValueError('The precise post-domain original location changed')
        executed = source.replace(marker, insertion + marker)
        if executed.replace(insertion, '') != source:
            raise ValueError('The entire original portable body was not preserved')
        virtual = str(Path(__file__).resolve()) + '::actual_domain_result_observer'
        linecache.cache[virtual] = (len(executed), None, executed.splitlines(keepends=True), virtual)
        module.__dict__['_held10_one_shot_initial_RHS'] = memo
        exec(compile(executed, virtual, 'exec'), module.__dict__)
        original_solve = module.solve_bvp

        def solve(fun, bc, x, y, p, **options):
            if options.get('S') is not None:
                memo.pending = None
                memo.event('singular_S_solver_case_not_cached')
                return original_solve(fun, bc, x, y, p, **options)
            return original_solve(memo.first_complete_call(fun), bc, x, y, p, **options)

        module.solve_bvp = solve
        memo.event('same_original_portable_domain_and_first_complete_solver_locations_installed',
            original_main_sha256=hashlib.sha256(source.encode()).hexdigest(),
            executed_main_sha256=hashlib.sha256(executed.encode()).hexdigest(),
            exact_inverse_source_identity=True, additional_model_evaluations=0)
        return module

    loader_owner.load_module = load

    def restore():
        if loader_owner.load_module is not load:
            raise RuntimeError('The one-shot original loader owner changed')
        loader_owner.load_module = original_loader
        memo.pending = None
        memo.event('actual_one_shot_loader_restored',
                   loader_identity_restored=loader_owner.load_module is original_loader,
                   any_unused_result_released=True)

    return memo.record, restore
