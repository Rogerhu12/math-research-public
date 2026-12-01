"""Assemble all physical contact rows once, including explicitly stored zeros."""
import numpy as np
from scipy.sparse import csr_matrix


def assemble(terms, columns):
    lengths = [row.nnz for row, _ in terms]
    count = sum(lengths)
    dtype = np.int64 if max(count, columns, len(terms)) >= 2**31 else np.int32
    boundaries = np.empty(len(terms) + 1, dtype=dtype)
    boundaries[0] = 0
    np.cumsum(lengths, dtype=dtype, out=boundaries[1:])
    indices = np.empty(count, dtype=dtype)
    values = np.empty(count, dtype=np.float64)
    for i, (row, factor) in enumerate(terms):
        if row.format != 'csr' or row.shape != (1, columns):
            raise ValueError('expected a complete one-row physical contact Jacobian')
        sl = slice(boundaries[i], boundaries[i + 1])
        indices[sl] = row.indices
        np.multiply(row.data, factor, out=values[sl])
    return csr_matrix((values, indices, boundaries), shape=(len(terms), columns), copy=False)


def whiten(jacobian, diagonal):
    """Scale columns directly in CSR while preserving each sparse entry."""
    matrix = jacobian.copy()
    for start in range(0, matrix.nnz, 16384):
        segment = slice(start, start + 16384)
        matrix.data[segment] *= diagonal[matrix.indices[segment]]
    return matrix
