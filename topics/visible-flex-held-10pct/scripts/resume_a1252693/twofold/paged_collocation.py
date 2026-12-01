"""Store the original Lobatto Jacobian as local row blocks for balanced disk QR."""
import hashlib
import inspect
import json
import os
from pathlib import Path
import resource
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import _bvp
from scipy.sparse import csr_matrix

SCRIPTS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(SCRIPTS), str(SCRIPTS / "resume_20261128/design")]
from direct_csr_collocation import construct
from resume_f9f458c8_stream_qr import DiskQR


class BlockRows:
    def __init__(self, n, m, k, root):
        self.n, self.m, self.k = n, m, k
        self.width = 2*n + k
        self.shape = (n*m+k, n*m+k)
        self.temp = TemporaryDirectory(dir=root)
        self.root = Path(self.temp.name)
        self.files = []

    def build(self, x, h, y, p, mid, fun_jac, bc_jac):
        n, m, k = self.n, self.m, self.k
        boundary = bc_jac(y[:, 0], y[:, -1], p)
        self.end = np.column_stack(boundary)
        hasher = hashlib.sha256()
        self.block = 16
        for first in range(0, m - 1, self.block):
            stop = min(m - 1, first + self.block)
            sl = slice(first, stop)
            nodes = slice(first, stop + 1)
            a, b = fun_jac(x[nodes], y[:, nodes], p)
            c, d = fun_jac(x[sl] + .5*h[sl], mid[:, sl], p)
            if first == 0:
                i, j = _bvp.compute_jac_indices(n, stop-first+1, k)
                reference = _bvp.construct_global_jac(n, stop-first+1, k, i, j, h[sl],
                                                      a, c, b, d.copy(), *boundary)
            mat = construct(n, stop-first+1, k, None, None, h[sl], a, c, b, d, *boundary)
            if first == 0 and (reference != mat).nnz:
                raise ArithmeticError("Coefficient mismatch against the original SciPy Jacobian")
            rows = mat.data.reshape(-1, self.width)[:(stop-first)*n]
            file = self.root / f"original-{first:06d}.npy"
            with file.open("wb") as fp:
                np.save(fp, rows, allow_pickle=False)
                fp.flush()
                os.fdatasync(fp.fileno())
                os.posix_fadvise(fp.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
            hasher.update(rows.tobytes())
            self.files.append(file)
        hasher.update(self.end.tobytes())
        self.hashes = {"dense_original_local_rows": hasher.hexdigest()}
        self.cache = (None, None)
        print("PAGED-ORIGINAL", json.dumps(dict(n=n, m=m, k=k, rows=self.shape[0], **self.hashes)), flush=True)

    def __getitem__(self, key):
        n, m, k, w = self.n, self.m, self.k, self.width
        start, stop, step = key.indices(self.shape[0])
        assert step == 1
        count = stop - start
        values = np.empty((count, w))
        cols = np.empty((count, w), dtype=np.int32)
        terminal = (m-1)*n
        pos = start
        while pos < stop:
            if pos >= terminal:
                values[pos-start:] = self.end[pos-terminal:stop-terminal]
                cols[pos-start:, :n] = np.arange(n)
                cols[pos-start:, n:2*n] = terminal + np.arange(n)
                break
            i = pos // (n*self.block)
            left = i*n*self.block
            right = min(stop, terminal, left+n*self.block)
            if self.cache[0] != i:
                with self.files[i].open("rb") as stream:
                    local = np.load(stream, allow_pickle=False)
                    os.posix_fadvise(stream.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
                self.cache = (i, local)
            values[pos-start:right-start] = self.cache[1][pos-left:right-left]
            intervals = np.arange(pos, right) // n
            cols[pos-start:right-start, :2*n] = n*intervals[:, None] + np.arange(2*n)
            pos = right
        cols[:, 2*n:] = n*m + np.arange(k)
        result = csr_matrix((values.ravel(), cols.ravel(), w*np.arange(count+1, dtype=np.int32)),
                            shape=(count, self.shape[0]))
        result.eliminate_zeros()
        return result

    def __matmul__(self, v):
        result = np.empty(self.shape[0])
        for first in range(0, len(result), 512):
            stop = min(first+512, len(result))
            result[first:stop] = self[first:stop] @ v
        return result


def install(root, record, parent_sha, tolerance, *, one_factor_at_a_time=False):
    import f6curve_domain_newton as domain
    old_prepare, old_factor, old_newton = _bvp.prepare_sys, domain.splu, _bvp.solve_newton
    root = Path(root)
    root.mkdir(exist_ok=True, parents=True)
    previous_temp = None

    def prepare(n, m, k, fun, bc, fun_jac, bc_jac, x, h):
        def residual(y, p):
            return _bvp.collocation_fun(fun, y, p, x, h)

        def jac(y, p, y_middle, f, f_middle, bc0):
            nonlocal previous_temp
            if previous_temp is not None:
                # The domain Newton driver requests a fresh matrix only after its
                # previous factor has completed every directional and merit solve.
                previous_temp.cleanup()
            block = BlockRows(n, m, k, root)
            if one_factor_at_a_time:
                previous_temp = block.temp
            block.build(x, h, y, p, y_middle, fun_jac, bc_jac)
            return block

        return residual, jac

    def checkpoint(n, m, h, col_fun, bc, jac, y, p, B, bvp_tol, bc_tol):
        x = inspect.getclosurevars(col_fun).nonlocals["x"]
        assert np.array_equal(np.diff(x), h)
        temporary = record.with_suffix(".tmp.npz")
        np.savez_compressed(temporary, x=x, y=y, p=p, source=parent_sha, tolerance=tolerance)
        temporary.replace(record)
        print("PAGED-MESH", m, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, flush=True)
        result = old_newton(n, m, h, col_fun, bc, jac, y, p, B, bvp_tol, bc_tol)
        np.savez_compressed(temporary, x=x, y=result[0], p=result[1], source=parent_sha, tolerance=tolerance)
        temporary.replace(record)
        return result

    def factor(block):
        qr = DiskQR(block, block.root / "balanced")

        class Checked:
            def solve(self, rhs):
                v = qr.solve(rhs)
                residual = np.max(abs(rhs - block @ v))
                b = max(np.max(abs(rhs)), np.finfo(float).tiny)
                backward = residual / (b + qr.matrix_inf*np.max(abs(v)))
                print("PAGED-SOLVE", json.dumps(dict(relative=residual/b, backward=backward,
                                                    pairs=qr.stats["complete_pairs"])), flush=True)
                if not (np.isfinite(backward) and residual/b <= 2e-7 and backward <= 2e-12):
                    raise ArithmeticError("Full original collocation backward error")
                return v

        return Checked()

    _bvp.prepare_sys, domain.splu, _bvp.solve_newton = prepare, factor, checkpoint

    def restore():
        _bvp.prepare_sys, domain.splu, _bvp.solve_newton = old_prepare, old_factor, old_newton
        if previous_temp is not None:
            previous_temp.cleanup()

    return restore
