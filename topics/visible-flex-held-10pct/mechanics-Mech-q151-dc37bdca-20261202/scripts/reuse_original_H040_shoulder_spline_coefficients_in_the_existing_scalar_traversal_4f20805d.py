"""Reuse frozen shoulder-spline values within one H040 scalar material traversal."""
from collections import OrderedDict
from contextlib import contextmanager
from hashlib import sha256
import inspect
from pathlib import Path
import sys
from time import perf_counter_ns
from types import MethodType
from unittest.mock import patch


OBSERVER_SHA = '6897298caee8b6c52d9095a31188c390d9026b10a2c26aa6849a88b4f297e32d'
GEOMETRY_SHA = '56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d'
SPLINE_SHA = '8b2a452ff74bb685bf0b264bce1f40d598e47d36f26a3bdc269ecac2b50aac5e'


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


class ShoulderCoefficients:
    """Two radial slices of one original geometry and its current representative."""
    def __init__(self, original, shoulder):
        self.original = original
        self.shoulder = shoulder
        self.groups = OrderedDict()
        self.first_misses = []
        self.hits = 0
        self.misses = 0
        self.bypassed = 0
        self.evictions = 0
        self.original_ns = 0
        self.lookup_ns = 0
        self.value_bytes = 0
        self.peak_value_bytes = 0

    def __getattr__(self, name):
        # _shoulder also reads the representative's native endpoint jet bank.
        return getattr(self.original, name)

    def __call__(self, q, nu=0):
        begin = perf_counter_ns()
        if (sys._getframe(1).f_code not in self.shoulder or type(nu) is not int
                or nu not in (0, 1, 2) or q.ndim != 1 or not 1 <= len(q) <= 2
                or q.dtype.kind != 'f' or q.dtype.itemsize != 8):
            self.bypassed += 1
            return self.original(q, nu)
        key = (q.dtype.str, q.shape, q.tobytes())
        group = self.groups.get(key)
        if group is None:
            if len(self.groups) == 2:
                _, stale = self.groups.popitem(last=False)
                self.evictions += 1
                self.value_bytes -= sum(a.nbytes for a in stale.values())
            group = self.groups[key] = {}
        else:
            self.groups.move_to_end(key)
        if nu in group:
            self.hits += 1
            value = group[nu]
            self.lookup_ns += perf_counter_ns() - begin
            return value
        self.misses += 1
        started = perf_counter_ns()
        self.lookup_ns += started - begin
        # The frozen representative owns interval selection, long-double
        # evaluation and the original shared-jet endpoint substitution.
        value = self.original(q, nu)
        self.original_ns += perf_counter_ns() - started
        if len(self.first_misses) < 3:
            self.first_misses.append(dict(q_dtype=q.dtype.str, q_shape=list(q.shape),
                q_sha256=sha256(key[2]).hexdigest(), derivative=nu,
                value_shape=list(value.shape), value_dtype=value.dtype.str,
                value_sha256=sha256(value.tobytes(order='C')).hexdigest()))
        group[nu] = value
        self.value_bytes += value.nbytes
        self.peak_value_bytes = max(self.peak_value_bytes, self.value_bytes)
        return value

    def stats(self):
        return dict(active=True, geometry_sha256=GEOMETRY_SHA, spline_sha256=SPLINE_SHA,
                    hits=self.hits, misses=self.misses, bypassed=self.bypassed,
                    evicted_radial_slices=self.evictions,
                    original_miss_time_ns=self.original_ns, lookup_time_ns=self.lookup_ns,
                    live_radial_slices=len(self.groups), live_array_bytes=self.value_bytes,
                    peak_array_bytes=self.peak_value_bytes, first_misses=self.first_misses)


def coefficient_cache(stream):
    tiled = getattr(getattr(stream, 'old', None), '_geom', None)
    geometry = getattr(tiled, 'source', None)
    original = getattr(geometry, 'rep', None)
    if type(geometry).__name__ != 'Q151Geometry' or type(original).__name__ != 'SharedJetQuintic':
        return None, 'Original sampled geometry or spline type was unavailable'
    shoulder = getattr(geometry, '_shoulder', None)
    if (shoulder is None or digest(inspect.getfile(type(geometry))) != GEOMETRY_SHA
            or digest(inspect.getfile(type(original))) != SPLINE_SHA):
        return None, 'Original sampled geometry or spline source differed'
    # The frozen method evaluates its three coefficients in a list
    # comprehension. In Python 3.12+ that comprehension may be inlined.
    code = shoulder.__func__.__code__
    callers = {code}
    callers.update(item for item in code.co_consts
                   if type(item) is type(code) and item.co_name == '<listcomp>')
    return (geometry, ShoulderCoefficients(original, callers)), None


@contextmanager
def cache_in_observed_uniform_rules(timer):
    """Enter before the existing passive timing context, around the original run."""
    if digest(timer.__file__) != OBSERVER_SHA:
        print('H040 spline cache inactive: original timing module differs', flush=True)
        yield
        return
    original_attach = timer.Timing.attach
    original_save = timer.Timing.save
    live = {}

    def save(observation, name, data):
        entry = live.get(observation)
        if entry is not None:
            stats = entry.stats() if isinstance(entry, ShoulderCoefficients) else entry
            data = dict(data, shoulder_spline_cache=stats)
        return original_save(observation, name, data)

    def attach(observation, stream, folder, common, directory, setup_ns):
        original_attach(observation, stream, folder, common, directory, setup_ns)
        measured = vars(stream).get('evaluate')
        fn = getattr(measured, '__func__', None)
        if (fn is None or fn.__qualname__ != 'Timing.attach.<locals>.evaluate'
                or fn.__code__.co_filename != original_attach.__code__.co_filename):
            return

        def evaluate(instance, x):
            cache = None
            reason = None
            try:
                cache, reason = coefficient_cache(instance)
            except (OSError, TypeError, AttributeError) as exc:
                reason = type(exc).__name__ + ': ' + str(exc)
            if cache is None:
                live[observation] = dict(active=False, reason=reason)
                try:
                    return measured(x)
                finally:
                    live.pop(observation, None)
            geometry, coefficients = cache
            live[observation] = coefficients
            try:
                with patch.object(geometry, 'rep', coefficients):
                    return measured(x)
            finally:
                live.pop(observation, None)
        stream.evaluate = MethodType(evaluate, stream)

    with patch.object(timer.Timing, 'attach', attach), patch.object(timer.Timing, 'save', save):
        yield
