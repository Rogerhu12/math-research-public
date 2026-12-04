"""Lossless, process-local cache of fixed material sample arrays.

Only the output of an unchanged ``shell.sample(chart, q, u, side)`` is cached.
There is no displacement, thickness-dependent constitutive tensor, equilibrium,
force, tangent, quadrature weight or convergence decision in a cache member.
The production sample, Field and Basis implementations remain the operators.
Files are disposable runtime work, never accepted numerical source artifacts.
"""
from copy import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import zipfile

import numpy as np

from free_shell_4f20805d import Field
from q151_ritz import Basis, forms


SCHEMA = 'q151-process-local-fixed-sample-cache-v1'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def byte_digest(value):
    """Preserve the original dtype and all bits, including signed zeros."""
    a = np.ascontiguousarray(value)
    require(not a.dtype.hasobject, 'An object array cannot be cached')
    return hashlib.sha256(a.view(np.uint8)).hexdigest()


def array_record(value):
    a = np.asarray(value)
    return dict(dtype=a.dtype.str, shape=list(a.shape), sha256=byte_digest(a))


def byte_planes(value):
    """Reorder bytes only, making equal exponent/sign bytes cheap to compress."""
    a = np.ascontiguousarray(value)
    require(a.dtype.kind in 'biufc', 'Only numeric fixed sample arrays are supported')
    return np.ascontiguousarray(a.view(np.uint8).reshape(a.size, a.itemsize).T)


def from_byte_planes(value, record):
    dtype = np.dtype(record['dtype'])
    size = int(np.prod(record['shape']))
    require(dtype.kind in 'biufc' and value.dtype == np.uint8 and
            value.shape == (dtype.itemsize, size), 'Changed byte-plane layout')
    return np.ascontiguousarray(value.T).view(dtype).reshape(record['shape'])


def json_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def write_numeric_archive(path, arrays):
    """Write lossless byte planes. The caller owns atomic rename and its budget."""
    with zipfile.ZipFile(path, mode='w', compression=zipfile.ZIP_DEFLATED,
                         compresslevel=1, allowZip64=True) as archive:
        for name, value in arrays.items():
            require(name and name.replace('_', '').isalnum(), 'Invalid numeric cache member name')
            require(np.asarray(value).flags.c_contiguous,
                    'Keep the original operator for a non-C-contiguous numeric array')
            with archive.open(name + '.npy', 'w', force_zip64=True) as target:
                np.lib.format.write_array(target, byte_planes(value), allow_pickle=False)


def read_numeric_archive(path, records):
    with np.load(path, allow_pickle=False) as archive:
        require(set(archive.files) == set(records), 'Changed cached member list')
        arrays = {key: from_byte_planes(archive[key], records[key]) for key in archive.files}
    for key, value in arrays.items():
        require(array_record(value) == records[key], 'Changed cached raw array ' + key)
    return arrays


def pack(view):
    """Accept only the existing geometry-only Field and Cartesian Basis layout."""
    require(type(view) is Field and set(vars(view)) == {'grid', 'basis', 'size'},
            'Unsupported sample object; use its original sampler')
    require(type(view.grid) is SimpleNamespace and type(view.basis) is Basis and
            set(vars(view.basis)) == {'m', 'H', 'B', 'shape', 'size', 'extra'},
            'Unsupported sample grid or basis; use its original sampler')
    grid = vars(view.grid)
    require(all(isinstance(a, np.ndarray) and not a.dtype.hasobject for a in grid.values()) and
            {'q', 'u', 'y0'}.issubset(grid), 'Unsupported nonnumeric sample grid')
    b = view.basis
    require(len(b.H) == len(b.B) == 3 and len(b.shape) == 3 and
            int(np.prod(b.shape)) == b.size and view.size == b.size + len(b.extra),
            'Unsupported sample basis dimensions')
    arrays = {f'grid_{name}': a for name, a in grid.items()}
    arrays['basis_m'] = b.m
    for label, seq in (('H', b.H), ('B', b.B), ('extra', b.extra)):
        arrays.update({f'{label}_{i:02d}': value for i, value in enumerate(seq)})
    require(all(np.asarray(a).flags.c_contiguous for a in arrays.values()),
            'A non-C-contiguous sample must keep its original sampler memory layout')
    header = dict(storage='lossless_byte_planes_deflate1',
                  grid_names=sorted(grid), basis_shape=list(b.shape), basis_size=b.size,
                  field_size=view.size, extra_count=len(b.extra),
                  arrays={key: array_record(value) for key, value in arrays.items()})
    return arrays, header


def unpack(arrays, header):
    require(set(arrays) == set(header['arrays']), 'Changed cached array inventory')
    for key, value in arrays.items():
        require(array_record(value) == header['arrays'][key], 'Changed cached array ' + key)
    view = Field()
    view.grid = SimpleNamespace(**{key: arrays['grid_' + key] for key in header['grid_names']})
    # __init__ would regenerate spherical and material samples. All of its
    # numeric fields are instead restored exactly, with the same Basis methods.
    view.basis = b = Basis.__new__(Basis)
    b.m = arrays['basis_m']
    b.H = [arrays[f'H_{i:02d}'] for i in range(3)]
    b.B = [arrays[f'B_{i:02d}'] for i in range(3)]
    b.extra = [arrays[f'extra_{i:02d}'] for i in range(header['extra_count'])]
    b.shape = tuple(header['basis_shape'])
    b.size, view.size = header['basis_size'], header['field_size']
    require(view.grid.y0.shape == (6, len(view.grid.q), len(view.grid.u), 3) and
            all(v.shape == view.grid.y0.shape for v in b.extra), 'Changed cached jet layout')
    return view


class FrozenSampleCache:
    """Read one immutable shell, and fall back to its sampler on I/O failure.

    Context must identify the caller's already qualified fixed dictionary and
    material state. A fresh random directory is created for each attachment;
    cache files from another process or a downloaded artifact are never loaded.
    Every load checks the in-memory signed header and every raw array digest.
    """
    def __init__(self, model, context, audit_path=None, parent=None,
                 max_bytes=12 * 1024**3, reserve_bytes=512 * 1024**2):
        require(isinstance(context, dict) and context and max_bytes > 0 and reserve_bytes >= 0,
                'A qualified caller identity and positive cache budget are required')
        self.model, self.original = model, model.sample
        self.context = json.loads(json.dumps(context, sort_keys=True))
        self.context_sha256 = json_digest(self.context)
        self.guard = self.model_guard()
        self.directory = Path(tempfile.mkdtemp(prefix='q151-fixed-samples-', dir=parent))
        self.audit_path = Path(audit_path) if audit_path is not None else None
        self.max_bytes, self.reserve_bytes = int(max_bytes), int(reserve_bytes)
        self.entries, self.entry_sizes, self.disabled_keys = {}, {}, set()
        self.stats = dict(calls=0, original_sample_calls=0, cache_hits=0, writes=0,
            raw_bytes_written=0, stored_bytes=0, written_array_count=0,
            original_sample_seconds=0., write_seconds=0., read_seconds=0.,
            io_fallbacks=0, layout_fallbacks=0, space_fallbacks=0,
            cache_corruption_fallbacks=0, failures=[])
        self.last_audit = 0.
        self.closed = False
        self.flush()

    def model_guard(self):
        m = self.model
        return (m.size, m.K, m.M, m.h, m.scale, id(m.grid), id(m.basis),
                id(getattr(m, 'parent', None)), id(getattr(m, 'phase_transform', None)),
                id(getattr(m, 'phase_marker_projection', None)))

    def request(self, chart, q, u, side):
        require(chart in ('shoulder', 'cap') and side in (-1, 1), 'Unknown material chart')
        return dict(context_sha256=self.context_sha256, chart=chart, side=int(side),
                    q=array_record(np.asarray(q)), u=array_record(np.asarray(u)))

    def failure(self, kind, key, exc=None):
        self.stats[kind] += 1
        if len(self.stats['failures']) < 20:
            self.stats['failures'].append(dict(kind=kind, sample=key,
                reason=None if exc is None else type(exc).__name__ + ': ' + str(exc)))
        self.disabled_keys.add(key)

    def load(self, path, header):
        require(header['storage'] == 'lossless_byte_planes_deflate1', 'Unknown cache encoding')
        arrays = read_numeric_archive(path, header['arrays'])
        return unpack(arrays, header)

    def write(self, key, arrays, header):
        path = self.directory / (key + '.npz')
        temp = path.with_suffix('.partial')
        try:
            write_numeric_archive(temp, arrays)
            # The complete first read verifies all payload bits before the key
            # becomes eligible for reuse. No equation is evaluated a second time.
            restored = self.load(temp, header)
            require(pack(restored)[1] == {k: v for k, v in header.items() if k != 'request'},
                    'Changed sample after lossless storage')
            del restored
            size = temp.stat().st_size
            if self.stats['stored_bytes'] + size > self.max_bytes:
                self.failure('space_fallbacks', key)
                return
            temp.replace(path)
            self.entries[key] = (path, header)
            self.entry_sizes[key] = size
            self.stats['writes'] += 1
            self.stats['stored_bytes'] += size
            self.stats['raw_bytes_written'] += sum(np.asarray(v).nbytes for v in arrays.values())
            self.stats['written_array_count'] += len(arrays)
        finally:
            if temp.exists():
                temp.unlink()

    def sample(self, owner, chart, q, u, side):
        require(owner is self.model and not self.closed and self.model_guard() == self.guard,
                'A fixed sample cache cannot follow a changed shell or material state')
        request = self.request(chart, q, u, side)
        key = json_digest(request)
        self.stats['calls'] += 1
        if key in self.entries:
            path, header = self.entries[key]
            started = time.monotonic()
            try:
                result = self.load(path, header)
                self.stats['cache_hits'] += 1
                return result
            except (OSError, ValueError, EOFError, zipfile.BadZipFile) as exc:
                self.failure('cache_corruption_fallbacks', key, exc)
                # Only this private cache member may be discarded. The actual
                # source sampler is called below; no cached approximation wins.
                self.entries.pop(key)
                self.stats['stored_bytes'] -= self.entry_sizes.pop(key)
                try:
                    path.unlink()
                except OSError:
                    pass
            finally:
                self.stats['read_seconds'] += time.monotonic() - started
                self.flush()
        started = time.monotonic()
        result = self.original(chart, q, u, side)
        self.stats['original_sample_calls'] += 1
        self.stats['original_sample_seconds'] += time.monotonic() - started
        if key not in self.disabled_keys:
            try:
                arrays, header = pack(result)
            except ValueError as exc:
                self.failure('layout_fallbacks', key, exc)
            else:
                header['request'] = request
                # A conservative raw-size allowance covers transient output.
                needed = sum(np.asarray(v).nbytes for v in arrays.values())
                try:
                    if (shutil.disk_usage(self.directory).free < needed + self.reserve_bytes or
                            self.stats['stored_bytes'] >= self.max_bytes):
                        self.failure('space_fallbacks', key)
                    else:
                        started = time.monotonic()
                        try:
                            self.write(key, arrays, header)
                        finally:
                            self.stats['write_seconds'] += time.monotonic() - started
                except (OSError, ValueError, EOFError, zipfile.BadZipFile) as exc:
                    self.failure('io_fallbacks', key, exc)
        self.flush()
        return result

    def source_blocks(self, quadrature):
        """Use the original source block algebra with cached geometry samples.

        The shell object and its sample method are never changed. In particular,
        copy(shell) keeps its normal class-bound sampler and cannot inherit a
        callable bound to another wall or another geometric scale. This matches
        OriginalSpans.blocks line for line after the one sample retrieval.
        """
        require(quadrature.shell is self.model and quadrature.cached is None,
                'The cache requires its exact owner and the original streamed rule')
        for side in (1, -1):
            for chart in ('shoulder', 'cap'):
                q, w, u, wu = quadrature.rule.integration(chart, side)
                outsign = -side if chart == 'shoulder' else side
                count = max(1, 2048 // len(u))
                for start in range(0, len(q), count):
                    part = slice(start, start + count)
                    view = self.sample(quadrature.shell, chart, q[part], u, side)
                    ref = copy(quadrature.shell.s)
                    ref.a, ref.b, _, jac = forms(view.grid.y0)
                    inv = 1 / jac**2
                    ref.detai, ref.ai = inv, (ref.a[2] * inv, -ref.a[1] * inv, ref.a[0] * inv)
                    ref.weights = jac * w[part, None] * wu[None, :]
                    block = copy(quadrature.shell)
                    block.basis, block.grid, block.s = view.basis, view.grid, ref
                    yield block, jac, outsign

    def report(self):
        manifest = {key: json_digest(header) for key, (_, header) in self.entries.items()}
        return dict(schema=SCHEMA, context=self.context, context_sha256=self.context_sha256,
            implementation_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            cached_sample_count=len(self.entries), sample_manifest_sha256=json_digest(manifest),
            cache_closed=self.closed, stats=json.loads(json.dumps(self.stats)),
            model_coefficients=self.model.size, material_h_mm=self.model.h, scale=self.model.scale,
            old_sample_operator_changed=False, cached_equilibrium_or_force_arrays=0,
            owner_sampler_replaced=False, copied_model_cannot_share_bound_sampler=True,
            full_raw_payload_digest_verified_on_every_load=True,
            restored_cross_process_cache_members=0, numerical_acceptance_gates_changed=False,
            cache_disposable_not_an_official_array_artifact=True)

    def flush(self, force=False):
        if self.audit_path is None or (not force and time.monotonic() - self.last_audit < 30.):
            return
        temp = self.audit_path.with_suffix('.tmp')
        try:
            self.audit_path.parent.mkdir(parents=True, exist_ok=True)
            temp.write_text(json.dumps(self.report(), ensure_ascii=False, indent=2) + '\n')
            os.replace(temp, self.audit_path)
            self.last_audit = time.monotonic()
        except OSError as exc:
            # A diagnostic write cannot disable the original source sampler.
            # The next ordinary flush retries; the solver owns its checkpoints.
            if len(self.stats['failures']) < 20:
                self.stats['failures'].append(dict(kind='audit_write_failure',
                    reason=type(exc).__name__ + ': ' + str(exc)))
        finally:
            try:
                if temp.exists():
                    temp.unlink()
            except OSError:
                pass

    def close(self):
        if not self.closed:
            self.closed = True
            try:
                self.flush(force=True)
            finally:
                shutil.rmtree(self.directory, ignore_errors=True)

