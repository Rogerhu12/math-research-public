"""Reuse exact phase-shift arrays from the frozen FreeShell.sample contraction."""
from contextlib import contextmanager
from hashlib import sha256
import inspect
from pathlib import Path
import textwrap
from time import perf_counter_ns
from types import MethodType
from unittest.mock import patch


FREE_SHELL = 'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd'
H040_CHART = '4ef0dde8ec7b6b582e642769c8b9f86a1b90a03870fcc0a994bf22da30174e4d'
EXPRESSION = 'np.exp(1j*frequency[:,None]*(u-a)[None,:])'
MIB = 1024**2


def available_bytes():
    """Conservative available host/cgroup memory, where exposed by Linux."""
    available = []
    try:
        for line in Path('/proc/meminfo').read_text().splitlines():
            if line.startswith('MemAvailable:'):
                available.append(int(line.split()[1])*1024)
                break
    except (OSError, ValueError, IndexError):
        pass
    for limit_file, use_file in (
        ('/sys/fs/cgroup/memory.max', '/sys/fs/cgroup/memory.current'),
        ('/sys/fs/cgroup/memory/memory.limit_in_bytes', '/sys/fs/cgroup/memory/memory.usage_in_bytes'),
    ):
        try:
            cap = int(Path(limit_file).read_text().strip())
            used = int(Path(use_file).read_text().strip())
            if cap > 0 and used >= 0:
                available.append(max(0, cap-used))
        except (OSError, ValueError):
            pass
    return min(available) if available else None


def source_hash(method):
    return sha256(Path(inspect.getfile(method)).read_bytes()).hexdigest()


class PhaseExponentials:
    """One physical worker, at most eleven original complex128 result arrays.

    The byte cap applies to retained ndarray payloads. Keys also hold actual
    angular/frequency inputs. Those are bounded separately by the shape test.
    """
    def __init__(self, max_bytes=176*MIB, reserve_bytes=1024*MIB):
        self.max_bytes = min(max(0, int(max_bytes)), 176*MIB)
        self.reserve_bytes = max(1024*MIB, int(reserve_bytes))
        self.tables = {}
        self.live_bytes = self.peak_bytes = 0
        self.live_key_bytes = self.peak_key_bytes = 0
        self.hits = self.misses = self.bypassed = 0
        self.lookup_ns = self.miss_ns = self.bypass_ns = 0
        self.calls = self.evictions = self.attached = 0
        self.memory_ok = False
        self.remaining_this_sample = 0
        self.minimum_available_bytes = None
        self.first = []
        self.inactive_reason = None

    def clear(self):
        self.tables.clear()
        self.live_bytes = self.live_key_bytes = 0

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.clear()

    def enter_sample(self):
        self.calls += 1
        free = available_bytes()
        if free is not None:
            self.minimum_available_bytes = (free if self.minimum_available_bytes is None
                                            else min(free, self.minimum_available_bytes))
        # Leave room for the original exp temporaries and subsequent contraction.
        self.remaining_this_sample = max(0, free-self.reserve_bytes-64*MIB) if free is not None else 0
        self.memory_ok = free is not None and free >= self.reserve_bytes+64*MIB
        if not self.memory_ok and self.tables:
            self.evictions += 1
            self.clear()

    @staticmethod
    def original(np, frequency, u, a):
        return np.exp(1j*frequency[:,None]*(u-a)[None,:])

    def fallback(self, np, frequency, u, a):
        self.bypassed += 1
        t = perf_counter_ns()
        value = self.original(np, frequency, u, a)
        self.bypass_ns += perf_counter_ns()-t
        return value

    def value(self, np, frequency, u, a):
        if (not self.memory_ok or frequency.ndim != 1 or u.ndim != 1
                or not 0 < len(frequency) <= 256 or not 0 < len(u) <= 4096
                or frequency.dtype != np.float64 or u.dtype != np.float64
                or type(a) is not np.float64 or not np.isfinite(a)):
            return self.fallback(np, frequency, u, a)
        t = perf_counter_ns()
        # Values, shape, dtype, memory order and ufunc are the exact operands.
        # Equality uses every input byte, independently of object identities.
        key = (np.exp, frequency.shape, frequency.dtype.str, frequency.strides, frequency.tobytes(),
               u.shape, u.dtype.str, u.strides, u.tobytes(), a.tobytes())
        found = self.tables.get(key)
        self.lookup_ns += perf_counter_ns()-t
        if found is not None:
            self.hits += 1
            return found
        expected = frequency.size*u.size*16
        if (len(self.tables) >= 11 or self.live_bytes+expected > self.max_bytes
                or expected > self.remaining_this_sample):
            return self.fallback(np, frequency, u, a)
        t = perf_counter_ns()
        value = self.original(np, frequency, u, a)
        self.miss_ns += perf_counter_ns()-t
        self.misses += 1
        if (value.dtype != np.complex128 or value.shape != (frequency.size, u.size)
                or value.nbytes != expected or not value.flags.c_contiguous):
            return value
        value.setflags(write=False)
        self.tables[key] = value
        self.live_bytes += value.nbytes
        self.remaining_this_sample -= value.nbytes
        self.peak_bytes = max(self.peak_bytes, self.live_bytes)
        self.live_key_bytes += len(key[4])+len(key[8])+len(key[9])
        self.peak_key_bytes = max(self.peak_key_bytes, self.live_key_bytes)
        if len(self.first) < 11:
            self.first.append(dict(frequency=sha256(key[4]).hexdigest(), angular=sha256(key[8]).hexdigest(),
                                   angle=a.hex(), shape=list(value.shape), dtype=value.dtype.str,
                                   table_sha256=sha256(memoryview(value).cast('B')).hexdigest()))
        return value

    def summary(self):
        return dict(sample_source=FREE_SHELL, table_bytes_limit=self.max_bytes,
                    memory_reserve_bytes=self.reserve_bytes, attached=self.attached, sample_calls=self.calls,
                    hits=self.hits, original_misses=self.misses, bypassed=self.bypassed,
                    key_lookup_time_ns=self.lookup_ns, original_miss_time_ns=self.miss_ns,
                    original_bypass_time_ns=self.bypass_ns, released_for_memory=self.evictions,
                    minimum_available_bytes=self.minimum_available_bytes, retained_array_bytes=self.live_bytes,
                    peak_retained_array_bytes=self.peak_bytes, peak_retained_key_bytes=self.peak_key_bytes,
                    first_tables=list(self.first), last_inactive_reason=self.inactive_reason)

    def method(self, shell):
        original = shell.sample
        method = original.__func__
        if (method is not type(shell).sample or method.__qualname__ != 'FreeShell.sample'
                or method.__closure__ or source_hash(method) != FREE_SHELL):
            raise ValueError('Different original FreeShell.sample')
        source = textwrap.dedent(inspect.getsource(method))
        before = 'exp = '+EXPRESSION
        after = 'exp = original_phase_exponential(np,frequency,u,a)'
        if (source.count(before) != 1 or after in source or
                source.count("shifted = np.einsum('drkc,ku->druc',raw_spectrum,exp,optimize=True).real") != 1):
            raise ValueError('Different original phase-shift contraction')
        changed = source.replace(before, after)
        if changed.replace(after, before) != source:
            raise ValueError('Different original sample body')
        env = dict(method.__globals__, original_phase_exponential=self.value)
        exec(compile(changed, inspect.getfile(method)+'::original_phase_exponentials', 'exec'), env)
        target = env['sample']
        def sample(instance, chart, q, u, side):
            self.enter_sample()
            return target(instance, chart, q, u, side)
        return MethodType(sample, shell)

    @contextmanager
    def use_original_sample(self, shell):
        try:
            sample = self.method(shell)
        except (AttributeError, KeyError, TypeError, ValueError, OSError) as exc:
            self.inactive_reason = type(exc).__name__+': '+str(exc)
            yield False
            return
        self.attached += 1
        with patch.object(shell, 'sample', sample):
            yield True

    @contextmanager
    def h040_source(self, stream):
        try:
            fine = stream.old
            sample = fine.sample
            method = sample.__func__
            if (sample.__self__ is not fine or method.__qualname__ != 'build.<locals>.arbitrary'
                    or source_hash(method) != H040_CHART):
                raise ValueError('Different measured H040 source sample')
            shell = inspect.getclosurevars(method).nonlocals['old']
        except (AttributeError, KeyError, TypeError, ValueError, OSError) as exc:
            self.inactive_reason = type(exc).__name__+': '+str(exc)
            yield False
            return
        with self.use_original_sample(shell) as enabled:
            yield enabled
