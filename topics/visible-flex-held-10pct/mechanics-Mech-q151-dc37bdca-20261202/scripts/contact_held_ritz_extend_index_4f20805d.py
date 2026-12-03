"""Index four added Cartesian radial orders while keeping the old F15 material fields."""
import numpy as np


def coordinate_indices(old, fine):
    """Physical coefficients are indexed by parity/m, radial harmonic j, then XYZ."""
    if (old.K,fine.K) not in ((12,16),(16,20),(20,24)) or old.M != 8 or fine.M != old.M:
        raise ValueError('Expected one adjacent four-order extension of the signed M8 F15 chart')
    if old.size!=3*(2*old.M+1)*old.K+15 or fine.size!=3*(2*fine.M+1)*fine.K+15:
        raise ValueError('Wrong old or fine F15 Cartesian chart dimension')
    if (old.enrichment != fine.enrichment or len(old.enrichment) != 15
            or tuple(old.angles) != tuple(fine.angles)):
        raise ValueError('Source-phase or rigid-motion enrichment identity changed')
    index = np.arange(fine.basis.size).reshape(fine.basis.shape)
    kept = np.r_[index[:, :old.K, :].ravel(), np.arange(fine.basis.size, fine.size)]
    added = index[:, old.K:, :].ravel()
    if not np.array_equal(np.sort(np.r_[kept, added]), np.arange(fine.size)):
        raise ValueError('The inclusion is not a partition of the full fine space')
    return kept, added
