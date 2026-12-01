"""Regularize and equilibrate native normal bands by consecutive file columns."""
import time

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded


def equilibrate(band,h2,regularization,step=256):
    width,n=band.shape
    nc,derivatives,nr=h2.shape
    if n!=nr*nc or derivatives!=6 or width!=min(6*nc,n):
        raise ValueError('Unexpected native H2 band representation')
    diag=np.empty(n)
    for lo in range(0,n,step):
        hi=min(lo+step,n)
        columns=np.arange(lo,hi)
        # Every scalar diagonal receives the zeroth radial diagonal exactly once.
        diag[lo:hi]=band[0,lo:hi]+regularization*h2[columns%nc,0,columns//nc]
    if not np.isfinite(diag).all() or np.any(diag<=0):
        raise ArithmeticError('Nonpositive regularized normal diagonal')
    scale=1/np.sqrt(diag)
    offsets=np.arange(width)[:,None]
    for lo in range(0,n,step):
        hi=min(lo+step,n)
        columns=np.arange(lo,hi)
        tile=np.array(band[:,lo:hi],order='F',copy=True)
        for d in range(min(5,nr-1)+1):
            support=(nr-d)*nc
            count=max(0,min(hi,support)-lo)
            if count:
                c=columns[:count]
                tile[d*nc,:count]+=regularization*h2[c%nc,d,c//nc]
        row=offsets+columns
        valid=row<n
        weight=scale[np.minimum(row,n-1)]*scale[columns]
        np.multiply(tile,weight,out=tile,where=valid)
        band[:,lo:hi]=tile
    return scale,diag


def solve(core,band,h2,regularization,gradient):
    start=time.monotonic()
    if not isinstance(band,np.memmap) or not band.flags.f_contiguous or band.dtype!=np.float64:
        raise ValueError('A single actual Fortran band is required')
    scale,diag=equilibrate(band,h2,regularization)
    factor=cholesky_banded(band,lower=True,overwrite_ab=True,check_finite=False)
    if factor.ctypes.data!=band.ctypes.data:
        raise ArithmeticError('Native Cholesky allocated a second physical band')
    direction=scale*cho_solve_banded((factor,True),-scale*gradient.ravel(),check_finite=False)
    return direction.reshape(gradient.shape),factor,scale,dict(lambda_step=float(regularization),
        factorization_seconds=time.monotonic()-start,factor_bytes=factor.nbytes,
        physical_Gram_band_consumed_inplace=True,factor_shares_original_band_storage=True,
        minimum_diagonal=float(diag.min()),maximum_diagonal=float(diag.max()),
        regularized_and_equilibrated_disjoint_file_columns=True)
