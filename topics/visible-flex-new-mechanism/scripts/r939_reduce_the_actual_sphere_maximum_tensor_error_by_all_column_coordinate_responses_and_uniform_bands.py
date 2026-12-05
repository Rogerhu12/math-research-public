"""Take actual complete-sphere steps from uniform full-tensor support cuts.

All material-coordinate responses use retained forward factors. The
single general reference, its chart, and its exact-query cache are
restored unchanged. A phase slack is only an affine model diagnostic;
finite shapes must decrease their actual sampled maximum tensor error.
"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor

import r939_descend_the_complete_spherical_tensor_with_two_true_adjoints_and_dense_cartesian_bending_cuts as previous
import r939_restore_the_fixed_cap_compatible_reference_and_its_exact_query_cache_without_repeating_its_definition as retained
import r939_reuse_one_forward_factor_for_all_cartesian_columns_and_separate_uniform_full_tensor_bands as response

cart, adj, qp, green, orientation = previous.cart, previous.adj, previous.qp, previous.green, previous.orientation


class UniformContinuation(previous.Experiment):
    def __init__(self, cfg, out):
        super().__init__(cfg, out)
        self.selected = Path(cfg["selected_field_directory"])
        self.old_summary = json.loads((self.selected / "summary.json").read_text())
        for f in self.saved_current_fields:
            if not np.array_equal(f["physical_coefficients"], self.start_coeff):
                raise ArithmeticError("A selected field belongs to a different physical world")
        self.reference = retained.RetainedReference(self)
        self.spectral_temperature = self.reference.temperature
        self.uniform_models = []
        self.new_response_scalar_rhs = 0
        self.response_factors_reused = 0
        self.geometry_bases_reused = []
        for file in self.selected.glob("geometry-base-*.npz"):
            shutil.copy2(file, self.out / file.name)
        self.save_summary()

    def point(self, I, coordinates, B):
        G, dG = self.reference.target(coordinates[:, 0], coordinates[:, 1])
        return adj.general_tensor_terms(
            I, coordinates, B, G, dG,
            spectral_temperature=self.spectral_temperature,
            exponent_shift=self.cfg["exponent_shift"])

    def save_summary(self):
        super().save_summary()
        file = self.out / "summary.json"
        data = json.loads(file.read_text())
        data.update(
            common_reference_kind="the unchanged cap-compatible tensor from run 47486947049",
            selected_prior_world=self.cfg.get("selected_input_run"),
            selected_prior_field_pattern=self.cfg.get("selected_field_pattern"),
            original_scalar_is_archived_but_unused=True,
            acceptance_merit="actual sampled maximum full relative tensor error",
            new_uniform_models=getattr(self, "uniform_models", []),
            new_column_response_scalar_right_sides=getattr(self, "new_response_scalar_rhs", 0),
            retained_forward_factors_used_for_column_responses=getattr(self, "response_factors_reused", 0),
            restored_geometry_bases=getattr(self, "geometry_bases_reused", []))
        if hasattr(self, "reference"):
            data["fixed_reference"] = self.reference.save_manifest()
        file.write_text(json.dumps(previous.plain(data), indent=2, allow_nan=False) + "\n")

    def geometry_layout(self, times, layout, name):
        key = (tuple(float(t) for t in times), tuple(layout))
        if key in self.geometry_cache:
            return self.geometry_cache[key]
        file = self.selected / ("geometry-base-%s.npz" % name)
        if not file.exists():
            raise ArithmeticError("The paid geometry base was not restored: " + file.name)
        with np.load(file) as old:
            tt, xs, angles, frames = [old[k].copy() for k in ("times", "xs", "angles", "base_worlds")]
        radial, angular, tail_count, phase = layout
        q = (np.arange(int(tail_count)) + .37) / int(tail_count)
        cut = self.R.cylinder.end
        expected_x = np.sort(np.r_[np.linspace(-cut, cut, int(radial)), -cut + np.log(q), cut - np.log(q)])
        expected_a = 2 * np.pi * (np.arange(int(angular)) + phase) / int(angular)
        if not (np.array_equal(tt, times) and np.array_equal(xs, expected_x)
                and np.array_equal(angles, expected_a)):
            raise ArithmeticError("The retained complete geometry layout changed")
        XX, UU = np.broadcast_arrays(xs[:, None], angles)
        data = dict(times=tt, xs=xs, angles=angles, X=XX, U=UU,
                    scalars=self.basis.six_scalars(XX, UU),
                    base=list(frames), name=name)
        self.geometry_cache[key] = data
        self.geometry_bases_reused.append(dict(name=file.name, bytes=file.stat().st_size,
                                               sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
        return data

    def complete_responses(self, state, iteration):
        groups = []
        for it, (t, f) in enumerate(zip(self.times, state["fields"])):
            R = response.CompleteMetricResponse(
                f["W"], f["point"], f["matrix"], self.B, self.dx, self.du, self.weights,
                self.basis, t, self.scalars, factor=f["factor"], chunk=self.cfg["response_column_chunk"])
            self.new_response_scalar_rhs += R.read["scalar_coordinate_right_sides"]
            self.response_factors_reused += 1
            np.savez_compressed(self.out / ("complete-response-%02d-time-%02d.npz" % (iteration, it)),
                coordinate_response=R.response, coordinate_rhs=R.loads, matrix=f["matrix"],
                physical_coefficients=state["physical_coeff"], time=t)
            regions = [R]
            for tail, point in zip(self.tail, f["tails"]):
                N = len(tail["points"])
                zero_world = np.zeros((6, N, 3))
                zero_scalars = np.zeros((6, N, self.basis.scalar_count))
                regions.append(R.on_other_points(zero_world, point, tail["basis"],
                                tail["dx"], tail["du"], zero_scalars))
            groups.append(regions)
            previous.emit("UNIFORM_COLUMN_RESPONSE", dict(iteration=iteration, time_index=it, **R.read))
            self.save_summary()
        return groups

    def position_rows(self, direction):
        rows, bounds, worst = [], [], 0.
        for t in self.times:
            displacement = self.basis.jets(direction, t, scalars=self.scalars)[0]
            lengths = np.linalg.norm(displacement, axis=1)
            worst = max(worst, float(lengths.max()))
            ids = np.flatnonzero(lengths > self.cfg["maximum_position_step"] + 2e-10)
            ids = ids[np.argsort(lengths[ids])[-self.cfg["position_rows_per_time"]:]]
            if len(ids):
                rays = displacement[ids] / lengths[ids, None]
                rows.append(np.einsum("t,nb,nc->ntbc",
                    self.basis.time_basis(t), self.scalars[0, ids], rays).reshape(len(ids), self.basis.count))
                bounds.append(np.full(len(ids), self.cfg["maximum_position_step"]))
        return rows, bounds, worst

    def uniform_direction(self, state, groups, iteration):
        scalar = np.zeros((3 * self.basis.scalar_count,) * 2)
        for t, weight, f in zip(self.times, self.tw, state["fields"]):
            local = self.basis.scalar_riesz(f["bending"], self.weights, self.scalars,
                                           self.cfg["riesz_length"])
            scalar += weight * self.basis.time_riesz(local, t)
        scalar += max(1., float(np.max(np.diag(scalar)))) * 1e-11 * np.eye(len(scalar))
        H = np.kron(scalar, np.eye(3))
        H /= max(1., float(np.max(np.diag(H))))
        n = self.basis.count
        coefficient_bound = self.cfg["coefficient_trust_bound"]
        hard_C = [np.eye(n), -np.eye(n)]
        hard_b = [np.full(n, coefficient_bound), np.full(n, coefficient_bound)]
        metric_C, metric_b = [], []
        direction, rho = np.zeros(n), 0.
        requested = self.cfg["requested_uniform_fraction"] * state["read"]["maximum_sampled_metric_error"]
        exchanges, final_scan = [], None
        for exchange in range(self.cfg["maximum_uniform_exchanges"]):
            added_h, added_m, scans = 0, 0, []
            for it, (t, f, regions) in enumerate(zip(self.times, state["fields"], groups)):
                Y = f["W"] + self.basis.jets(direction, t, scalars=self.scalars)
                bending = f["bending"].scan(Y, maximum_rows=self.cfg["new_rows_per_time"],
                                            tolerance=2e-9, lower_metric_floor=.05)
                C, upper, _ = f["bending"].support_rows(
                    bending, n, lambda m, ids, tt=t: self.basis.column(m, tt, ids, self.scalars))
                if len(upper):
                    hard_C.append(C); hard_b.append(upper); added_h += len(upper)
                region_reads = []
                for region_number, R in enumerate(regions):
                    scan = R.scan(direction, requested,
                                  maximum_rows=self.cfg["metric_rows_per_region"],
                                  tolerance=rho + self.cfg["affine_cut_tolerance"])
                    C, upper = R.support_rows(scan)
                    if len(upper):
                        metric_C.append(C); metric_b.append(upper); added_m += len(upper)
                    region_reads.append(scan["read"])
                    np.savez_compressed(self.out / ("metric-witness-%02d-%02d-time-%02d-region-%d.npz"
                        % (iteration, exchange, it, region_number)),
                        direction=direction, requested_error=requested, model_slack=rho,
                        **{key: value for key, value in scan.items() if key != "read"})
                scans.append(dict(time=float(t), bending=bending["read"], regions=region_reads))
            pos_C, pos_b, maximum_displacement = self.position_rows(direction)
            hard_C.extend(pos_C); hard_b.extend(pos_b)
            added_h += sum(len(b) for b in pos_b)
            final_scan = dict(all_retained_regions_separated=added_h + added_m == 0,
                              maximum_sampled_displacement=maximum_displacement, frames=scans)
            if added_h + added_m == 0:
                exchanges.append(dict(exchange=exchange, final_scan=final_scan,
                                      phase_metric_slack=rho, new_rows=0))
                break
            Ch, bh = np.vstack(hard_C), np.concatenate(hard_b)
            Cm = np.vstack(metric_C) if metric_C else np.empty((0, n))
            bm = np.concatenate(metric_b) if metric_b else np.empty(0)
            C, upper = np.vstack([Ch, Cm]), np.r_[bh, bm]
            np.savez_compressed(self.out / ("uniform-master-%02d-%02d.npz" % (iteration, exchange)),
                                H=H, C=C, upper=upper, hard_rows=len(bh),
                                requested_error=requested, prior_direction=direction)
            stream = io.StringIO()
            try:
                with contextlib.redirect_stdout(stream):
                    direction, kkt = qp.solve_many_curvature_qp(
                        H, np.zeros(n), C, upper, len(bh),
                        feasibility_tolerance=5e-8, stationarity_tolerance=3e-6,
                        maximum_iterations=self.cfg["quadratic_iterations"])
            finally:
                (self.out / ("uniform-master-%02d-%02d.txt" % (iteration, exchange))).write_text(stream.getvalue())
            rho = float(kkt["minimum_common_curvature_shortfall"])
            exchanges.append(dict(exchange=exchange, added_hard_rows=added_h, added_metric_rows=added_m,
                                  requested_error=requested, phase_metric_slack=rho, kkt=kkt,
                                  preceding_scan=final_scan))
            np.savez_compressed(self.out / ("uniform-direction-%02d-exchange-%02d.npz" % (iteration, exchange)),
                                physical_direction=direction, requested_error=requested, model_slack=rho)
            previous.emit("UNIFORM_MASTER", dict(iteration=iteration, exchange=exchange,
                hard_rows=len(bh), metric_rows=len(bm), requested_error=requested,
                phase_metric_slack=rho, maximum_violation=kkt["maximum_inequality_violation"],
                stationarity=kkt["stationarity_relative_error"]))
        # A final exhaustive scan records the actual affine-band/position status even if
        # the registered exchange budget ended immediately after its last quadratic solve.
        all_reads = []
        for regions in groups:
            all_reads.append([R.scan(direction, requested, maximum_rows=0,
                tolerance=rho + self.cfg["affine_cut_tolerance"])["read"] for R in regions])
        actual_pos = max(float(np.linalg.norm(self.basis.jets(direction, t, scalars=self.scalars)[0], axis=1).max())
                         for t in self.times)
        norm = float(np.linalg.norm(direction))
        read = dict(iteration=iteration, requested_error=requested, phase_metric_slack=rho,
                    exchanges=exchanges, final_metric_scans=all_reads,
                    maximum_sampled_position_step=actual_pos, coefficient_norm=norm,
                    all_columns=self.basis.count, quadratic_is_not_a_finite_shape_certificate=True)
        self.uniform_models.append(read)
        self.save_summary()
        if norm < 1e-13:
            raise ArithmeticError("The uniform metric program returned a zero physical direction")
        return direction, read

    def response_difference(self, state, groups, direction):
        for h in self.cfg["finite_difference_steps"]:
            plus = self.evaluate(state["physical_coeff"] + h * direction, "uniform-response-plus-%g" % h)
            minus = self.evaluate(state["physical_coeff"] - h * direction, "uniform-response-minus-%g" % h)
            maxima = dict(chart=0., induced_tensor=0., target_tensor=0.)
            for it, regions in enumerate(groups):
                cp = plus["fields"][it]["chart"]
                cm = minus["fields"][it]["chart"]
                dc = regions[0].variations(direction)["chart_coefficients"]
                maxima["chart"] = max(maxima["chart"], float(np.linalg.norm((cp - cm) / (2 * h) - dc))
                                      / max(1., float(np.linalg.norm(dc))))
                for j, R in enumerate(regions):
                    p = plus["fields"][it]["point"] if j == 0 else plus["fields"][it]["tails"][j - 1]
                    m = minus["fields"][it]["point"] if j == 0 else minus["fields"][it]["tails"][j - 1]
                    v = R.variations(direction)
                    Hp = p["inverse_map_gradient"].swapaxes(1, 2) @ p["metric"] @ p["inverse_map_gradient"]
                    Hm = m["inverse_map_gradient"].swapaxes(1, 2) @ m["metric"] @ m["inverse_map_gradient"]
                    pairs = (("induced_tensor", (Hp - Hm) / (2 * h), v["common_induced_tensor"]),
                             ("target_tensor", (p["target_tensor"] - m["target_tensor"]) / (2 * h),
                              v["common_target_tensor"]))
                    for key, actual, predicted in pairs:
                        error = R.white @ (actual - predicted) @ R.white.swapaxes(1, 2)
                        scale = R.white @ predicted @ R.white.swapaxes(1, 2)
                        rel = float(np.max(np.linalg.norm(error, axis=(1, 2))
                                    / np.maximum(1., np.linalg.norm(scale, axis=(1, 2)))))
                        maxima[key] = max(maxima[key], rel)
            record = dict(step=h, maximum_metric_scaled_matrix_errors=maxima,
                          fixed_rays_no_eigenvector_derivative=True,
                          plus_serial=plus["read"]["serial"], minus_serial=minus["read"]["serial"])
            self.finite_difference.append(record)
            self.save_summary()
            previous.emit("UNIFORM_RESPONSE_DIFFERENCE", record)
            if max(maxima.values()) > self.cfg["response_difference_tolerance"]:
                raise ArithmeticError("The complete actual matrix response failed its physical difference")

    def initial_geometry(self):
        selected = self.cfg["selected_evaluation_serial"]
        matches = [trial["geometry"] for step in self.old_summary["steps"] for trial in step["trials"]
                   if trial.get("accepted") and trial.get("evaluation_serial") == selected]
        if len(matches) != 1:
            raise ArithmeticError("The selected world's paid working geometry is ambiguous")
        return matches[0]

    def run(self):
        state = self.evaluate(self.start_coeff.copy(), "retained-compatible-final-world",
                              restore=True, with_adjoint=False)
        self.initial_read = state["read"]
        expected = [row for row in self.old_summary["evaluations"]
                    if row["serial"] == self.cfg["selected_evaluation_serial"]]
        if len(expected) != 1 or abs(state["read"]["maximum_sampled_metric_error"]
                                    - expected[0]["maximum_sampled_metric_error"]) > 3e-9:
            raise ArithmeticError("The exact retained world/reference read does not match its receipt")
        layout = self.geometry_layout(self.times, self.cfg["geometry"], "working")
        geo = self.initial_geometry()
        self.initial_read["geometry"] = geo
        self.initial_read["working_geometry_restored_without_repeating_all_pairs"] = True
        self.save_summary()
        fd_done = not self.cfg.get("check_response_difference", True)
        accepted_count = 0
        for iteration in range(self.cfg["physical_iterations"]):
            groups = self.complete_responses(state, iteration)
            direction, model = self.uniform_direction(state, groups, iteration)
            if not fd_done:
                self.response_difference(state, groups, direction)
                fd_done = True
            trials, selected = [], None
            old_error = state["read"]["maximum_sampled_metric_error"]
            for amplitude in self.cfg["amplitudes"]:
                coeff = state["physical_coeff"] + amplitude * direction
                scans = [f["bending"].scan(f["W"] + amplitude * self.basis.jets(
                            direction, t, scalars=self.scalars),
                            maximum_rows=0, tolerance=2e-9, lower_metric_floor=.05)["read"]
                         for t, f in zip(self.times, state["fields"])]
                trial = dict(amplitude=amplitude, dense_core=scans, accepted=False)
                if any(v["bending_violations"] or v["metric_violations"] for v in scans):
                    trial["rejection"] = "dense_actual_bending_gate"
                    trials.append(trial); continue
                tag = "uniform-iteration-%02d-amplitude-%g" % (iteration, amplitude)
                g = self.geometry(coeff, layout, tag)
                trial["geometry"] = g
                if (g["maximum_sampled_curvature"] > max(1 / self.cfg["radius"], geo["maximum_sampled_curvature"]) + 1e-8
                    or g["maximum_ball_residual"] > max(self.cfg["ball_tolerance"], geo["maximum_ball_residual"] + 1e-10)
                    or g["initial_sampled_diameter"] > self.cfg["initial_diameter_limit"]):
                    trial["rejection"] = "complete_sampled_geometry"
                    trials.append(trial); continue
                try:
                    candidate = self.evaluate(coeff, tag)
                except (ArithmeticError, ValueError, np.linalg.LinAlgError) as error:
                    trial.update(rejection="actual_chart_or_target_read", error=repr(error))
                    trials.append(trial); continue
                trial.update(evaluation_serial=candidate["read"]["serial"],
                    maximum_sampled_metric_error=candidate["read"]["maximum_sampled_metric_error"],
                    objective=candidate["read"]["objective"])
                if (candidate["read"]["maximum_sampled_metric_error"]
                    < old_error - self.cfg["required_metric_decrease"]
                    and candidate["read"]["minimum_sampled_jacobian"] > .04):
                    charts = []
                    for frame in candidate["fields"]:
                        chart = green.Chart(self.R.reg, frame["chart"])
                        chart.constant = frame["shift"]
                        charts.append(chart)
                    certificate = orientation.certify(charts, self.R.reg, self.cfg["orientation_sectors"])
                    trial["all_time_material_chart_certificate"] = certificate
                    if not certificate["regular_everywhere"]:
                        trial["rejection"] = "complete_time_material_chart"
                        trials.append(trial); continue
                    candidate["all_time_certificate"] = certificate
                    trial["accepted"] = True
                    trials.append(trial); selected = (candidate, g); break
                trial["rejection"] = "actual_uniform_tensor_merit"
                trials.append(trial)
            self.steps.append(dict(iteration=iteration, model_index=iteration, trials=trials,
                                   accepted=selected is not None))
            self.save_summary()
            previous.emit("UNIFORM_PHYSICAL_STEP", dict(iteration=iteration, accepted=selected is not None,
                tried_amplitudes=len(trials), previous_error=old_error,
                selected_error=selected[0]["read"]["maximum_sampled_metric_error"] if selected else None))
            if selected is None:
                break
            state, geo = selected
            accepted_count += 1
            np.savez_compressed(self.out / ("accepted-uniform-world-%02d.npz" % iteration),
                physical_coefficients=state["physical_coeff"], charts=np.stack([f["chart"] for f in state["fields"]]),
                shifts=np.stack([f["shift"] for f in state["fields"]]), times=self.times)
        if accepted_count:
            self.certificate = state["all_time_certificate"]
            previous.emit("UNIFORM_CHART_CERTIFICATE", self.certificate)
            for i, description in enumerate(self.cfg["held"]):
                lay = self.geometry_layout(np.linspace(0, 1, 17), description, "held-%d" % i)
                rec = self.held_read(state, lay, "uniform-held-%d" % i)
                self.held.append(rec)
                self.save_summary()
                previous.emit("UNIFORM_HELD", dict(layout=i,
                    maximum_sampled_metric_error=rec["maximum_sampled_metric_error"],
                    maximum_sampled_curvature=rec["geometry"]["maximum_sampled_curvature"],
                    maximum_ball_residual=rec["geometry"]["maximum_ball_residual"],
                    initial_sampled_diameter=rec["geometry"]["initial_sampled_diameter"]))
        else:
            self.certificate = dict(self.old_summary["final_chart_certificate"],
                                    restored_unchanged_world_certificate=True)
            self.held = self.old_summary["held"]
            previous.emit("UNIFORM_NO_NEW_WORLD", dict(
                original_all_time_certificate_and_two_held_layouts_reused=True))
        np.savez_compressed(self.out / "final_cartesian_world_and_two_global_charts.npz",
            physical_coefficients=state["physical_coeff"], charts=np.stack([f["chart"] for f in state["fields"]]),
            shifts=np.stack([f["shift"] for f in state["fields"]]), times=self.times,
            original_shape=self.R.data["shape"], reference=self.R.data["reference"],
            archived_unused_scalar=self.R.data["scalar"], reference_kind="same_frozen_original_material_general_tensor",
            reference_file="fixed_hard_cap_compatible_reference.npz",
            physical_basis=self.cfg["physical_basis"], cartesian_knots=self.basis.knots,
            cartesian_controls=self.basis.controls, fixed_spectral_temperature=self.spectral_temperature,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        self.save_summary()


if __name__ == "__main__":
    UniformContinuation(json.load(open(sys.argv[1])), Path(sys.argv[2])).run()
