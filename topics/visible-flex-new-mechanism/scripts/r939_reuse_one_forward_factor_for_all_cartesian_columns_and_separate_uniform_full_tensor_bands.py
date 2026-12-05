"""Full finite-Galerkin metric responses and fixed-ray uniform tensor cuts.

The retained actual forward matrix is factored once. The same factor is
applied to every new physical column. Spectral support vectors are frozen
when forming a row, so repeated eigenvalues never require differentiating
an eigenvector. These are affine first-variation gates, not finite-shape
or continuum certificates.
"""
import numpy as np
from scipy.linalg import cho_factor, cho_solve


class CompleteMetricResponse:
    def __init__(self, W, point, matrix, basis_zero, basis_x, basis_u, weights,
                 cartesian_basis, time, scalar_jets, factor=None, chunk=32):
        self.W = np.asarray(W)
        self.point = point
        self.P = np.moveaxis(self.W[1:3], 0, -1)
        self.B0, self.dx, self.du = map(np.asarray, (basis_zero, basis_x, basis_u))
        self.weights = np.asarray(weights)
        self.basis = cartesian_basis
        self.time = float(time)
        self.scalar = np.asarray(scalar_jets)
        self.count = cartesian_basis.count
        self.points = len(self.P)
        self.matrix = np.asarray(matrix)
        factor = factor if factor is not None else cho_factor(self.matrix, lower=True)
        self.C = point["inverse_map_gradient"]
        self.H = self.C.swapaxes(1, 2) @ point["metric"] @ self.C
        self.G = np.asarray(point["target_tensor"])
        self.dG = np.asarray(point["target_tensor_gradient"])
        self.white = np.linalg.inv(np.linalg.cholesky(self.G))
        self.response = np.empty((self.dx.shape[1], 2, self.count))
        self.loads = np.empty_like(self.response)
        inv = point["inverse_metric"]
        A = point["conductivity"]
        d = point["physical_area"]
        coordinate_gradient = point["map_gradient"].swapaxes(1, 2)
        maximum_residual = 0.
        blocks = 0
        for start in range(0, self.count, int(chunk)):
            columns = np.arange(start, min(self.count, start + int(chunk)))
            q = self.physical_first(columns)
            half = np.einsum("nci,ncjm->nijm", self.P, q, optimize=True)
            dI = half + half.swapaxes(1, 2)
            trace = np.einsum("nij,njim->nm", inv, dI)
            dA = (.5 * A[..., None] * trace[:, None, None, :]
                  - d[:, None, None, None] * np.einsum(
                      "nik,nklm,nlj->nijm", inv, dI, inv, optimize=True))
            source = np.einsum("nijm,nja->niam", dA, coordinate_gradient, optimize=True)
            rhs = -(self.dx.T @ (self.weights[:, None] * source[:, 0].reshape(self.points, -1))
                    + self.du.T @ (self.weights[:, None] * source[:, 1].reshape(self.points, -1)))
            response = cho_solve(factor, rhs)
            residual = float(np.linalg.norm(self.matrix @ response - rhs)) / max(1., float(np.linalg.norm(rhs)))
            maximum_residual = max(maximum_residual, residual)
            self.response[:, :, columns] = response.reshape(self.dx.shape[1], 2, len(columns))
            self.loads[:, :, columns] = rhs.reshape(self.dx.shape[1], 2, len(columns))
            blocks += 1
        self.read = dict(
            new_physical_columns=self.count, scalar_coordinate_right_sides=2 * self.count,
            forward_factor_reused=True, response_batches=blocks,
            maximum_relative_linear_response_residual=maximum_residual,
            fixed_common_tensor=True, fixed_post_chart_constants=True,
            support_rays_do_not_differentiate_eigenvectors=True)
        if maximum_residual > 2e-8:
            raise ArithmeticError("The actual coordinate response failed its retained operator")

    def physical_first(self, columns, indices=None):
        indices = np.arange(self.points) if indices is None else np.asarray(indices, dtype=int)
        out = np.zeros((len(indices), 3, 2, len(columns)))
        times = self.basis.time_basis(self.time)
        size = self.basis.scalar_count
        for j, m in enumerate(columns):
            ti, rem = divmod(int(m), 3 * size)
            scalar, axis = divmod(rem, 3)
            out[:, axis, 0, j] = times[ti] * self.scalar[1, indices, scalar]
            out[:, axis, 1, j] = times[ti] * self.scalar[2, indices, scalar]
        return out

    def variations(self, coefficients):
        a = np.asarray(coefficients, dtype=float)
        if a.shape != (self.count,):
            raise ValueError("The metric response uses a different Cartesian coefficient space")
        delta = self.basis.jets(a, self.time, scalars=self.scalar)
        q = np.moveaxis(delta[1:3], 0, -1)
        dI = self.P.swapaxes(1, 2) @ q + q.swapaxes(1, 2) @ self.P
        dc = np.einsum("iam,m->ia", self.response, a)
        dy = self.B0 @ dc
        dB = np.stack([self.dx @ dc, self.du @ dc], axis=-1)
        Z = dB @ self.C
        dH = self.C.swapaxes(1, 2) @ dI @ self.C - Z.swapaxes(1, 2) @ self.H - self.H @ Z
        dG = np.einsum("nija,na->nij", self.dG, dy)
        return dict(chart_coefficients=dc, coordinates=dy, map_gradient=dB,
                    physical_metric=dI, common_induced_tensor=dH, common_target_tensor=dG)

    def scan(self, coefficients, epsilon, maximum_rows=24, tolerance=1e-9):
        epsilon = float(epsilon)
        if epsilon < 0:
            raise ValueError("The proposed uniform metric tolerance must be nonnegative")
        v = self.variations(coefficients)
        H, G = self.H + v["common_induced_tensor"], self.G + v["common_target_tensor"]
        result = dict(read=dict(epsilon=epsilon, points=self.points,
                                 affine_first_variation_only=True))
        for kind, value in (("upper", (1 + epsilon) * G - H),
                            ("lower", H - (1 - epsilon) * G)):
            matrix = self.white @ value @ self.white.swapaxes(1, 2)
            matrix = .5 * (matrix + matrix.swapaxes(1, 2))
            eigenvalue, eigenvector = np.linalg.eigh(matrix)
            indices = np.flatnonzero(eigenvalue[:, 0] < -tolerance)
            indices = indices[np.argsort(eigenvalue[indices, 0])[:int(maximum_rows)]]
            # Pull each fixed Euclidean ray back to a G-orthonormal common-coordinate ray.
            rays = (self.white[indices].swapaxes(1, 2) @ eigenvector[indices, :, 0, None])[..., 0]
            result[kind + "_indices"] = indices
            result[kind + "_rays"] = rays
            result[kind + "_eigenvalues"] = eigenvalue[indices, 0]
            result["read"][kind + "_minimum_eigenvalue"] = float(eigenvalue[:, 0].min())
            result["read"][kind + "_violations"] = int(np.count_nonzero(eigenvalue[:, 0] < -tolerance))
        return result

    def support_rows(self, witnesses):
        epsilon = witnesses["read"]["epsilon"]
        parts = []
        flat_response = self.response.reshape(self.dx.shape[1], -1)
        for kind, bound, sign in (("upper", 1 + epsilon, 1.),
                                  ("lower", 1 - epsilon, -1.)):
            ids = witnesses[kind + "_indices"]
            if not len(ids):
                continue
            v = witnesses[kind + "_rays"]
            u = (self.C[ids] @ v[..., None])[..., 0]
            hv = (self.H[ids] @ v[..., None])[..., 0]
            pu = (self.P[ids] @ u[..., None])[..., 0]
            dy = (self.B0[ids] @ flat_response).reshape(len(ids), 2, self.count)
            dx = (self.dx[ids] @ flat_response).reshape(len(ids), 2, self.count)
            du = (self.du[ids] @ flat_response).reshape(len(ids), 2, self.count)
            angular_gradient = (self.scalar[1, ids] * u[:, 0, None]
                                + self.scalar[2, ids] * u[:, 1, None])
            direct = 2 * np.einsum("t,nb,nc->ntbc",
                    self.basis.time_basis(self.time), angular_gradient, pu).reshape(len(ids), self.count)
            map_term = -2 * np.einsum("na,nam->nm", hv,
                            dx * u[:, 0, None, None] + du * u[:, 1, None, None])
            reference_slope = np.einsum("ni,nija,nj->na", v, self.dG[ids], v)
            reference_term = -bound * np.einsum("na,nam->nm", reference_slope, dy)
            base_h = np.einsum("ni,nij,nj->n", v, self.H[ids], v)
            base_g = np.einsum("ni,nij,nj->n", v, self.G[ids], v)
            parts.append((sign * (direct + map_term + reference_term),
                          sign * (bound * base_g - base_h)))
        if not parts:
            return np.empty((0, self.count)), np.empty(0)
        return np.vstack([v[0] for v in parts]), np.concatenate([v[1] for v in parts])

    def on_other_points(self, world_six_jets, point, basis_zero, basis_x, basis_u, scalar_jets):
        """Reuse the same global coordinate response on a second point set.

        In particular both infinite-tail quadratures have zero compact
        physical changes, but nonzero harmonic coordinate responses.
        No additional coordinate equation or column system is solved.
        """
        out = object.__new__(type(self))
        out.W, out.point = np.asarray(world_six_jets), point
        out.P = np.moveaxis(out.W[1:3], 0, -1)
        out.B0, out.dx, out.du = map(np.asarray, (basis_zero, basis_x, basis_u))
        out.basis, out.time = self.basis, self.time
        out.scalar = np.asarray(scalar_jets)
        out.count, out.points = self.count, len(out.P)
        out.C = point["inverse_map_gradient"]
        out.H = out.C.swapaxes(1, 2) @ point["metric"] @ out.C
        out.G = np.asarray(point["target_tensor"])
        out.dG = np.asarray(point["target_tensor_gradient"])
        out.white = np.linalg.inv(np.linalg.cholesky(out.G))
        out.response, out.loads = self.response, self.loads
        out.matrix, out.weights = self.matrix, None
        out.read = dict(self.read, additional_right_sides=0, response_reused_on_new_points=True)
        return out
