"""Couple each physical metric band to a genuine anchor frame's induced tensor.

The two response objects share the same physical coefficient vector.
Their point sets are the current source sites and their inverse-anchor
sites, respectively. Their common physical coordinates coincide.
"""
import numpy as np


def induced_ray_rows(R, indices, rays):
    ids, v = np.asarray(indices, dtype=int), np.asarray(rays)
    if not len(ids):
        return np.empty((0, R.count)), np.empty((0, 2, R.count))
    flat = R.response.reshape(R.dx.shape[1], -1)
    dy = (R.B0[ids] @ flat).reshape(len(ids), 2, R.count)
    dx = (R.dx[ids] @ flat).reshape(len(ids), 2, R.count)
    du = (R.du[ids] @ flat).reshape(len(ids), 2, R.count)
    u = (R.C[ids] @ v[..., None])[..., 0]
    hv = (R.H[ids] @ v[..., None])[..., 0]
    pu = (R.P[ids] @ u[..., None])[..., 0]
    gradient = R.scalar[1, ids] * u[:, 0, None] + R.scalar[2, ids] * u[:, 1, None]
    direct = 2 * np.einsum("t,nb,nc->ntbc",
        R.basis.time_basis(R.time), gradient, pu).reshape(len(ids), R.count)
    map_part = -2 * np.einsum("na,nam->nm", hv,
        dx * u[:, 0, None, None] + du * u[:, 1, None, None])
    return direct + map_part, dy


class ActualFrameReferenceBand:
    def __init__(self, current_response, anchor_response):
        self.current, self.anchor = current_response, anchor_response
        R, A = self.current, self.anchor
        if R.count != A.count or R.points != A.points:
            raise ValueError("The two actual responses do not share physical columns and paired query points")
        self.H, self.G, self.dG, self.white = R.H, R.G, R.dG, R.white
        mismatch = self.white @ (A.H - self.G) @ self.white.swapaxes(1, 2)
        error = float(np.max(np.linalg.norm(mismatch, axis=(1, 2))))
        if error > 3e-8:
            raise ArithmeticError("The reference is not the paired actual anchor tensor: " + str(error))
        self.read = dict(reference_is_actual_anchor_induced_tensor=True,
                         paired_anchor_tensor_scaled_mismatch=error,
                         both_physical_and_coordinate_reference_variations_included=True,
                         one_reference_within_each_candidate=True,
                         reference_changes_between_joint_candidate_designs=True)

    def variations(self, coefficients):
        current = self.current.variations(coefficients)
        anchor = self.anchor.variations(coefficients)
        delta_G = anchor["common_induced_tensor"] + np.einsum(
            "nija,na->nij", self.dG, current["coordinates"] - anchor["coordinates"])
        return dict(common_induced_tensor=current["common_induced_tensor"],
                    common_target_tensor=delta_G, current=current, anchor=anchor)

    def scan(self, coefficients, epsilon, maximum_rows=24, tolerance=1e-9):
        epsilon = float(epsilon)
        if epsilon < 0:
            raise ValueError("The requested full-tensor band must be nonnegative")
        variation = self.variations(coefficients)
        H = self.H + variation["common_induced_tensor"]
        G = self.G + variation["common_target_tensor"]
        out = dict(read=dict(epsilon=epsilon, points=len(H), affine_first_variation_only=True,
                             coupled_actual_anchor_reference=True))
        for kind, value in (("upper", (1 + epsilon) * G - H),
                            ("lower", H - (1 - epsilon) * G)):
            matrix = self.white @ value @ self.white.swapaxes(1, 2)
            eigenvalue, eigenvector = np.linalg.eigh(.5 * (matrix + matrix.swapaxes(1, 2)))
            ids = np.flatnonzero(eigenvalue[:, 0] < -tolerance)
            ids = ids[np.argsort(eigenvalue[ids, 0])[:int(maximum_rows)]]
            rays = (self.white[ids].swapaxes(1, 2) @ eigenvector[ids, :, 0, None])[..., 0]
            out[kind + "_indices"], out[kind + "_rays"] = ids, rays
            out[kind + "_eigenvalues"] = eigenvalue[ids, 0]
            out["read"][kind + "_minimum_eigenvalue"] = float(eigenvalue[:, 0].min())
            out["read"][kind + "_violations"] = int(np.count_nonzero(eigenvalue[:, 0] < -tolerance))
        return out

    def support_rows(self, witnesses):
        base, upper = self.current.support_rows(witnesses)
        extra = []
        epsilon = witnesses["read"]["epsilon"]
        for kind, bound, sign in (("upper", 1 + epsilon, 1.),
                                  ("lower", 1 - epsilon, -1.)):
            ids, v = witnesses[kind + "_indices"], witnesses[kind + "_rays"]
            if not len(ids):
                continue
            dH, dy = induced_ray_rows(self.anchor, ids, v)
            target_gradient = np.einsum("ni,nija,nj->na", v, self.dG[ids], v)
            anchor_transport = np.einsum("na,nam->nm", target_gradient, dy)
            extra.append(-sign * bound * (dH - anchor_transport))
        if not extra:
            return base, upper
        return base + np.vstack(extra), upper
