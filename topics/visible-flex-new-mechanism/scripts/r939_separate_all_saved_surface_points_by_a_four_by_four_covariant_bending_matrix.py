"""Dense fixed-block bending supports from the actual Cartesian two-jets.

Array order is X, Xq, Xu, Xqq, Xqu, Xuu, with shape (6, points, 3).
All matrices use the frozen actual base metric and its connection.
Scans are ordinary floating point tests at the supplied points, not cell
or all-time certificates. A failed sufficient matrix does not by itself
establish a failure of the true principal-curvature bound.
"""
import numpy as np


def _six(value):
    value = np.asarray(value, dtype=float)
    if value.ndim != 3 or value.shape[0] != 6 or value.shape[2] != 3:
        raise ValueError("Expected six actual Cartesian jets with shape (6,N,3)")
    if value.shape[1] == 0 or not np.isfinite(value).all():
        raise ValueError("Expected a nonempty finite actual two-jet")
    return value


def _second(W):
    return np.stack((W[3], W[4], W[4], W[5]), axis=1).reshape(-1, 2, 2, 3)


def _sigma(vector):
    z = np.empty(vector.shape[:-1] + (2, 2), dtype=complex)
    z[..., 0, 0] = vector[..., 2]
    z[..., 1, 1] = -vector[..., 2]
    z[..., 0, 1] = vector[..., 0] - 1j * vector[..., 1]
    z[..., 1, 0] = vector[..., 0] + 1j * vector[..., 1]
    return z


def _quadratic(vector, matrix):
    return np.einsum("ni,nij,nj->n", vector.conj(), matrix, vector).real


class DenseCovariantBending:
    def __init__(self, W, radius):
        self.W = _six(W)
        self.radius = float(radius)
        if not np.isfinite(self.radius) or self.radius <= 0:
            raise ValueError("The requested radius must be positive")
        self.P = np.moveaxis(self.W[1:3], 0, -1)
        self.G = self.P.swapaxes(1, 2) @ self.P
        self.white = np.linalg.inv(np.linalg.cholesky(self.G))
        dual = np.linalg.solve(self.G, self.P.swapaxes(1, 2))
        self.gamma = np.einsum("nkc,nijc->nijk", dual, _second(self.W))
        self.count = self.W.shape[1]

    def subset(self, indices):
        indices = np.asarray(indices, dtype=int)
        sub = object.__new__(DenseCovariantBending)
        sub.W = self.W[:, indices]
        sub.radius = self.radius
        sub.P = self.P[indices]
        sub.G = self.G[indices]
        sub.white = self.white[indices]
        sub.gamma = self.gamma[indices]
        sub.count = len(indices)
        return sub

    def matrices(self, Y, increment=False):
        """Return M and the whitened affine lower metric.

        With increment=True, Y is a displacement jet and both returned
        matrices are their affine coefficients, with no base constant.
        """
        Y = _six(Y)
        if Y.shape[1] != self.count:
            raise ValueError("The trial and frozen material labels differ")
        J = np.moveaxis(Y[1:3], 0, -1)
        lower = self.P.swapaxes(1, 2) @ J + J.swapaxes(1, 2) @ self.P
        if not increment:
            lower = lower - self.G
        acceleration = _second(Y) - np.einsum("nijk,nck->nijc", self.gamma, J)
        lower = self.white @ lower @ self.white.swapaxes(1, 2)
        acceleration = np.einsum(
            "nai,nijc,nbj->nabc", self.white, acceleration, self.white)
        blocks = (lower[..., None, None] * np.eye(2)
                  + self.radius * _sigma(acceleration))
        matrix = blocks.transpose(0, 1, 3, 2, 4).reshape(self.count, 4, 4)
        # Symmetrization only removes evaluation roundoff; both tensors
        # in the mathematical definition are symmetric in material indices.
        matrix = .5 * (matrix + matrix.swapaxes(1, 2).conj())
        lower = .5 * (lower + lower.swapaxes(1, 2))
        return matrix, lower

    def scan(self, Y, maximum_rows=32, batch_size=4096,
             tolerance=1.e-9, lower_metric_floor=1.e-8,
             retain_point_values=False):
        """Scan every supplied point; keep at most maximum_rows of each kind.

        Return witnesses as arrays for artifact storage and a separate
        small read dictionary. This function does not print spatial arrays.
        """
        Y = _six(Y)
        if Y.shape[1] != self.count:
            raise ValueError("The whole trial has different material labels")
        maximum_rows = int(maximum_rows)
        batch_size = int(batch_size)
        if maximum_rows < 0 or batch_size < 1:
            raise ValueError("Invalid dense scan batch or row count")
        records = {
            "bending": [np.empty(0, dtype=int), np.empty(0),
                        np.empty((0, 4), dtype=complex)],
            "metric": [np.empty(0, dtype=int), np.empty(0),
                       np.empty((0, 2), dtype=complex)]}
        minimum_bending = np.inf
        minimum_metric = np.inf
        bad_bending = 0
        bad_metric = 0
        all_bending = np.empty(self.count) if retain_point_values else None
        all_metric = np.empty(self.count) if retain_point_values else None

        def offer(kind, indices, values, vectors, threshold):
            if maximum_rows == 0:
                return
            keep = np.flatnonzero(values < threshold)
            if not len(keep):
                return
            keep = keep[np.argsort(values[keep])[:maximum_rows]]
            old_i, old_v, old_z = records[kind]
            new_i = np.r_[old_i, indices[keep]]
            new_v = np.r_[old_v, values[keep]]
            new_z = np.concatenate((old_z, vectors[keep]), axis=0)
            choice = np.argsort(new_v)[:maximum_rows]
            records[kind] = [new_i[choice], new_v[choice], new_z[choice]]

        for start in range(0, self.count, batch_size):
            stop = min(self.count, start + batch_size)
            indices = np.arange(start, stop)
            frozen = self.subset(indices)
            M, L = frozen.matrices(Y[:, start:stop])
            lam, vec = np.linalg.eigh(M)
            mu, tangents = np.linalg.eigh(L)
            low_m = lam[:, 0]
            low_l = mu[:, 0]
            minimum_bending = min(minimum_bending, float(low_m.min()))
            minimum_metric = min(minimum_metric, float(low_l.min()))
            bad_bending += int(np.count_nonzero(low_m < -tolerance))
            bad_metric += int(np.count_nonzero(low_l < lower_metric_floor))
            offer("bending", indices, low_m, vec[:, :, 0], -tolerance)
            offer("metric", indices, low_l, tangents[:, :, 0],
                  lower_metric_floor)
            if retain_point_values:
                all_bending[start:stop] = low_m
                all_metric[start:stop] = low_l

        result = {
            "read": dict(
                points=self.count, radius=self.radius,
                minimum_bending_eigenvalue=minimum_bending,
                minimum_affine_metric_eigenvalue=minimum_metric,
                bending_violations=bad_bending, metric_violations=bad_metric,
                retained_bending_rows=len(records["bending"][0]),
                retained_metric_rows=len(records["metric"][0]),
                tolerance=float(tolerance),
                lower_metric_floor=float(lower_metric_floor),
                finite_points_only=True,
                ordinary_floating_point_not_directed=True,
                sufficient_test_not_necessary_away_from_base=True),
            "bending_indices": records["bending"][0],
            "bending_values": records["bending"][1],
            "bending_vectors": records["bending"][2],
            "metric_indices": records["metric"][0],
            "metric_values": records["metric"][1],
            "metric_vectors": records["metric"][2]}
        if retain_point_values:
            result["all_bending_eigenvalues"] = all_bending
            result["all_metric_eigenvalues"] = all_metric
        return result

    def support_rows(self, witnesses, column_count, column,
                     lower_metric_floor=None):
        """Return C,b for C*a <= b using exact physical displacement columns.

        column(m, indices) must return the full six Cartesian jets of V_m
        at precisely those labels, including derivatives of any moving
        normal. The coefficients are absolute increments about self.W.
        No whitening or coefficient scaling is silently applied to them.
        """
        column_count = int(column_count)
        if lower_metric_floor is None:
            lower_metric_floor = witnesses["read"]["lower_metric_floor"]
        groups = []
        for kind, floor in (("bending", 0.), ("metric", lower_metric_floor)):
            ids = np.asarray(witnesses[kind + "_indices"], dtype=int)
            if not len(ids):
                continue
            vectors = np.asarray(witnesses[kind + "_vectors"])
            frozen = self.subset(ids)
            M0, L0 = frozen.matrices(frozen.W)
            baseline = M0 if kind == "bending" else L0
            upper = _quadratic(vectors, baseline) - float(floor)
            C = np.empty((len(ids), column_count))
            for m in range(column_count):
                dM, dL = frozen.matrices(column(m, ids), increment=True)
                C[:, m] = -_quadratic(
                    vectors, dM if kind == "bending" else dL)
            groups.append((C, upper, dict(kind=kind, indices=ids)))
        if not groups:
            return (np.empty((0, column_count)), np.empty(0), [])
        return (np.vstack([g[0] for g in groups]),
                np.concatenate([g[1] for g in groups]),
                [g[2] for g in groups])
