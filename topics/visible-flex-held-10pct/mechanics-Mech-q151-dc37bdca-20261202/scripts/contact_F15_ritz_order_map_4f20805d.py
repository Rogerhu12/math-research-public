"""Adjacent F15 Cartesian Ritz embeddings with the signed older coordinates retained."""
import numpy as np
from scipy.linalg import eigh,lstsq
from contact_F15_nested_ritz_4f20805d import _raw,_relative,embed


def coordinate_indices(old, fine):
    """Physical coefficients are indexed by parity/m, radial harmonic j, then XYZ."""
    radial=(old.K,fine.K) in ((12,16),(16,20),(20,24)) and old.M==fine.M==8
    angular=old.K==fine.K and old.K in (16,20,24) and (old.M,fine.M)==(8,12)
    if not (radial or angular):
        raise ValueError('Expected four radial orders at fixed M8 or four azimuthal harmonics at fixed radial K')
    if old.size!=3*(2*old.M+1)*old.K+15 or fine.size!=3*(2*fine.M+1)*fine.K+15:
        raise ValueError('Wrong old or fine F15 Cartesian chart dimension')
    if (old.enrichment != fine.enrichment or len(old.enrichment) != 15
            or tuple(old.angles) != tuple(fine.angles)):
        raise ValueError('Source-phase or rigid-motion enrichment identity changed')
    index = np.arange(fine.basis.size).reshape(fine.basis.shape)
    angular_count=len(old.basis.m)
    if not np.array_equal(fine.basis.m[:angular_count],old.basis.m):
        raise ValueError('The original real harmonic labels changed')
    kept = np.r_[index[:angular_count,:old.K,:].ravel(), np.arange(fine.basis.size, fine.size)]
    added = (index[:,old.K:,:] if radial else index[angular_count:,:,:]).ravel()
    if not np.array_equal(np.sort(np.r_[kept, added]), np.arange(fine.size)):
        raise ValueError('The inclusion is not a partition of the full fine space')
    return kept, added


def nested_tangent(old, fine, Aold, Wold, Afine, kept, added):
    """Keep every old allowed column and scale only the appended physical directions."""
    angular_extension=(old.K==fine.K and (old.M,fine.M)==(8,12) and len(added)==24*old.K)
    if (Aold.shape != (6,old.size) or Afine.shape != (6,fine.size) or Wold.shape != (old.size,old.size-6)
            or not (len(added) in (12,204) or angular_extension)):
        raise ValueError('Wrong dimensions for the old and fine upper-patch control')
    relative_A = _relative(Afine[:,kept], Aold)
    if relative_A > 1.e-11 or np.linalg.matrix_rank(Aold) != 6:
        raise ValueError('The native six upper control rows do not restrict to the parent')
    old_coordinates = embed(Wold, fine.size, kept)
    scale = np.linalg.norm(Aold, axis=1)
    lifted, _, rank, _ = lstsq(Aold/scale[:,None], Afine[:,added]/scale[:,None], lapack_driver='gelsy')
    if rank != 6:
        raise ValueError('The six constraints cannot be lifted into the old space')
    additions = -embed(lifted, fine.size, kept)
    additions[added] = np.eye(len(added))
    H = fine.reference_stiffness()
    H0 = old.reference_stiffness()
    relative_H = _relative(H[np.ix_(kept,kept)], H0)
    if relative_H > 2.e-9:
        raise ValueError('Natural Koiter metric on the old field changed')
    # A floor affects only the choice and scale of a basis. No column is removed.
    def scaled_eigh(matrix):
        ev, vec = eigh((matrix+matrix.T)*.5)
        floor = max(1.e-10, float(ev[-1])*1.e-13)
        if not np.isfinite(ev).all() or ev[0] < -1.e-9*max(1.,ev[-1]):
            raise ValueError('Indefinite natural Koiter Gram matrix')
        return ev, vec, floor
    off = old_coordinates.T@H@additions
    old_values, Q, floor_old = scaled_eigh(old_coordinates.T@H@old_coordinates)
    additions -= old_coordinates@(Q@((Q.T@off)/np.maximum(old_values, floor_old)[:,None]))
    values, V, floor = scaled_eigh(additions.T@H@additions)
    new_coordinates = (additions@V)/np.sqrt(np.maximum(values, floor))
    tangent = np.column_stack((old_coordinates, new_coordinates))
    error = float(np.max(abs((Afine/np.linalg.norm(Afine,axis=1)[:,None])@tangent)))
    actual_rank = int(np.linalg.matrix_rank(tangent))
    if actual_rank != fine.size-6 or error > 1.e-7 or not np.array_equal(tangent[kept,:Wold.shape[1]], Wold):
        raise ValueError('A physical allowed direction is missing or changes the old controls')
    receipt = dict(old_coordinates=old.size, fine_coordinates=fine.size, old_allowed=Wold.shape[1], fine_allowed=actual_rank, added=len(added),
                   old_columns_retained_exact=True, relative_A_restriction=relative_A, relative_H0_restriction=relative_H,
                   control_residual=error, old_W_sha256=_raw(Wold), fine_W_sha256=_raw(tangent),
                   old_metric_min=float(old_values[0]), old_metric_floor=floor_old,
                   new_metric_min=float(values[0]), new_metric_floor=floor,
                   new_metric_floor_count=int(np.count_nonzero(values<floor)),
                   Koiter_cross_after=float(np.linalg.norm(old_coordinates.T@H@new_coordinates)))
    return tangent, receipt
