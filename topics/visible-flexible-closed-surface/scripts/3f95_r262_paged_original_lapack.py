"""Keep the original single-band SciPy DPBTRF/DPBTRS solve on a shared file mapping.

The physical covariance, eight-row assembly batches, prior, original regularized
diagonal, source packets and independent nonlinear observers keep their native
ordering. The solver's C-order copy of a prior band and H1 preconditioner are
unused on the in-place path. Whole-field SHA comparison decides identity.
"""
import argparse
import hashlib
import importlib.util
import json
import mmap
import os
from pathlib import Path
import tempfile
import threading
import time

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded

EXPECTED = {
    '3f95_r262_stream_linear.py': '1cf744f72107396c5d4fc75dccc2632b9349aca5e91a60d569414fc36bc51a8e',
    '3f95_r262_external_training.py': '8c3dafd83b57dd7a523b454c355e7a35979641ed445b948ba0955455af5d836c',
    '3f95_r262_paired_observers.py': '079ded9adfb48f71f6f68f5f6ef267b1077aed93c1765c00a64192af70c12570',
    '2ecf-m12-h2-inplace-direct-lm.py': '771daeed3f56303b87d79323c0d04fdb9627a32c72d1dfa43d739adf9cfb27a1',
}


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def module(scripts, name):
    p = scripts / name
    if digest(p) != EXPECTED[name]:
        raise ValueError('The frozen source changed: ' + name)
    s = importlib.util.spec_from_file_location(p.stem, p)
    obj = importlib.util.module_from_spec(s)
    s.loader.exec_module(obj)
    return obj


class SharedBand:
    def __init__(self, directory):
        self.dir = directory
        self.file = None
        self.data = None
        self.stop = threading.Event()
        self.thread = None
        self.guard_errors = []
        self.release_count = 0

    def allocate(self, shape):
        self.close()
        self.stop.clear()
        self.file = tempfile.TemporaryFile(dir=self.dir)
        # Reserve on real disk before touching mapped pages. A sparse file could
        # otherwise deliver SIGBUS if another job fills the volume later.
        size = int(np.prod(shape)) * np.dtype(float).itemsize
        os.posix_fallocate(self.file.fileno(), 0, size)
        self.data = np.memmap(self.file, mode='r+', shape=shape, dtype=float, order='F')
        self.data._mmap.madvise(mmap.MADV_RANDOM)
        self.thread = threading.Thread(target=self.guard, daemon=True)
        self.thread.start()
        return self.data

    def guard(self):
        try:
            while not self.stop.wait(.20):
                with Path('/proc/self/statm').open() as f:
                    rss = int(f.read().split()[1]) * os.sysconf('SC_PAGE_SIZE')
                if rss > (256 << 20):
                    self.release()
        except Exception as err:
            self.guard_errors.append(repr(err))

    def release(self):
        # MAP_SHARED preserves dirty data. Flush first and request eviction of
        # clean pages afterwards. Neither operation writes floating-point data.
        self.data.flush()
        self.data._mmap.madvise(mmap.MADV_DONTNEED)
        os.posix_fadvise(self.file.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        self.release_count += 1

    def close(self):
        self.stop.set()
        if self.thread is not None:
            self.thread.join()
            self.thread = None
        if self.file is not None:
            self.file.close()
            self.file = None
            self.data = None
        if self.guard_errors:
            raise RuntimeError('File mapping page eviction failed: ' + str(self.guard_errors))


class PhysicalArrays:
    def __init__(self, original, band):
        self.original = original
        self.band = band

    def __getattr__(self, key):
        return getattr(self.original, key)

    def zeros(self, shape, *args, **kwargs):
        if not args and kwargs == {'order': 'F'} and isinstance(shape, tuple) and len(shape) == 2:
            if shape[0] % 6 or shape[0] >= shape[1]:
                raise ValueError('Unexpected physical band shape')
            return self.band.allocate(shape)
        return self.original.zeros(shape, *args, **kwargs)


def scale_in_columns(a, scale, stride=512):
    n = len(scale)
    for lo in range(0, n, stride):
        for d in range(a.shape[0]):
            hi = min(lo + stride, n - d)
            if lo < hi:
                a[d, lo:hi] *= scale[lo + d:hi + d] * scale[lo:hi]


def solve(core, p, bands, lam, gradient):
    started = time.monotonic()
    if not isinstance(p, np.memmap) or not p.flags.f_contiguous or p.dtype != np.float64:
        raise ValueError('Expected one correctly ordered physical band')
    core.add_h2(p, bands, lam)
    diag = p[0].copy()
    if np.any(diag <= 0) or not np.all(np.isfinite(diag)):
        raise ArithmeticError('Nonpositive regularized normal diagonal')
    scale = 1 / np.sqrt(diag)
    scale_in_columns(p, scale)
    factor = cholesky_banded(p, lower=True, overwrite_ab=True, check_finite=False)
    if factor.ctypes.data != p.ctypes.data:
        raise ArithmeticError('A second physical band was allocated')
    rhs = -scale * gradient.ravel()
    direction = scale * cho_solve_banded((factor, True), rhs, check_finite=False)
    stats = dict(lambda_step=float(lam), factorization_seconds=time.monotonic() - started,
                 factor_bytes=factor.nbytes, physical_Gram_band_consumed_inplace=True,
                 factor_shares_original_band_storage=True, minimum_diagonal=float(diag.min()),
                 maximum_diagonal=float(diag.max()))
    return direction.reshape(gradient.shape), factor, scale, stats


def fixture(scripts, spool):
    core = module(scripts, '2ecf-m12-h2-inplace-direct-lm.py')
    seed = np.random.default_rng(913256)
    nb, nc = 79, 9
    n, width = nb * nc, 6 * nc
    H = np.asfortranarray(seed.normal(size=(width, n)) * .0002)
    H[0] += 2
    S = seed.normal(size=(nc, 6, nb)) * .1
    S[:, 0] += 1
    g = seed.normal(size=(nb, nc))
    old = core.factor_solve(np.array(H, order='F'), S, 1e-5, g)
    disk = SharedBand(spool)
    try:
        p = disk.allocate(H.shape)
        if np.any(p):
            raise ArithmeticError('Temporary file did not start at zero')
        p[:] = H
        disk.release()
        new = solve(core, p, S, 1e-5, g)
        disk.release()
        for a, b in zip(old[:3], new[:3]):
            if a.tobytes(order='A') != b.tobytes(order='A'):
                raise ArithmeticError('The original native LAPACK fixture differs')
        print(json.dumps(dict(bitwise=True, degrees=n, half_band=width-1,
                              factor_bytes=old[1].nbytes, releases=disk.release_count)), flush=True)
    finally:
        disk.close()


def main():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument('--scripts', type=Path, required=True)
    p.add_argument('--out', type=Path)
    p.add_argument('--fixture', action='store_true')
    a, rest = p.parse_known_args()
    s = a.scripts.resolve()
    spool = Path(os.environ['R262_PAGED_WORK']).resolve()
    spool.mkdir(parents=True, exist_ok=True)
    if a.fixture:
        return fixture(s, spool)
    if not a.out:
        raise ValueError('The original field output is required')
    stream = module(s, '3f95_r262_stream_linear.py')
    native = module(s, '3f95_r262_external_training.py')
    paired = module(s, '3f95_r262_paired_observers.py')
    orig = stream.bounded_band_check
    disk = SharedBand(spool)
    def external(raw, counters):
        if digest(raw.__file__) != stream.STREAM_SHA:
            raise ValueError('Wrong streaming Jacobian definition')
        raw.observe = native.observatory(raw)
        return native.class_for(raw)
    def attach(core, counters):
        if digest(core.__file__) != EXPECTED['2ecf-m12-h2-inplace-direct-lm.py']:
            raise ValueError('Wrong native normal solver')
        orig(core, counters)
        old = core.load
        def loaded(label, path):
            m = old(label, path)
            if label == 'm12_complete_Gram_assembly_only':
                m.np = PhysicalArrays(m.np, disk)
            if label == 'm12_original_warm_core':
                cls = m.TailQueries
                def init(obj, report, cache):
                    state = paired.mapped_tail(cls, report, cache)
                    obj.__dict__.update(state.__dict__)
                cls.__init__ = init
            return m
        core.load = loaded
        core.factor_solve = lambda H, S, lam, g: solve(core, H, S, lam, g)
        return core
    stream.stream_class = external
    stream.bounded_band_check = attach
    try:
        stream.main()
    finally:
        disk.close()
    row = json.loads(a.out.read_text())
    row['prior_storage_adapter_sha256'] = row['script_sha256']
    row['script_sha256'] = digest(__file__)
    row['paged_native_lapack'] = dict(original_inplace_and_normalized=True,
                                      page_release_count=disk.release_count)
    a.out.write_text(json.dumps(row, indent=2, allow_nan=False) + '\n')
    print(json.dumps(dict(field=row['field_sha256'], releases=disk.release_count)), flush=True)


if __name__ == '__main__':
    main()
