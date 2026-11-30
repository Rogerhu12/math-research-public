"""Use the repository's pivoted balanced orthogonal solver on the identical complete collocation matrix."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile

import numpy as np

from reach10_m3_disk_joint import SCRIPTS
sys.path.insert(0,str(SCRIPTS/'resume_20261128'))
from block_qr_v2 import BlockQR
from resume_f9f458c8_stream_qr import DiskQR


def emit(**record):print(json.dumps(record,allow_nan=False),flush=True)


def local(matrix,n,m,k,splu):
    vector=np.cos(np.arange(matrix.shape[0])*.139)
    rhs=matrix@vector
    try:
        ref=splu(matrix).solve(rhs)
        other=BlockQR(matrix,n,m,k).solve(rhs)
    except (RuntimeError,np.linalg.LinAlgError) as err:
        # The small middle interval with the full problem's two outer endpoint rows
        # need not have full rank on its own. It is not the full physical linear system.
        emit(event='nine_sample_rank',value=str(err))
        return
    denom=max(np.max(abs(rhs)),np.finfo(float).tiny)
    a=np.max(abs(matrix@ref-rhs))/denom;b=np.max(abs(matrix@other-rhs))/denom
    emit(event='actual_local_superlu_vs_pivoted_qr',matrix=matrix.shape[0],local_original_SuperLU=a,
        local_QR=b,relative_direction_difference=np.max(abs(other-ref))/max(np.max(abs(ref)),1e-300))
    if max(a,b)>2e-7:raise ArithmeticError('Actual local original matrix solve failed its residual check')


class Rows:
    def __init__(self,A,n,m,k):
        if A.shape!=(n*m+k,)*2:raise ValueError('Wrong full original matrix')
        self.csr=A.tocsr();self.csr.eliminate_zeros();self.shape=A.shape
        self.n,self.m,self.k=n,m,k
        self.hashes={key:hashlib.sha256(np.asarray(getattr(self.csr,key)).view(np.uint8)).hexdigest()
            for key in ('data','indices','indptr')}
    def __getitem__(self,key):return self.csr[key]
    def __matmul__(self,v):return self.csr@v


def full(A,n,m,k,out):
    data=Rows(A,n,m,k);tmp=tempfile.TemporaryDirectory(prefix='balanced-qr-',dir=out)
    emit(event='pivoted_balanced_QR_begin',nodes=m,states=n,parameters=k,original_nonzeros=data.csr.nnz,
        original_CSR_hashes=data.hashes,all_boundary_rows=n+k)
    q=DiskQR(data,Path(tmp.name));q.tmp=tmp
    emit(event='pivoted_balanced_QR_full_factor',matrix_hashes=data.hashes,**q.stats)
    class Checked:
        def solve(self,rhs):
            v=q.solve(rhs)
            e=rhs-data@v
            b=np.max(abs(rhs));a=np.max(abs(v));eps=np.finfo(float).tiny
            relative=np.max(abs(e))/max(b,eps)
            backward=np.max(abs(e))/max(b+q.matrix_inf*a,eps)
            emit(event='original_full_QR_solve_return',relative_to_original_RHS=float(relative),
                normwise_backward=float(backward),**q.stats)
            if not (np.isfinite(relative) and relative<=2e-7 and backward<=2e-12):
                raise ArithmeticError('Full original linearized equations failed their residual checks')
            return v
    return Checked()
