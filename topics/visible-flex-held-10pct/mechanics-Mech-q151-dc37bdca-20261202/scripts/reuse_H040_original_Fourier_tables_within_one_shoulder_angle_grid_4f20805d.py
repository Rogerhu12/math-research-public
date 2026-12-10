"""Reuse the original Fourier sine and cosine tables for one shoulder angle grid."""
from contextlib import contextmanager
from hashlib import sha256
import inspect
from pathlib import Path
from time import perf_counter_ns
from types import FunctionType, MethodType
from unittest.mock import patch
import weakref


COEFFICIENT_HELPER = '07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64'
GEOMETRY = '56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d'
FOURIER = '85d0974c5be706a100c01eb733c2e7c55cee5b4b1bcdde24701d6a1566478930'


def digest_file(path):
    return sha256(Path(path).read_bytes()).hexdigest()


class PhaseTables:
    """At most four trigonometric arrays belonging to one live original psi."""
    def __init__(self):
        self.psi_ref = None
        self.tables = {}
        self.live_bytes = 0
        self.peak_bytes = 0
        self.hits = 0
        self.misses = 0
        self.bypassed = 0
        self.groups = 0
        self.miss_ns = 0
        self.first = []

    def clear(self):
        self.psi_ref = None
        self.tables.clear()
        self.live_bytes = 0

    def released(self, dead):
        if dead is self.psi_ref:
            self.clear()

    @staticmethod
    def original_value(psi, modes, trig, common):
        if common:
            return trig(psi[0,:,None]*modes)
        return trig(psi[:,:,None]*modes)

    def table(self, psi, modes, trig, common):
        if (psi.ndim != 2 or not 1 <= psi.shape[0] <= 2 or not 1 <= psi.shape[1] <= 64
                or psi.dtype.kind != 'f' or psi.dtype.itemsize != 8
                or modes.ndim != 1 or len(modes) > 149):
            self.bypassed += 1
            return self.original_value(psi, modes, trig, common)
        if self.psi_ref is None or self.psi_ref() is not psi:
            self.clear()
            self.psi_ref = weakref.ref(psi, self.released)
            self.groups += 1
        # The original modes object and ufunc remain alive with their value.
        # The value is a fresh ufunc result and has no reference back to psi.
        key = (id(modes), id(trig), common)
        row = self.tables.get(key)
        if row is not None and row[0] is modes and row[1] is trig:
            self.hits += 1
            return row[2]
        if len(self.tables) >= 4:
            self.bypassed += 1
            return self.original_value(psi, modes, trig, common)
        started = perf_counter_ns()
        value = self.original_value(psi, modes, trig, common)
        self.miss_ns += perf_counter_ns() - started
        self.misses += 1
        self.tables[key] = (modes, trig, value)
        self.live_bytes += value.nbytes
        self.peak_bytes = max(self.peak_bytes, self.live_bytes)
        if len(self.first) < 4:
            self.first.append(dict(psi_shape=list(psi.shape),
                psi_sha256=sha256(psi.tobytes(order='C')).hexdigest(), trig=trig.__name__,
                modes_sha256=sha256(modes.tobytes(order='C')).hexdigest(),
                value_shape=list(value.shape), value_dtype=value.dtype.str,
                value_sha256=sha256(value.tobytes(order='C')).hexdigest()))
        return value

    def summary(self):
        return dict(active=True, geometry_sha256=GEOMETRY, fourier_source_sha256=FOURIER,
                    hits=self.hits, misses=self.misses, bypassed=self.bypassed,
                    psi_groups=self.groups, live_array_bytes=self.live_bytes,
                    peak_array_bytes=self.peak_bytes, original_miss_time_ns=self.miss_ns,
                    first_tables=self.first)


def scoped_shoulder(geometry):
    original = geometry._shoulder
    method = original.__func__
    if (type(geometry).__name__ != 'Q151Geometry' or method.__name__ != '_shoulder'
            or digest_file(inspect.getfile(type(geometry))) != GEOMETRY):
        raise ValueError('Different frozen shoulder method')
    fourier = method.__globals__['_fourier']
    source = inspect.getsource(fourier)
    if (fourier.__module__ != method.__module__ or
            sha256(source.encode()).hexdigest() != FOURIER):
        raise ValueError('Different frozen Fourier evaluation')
    edits = (('trig(psi[0,:,None]*modes)', 'phase_table(psi,modes,trig,True)'),
             ('trig(psi[:,:,None]*modes)', 'phase_table(psi,modes,trig,False)'))
    changed = source
    for before, after in edits:
        if changed.count(before) != 1 or after in changed:
            raise ValueError('Different angular contraction source')
        changed = changed.replace(before, after)
    recovered = changed
    for before, after in reversed(edits):
        recovered = recovered.replace(after, before)
    if recovered != source:
        raise ValueError('Different original Fourier body')
    tables = PhaseTables()
    namespace = dict(fourier.__globals__, phase_table=tables.table)
    exec(compile(changed, inspect.getfile(fourier)+'::original_angle_tables', 'exec'), namespace)
    # Keep the original _shoulder code and all its comprehension code objects.
    # The existing spline cache checks those objects at its actual caller.
    scope = dict(method.__globals__, _fourier=namespace['_fourier'])
    clone = FunctionType(method.__code__, scope, method.__name__, method.__defaults__, method.__closure__)
    clone.__kwdefaults__ = method.__kwdefaults__
    return tables, MethodType(clone, geometry)


@contextmanager
def cache_with_observed_coefficients(coefficients, timer, original_context):
    """Enter in place of the existing coefficient context for this execution."""
    if digest_file(coefficients.__file__) != COEFFICIENT_HELPER:
        with original_context(timer):
            yield
        return
    live = {}
    with original_context(timer):
        previous_attach = timer.Timing.attach
        previous_save = timer.Timing.save

        def save(observation, name, data):
            tables = live.get(observation)
            if tables is not None:
                extra = tables.summary() if isinstance(tables, PhaseTables) else tables
                data = dict(data, shoulder_fourier_tables=extra)
            return previous_save(observation, name, data)

        def attach(observation, stream, folder, common, directory, setup_ns):
            previous_attach(observation, stream, folder, common, directory, setup_ns)
            measured = vars(stream).get('evaluate')
            method = getattr(measured, '__func__', None)
            if (method is None or method.__code__.co_filename != str(Path(coefficients.__file__).resolve())
                    or method.__qualname__ != 'cache_in_observed_uniform_rules.<locals>.attach.<locals>.evaluate'):
                return

            def evaluate(instance, x):
                geometry = getattr(getattr(getattr(instance, 'old', None), '_geom', None), 'source', None)
                try:
                    tables, shoulder = scoped_shoulder(geometry)
                except (AttributeError, KeyError, OSError, TypeError, ValueError) as exc:
                    live[observation] = dict(active=False, reason=type(exc).__name__+': '+str(exc))
                    try:
                        return measured(x)
                    finally:
                        live.pop(observation, None)
                live[observation] = tables
                try:
                    with patch.object(geometry, '_shoulder', shoulder):
                        return measured(x)
                finally:
                    tables.clear()
                    live.pop(observation, None)
            stream.evaluate = MethodType(evaluate, stream)

        with patch.object(timer.Timing, 'attach', attach), patch.object(timer.Timing, 'save', save):
            yield
