"""Freeze a general reference in the original common cap coordinates.

The nine chosen physical worlds are first averaged in their original
shared material coordinates. A single new reference coordinate equation
is then solved. Pulling back that one metric by that one map preserves
compatibility with the exact hard caps; averaging nine differently
registered cap metrics would not have that property.
"""
from collections import OrderedDict
import hashlib
import json

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import r939_read_the_two_physical_polar_jets_and_all_cartesian_material_derivatives_in_the_same_global_sphere_chart as fields
import r939_recover_a_single_tensor_and_both_true_material_derivatives_from_all_nine_world_two_jets as averaging
import r939_certify_every_time_and_both_poles_of_the_complete_spherical_material_chart_from_its_finite_spline_controls as orientation

green = fields.green
world = fields.world
b = fields.b


class FixedCompatibleReference:
    def __init__(self, experiment):
        self.E = experiment
        self.R = experiment.R
        self.coeff = experiment.start_coeff.copy()
        self.times = experiment.times.copy()
        self.cache = OrderedDict()
        self.queries = 0
        self.cache_hits = 0
        self.maximum_inverse_error = 0.
        self.power = float(experiment.cfg["reference_power"])
        anchors = np.stack([f["world_six_jets"] for f in experiment.saved_current_fields])
        g, dg = averaging.tensor_and_gradient(anchors, self.power, normalize=True)
        M, rhs = experiment.matrix(g)
        c = cho_solve(cho_factor(M, lower=True), rhs)
        self.chart = green.Chart(self.R.reg, c)
        self.chart.constant[:] = 0.
        self.certificate = orientation.certify([self.chart] * 9, self.R.reg,
                                                experiment.cfg["orientation_sectors"])
        if not self.certificate["regular_everywhere"]:
            raise ArithmeticError("The one frozen reference chart is not globally certified")
        self.reference_residual = float(np.linalg.norm(M @ c - rhs))
        np.savez_compressed(experiment.out / "fixed_hard_cap_compatible_reference.npz",
            anchor_physical_coefficients=self.coeff, times=self.times,
            original_shape=self.R.data["shape"], original_reference=self.R.data["reference"],
            reference_chart=c, reference_shift=self.chart.constant,
            reference_core_tensor=g, reference_core_gradient=dg,
            reference_matrix=M, reference_rhs=rhs, source_points=experiment.source_points,
            reference_power=self.power, normalize=True,
            physical_basis=experiment.cfg["physical_basis"])
        self.gradient_checks = []
        self.baseline_maximum_error = None
        self.temperature = None
        self.save_manifest()

    def save_manifest(self):
        record = dict(
            reference_type="one normalized original-material tensor pulled back by its one frozen chart",
            exact_common_cap_metric_is_preserved=True,
            same_zero_post_chart_constants_at_all_times=True,
            original_anchor_worlds=self.E.cfg["selected_input_run"],
            anchor_field_pattern=self.E.cfg["selected_field_pattern"],
            new_reference_two_rhs_forward_solves=1,
            reference_equation_residual=self.reference_residual,
            reference_chart_certificate=self.certificate, reference_power=self.power,
            normalized_power_means=True, target_evaluations=self.queries,
            exact_query_cache_hits=self.cache_hits,
            maximum_target_inverse_error=self.maximum_inverse_error,
            independent_reference_gradient_checks=self.gradient_checks,
            initial_sampled_metric_error=self.baseline_maximum_error,
            fixed_spectral_temperature=self.temperature,
            fixed_exponent_shift=self.E.cfg["exponent_shift"],
            all_other_current_world_forward_fields_are_restored=True)
        (self.E.out / "fixed_reference_manifest.json").write_text(json.dumps(record, indent=2) + "\n")
        return record

    def original_jets(self, t, x, angle):
        x, angle = np.asarray(x), np.asarray(angle)
        s = self.R.cylinder.inverse(x)
        poses, _ = world.f.poses(self.R.z, float(t), s, self.R.p, .018)
        ans = []
        chunk = int(self.E.cfg["reference_chunk"])
        for first in range(0, len(x), chunk):
            sl = slice(first, first + chunk)
            ss, xx, aa = s[sl], x[sl], angle[sl]
            _, r, _, dr, _, _ = b.shape(ss)
            q, v, u, vv, vu, uu = fields.body_at_points(
                self.R.z, float(t), ss, aa, self.R.p, self.R.h,
                self.E.cfg["reference_angular_nodes"])
            O = poses[sl, :3, :3]
            X = (O @ q[..., None])[..., 0] + poses[sl, :3, 3]
            P = O @ np.stack([r[:, None] * v, u], axis=-1)
            xxj = (r * r)[:, None] * vv + (r * dr)[:, None] * v
            xuj = r[:, None] * vu
            two = np.stack([np.stack([xxj, xuj], axis=-1),
                            np.stack([xuj, uu], axis=-1)], axis=-1)
            two = np.einsum("nij,njab->niab", O, two, optimize=True)
            W = np.stack([X, P[..., 0], P[..., 1],
                          two[..., 0, 0], two[..., 0, 1], two[..., 1, 1]])
            W += self.E.basis.jets(self.coeff, float(t), xx, aa)
            ans.append(W)
        return np.concatenate(ans, axis=1)

    def original_tensor(self, x, angle):
        x, angle = np.asarray(x), np.asarray(angle)
        n = len(x)
        g, dg = np.empty((n, 2, 2)), np.empty((n, 2, 2, 2))
        core = abs(x) < self.R.cylinder.end
        if np.any(core):
            jets = np.stack([self.original_jets(t, x[core], angle[core]) for t in self.times])
            g[core], dg[core] = averaging.tensor_and_gradient(jets, self.power, normalize=True)
        if np.any(~core):
            s = self.R.cylinder.inverse(x[~core])
            _, r, _, dr, _, _ = b.shape(s)
            g[~core] = r[:, None, None] ** 2 * np.eye(2)
            dg[~core] = 0.
            dg[~core, :, :, 0] = (2 * r * r * dr)[:, None, None] * np.eye(2)
        return g, dg

    def target(self, U, angle):
        U, angle = np.broadcast_arrays(U, angle)
        shape = U.shape
        pos = np.stack([U.ravel(), angle.ravel()], axis=-1)
        key = hashlib.sha256(pos.tobytes()).hexdigest()
        if key in self.cache:
            self.cache_hits += 1
            G, dG = self.cache.pop(key)
            self.cache[key] = (G, dG)
            return G.reshape(shape + (2, 2)), dG.reshape(shape + (2, 2, 2))
        x, a, inverse_error = self.chart.inverse(pos[:, 0], pos[:, 1])
        self.maximum_inverse_error = max(self.maximum_inverse_error, inverse_error)
        source_g, source_dg = self.original_tensor(x, a)
        _, B, h = self.chart.get(x, a, 2)
        C, C2 = green.inverse_jet(B, h)
        G = C.swapaxes(1, 2) @ source_g @ C
        dG = np.einsum("nijk,nkc,nia,njb->nabc", source_dg, C, C, C, optimize=True)
        dG += np.einsum("nij,niac,njb->nabc", source_g, C2, C, optimize=True)
        dG += np.einsum("nij,nia,njbc->nabc", source_g, C, C2, optimize=True)
        if not np.isfinite(G).all() or not np.isfinite(dG).all():
            raise ArithmeticError("The frozen reference tensor or its derivatives are not finite")
        serial = self.queries
        self.queries += 1
        np.savez_compressed(self.E.out / ("frozen-reference-query-%04d.npz" % serial),
                            coordinates=pos, original_coordinates=np.stack([x, a], axis=-1),
                            tensor=G, gradient=dG, inverse_error=inverse_error,
                            query_sha256=key)
        self.cache[key] = (G, dG)
        while len(self.cache) > int(self.E.cfg["reference_cache_size"]):
            self.cache.popitem(last=False)
        self.save_manifest()
        return G.reshape(shape + (2, 2)), dG.reshape(shape + (2, 2, 2))

    def check_gradient(self):
        ids = np.linspace(0, len(self.E.source_points) - 1, 7, dtype=int)
        pos = self.chart.get(self.E.source_points[ids, 0], self.E.source_points[ids, 1], 0)
        G, dG = self.target(pos[:, 0], pos[:, 1])
        white = np.linalg.inv(np.linalg.cholesky(G))
        for step in self.E.cfg["reference_difference_steps"]:
            for axis in range(2):
                d = np.zeros_like(pos); d[:, axis] = step
                plus = self.target(*(pos + d).T)[0]
                minus = self.target(*(pos - d).T)[0]
                actual = (plus - minus) / (2 * step)
                error = white @ (actual - dG[..., axis]) @ white.swapaxes(1, 2)
                slope = white @ dG[..., axis] @ white.swapaxes(1, 2)
                relative = float(np.max(np.linalg.norm(error, axis=(1, 2))
                    / np.maximum(1., np.linalg.norm(slope, axis=(1, 2)))))
                self.gradient_checks.append(dict(axis=axis, step=step,
                                                   relative_metric_scaled_error=relative))
        self.save_manifest()
        worst = max(v["relative_metric_scaled_error"] for v in self.gradient_checks)
        if worst > self.E.cfg["reference_difference_tolerance"]:
            raise ArithmeticError("The actual frozen-reference derivative failed its coordinate difference: " + str(worst))
        return self.gradient_checks

    def seed_and_choose_temperature(self):
        maximum = 0.
        for it, field in enumerate(self.E.saved_current_fields):
            c = self.R.data["chart"][it]
            pos = self.E.source_points + self.E.B @ c
            B = np.stack([self.E.dx @ c, self.E.du @ c], axis=-1) + np.eye(2)
            records = [(pos, B, field["metric"])]
            for tail in self.E.tail:
                y = tail["points"] + tail["basis"] @ c
                J = np.stack([tail["dx"] @ c, tail["du"] @ c], axis=-1) + np.eye(2)
                records.append((y, J, tail["metric"]))
            for y, J, I in records:
                G, _ = self.target(y[:, 0], y[:, 1])
                inv = np.linalg.inv(J)
                H = inv.swapaxes(1, 2) @ I @ inv
                W = np.linalg.inv(np.linalg.cholesky(G))
                maximum = max(maximum, float(np.max(abs(np.linalg.eigvalsh(W @ H @ W.swapaxes(1, 2)) - 1.))))
        self.baseline_maximum_error = maximum
        self.temperature = self.E.cfg["spectral_focus"] / max(maximum * maximum, 1e-10)
        self.save_manifest()
        return self.temperature
