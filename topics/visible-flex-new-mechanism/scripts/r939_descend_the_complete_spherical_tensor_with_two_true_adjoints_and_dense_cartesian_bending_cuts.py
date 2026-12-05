"""New full-tensor adjoints and true Cartesian steps on the archived moving sphere.

The archived final physical world is restored once. Its final chart
residual is measured before any new solve. Every new forward/adjoint
field, physical trial and finite-curvature master has a unique name.
Both infinite polar ends enter the objective and the adjoint loads.
"""
import contextlib
import hashlib
import io
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor, cho_solve

import r939_recover_the_registered_sphere_world_tangents_and_common_scale_for_the_full_tensor_shape_adjoint as recovery
import r939_form_two_whole_sphere_scale_adjoint_loads_and_their_actual_cartesian_shape_stress as adj
import r939_separate_all_saved_surface_points_by_a_four_by_four_covariant_bending_matrix as bend
import r939_make_compact_c2_cartesian_sphere_changes_and_read_their_true_second_jets as cart
import r939_solve_the_actual_shape_quadratic_by_whitening_and_checked_nonnegative_projection as qp
import r939_certify_every_time_and_both_poles_of_the_complete_spherical_material_chart_from_its_finite_spline_controls as orientation

green = recovery.green
physical = recovery.physical
world = recovery.world
b = recovery.b


def plain(v):
    if isinstance(v, np.ndarray):
        return v.tolist()
    if isinstance(v, np.generic):
        return v.item()
    if isinstance(v, dict):
        return {k: plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [plain(x) for x in v]
    return v


def emit(marker, record):
    print(marker, json.dumps(plain(record), allow_nan=False), flush=True)


class Experiment:
    def __init__(self, cfg, out):
        self.cfg, self.out = cfg, Path(out)
        self.out.mkdir(exist_ok=True, parents=True)
        self.start = time.perf_counter_ns()
        self.source = Path(cfg.get("restore_directory", "previous"))
        self.R = recovery.Recovery(self.source, cfg)
        self.ops = self.R.operators
        self.times = np.asarray(self.R.times)
        if len(self.times) != 9 or np.max(abs(self.times - np.linspace(0, 1, 9))) > 1e-13:
            raise ValueError("The all-time chart certificate expects the registered nine times")
        self.tw = np.ones(9) / 8
        self.tw[[0, -1]] *= .5
        self.B = self.R.B0
        self.dx = self.ops["basis_x"]
        self.du = self.ops["basis_u"]
        self.weights = self.ops["weights"]
        self.edge = self.ops["edge_energy"]
        self.source_points = np.stack([self.R.X.ravel(), self.R.U.ravel()], axis=-1)
        self.basis = cart.CartesianBasis(self.R.cylinder.end, *cfg["physical_basis"])
        self.scalars = self.basis.six_scalars(self.R.X, self.R.U)
        self.base = []
        self.restore_reads = []
        self.start_coeff = np.zeros(self.basis.count)
        self.saved_current_fields = []
        self.archived_matrices = self.ops["complete_matrix"]
        selected = cfg.get("selected_field_directory")
        if selected:
            selected = Path(selected)
            definition = np.load(selected / "final_cartesian_world_and_two_global_charts.npz")
            self.start_coeff = definition["physical_coefficients"].copy()
            if self.start_coeff.shape != (self.basis.count,):
                raise ValueError("The retained physical basis changed")
            original_data = self.R.data
            self.R.data = {key: original_data[key].copy() for key in original_data.files}
            self.R.data["chart"] = definition["charts"].copy()
            self.R.data["shift"] = definition["shifts"].copy()
            if cfg.get("canonical_zero_shifts", False):
                self.R.data["shift"][:] = 0.
            for it, t in enumerate(self.times):
                name = cfg["selected_field_pattern"].format(it=it)
                saved = np.load(selected / name)
                field = {key: saved[key].copy() for key in saved.files}
                W = field["world_six_jets"]
                P = np.moveaxis(W[1:3], 0, -1)
                gap = float(np.max(abs(P.swapaxes(1, 2) @ P - field["metric"])))
                if gap > 3e-10:
                    raise ArithmeticError("The retained physical and operator fields do not match")
                self.base.append(W - self.basis.jets(self.start_coeff, t, scalars=self.scalars))
                self.saved_current_fields.append(field)
                self.restore_reads.append(dict(time=float(t), physical_metric_gap=gap,
                                                reused_selected_six_jet=name,
                                                canonical_zero_shifts=bool(cfg.get("canonical_zero_shifts", False))))
            self.archived_matrices = np.stack([v["source_matrix"] for v in self.saved_current_fields])
        else:
            for it in range(9):
                X, P, second, gap = self.R.frame(it)
                self.base.append(cart.packed_world(X, P, second))
                self.restore_reads.append(dict(time=float(self.times[it]), physical_metric_gap=gap))
        self.tail = self.make_tails(*cfg["tail_quadrature"])
        self.evaluations = []
        self.steps = []
        self.held = []
        self.certificate = {}
        self.serial = 0
        self.forward_solves = 0
        self.reused_forward_fields = 0
        self.adjoint_solves = 0
        self.geometry_cache = {}
        self.initial_read = None
        self.finite_difference = []
        self.restored_members = []
        for file in sorted(self.source.iterdir()):
            if file.is_file():
                data = file.read_bytes()
                self.restored_members.append(dict(name=file.name, bytes=len(data),
                                                   sha256=hashlib.sha256(data).hexdigest()))
        self.save_summary()

    def save_summary(self):
        summary = dict(
            source_run=self.cfg["prior_run"], source_artifact=self.cfg["prior_artifact"],
            restored_members=self.restored_members, restoration=self.restore_reads,
            physical_columns=self.basis.count, source_times=self.times,
            initial=self.initial_read, evaluations=self.evaluations, steps=self.steps,
            finite_difference=self.finite_difference, held=self.held,
            final_chart_certificate=self.certificate,
            new_forward_solves=self.forward_solves,
            restored_forward_fields_reused=self.reused_forward_fields,
            new_two_rhs_adjoint_solves=self.adjoint_solves,
            scientific_wall_ns=time.perf_counter_ns() - self.start,
            common_metric_frozen=True, physical_caps_retained_exactly=True,
            finite_geometry_does_not_certify_continuous_reach=True,
            frozen_reference_refinement_not_yet_completed=True)
        (self.out / "summary.json").write_text(json.dumps(plain(summary), indent=2, allow_nan=False) + "\n")

    def make_tails(self, order, angles):
        q, qw = np.polynomial.legendre.leggauss(int(order))
        q, qw = (q + 1) / 2, qw / 2
        a = 2 * np.pi * (np.arange(int(angles)) + .193) / int(angles)
        tails = []
        for sign in (-1, 1):
            x = sign * (self.R.cylinder.end - np.log(q))
            X, U = np.broadcast_arrays(x[:, None], a)
            s = self.R.cylinder.inverse(x)
            r = b.shape(s)[1]
            I = np.broadcast_to(r[:, None, None, None] ** 2 * np.eye(2),
                                X.shape + (2, 2)).reshape(-1, 2, 2).copy()
            tails.append(dict(
                points=np.stack([X.ravel(), U.ravel()], axis=-1), metric=I,
                basis=self.R.reg.matrix(X, U).reshape(-1, self.R.reg.size),
                dx=self.R.reg.matrix(X, U, 1, 0).reshape(-1, self.R.reg.size),
                du=self.R.reg.matrix(X, U, 0, 1).reshape(-1, self.R.reg.size),
                weights=np.repeat(qw / q, int(angles)) * 2 * np.pi / int(angles),
                compact_coordinate=q, sign=sign))
        np.savez_compressed(self.out / "whole_infinite_tail_quadrature.npz",
            q=q, q_weights=qw, angles=a,
            left_points=tails[0]["points"], right_points=tails[1]["points"],
            weights=tails[0]["weights"], metric=tails[0]["metric"])
        return tails

    def matrix(self, I):
        A = np.sqrt(np.linalg.det(I))[:, None, None] * np.linalg.inv(I)
        F = A[:, 0, 0, None] * self.dx + A[:, 0, 1, None] * self.du
        G = A[:, 1, 0, None] * self.dx + A[:, 1, 1, None] * self.du
        M = self.dx.T @ (self.weights[:, None] * F) + self.du.T @ (self.weights[:, None] * G) + self.edge
        RHS = -(self.dx.T @ (self.weights[:, None] * (A[:, 0, :] - [1., 0.]))
                + self.du.T @ (self.weights[:, None] * (A[:, 1, :] - [0., 1.])))
        return .5 * (M + M.T), RHS

    def point(self, I, coordinates, B):
        ell, dell = self.R.target(coordinates[:, 0], coordinates[:, 1])
        return adj.tensor_terms(I, coordinates, B, ell, dell)

    def mapped(self, data, coeff, shift):
        pos = data["points"] + data["basis"] @ coeff + shift
        J = np.stack([data["dx"] @ coeff, data["du"] @ coeff], axis=-1) + np.eye(2)
        return self.point(data["metric"], pos, J)

    def evaluate(self, physical_coeff, label, restore=False, with_adjoint=False):
        number = self.serial
        self.serial += 1
        tag = "%03d-%s" % (number, label)
        physical_coeff = np.asarray(physical_coeff, dtype=float)
        fields = []
        total = 0.
        worst = 0.
        minimum_jacobian = np.inf
        gradient = np.zeros(self.basis.count)
        Riesz = np.zeros((3 * self.basis.scalar_count,) * 2)
        frame_reads = []
        for it, (t, wt, W0) in enumerate(zip(self.times, self.tw, self.base)):
            W = W0 + self.basis.jets(physical_coeff, t, scalars=self.scalars)
            P = np.moveaxis(W[1:3], 0, -1)
            I = P.swapaxes(1, 2) @ P
            M, RHS = self.matrix(I)
            factor = cho_factor(M, lower=True, check_finite=True)
            old_c = self.R.data["chart"][it]
            archived_residual = float(np.linalg.norm(M @ old_c - RHS))
            if restore and archived_residual <= 3e-11 * max(1., float(np.linalg.norm(RHS))):
                c = old_c.copy()
                self.reused_forward_fields += 1
                solve_kind = "reuse_archived_final_chart"
            else:
                c = cho_solve(factor, RHS)
                self.forward_solves += 1
                solve_kind = ("first_solve_on_the_archived_final_physical_world"
                              if restore else "new_physical_world_forward_solve")
            shift = self.R.data["shift"][it]
            pos = self.source_points + self.B @ c + shift
            J = np.stack([self.dx @ c, self.du @ c], axis=-1) + np.eye(2)
            # Preserve the newly paid forward field before any nonlinear reading.
            np.savez_compressed(self.out / ("forward-%s-time-%02d.npz" % (tag, it)),
                                physical_coefficients=physical_coeff, world_six_jets=W,
                                metric=I, matrix=M, rhs=RHS, chart_coefficients=c,
                                chart_shift=shift, coordinates=pos, coordinate_jacobian=J)
            point = self.point(I, pos, J)
            tail_points = [self.mapped(v, c, shift) for v in self.tail]
            reads = [adj.read(point, self.weights)] + [
                adj.read(p, v["weights"]) for p, v in zip(tail_points, self.tail)]
            objective = sum(v["weighted_objective"] for v in reads)
            max_error = max(v["maximum_sampled_relative_metric_error"] for v in reads)
            min_j = min(v["minimum_sampled_chart_jacobian"] for v in reads)
            total += wt * objective
            worst = max(worst, max_error)
            minimum_jacobian = min(minimum_jacobian, min_j)
            frame = dict(time=float(t), kind=solve_kind, weighted_objective=objective,
                         maximum_sampled_metric_error=max_error, minimum_jacobian=min_j,
                         archived_matrix_gap=float(np.max(abs(M - self.archived_matrices[it]))) if restore else None,
                         archived_chart_residual_on_this_world=archived_residual,
                         current_forward_residual=float(np.linalg.norm(M @ c - RHS)),
                         core_and_both_whole_tails=reads)
            arrays = dict(physical_coefficients=physical_coeff, world_six_jets=W,
                          metric=I, conductivity=point["conductivity"],
                          chart_coefficients=c, chart_shift=shift,
                          coordinates=pos, coordinate_jacobian=J,
                          relative_tensor=point["relative_tensor"],
                          source_matrix=M, source_rhs=RHS, source_weights=self.weights)
            for k, p in enumerate(tail_points):
                arrays["tail%d_coordinates" % k] = p["coordinates"]
                arrays["tail%d_jacobian" % k] = p["map_gradient"]
                arrays["tail%d_relative_tensor" % k] = p["relative_tensor"]
            bending = bend.DenseCovariantBending(W, self.cfg["radius"])
            if with_adjoint:
                load = adj.adjoint_load(point, self.B, self.dx, self.du, self.weights)
                for tail_point, v in zip(tail_points, self.tail):
                    load += adj.adjoint_load(tail_point, v["basis"], v["dx"], v["du"], v["weights"])
                psi = cho_solve(factor, load)
                self.adjoint_solves += 1
                S, grad_psi = adj.core_stress(point, psi, self.dx, self.du)
                stress = adj.physical_stress(P, S)
                gradient += wt * self.basis.project(stress, t, self.weights, self.scalars)
                rs = self.basis.scalar_riesz(bending, self.weights, self.scalars,
                                            self.cfg["riesz_length"])
                Riesz += wt * self.basis.time_riesz(rs, t)
                arrays.update(adjoint_coefficients=psi, adjoint_rhs=load,
                              adjoint_gradient=grad_psi, metric_stress=S, physical_stress=stress)
                frame["two_rhs_adjoint_residual"] = float(np.linalg.norm(M @ psi - load))
            file = self.out / ("field-%s-time-%02d.npz" % (tag, it))
            np.savez_compressed(file, **arrays)
            frame["saved_field"] = file.name
            frame_reads.append(frame)
            fields.append(dict(W=W, point=point, chart=c, shift=shift.copy(), matrix=M,
                               bending=bending, factor=factor, rhs=RHS,
                               tails=tail_points, saved_field=file.name))
        read = dict(serial=number, label=label, objective=float(total),
                    maximum_sampled_metric_error=float(worst),
                    minimum_sampled_jacobian=float(minimum_jacobian),
                    has_new_adjoints=bool(with_adjoint), frames=frame_reads)
        self.evaluations.append(read)
        result = dict(read=read, fields=fields, physical_coeff=physical_coeff.copy(),
                      gradient=gradient, riesz=Riesz)
        np.savez_compressed(self.out / ("state-%s.npz" % tag),
                            physical_coefficients=physical_coeff,
                            charts=np.stack([v["chart"] for v in fields]),
                            shifts=np.stack([v["shift"] for v in fields]), times=self.times,
                            original_shape=self.R.data["shape"], reference=self.R.data["reference"],
                            common_scalar=self.R.data["scalar"])
        self.save_summary()
        emit("SPHERE_TENSOR_EVALUATION", {k: read[k] for k in read if k != "frames"})
        return result

    def add_adjoints(self, state, label):
        """Reuse every paid forward and tail field; only the two new RHS are solved."""
        g = np.zeros(self.basis.count)
        Riesz = np.zeros((3 * self.basis.scalar_count,) * 2)
        for it, (t, wt, f) in enumerate(zip(self.times, self.tw, state["fields"])):
            point = f["point"]
            load = adj.adjoint_load(point, self.B, self.dx, self.du, self.weights)
            for tp, tail in zip(f["tails"], self.tail):
                load += adj.adjoint_load(tp, tail["basis"], tail["dx"], tail["du"], tail["weights"])
            psi = cho_solve(f["factor"], load)
            self.adjoint_solves += 1
            S, grad_psi = adj.core_stress(point, psi, self.dx, self.du)
            P = np.moveaxis(f["W"][1:3], 0, -1)
            stress = adj.physical_stress(P, S)
            g += wt * self.basis.project(stress, t, self.weights, self.scalars)
            Riesz += wt * self.basis.time_riesz(
                self.basis.scalar_riesz(f["bending"], self.weights, self.scalars,
                                        self.cfg["riesz_length"]), t)
            np.savez_compressed(self.out / ("adjoint-%s-time-%02d.npz" % (label, it)),
                                forward_field=f["saved_field"], coefficients=psi, rhs=load,
                                gradient=grad_psi, metric_stress=S, physical_stress=stress,
                                residual=f["matrix"] @ psi - load)
        state["gradient"], state["riesz"] = g, Riesz
        state["read"]["has_new_adjoints"] = True
        state["read"]["separate_adjoint_prefix"] = "adjoint-" + label
        self.save_summary()

    def physical_frame(self, t, xs, angles):
        s = self.R.cylinder.inverse(xs)
        raw = world.change(self.R.z, t, s, angles, self.R.p, self.R.h)[0]
        poses, _ = physical.f.poses(self.R.z, t, s, self.R.p, .018)
        O = poses[:, None, :3, :3]
        center = poses[:, None, :3, 3]
        _, radius, _, dr, _, _ = b.shape(s)
        radius, dr = radius[:, None, None], dr[:, None, None]
        Q, V, U, S2, M, D = raw
        X = (O @ Q[..., None])[..., 0] + center
        P = O @ np.stack([radius * V, U], axis=-1)
        xx, xu = radius * radius * S2 + radius * dr * V, radius * M
        second = np.stack([np.stack([xx, xu], axis=-1),
                           np.stack([xu, D], axis=-1)], axis=-1)
        dd = np.einsum("suij,sujab->suiab", np.broadcast_to(O, Q.shape[:-1] + (3, 3)),
                       second, optimize=True)
        return cart.packed_world(X, P, dd)

    def geometry_layout(self, times, layout, name):
        key = (tuple(float(t) for t in times), tuple(layout))
        if key in self.geometry_cache:
            return self.geometry_cache[key]
        radial, angular, tail_count, phase = layout
        radial, angular, tail_count = int(radial), int(angular), int(tail_count)
        q = (np.arange(tail_count) + .37) / tail_count
        cut = self.R.cylinder.end
        xs = np.sort(np.r_[np.linspace(-cut, cut, radial),
                           -cut + np.log(q), cut - np.log(q)])
        angles = 2 * np.pi * (np.arange(angular) + phase) / angular
        XX, UU = np.broadcast_arrays(xs[:, None], angles)
        scalar = self.basis.six_scalars(XX, UU)
        frames = [self.physical_frame(float(t), xs, angles) for t in times]
        data = dict(times=np.asarray(times), xs=xs, angles=angles, X=XX, U=UU,
                    scalars=scalar, base=frames, name=name)
        self.geometry_cache[key] = data
        np.savez_compressed(self.out / ("geometry-base-%s.npz" % name),
                            times=times, xs=xs, angles=angles, base_worlds=np.stack(frames))
        return data

    def geometry(self, coeff, layout, label, all_pairs=True):
        reads = []
        for it, (t, W) in enumerate(zip(layout["times"], layout["base"])):
            Y = W + self.basis.jets(coeff, float(t), scalars=layout["scalars"])
            if all_pairs:
                r = cart.ordered_ball_read(Y, self.cfg["radius"])
            else:
                r = cart.surface_read(Y)[0]
            r["time"] = float(t)
            reads.append(r)
            np.savez_compressed(self.out / ("geometry-%s-time-%02d.npz" % (label, it)),
                                world_six_jets=Y, time=t, xs=layout["xs"], angles=layout["angles"])
        return dict(label=label, frames=reads,
                    maximum_sampled_curvature=max(r["maximum_sampled_absolute_curvature"] for r in reads),
                    maximum_ball_residual=max(max(r.get("maximum_plus_ball_residual", -1.),
                                                  r.get("maximum_minus_ball_residual", -1.)) for r in reads),
                    initial_sampled_diameter=reads[0].get("sampled_diameter"),
                    finite_points_only=True)

    def direction(self, state, iteration):
        Riesz = state["riesz"].copy()
        diagonal = float(np.max(np.diag(Riesz)))
        Riesz += max(diagonal, 1.) * 1e-11 * np.eye(len(Riesz))
        H = np.kron(Riesz, np.eye(3))
        g = state["gradient"]
        free = -cho_solve(cho_factor(H, lower=True), g)
        size = max(float(np.linalg.norm(self.basis.jets(free, t, scalars=self.scalars)[0], axis=1).max())
                   for t in self.times)
        if size <= 1e-16:
            raise ArithmeticError("The new Cartesian physical gradient is zero")
        scale = self.cfg["maximum_position_step"] / size
        objective_gradient = scale * g
        direction = free * scale
        cuts, bounds = [], []
        exchanges = []
        for exchange in range(self.cfg["maximum_dense_exchanges"]):
            new_rows, new_bounds = [], []
            reads = []
            for it, (t, f) in enumerate(zip(self.times, state["fields"])):
                Y = f["W"] + self.basis.jets(direction, t, scalars=self.scalars)
                scan = f["bending"].scan(Y, maximum_rows=self.cfg["new_rows_per_time"],
                                           tolerance=2e-9, lower_metric_floor=.05)
                reads.append(scan["read"])
                C, upper, groups = f["bending"].support_rows(
                    scan, self.basis.count,
                    lambda m, indices, tt=t: self.basis.column(m, tt, indices, self.scalars))
                if len(upper):
                    new_rows.append(C); new_bounds.append(upper)
                np.savez_compressed(self.out / ("dense-%02d-%02d-time-%02d.npz" % (iteration, exchange, it)),
                    direction=direction, **{k: v for k, v in scan.items() if k != "read"})
            if not new_rows:
                exchanges.append(dict(exchange=exchange, all_saved_core_points_pass=True, scans=reads))
                break
            cuts.extend(new_rows); bounds.extend(new_bounds)
            C, upper = np.vstack(cuts), np.concatenate(bounds)
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                direction, kkt = qp.solve_many_curvature_qp(
                    H, objective_gradient, C, upper, len(upper),
                    feasibility_tolerance=3e-8, stationarity_tolerance=3e-6,
                    maximum_iterations=500)
            (self.out / ("master-%02d-%02d.txt" % (iteration, exchange))).write_text(stream.getvalue())
            np.savez_compressed(self.out / ("master-%02d-%02d.npz" % (iteration, exchange)),
                                H=H, g=objective_gradient, C=C, upper=upper, direction=direction)
            exchanges.append(dict(exchange=exchange, all_saved_core_points_pass=False, scans=reads, kkt=kkt))
        np.savez_compressed(self.out / ("new-direction-%02d.npz" % iteration),
                            physical_direction=direction, raw_gradient=g, scalar_time_riesz=Riesz,
                            scaled_objective_gradient=objective_gradient)
        return direction, dict(
            exchanges=exchanges, actual_objective_derivative=float(g @ direction),
            new_cartesian_columns=self.basis.count, maximum_free_step=self.cfg["maximum_position_step"])

    def check_fd(self, state, direction):
        analytic = float(state["gradient"] @ direction)
        for h in self.cfg["finite_difference_steps"]:
            plus = self.evaluate(state["physical_coeff"] + h * direction, "fd-plus-%g" % h)
            minus = self.evaluate(state["physical_coeff"] - h * direction, "fd-minus-%g" % h)
            actual = (plus["read"]["objective"] - minus["read"]["objective"]) / (2 * h)
            rel = abs(actual - analytic) / max(1e-12, abs(actual), abs(analytic))
            record = dict(step=h, analytic=analytic, centered_finite_difference=actual,
                          relative_error=rel, plus_serial=plus["read"]["serial"], minus_serial=minus["read"]["serial"])
            self.finite_difference.append(record)
            self.save_summary()
            emit("SPHERE_TENSOR_FINITE_DIFFERENCE", record)
        if self.finite_difference[-1]["relative_error"] > self.cfg["finite_difference_tolerance"]:
            raise ArithmeticError("The actual full-sphere tensor derivative did not pass its physical finite difference")

    def held_read(self, state, layout, label):
        charts = np.stack([f["chart"] for f in state["fields"]])
        shifts = np.stack([f["shift"] for f in state["fields"]])
        CC = CubicSpline(self.times, charts)(layout["times"])
        SS = CubicSpline(self.times, shifts)(layout["times"])
        readings = []
        for t, base, cc, shift in zip(layout["times"], layout["base"], CC, SS):
            Y = base + self.basis.jets(state["physical_coeff"], t, scalars=layout["scalars"])
            P = np.moveaxis(Y[1:3], 0, -1)
            I = P.swapaxes(1, 2) @ P
            ch = green.Chart(self.R.reg, cc); ch.constant = shift
            pos, J = ch.get(layout["X"], layout["U"])
            pt = self.point(I, pos.reshape(-1, 2), J.reshape(-1, 2, 2))
            metric = float(np.max(abs(np.linalg.eigvalsh(pt["relative_tensor"]) - 1)))
            readings.append(dict(time=float(t), maximum_sampled_metric_error=metric,
                                 minimum_sampled_jacobian=float(np.linalg.det(J).min())))
        geo = self.geometry(state["physical_coeff"], layout, label, all_pairs=True)
        return dict(label=label, metric=readings, geometry=geo,
                    maximum_sampled_metric_error=max(v["maximum_sampled_metric_error"] for v in readings))

    def run(self):
        coeff = self.start_coeff.copy()
        state = self.evaluate(coeff, "new-final-world-forward-and-first-adjoint",
                              restore=True, with_adjoint=True)
        self.initial_read = state["read"]
        layout = self.geometry_layout(self.times, self.cfg["geometry"], "working")
        geo = self.geometry(coeff, layout, "initial")
        self.initial_read["geometry"] = geo
        self.save_summary()
        fd_done = False
        for iteration in range(self.cfg["physical_iterations"]):
            direction, direction_read = self.direction(state, iteration)
            if not fd_done:
                self.check_fd(state, direction)
                fd_done = True
            trials = []
            selected = None
            old_obj = state["read"]["objective"]
            old_error = state["read"]["maximum_sampled_metric_error"]
            for amplitude in self.cfg["amplitudes"]:
                new_coeff = state["physical_coeff"] + amplitude * direction
                scans = []
                for t, f in zip(self.times, state["fields"]):
                    Y = f["W"] + amplitude * self.basis.jets(direction, t, scalars=self.scalars)
                    scans.append(f["bending"].scan(Y, maximum_rows=0, tolerance=2e-9,
                                                    lower_metric_floor=.05)["read"])
                trial = dict(amplitude=amplitude, dense_core=scans, accepted=False)
                if any(v["bending_violations"] or v["metric_violations"] for v in scans):
                    trial["rejection"] = "dense_fixed_block_sufficient_gate"
                    trials.append(trial); continue
                tag = "iteration-%02d-amplitude-%g" % (iteration, amplitude)
                new_geo = self.geometry(new_coeff, layout, tag)
                trial["geometry"] = new_geo
                allowed_curvature = max(1 / self.cfg["radius"], geo["maximum_sampled_curvature"]) + 1e-8
                allowed_ball = max(self.cfg["ball_tolerance"], geo["maximum_ball_residual"] + 1e-10)
                if (new_geo["maximum_sampled_curvature"] > allowed_curvature
                    or new_geo["maximum_ball_residual"] > allowed_ball
                    or new_geo["initial_sampled_diameter"] > self.cfg["initial_diameter_limit"]):
                    trial["rejection"] = "actual_complete_sampled_geometry"
                    trials.append(trial); continue
                try:
                    candidate = self.evaluate(new_coeff, tag)
                except (ArithmeticError, ValueError, np.linalg.LinAlgError) as error:
                    trial["rejection"] = "new_chart_or_tensor_evaluation"
                    trial["error"] = repr(error)
                    trials.append(trial); continue
                trial["evaluation_serial"] = candidate["read"]["serial"]
                trial["objective"] = candidate["read"]["objective"]
                trial["maximum_sampled_metric_error"] = candidate["read"]["maximum_sampled_metric_error"]
                if (candidate["read"]["objective"] < old_obj - 1e-12 * max(1., old_obj)
                    and candidate["read"]["maximum_sampled_metric_error"] <= old_error + self.cfg["maximum_error_drift"]
                    and candidate["read"]["minimum_sampled_jacobian"] > .04):
                    trial["accepted"] = True
                    selected = (candidate, new_geo)
                    trials.append(trial); break
                trial["rejection"] = "finite_full_tensor_merit"
                trials.append(trial)
            self.steps.append(dict(iteration=iteration, direction=direction_read, trials=trials,
                                   accepted=selected is not None))
            self.save_summary()
            emit("SPHERE_TENSOR_PHYSICAL_STEP", dict(iteration=iteration,
                accepted=selected is not None, tried_amplitudes=len(trials),
                actual_objective_derivative=direction_read["actual_objective_derivative"]))
            if selected is None:
                break
            state, geo = selected
            np.savez_compressed(self.out / ("accepted-world-%02d.npz" % iteration),
                                physical_coefficients=state["physical_coeff"],
                                charts=np.stack([f["chart"] for f in state["fields"]]),
                                shifts=np.stack([f["shift"] for f in state["fields"]]),
                                times=self.times, original_shape=self.R.data["shape"],
                                reference=self.R.data["reference"], common_scalar=self.R.data["scalar"])
            if iteration + 1 < self.cfg["physical_iterations"]:
                self.add_adjoints(state, "accepted-%02d" % iteration)
        chs = []
        for f in state["fields"]:
            ch = green.Chart(self.R.reg, f["chart"]); ch.constant = f["shift"]
            chs.append(ch)
        self.certificate = orientation.certify(chs, self.R.reg, self.cfg["orientation_sectors"])
        self.save_summary()
        emit("SPHERE_TENSOR_CHART_CERTIFICATE", self.certificate)
        for number, layout_description in enumerate(self.cfg["held"]):
            lay = self.geometry_layout(np.linspace(0, 1, 17), layout_description, "held-%d" % number)
            rec = self.held_read(state, lay, "held-%d" % number)
            self.held.append(rec); self.save_summary()
            emit("SPHERE_TENSOR_HELD", dict(layout=number,
                maximum_sampled_metric_error=rec["maximum_sampled_metric_error"],
                maximum_sampled_curvature=rec["geometry"]["maximum_sampled_curvature"],
                maximum_ball_residual=rec["geometry"]["maximum_ball_residual"],
                initial_sampled_diameter=rec["geometry"]["initial_sampled_diameter"]))
        np.savez_compressed(self.out / "final_cartesian_world_and_two_global_charts.npz",
                            physical_coefficients=state["physical_coeff"],
                            charts=np.stack([f["chart"] for f in state["fields"]]),
                            shifts=np.stack([f["shift"] for f in state["fields"]]),
                            times=self.times, original_shape=self.R.data["shape"],
                            reference=self.R.data["reference"], common_scalar=self.R.data["scalar"],
                            cartesian_knots=self.basis.knots, cartesian_controls=self.basis.controls,
                            physical_basis=self.cfg["physical_basis"])
        self.save_summary()


if __name__ == "__main__":
    Experiment(json.load(open(sys.argv[1])), Path(sys.argv[2])).run()
