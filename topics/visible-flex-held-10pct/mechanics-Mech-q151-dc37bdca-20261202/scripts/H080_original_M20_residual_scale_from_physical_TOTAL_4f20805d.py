"""Estimate the ORIGINAL M20 residual scale from the same physical gradient.

This is a finite-precision numerical upper estimate, not an interval proof.
No final extended Hessian positivity or extra equilibrium test is introduced.
Only the natural constrained BASE metric is used. Unsupported estimates never
authorize stationarity; the caller may continue optimizing the physical field.
"""
from hashlib import sha256
import math
import numpy as np
from scipy.linalg import cho_factor, cho_solve, eigh

SUMMARY_SHA = "b8977c9266d3b26d3dd5ff612e0e4eaf275a3549ac5808019602097b8d3a9665"
MAP_SHA = "468be7e0ff56e905da8a68d18b9567f7198b8b9d083650b03d556fd7664b47a4"
A_SHA = "2e60a1c55a77b62acff1e46257c33f89f437964fea3900d8733e10c302195d6d"
H_SHA = "748229e48a9c0e6537552689b7c35c2dfa074fc8beed18bbfa16174db9847123"
W_SHA = "d693d40303e98e240ec40e4de35fb43f974145f3c72c828c09ed0d15be38a646"
N, M = 2967, 2961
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


class OriginalResidual:
    """Keep the old residual units although the optimization basis is new.

    physical order: base2967, phase12, pressure36, membrane6, curvature6.
    known24 columns are the actual old phase12/membrane6/curvature6 physical
    columns in that order. pressure_C retains its ORIGINAL M20 coordinates.

    source_bounds has summary (the parsed original complete summary),
    source_ref (its verified bytes/hash/ref registration), and map_ref
    (the verified original map source registration). The caller verifies
    those complete source bytes before construction.
    """

    def __init__(self, A0, H0, Z, pressure_B, pressure_C, known24, source_bounds):
        self.supported = False
        self.reason = None
        self.diagnostics = dict(
            schema="q151-original-M20-residual-numerical-bound-v1",
            interpretation="Finite-precision numerical upper estimate; not a proof.",
            old_W_recovered=False,
            new_physical_integrations=0,
            final_extended_Hessian_positive_required=False,
        )
        try:
            self._prepare(A0, H0, Z, pressure_B, pressure_C, known24, source_bounds)
            self.supported = True
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as exc:
            self.reason = type(exc).__name__ + ": " + str(exc)
            self.diagnostics["unsupported_reason"] = self.reason

    def _prepare(self, A0, H0, Z, pressure_B, pressure_C, known24, sources):
        A0 = finite_array(A0, (6, N), "original A0")
        H0 = finite_array(H0, (N, N), "original H0")
        self.Z = finite_array(Z, (N, M), "new complete null-space basis")
        self.B = finite_array(pressure_B, (36, 36), "original pressure B")
        self.C = finite_array(pressure_C, (M, 36), "original pressure C")
        self.known = finite_array(known24, (3027, 24), "original physical columns")
        require(raw(A0) == A_SHA and raw(H0) == H_SHA,
                "Base matrices differ from the original free M20 matrices")
        summary = sources["summary"]
        sr, mr = sources["source_ref"], sources["map_ref"]
        require(sr["sha256"] == SUMMARY_SHA and sr["bytes"] == 65838,
                "Different original M20 summary registration")
        require(mr["sha256"] == MAP_SHA and mr["bytes"] == 4773,
                "Different original nested metric map registration")
        identity = summary["target_frame_identity"]
        require(identity == dict(A_sha256=A_SHA, H0_sha256=H_SHA, W_sha256=W_SHA),
                "Different original free M20 frame")
        inc = summary["inclusion"]
        require((inc["fine_coordinates"], inc["fine_allowed"], inc["old_allowed"],
                 inc["added"], inc["old_columns_retained_exact"]) ==
                (N, M, 2385, 576, True), "Different nested dimension/order")
        require(inc["old_metric_floor"] == 1.e-10 and
                inc["new_metric_floor_count"] == 0 and
                inc["new_metric_min"] > inc["new_metric_floor"],
                "Original metric scaling no longer supports this bound")
        cross = float(inc["Koiter_cross_after"])
        self.delta = float(inc["control_residual"])
        require(0 <= cross < 1.e-9 and 0 <= self.delta < 1.e-12,
                "Different original metric/control defects")
        # The original floor=max(1e-10, lambda_max*1e-13) bounds the
        # retained old Gram by 1000; the whitened 576-block is at most 1.
        # The recorded cross is a Frobenius norm. 1024 leaves a numerical
        # margin far larger than that cross and the recorded restriction error.
        self.Gamma = 1024.0
        require(1000.0 + cross < self.Gamma, "Insufficient old Gram margin")
        self.diagnostics["sources"] = dict(summary=sr, map=mr)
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
        # the reported 8.9e-16 as an exact real-arithmetic constraint.
        eta = self.constraint_dot_allowance
        deff = d - eta * self.Rnorm
        require(deff > 0, "Unsupported constraint rounding denominator")
        t, aa = self._quadratic_bound(
            math.sqrt(6.0) * self.delta / deff,
            (self.zeta + eta * self.Znorm) / (deff * math.sqrt(self.mu)),
            1.0,
        )
        self.base_t, self.base_a = t, aa
        self.base_euclidean = self.Znorm * t / math.sqrt(self.mu) + self.Rnorm * aa
        self.column_constraint_bound = (math.sqrt(6.0) * self.delta
                                        + eta * self.base_euclidean)
        self.c1 = np.sum(np.abs(self.C), axis=0)
        self.c2 = np.linalg.norm(self.C, axis=0)
        self.pressure_t = np.empty(36)
        self.pressure_a = np.empty(36)
        for j in range(36):
            self.pressure_t[j], self.pressure_a[j] = self._quadratic_bound(
                self.column_constraint_bound * self.c1[j] / d,
                self.zeta / (d * math.sqrt(self.mu)),
                self.c2[j],
            )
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
        self.diagnostics["formulas"] = dict(
            base="T*rho + a*nu plus original/current dot allowances",
            pressure="abs(B_j dot g_pressure) + min(c1_j*base, D(C_j)) + old top product and final dot allowances",
            known24="actual original physical column dot total plus two dot allowances",
            fingers="absolute original travel TOTAL (k=1 N/mm scaling)",
            pressure_rows=[2979, 3015],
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

    def evaluate(self, physical_total, travel_total):
        g = finite_array(physical_total, (3027,), "physical TOTAL")
        gd = finite_array(travel_total, (2,), "travel TOTAL")
        if not self.supported:
            return dict(supported=False, original_scale_bound=None, groups={},
                        reason=self.reason, diagnostics=self.diagnostics)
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
            base_dot = 2 * gamma(N) * self.base_euclidean * ng
            base = self.base_t * rho + self.base_a * nu + base_dot
            combined = (self.pressure_t * rho + self.pressure_a * nu
                        + 2 * gamma(N) * self.c1 * self.base_euclidean * ng)
            base_part = np.minimum(self.c1 * base, combined)
            gp = g[2979:3015]
            low = np.abs(self.B.T @ gp)
            low_round = 2 * gamma(36) * (np.abs(self.B).T @ np.abs(gp))
            # Original top=fl(-W0@C); its multiplication error matters even
            # though the physical base component is represented anew.
            old_top_round = gamma(M) * self.c1 * self.base_euclidean * ng
            full_dot_round = 2 * gamma(N + 36) * (
                self.c1 * self.base_euclidean * ng + np.abs(self.B).T @ np.abs(gp))
            pressure = low + low_round + base_part + old_top_round + full_dot_round
            actual_known = self.known.T @ g
            known = np.abs(actual_known) + 2 * gamma(3027) * (
                np.abs(self.known).T @ np.abs(g))
            fingers = np.abs(gd)
            bound = max(float(base), float(pressure.max()), float(known.max()), float(fingers.max()))
            require(math.isfinite(bound), "Nonfinite original-scale estimate")
            return dict(
                supported=True, original_scale_bound=bound,
                groups=dict(base=float(base), pressure=float(pressure.max()),
                            phase=float(known[:12].max()),
                            membrane=float(known[12:18].max()),
                            curvature=float(known[18:24].max()),
                            fingers=float(fingers.max())),
                details=dict(
                    base_dual_K_norm_upper=rho, base_normal_component_upper=nu,
                    solve_residual_l2=norm2(residual),
                    solve_iterative_correction_l2=norm2(correction),
                    solve_rounding_allowance=residual_error,
                    projected_rhs_rounding_allowance=rhs_error,
                    pressure_component_upper=pressure.tolist(),
                    known_actual_projection=actual_known.tolist(),
                    known_component_upper=known.tolist(),
                    travel_total=gd.tolist(),
                    old_pressure_top_product_allowance=old_top_round.tolist(),
                ),
                diagnostics=self.diagnostics,
            )
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as exc:
            return dict(supported=False, original_scale_bound=None, groups={},
                        reason=type(exc).__name__ + ": " + str(exc),
                        diagnostics=self.diagnostics)
