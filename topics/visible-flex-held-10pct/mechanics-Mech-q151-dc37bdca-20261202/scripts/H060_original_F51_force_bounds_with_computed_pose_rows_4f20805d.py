"""Evaluate the original H060 F51 projected residual scale at a movable physical field.

The 108 available original columns are applied directly. The 4,113 missing
M28 columns are bounded with the measured M28 normalization and the natural
metric restricted to its six upper control rows. The two fixed finger
displacements are boundary data. This calculation has no travel components.
"""
from hashlib import sha256
import math

import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh


SUMMARY_SHA = "d3835f8e6703f3e4db3ab60a1b1fd89f6f401de5b96d2726f66a61dbaa1bd36e"
MAP_SHA = "f06e79933f1fca514da5ff01cf6f3e5cc4d41dd4c0761026ddae0ba473ceda0f"
A_SHA = "d071877045664d7197ae115be3936cb402fb1a18504281f9609f854223568376"
H_SHA = "2f45233884373a56529cc5150bdaffd98efe507b2cadf0c52b003c8c00d1a808"
W_SHA = "d90a3a57986e8e3f41cb9fb598c3fcbc465db3bacb07a302bb701ac30f41d42b"
N, M, FULL = 4119, 4113, 4227
U = np.finfo(np.float64).eps / 2.0


def require(ok, message):
    if not ok:
        raise ValueError(message)


def gamma(n):
    value = float(n) * U
    require(value < 1.0, "Invalid rounding dimension")
    return value / (1.0 - value)


def raw(a):
    return sha256(np.ascontiguousarray(a, dtype=np.float64).tobytes()).hexdigest()


def norm2(a):
    return float(np.linalg.norm(a))


def finite_array(a, shape, name):
    a = np.asarray(a, dtype=np.float64)
    require(a.shape == shape and np.isfinite(a).all(), "Invalid " + name)
    return a


class OriginalScale:
    """Read original columns in pressure72, phase12, added F51/24 order.

    A0 and H0 are the independently assembled M28 physical matrices; Z is
    an orthonormal 4119-by-4113 base for the new search coordinates. The
    caller supplies the complete signed M28 summary and the registrations
    of its file and the original nested_tangent source in source_bounds.
    An unsupported original-scale estimate still reports the 108 observed
    projected components for the current physical TOTAL.
    """

    def __init__(self, A0, H0, Z, known108, source_bounds):
        self.known = finite_array(known108, (FULL, 108), "108 original physical columns")
        self.known_abs = np.abs(self.known)
        self.supported = False
        self.reason = None
        self.diagnostics = dict(
            schema="q151-H060-original-M28-and-F51-residual-numerical-bound-v1",
            interpretation="Finite-precision numerical upper estimate; not interval arithmetic.",
            old_base_W_recovered=False,
            current_full_column_sha256=raw(self.known),
            known_allowed_columns=["pressure_72", "phase_12", "F51_added_24"],
            base_physical_rows=[0, N], full_physical_rows=FULL, old_allowed_dimensions=4221,
            new_material_integrations=0,
        )
        try:
            self._prepare(A0, H0, Z, source_bounds)
            self.supported = True
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as error:
            self.reason = type(error).__name__ + ": " + str(error)
            self.diagnostics["unsupported_reason"] = self.reason

    def _prepare(self, A0, H0, Z, sources):
        A0 = finite_array(A0, (6, N), "M28 six control rows")
        H0 = finite_array(H0, (N, N), "M28 natural matrix")
        self.Z = finite_array(Z, (N, M), "new complete null-space basis")
        actual_A, actual_H = raw(A0), raw(H0)
        self.diagnostics["matrix_comparison"] = dict(
            A=dict(shape=[6, N], actual_raw=actual_A, registered_raw=A_SHA, matched=(actual_A == A_SHA)),
            H0=dict(shape=[N, N], actual_raw=actual_H, registered_raw=H_SHA, matched=(actual_H == H_SHA)),
            registered_W_raw=W_SHA, new_Z_raw=raw(self.Z),
        )
        summary = sources["summary"]
        sr, mr = sources["source_ref"], sources["map_ref"]
        require(sr["sha256"] == SUMMARY_SHA and sr["bytes"] == 72515,
                "Different original M28 summary registration")
        require(mr["sha256"] == MAP_SHA and mr["bytes"] == 4773,
                "Different original M24/M28 metric map registration")
        self.diagnostics["sources"] = dict(summary=sr, map=mr)
        identity = summary["target_frame_identity"]
        require(identity == dict(A_sha256=A_SHA, H0_sha256=H_SHA, W_sha256=W_SHA),
                "Different registered M28 frame")
        pose=sources["pose_evidence"]
        require(pose["normalized_row_difference_operator_upper"] is not None,
                "No original normalized pose-row difference estimate available")
        self.row_difference=float(pose["normalized_row_difference_operator_upper"])
        require(actual_H == H_SHA, "Natural 0.6 mm matrix does not match the registered M28 natural metric")
        require(0 <= self.row_difference < 6. and math.isfinite(self.row_difference) and
                pose["original_high_columns_recovered"] == (actual_A == A_SHA) and
                (actual_A != A_SHA or self.row_difference == 0.),
                "Different normalized pose-row uncertainty")
        self.diagnostics["pose_row_difference_operator_upper"]=self.row_difference
        self.diagnostics["old_high_rows_recovered"]=(actual_A==A_SHA)
        inc = summary["inclusion"]
        require((inc["fine_coordinates"], inc["fine_allowed"], inc["old_allowed"],
                 inc["added"], inc["old_columns_retained_exact"]) ==
                (N, M, 3537, 576, True), "Different original nested dimension/order")
        require(inc["old_metric_floor"] == 1.e-10 and inc["new_metric_floor_count"] == 0
                and inc["new_metric_min"] > inc["new_metric_floor"],
                "Different original natural metric scaling")
        cross = float(inc["Koiter_cross_after"])
        self.delta = float(inc["control_residual"])
        require(0 <= cross < 1.e-9 and 0 <= self.delta < 1.e-12,
                "Different original M28 metric/control defects")
        # max(1e-10, lambda_max*1e-13) yields a 1000 upper estimate for
        # the retained block. All new directions were normalized above
        # their floor. The archive reports the actual cross Frobenius norm.
        self.Gamma = 1024.0
        require(1000.0 + cross < self.Gamma, "Insufficient original Gram margin")
        self.diagnostics["original_metric"] = dict(
            retained_block_upper_from_floor=1000.0, new_block_upper=1.0,
            cross_Frobenius=cross, numerical_Gram_upper=self.Gamma,
            measured_normalized_constraint_inf=self.delta,
            restriction_relative=inc["relative_H0_restriction"],
        )
        rownorm = np.linalg.norm(A0, axis=1)
        require(np.all(rownorm > 0), "Zero original constraint row")
        Abar = A0 / rownorm[:, None]
        self.R = np.linalg.solve(Abar @ Abar.T, Abar).T
        self.Rnorm = float(np.linalg.norm(self.R, 2))
        ar = Abar @ self.R
        ar_round = (gamma(N) * norm2(np.abs(Abar) @ np.abs(self.R))
                    + 8 * gamma(6) * float(np.linalg.norm(ar, np.inf)))
        d = float(np.linalg.svd(ar, compute_uv=False)[-1]) - ar_round
        zgram = self.Z.T @ self.Z
        zgram.flat[::M + 1] -= 1.0
        zabs = np.abs(self.Z)
        orth_round = (gamma(N) * float(np.linalg.norm(zabs, 1)) * float(np.linalg.norm(zabs, np.inf))
                      + 2 * U * (float(np.linalg.norm(zgram, np.inf)) + 1.0))
        orth = norm2(zgram) + orth_round
        require(orth < 1.e-6, "New Z does not span an orthonormal full base")
        self.Znorm = math.sqrt(1.0 + orth)
        az = Abar @ self.Z
        az_round = gamma(N) * norm2(np.abs(Abar) @ zabs)
        self.zeta = norm2(az) + az_round
        require(d > self.zeta * self.Rnorm / math.sqrt(1.0 - orth),
                "New [Z,R] coordinate decomposition is numerically singular")
        self.d = d
        H = (H0 + H0.T) / 2.0
        HZ = H @ self.Z
        K0 = self.Z.T @ HZ
        self.K = (K0 + K0.T) / 2.0
        zabs = np.abs(self.Z)
        habs = np.abs(H)
        # Bound the infinity norm of the absolute product without forming
        # a second dense K: |Z|^T |H| |Z| 1.
        envelope = float(np.max(zabs.T @ (habs @ zabs.sum(axis=1))))
        knorm = float(np.linalg.norm(self.K, np.inf))
        assembly = (2 * gamma(N) + gamma(N) ** 2 + 2 * U) * envelope
        # This explicitly recorded numerical eigensolver allowance accompanies
        # the actual smallest eigenpair residual; it is not an interval claim.
        ev, vv = eigh(self.K, subset_by_index=(0, 0), driver="evr")
        eig_residual = norm2(self.K @ vv[:, 0] - ev[0] * vv[:, 0])
        eig_allowance = eig_residual + 8 * gamma(M) * knorm
        self.kerror = float(assembly)
        self.mu = float(ev[0] - assembly - eig_allowance)
        self.diagnostics['base_metric_initial'] = dict(
            smallest_computed_eigenvalue=float(ev[0]), eigenpair_residual=eig_residual,
            eigenvalue_allowance=eig_allowance, assembly_allowance=assembly,
            positive_lower_estimate=self.mu, K_inf=knorm,
            new_Z_constraint_norm=self.zeta, constraint_right_inverse_min_singular=d,
            new_Z_orthogonality_norm_upper=orth)
        require(self.mu > 0 and math.isfinite(self.mu),
                "Base metric has no supported positive numerical lower estimate")
        self.factor = cho_factor(self.K, lower=True, check_finite=False)
        self.absK = np.abs(self.K)
        self.zabs = zabs
        HR = H @ self.R
        L = self.Z.T @ HR
        labserr = (2 * gamma(N) + gamma(N) ** 2 + 2 * U) * (
            zabs.T @ (habs @ np.abs(self.R)))
        S, residual, correction = self._solve(L)
        KS = self.K @ S
        small = (S.T @ KS + KS.T @ S) / 2.0
        smallerr = (2 * gamma(M) * norm2(np.abs(S).T @ (self.absK @ np.abs(S)))
                    + self.kerror * norm2(S) ** 2)
        smallerr += 8 * gamma(6) * float(np.linalg.norm(small, np.inf))
        benergy = math.sqrt(max(0.0, float(np.linalg.eigvalsh(small)[-1]) + smallerr))
        bres = (norm2(residual) + norm2(labserr)
                + norm2(gamma(M) * (self.absK @ np.abs(S)))
                + self.kerror * norm2(S) + 2 * U * (norm2(L) + norm2(KS)))
        self.beta = benergy + bres / math.sqrt(self.mu)
        smallM = self.R.T @ HR
        merr = (2 * gamma(N) + gamma(N) ** 2 + 2 * U) * norm2(
            np.abs(self.R).T @ (habs @ np.abs(self.R)))
        self.mnorm = float(np.linalg.norm(smallM, 2)) + merr
        self.constraint_dot_allowance = 4 * math.sqrt(6.0) * gamma(N)
        # First bound one old base column while accounting for the original
        # rounded Abar@W product and row normalization. This avoids treating
        # the reported control residual as an exact real-arithmetic constraint.
        eta = self.constraint_dot_allowance + self.row_difference
        deff = d - eta * self.Rnorm
        self.diagnostics["constraint_decomposition"]=dict(denominator=deff,
             right_inverse_norm=self.Rnorm,old_to_current_normalized_rows=self.row_difference,
             arithmetic_allowance=self.constraint_dot_allowance)
        require(deff > 0, "Original row uncertainty does not support a bulk residual bound")
        t, aa = self._quadratic_bound(
            math.sqrt(6.0) * self.delta / deff,
            (self.zeta + eta * self.Znorm) / (deff * math.sqrt(self.mu)),
            1.0,
        )
        self.base_t, self.base_a = t, aa
        self.base_euclidean = self.Znorm * t / math.sqrt(self.mu) + self.Rnorm * aa
        self.column_constraint_bound = (math.sqrt(6.0) * self.delta
                                        + eta * self.base_euclidean)
        self.diagnostics["base_metric"] = dict(
            dimension=M, smallest_computed_eigenvalue=float(ev[0]),
            eigenpair_residual=eig_residual, eigenvalue_allowance=eig_allowance,
            assembly_allowance=assembly, positive_lower_estimate=self.mu,
            K_inf=knorm, beta_upper_estimate=self.beta, normal_block_norm=self.mnorm,
            beta_solve_residual_Frobenius=norm2(residual),
            beta_iterative_correction_Frobenius=norm2(correction),
            new_Z_orthogonality_norm_upper=orth, new_Z_constraint_norm=self.zeta,
            Z_Gram_roundoff_allowance=orth_round, AZ_roundoff_allowance=az_round,
            AR_singular_value_allowance=ar_round,
            constraint_right_inverse_min_singular=d,
            original_constraint_roundoff_coefficient=eta,
            original_base_column_euclidean_upper=self.base_euclidean,
            original_base_column_constraint_upper=self.column_constraint_bound,
            original_base_column_K_norm_upper=self.base_t,
        )

    def _solve(self, rhs):
        value = cho_solve(self.factor, rhs, check_finite=False)
        correction = cho_solve(self.factor, rhs - self.K @ value, check_finite=False)
        value = value + correction
        return value, rhs - self.K @ value, correction

    def _quadratic_bound(self, E, b, cnorm):
        # If a<=E+b*T and T^2<=Gamma|c|^2+2 beta*a*T+|M|a^2,
        # this is the positive root. It retains the measured Z constraint leak.
        q = 1.0 - 2.0 * self.beta * b - self.mnorm * b * b
        require(q > 0 and math.isfinite(q), "Unsupported base quadratic denominator")
        linear = 2.0 * (self.beta + self.mnorm * b) * E
        constant = self.Gamma * cnorm * cnorm + self.mnorm * E * E
        T = (linear + math.sqrt(linear * linear + 4.0 * q * constant)) / (2.0 * q)
        return T, E + b * T

    def evaluate(self, physical_total):
        g = finite_array(physical_total, (FULL,), "full physical TOTAL")
        known_actual = self.known.T @ g
        dot_envelope = 2 * gamma(FULL) * (self.known_abs.T @ np.abs(g))
        known = np.abs(known_actual) + dot_envelope
        require(np.isfinite(known).all(), "Nonfinite original 108-column projection")
        groups = dict(base=None, pressure=float(known[:72].max()),
                      phase=float(known[72:84].max()), F51_added=float(known[84:].max()))
        details = dict(known_actual_projection=known_actual.tolist(),
                       known_component_upper=known.tolist(),
                       known_max_dot_allowance=float(dot_envelope.max()))
        if not self.supported:
            return dict(supported=False, original_scale_bound=None, groups=groups,
                        reason=self.reason, details=details, diagnostics=self.diagnostics)
        try:
            g0 = g[:N]
            rhs = self.Z.T @ g0
            solve, residual, correction = self._solve(rhs)
            Ks = self.K @ solve
            energy = float(solve @ Ks)
            energy_error = (2 * gamma(M) * float(np.abs(solve) @ (self.absK @ np.abs(solve)))
                            + self.kerror * norm2(solve) ** 2)
            rhs_error = norm2(gamma(N) * (self.zabs.T @ np.abs(g0)))
            residual_error = (norm2(gamma(M) * (self.absK @ np.abs(solve)))
                              + self.kerror * norm2(solve)
                              + 2 * U * (norm2(rhs) + norm2(Ks)))
            rho = (math.sqrt(max(0.0, energy + energy_error))
                   + (norm2(residual) + rhs_error + residual_error) / math.sqrt(self.mu))
            normal = self.R.T @ g0
            nu = norm2(normal) + gamma(N) * norm2(np.abs(self.R).T @ np.abs(g0))
            ng = norm2(g0)
            base_dot = 2 * gamma(FULL) * self.base_euclidean * ng
            base = self.base_t * rho + self.base_a * nu + base_dot
            groups["base"] = float(base)
            bound = max(base, float(known.max()))
            require(math.isfinite(bound), "Nonfinite original F51 scale estimate")
            details.update(base_dual_K_norm_upper=rho, base_normal_component_upper=nu,
                           solve_residual_l2=norm2(residual),
                           solve_iterative_correction_l2=norm2(correction),
                           solve_rounding_allowance=residual_error,
                           projected_rhs_rounding_allowance=rhs_error)
            return dict(supported=True, original_scale_bound=float(bound), groups=groups,
                        details=details, diagnostics=self.diagnostics)
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as error:
            return dict(supported=False, original_scale_bound=None, groups=groups,
                        reason=type(error).__name__ + ": " + str(error),
                        details=details, diagnostics=self.diagnostics)
