#!/usr/bin/env python3
"""Full balanced block QR of a retained collocation CSR, with restartable pair records.

Numerical operations in each pair and endpoint match block_qr_v2. Each record
contains the complete Householder data and transformed boundary matrix. Disk
reads follow the identical balanced tree on every solve and refinement pass.
"""
import argparse
import hashlib
import json
import mmap
import os
from pathlib import Path
import sys
import warnings

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'

import numpy as np
from scipy.linalg import LinAlgWarning, get_lapack_funcs, lu_factor, lu_solve, qr, solve_triangular
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'resume_20261128'))
from block_qr_v2 import BlockQR


def sha(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def save_record(path, **arrays):
    temp = path.with_suffix('.tmp')
    with temp.open('wb') as stream:
        np.savez(stream, **arrays)
        stream.flush()
        os.fdatasync(stream.fileno())
        os.posix_fadvise(stream.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
    temp.replace(path)


class PagedCSR:
    """Read one bounded row range at a time, including residual diagnostics."""
    def __init__(self, candidate):
        self.candidate = candidate
        manifest = candidate['actual_manifest']
        if sha(Path(candidate['manifest']['path'])) != candidate['manifest']['sha256']:
            raise ValueError('Retained layout checksum mismatch')
        if json.loads(Path(candidate['manifest']['path']).read_text()) != manifest:
            raise ValueError('Retained layout differs from the producer')
        stats = manifest['statistics']
        dims = stats['dimensions']
        self.n, self.m, self.k = (dims[key] for key in ('n', 'nodes', 'parameters'))
        self.shape = (self.n*self.m+self.k,)*2
        self.nnz = stats['post_original_zero_compaction_nnz']
        self.hashes = stats['post_original_zero_compaction_CSR_hashes']
        self.path = Path(candidate['backing_file'])
        if self.path.stat().st_size != manifest['file_bytes'] or stats['original_zero_compactions'] != 1:
            raise ValueError('Retained backing length or pruning receipt mismatch')
        self.backing = np.memmap(self.path, dtype=np.uint8, mode='r')
        arrays = {}
        for row in manifest['arrays']:
            name = row['field']
            count = self.shape[0]+1 if name == 'indptr' else self.nnz
            array = np.ndarray(count, dtype=row['dtype'], buffer=self.backing, offset=row['offset'])
            hasher = hashlib.sha256()
            for begin in range(0, count, 1<<19):
                block = array[begin:begin+(1<<19)]
                if name == 'data' and (not np.all(np.isfinite(block)) or np.any(block == 0)):
                    raise ValueError('Invalid retained post-prune data')
                hasher.update(block)
                self.release()
            if hasher.hexdigest() != self.hashes[name]:
                raise ValueError(f'Retained {name} checksum mismatch')
            arrays[name] = array
        self.csr = csr_matrix((arrays['data'], arrays['indices'], arrays['indptr']),shape=self.shape,copy=False)
        if not all(np.shares_memory(getattr(self.csr,k), v) for k,v in arrays.items()):
            raise ValueError('A full CSR copy would defeat bounded reads')
        self.release()

    def release(self):
        self.backing._mmap.madvise(mmap.MADV_DONTNEED)

    def __getitem__(self, key):
        block = self.csr[key]
        self.release()
        return block

    def __matmul__(self, vector):
        result = np.empty(self.shape[0])
        for start in range(0, len(result), 1024):
            end = min(start+1024, len(result))
            result[start:end] = self[start:end] @ vector
        return result


class DiskQR(BlockQR):
    def __init__(self, matrix, directory):
        self.matrix, self.directory = matrix, directory
        self.n, self.m, self.k = n, m, k = matrix.n, matrix.m, matrix.k
        self.dormqr = get_lapack_funcs('ormqr', dtype=np.float64)
        self.work_sizes, self.levels = {}, []
        self.refinement, self.diagnostic_rows = 2, 1024
        self.stats = dict(solve_calls=0,refinement_steps=0,maximum_componentwise_backward_error=0.,
                          maximum_normwise_backward_error=0., complete_pairs=0, reused_pairs=0)
        directory.mkdir(parents=True, exist_ok=True)
        layout = directory / 'identity.json'
        identity = dict(source=sha(Path(__file__)),reference=sha(HERE/'resume_20261128/block_qr_v2.py'),
                        dimensions=[n,m,k], hashes=matrix.hashes)
        if layout.exists():
            if json.loads(layout.read_text()) != identity:
                raise ValueError('The factor directory belongs to another operator')
        else:
            with layout.open('x') as stream:
                json.dump(identity, stream, indent=2)
        self.build()

    def edge(self, key):
        n, m = self.n, self.m
        left, right, path = key
        if path is None:
            row = self.matrix[left*n:(left+1)*n]
            ix = row.indices
            if not np.all(((ix >= left*n) & (ix < (right+1)*n)) | (ix >= n*m)):
                raise ValueError('Nonlocal interval column')
            return (row[:,left*n:(left+1)*n].toarray(), row[:,right*n:(right+1)*n].toarray(),
                    row[:,n*m:].toarray())
        with np.load(path, allow_pickle=False) as saved:
            bot = saved['bottom']
        return bot[:,:n], bot[:,n:2*n], bot[:,2*n:]

    def build(self):
        n, m, k = self.n, self.m, self.k
        edges = [(i,i+1,None) for i in range(m-1)]
        while len(edges)>1:
            level, next_edges = [], []
            for i in range(0,len(edges)-1,2):
                L, R = edges[i], edges[i+1]
                lo, mid, hi = L[0], L[1], R[1]
                path = self.directory / f'pair-{lo:05d}-{hi:05d}.npz'
                if path.exists():
                    self.stats['reused_pairs'] += 1
                else:
                    a,b,c = self.edge(L)
                    d,e,f = self.edge(R)
                    interior = np.asfortranarray(np.vstack((b,d)))
                    (hh,tau),upper,pivot = qr(interior,mode='raw',pivoting=True,overwrite_a=True,check_finite=False)
                    diag = np.abs(np.diag(upper))
                    if not np.all(np.isfinite(diag)) or np.any(diag == 0):
                        raise RuntimeError(f'Singular interior block at {mid}')
                    boundary = np.zeros((2*n,2*n+k),order='F')
                    boundary[:n,:n],boundary[n:,n:2*n] = a,e
                    boundary[:n,2*n:],boundary[n:,2*n:] = c,f
                    transformed = self._apply(hh,tau,boundary)
                    save_record(path,hh=hh,tau=tau,pivot=pivot,top=transformed[:n].copy(),
                                bottom=transformed[n:].copy())
                level.append((lo,mid,hi,path))
                next_edges.append((lo,hi,path))
                self.stats['complete_pairs'] += 1
            if len(edges)%2:
                level.append(None)
                next_edges.append(edges[-1])
            self.levels.append(level)
            edges = next_edges
        final = self.edge(edges[0])
        ep = self.matrix[(m-1)*n:]
        if not np.all((ep.indices<n) | (ep.indices >= (m-1)*n)):
            raise ValueError('Nonlocal endpoint column')
        endpoint = np.hstack((ep[:,:n].toarray(),ep[:,(m-1)*n:m*n].toarray(),ep[:,m*n:].toarray()))
        reduced = np.vstack((np.hstack(final), endpoint))
        self.row_scale = np.max(np.abs(reduced),axis=1)
        if np.any(self.row_scale == 0):
            raise RuntimeError('Singular reduced row')
        normalized = reduced/self.row_scale[:,None]
        self.col_scale = np.max(np.abs(normalized),axis=0)
        if np.any(self.col_scale == 0):
            raise RuntimeError('Singular reduced column')
        with warnings.catch_warnings():
            warnings.simplefilter('error',LinAlgWarning)
            self.final_factor = lu_factor(normalized/self.col_scale[None,:],check_finite=False)
        self.matrix_inf = self._absolute_row_sum_max()

    def _solve(self,rhs):
        n,m = self.n,self.m
        intervals = [rhs[i*n:(i+1)*n] for i in range(m-1)]
        saved = []
        for level in self.levels:
            next_rhs,top,cursor = [],[],0
            for item in level:
                if item is None:
                    next_rhs.append(intervals[cursor])
                    top.append(None)
                    cursor += 1
                else:
                    with np.load(item[3], allow_pickle=False) as record:
                        pair = np.concatenate(intervals[cursor:cursor+2])[:,None]
                        transformed = self._apply(record['hh'],record['tau'],pair)[:,0]
                    top.append(transformed[:n].copy())
                    next_rhs.append(transformed[n:].copy())
                    cursor += 2
            saved.append(top)
            intervals = next_rhs
        rhs_end = np.r_[intervals[0],rhs[(m-1)*n:]]
        endpoints = lu_solve(self.final_factor,rhs_end/self.row_scale,check_finite=False)/self.col_scale
        states = np.empty((m,n))
        states[0],states[-1],p = endpoints[:n],endpoints[n:2*n],endpoints[2*n:]
        for level,top in zip(reversed(self.levels),reversed(saved)):
            for item,top_rhs in zip(level,top):
                if item is None:
                    continue
                left,mid,right,path = item
                with np.load(path, allow_pickle=False) as r:
                    outer = np.r_[states[left],states[right],p]
                    value = solve_triangular(r['hh'][:n,:],top_rhs-r['top']@outer,
                                             lower=False,check_finite=False)
                    states[mid,r['pivot']] = value
        return np.r_[states.ravel(),p]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('candidate',type=Path)
    p.add_argument('directory',type=Path)
    args = p.parse_args()
    matrix = PagedCSR(json.loads(args.candidate.read_text()))
    factor = DiskQR(matrix,args.directory)
    info = dict(actual_complete_QR_returned=True,candidate=sha(args.candidate),
                nodes=matrix.m,dimension=matrix.shape[0],matrix_inf=factor.matrix_inf,
                final_LU_sha256=hashlib.sha256(factor.final_factor[0].tobytes()).hexdigest(),
                **factor.stats)
    (args.directory/'factor.json').write_text(json.dumps(info,indent=2)+'\n')
    print(json.dumps(info),flush=True)


if __name__ == '__main__':
    main()
