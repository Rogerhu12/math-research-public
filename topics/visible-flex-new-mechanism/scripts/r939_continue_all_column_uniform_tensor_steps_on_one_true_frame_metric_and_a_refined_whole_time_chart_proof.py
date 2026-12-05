"""Take new uniform tensor steps against one actual frozen frame metric.

The initial complete coordinate responses are restored from the last
unaccepted direction of the parent world: those responses do not depend
on the target metric. New physical states require new response systems.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np

import r939_reduce_the_actual_sphere_maximum_tensor_error_by_all_column_coordinate_responses_and_uniform_bands as parent
import r939_freeze_the_actual_induced_tensor_and_the_already_solved_chart_of_one_saved_physical_frame as actual
import r939_restore_the_unchanged_true_frame_metric_and_all_its_paid_queries_on_a_newer_physical_world as retained_actual
import r939_refine_the_existing_whole_time_chart_certificate_by_exact_radial_and_time_bernstein_restriction as orientation

previous, response, green = parent.previous, parent.response, parent.green


class TrueFrameContinuation(parent.UniformContinuation):
    def __init__(self,cfg,out):
        self.selected = Path(cfg["selected_field_directory"])
        self.old_summary = json.loads((self.selected/"summary.json").read_text())
        self.uniform_models = []
        self.new_response_scalar_rhs = self.response_factors_reused = 0
        self.geometry_bases_reused = []
        self.restored_column_right_sides = 0
        self.restored_column_records = []
        self.reference_comparison = None
        previous.Experiment.__init__(self,cfg,out)
        for f in self.saved_current_fields:
            if not np.array_equal(f["physical_coefficients"],self.start_coeff):
                raise ArithmeticError("The selected field has different physical coefficients")
        self.reference = (retained_actual.RetainedTrueFrameReference(self)
                          if cfg.get("retained_true_reference_directory")
                          else actual.TrueFrameReference(self))
        self.spectral_temperature = 0.
        for file in self.selected.glob("geometry-base-*.npz"):
            shutil.copy2(file,self.out/file.name)
        self.save_summary()
        if not cfg.get("retained_true_reference_directory"):
            check = self.reference.check_gradient()
            previous.emit("TRUE_FRAME_REFERENCE_GRADIENT",check)
        else:
            previous.emit("RETAINED_TRUE_FRAME_CHECKS",dict(
                original_derivative_checks=self.reference.gradient_checks,
                reference_definition_sha256=self.reference.definition_sha256,
                no_old_reference_check_repeated=True))

    def save_summary(self):
        previous.Experiment.save_summary(self)
        file = self.out/"summary.json"
        data = json.loads(file.read_text())
        data.update(
            common_reference_kind="one actual saved frame tensor and its frozen saved chart",
            selected_prior_world=self.cfg.get("selected_input_run"),
            selected_prior_field_pattern=self.cfg.get("selected_field_pattern"),
            original_scalar_and_old_pooled_tensor_are_not_targets=True,
            acceptance_merit="actual sampled maximum full relative tensor error",
            new_uniform_models=self.uniform_models,
            new_column_response_scalar_right_sides=self.new_response_scalar_rhs,
            retained_forward_factors_used_for_column_responses=self.response_factors_reused,
            restored_geometry_bases=self.geometry_bases_reused,
            restored_coordinate_response_scalar_right_sides=self.restored_column_right_sides,
            restored_response_records=self.restored_column_records,
            distinct_reference_comparison=self.reference_comparison,
            initial_refined_chart_certificate=getattr(self,"initial_chart_certificate",None))
        if hasattr(self,"reference"):
            data["fixed_reference"] = self.reference.save_manifest()
        file.write_text(json.dumps(previous.plain(data),indent=2,allow_nan=False)+"\n")

    def complete_responses(self,state,iteration):
        if iteration or not self.cfg.get("selected_response_pattern"):
            return super().complete_responses(state,iteration)
        if not np.array_equal(state["physical_coeff"],self.start_coeff):
            raise ArithmeticError("Old coordinate columns cannot be used on a changed world")
        groups = []
        folder = self.out/"retained-coordinate-responses"
        folder.mkdir(exist_ok=True)
        for it,(t,f) in enumerate(zip(self.times,state["fields"])):
            file = self.selected/self.cfg["selected_response_pattern"].format(it=it)
            with np.load(file) as z:
                stored = {k:z[k].copy() for k in z.files}
            if not np.array_equal(stored["physical_coefficients"],state["physical_coeff"]):
                raise ArithmeticError("A paid response belongs to a different physical state")
            if float(stored["time"]) != float(t):
                raise ArithmeticError("A paid response belongs to a different time")
            matrix_gap = float(np.linalg.norm(stored["matrix"]-f["matrix"]))
            if matrix_gap > 3e-11*max(1.,float(np.linalg.norm(f["matrix"]))):
                raise ArithmeticError("The restored response operator changed")
            R = object.__new__(response.CompleteMetricResponse)
            R.W,R.point = f["W"],f["point"]
            R.P = np.moveaxis(R.W[1:3],0,-1)
            R.B0,R.dx,R.du = self.B,self.dx,self.du
            R.weights,R.basis,R.time = self.weights,self.basis,float(t)
            R.scalar,R.count,R.points = self.scalars,self.basis.count,len(R.P)
            R.matrix = f["matrix"]
            R.C = R.point["inverse_map_gradient"]
            R.H = R.C.swapaxes(1,2) @ R.point["metric"] @ R.C
            R.G,R.dG = R.point["target_tensor"],R.point["target_tensor_gradient"]
            R.white = np.linalg.inv(np.linalg.cholesky(R.G))
            R.response,R.loads = stored["coordinate_response"],stored["coordinate_rhs"]
            if R.response.shape != (self.dx.shape[1],2,self.basis.count):
                raise ArithmeticError("The retained response has a different column space")
            flat,loads = R.response.reshape(self.dx.shape[1],-1),R.loads.reshape(self.dx.shape[1],-1)
            residual = float(np.linalg.norm(R.matrix@flat-loads))/max(1.,float(np.linalg.norm(loads)))
            if residual>2e-8:
                raise ArithmeticError("The retained response no longer solves its operator")
            R.read = dict(new_physical_columns=0,scalar_coordinate_right_sides=0,
                restored_scalar_coordinate_right_sides=2*self.basis.count,
                forward_factor_reused=False,response_batches=0,
                maximum_relative_linear_response_residual=residual,
                retained_matrix_difference=matrix_gap,
                fixed_common_tensor=True,fixed_post_chart_constants=True,
                target_changed_but_the_coordinate_equation_did_not=True,
                support_rays_do_not_differentiate_eigenvectors=True)
            shutil.copy2(file,folder/file.name)
            self.restored_column_right_sides += 2*self.basis.count
            self.restored_column_records.append(dict(
                name=file.name,bytes=file.stat().st_size,
                sha256=hashlib.sha256(file.read_bytes()).hexdigest(),**R.read))
            regions = [R]
            for tail,point in zip(self.tail,f["tails"]):
                N = len(tail["points"])
                regions.append(R.on_other_points(
                    np.zeros((6,N,3)),point,tail["basis"],tail["dx"],tail["du"],
                    np.zeros((6,N,self.basis.scalar_count))))
            groups.append(regions)
            previous.emit("REUSED_COORDINATE_COLUMNS",dict(time_index=it,**R.read))
            self.save_summary()
        return groups

    def geometry(self,coeff,layout,label,all_pairs=True):
        name = layout["name"]
        if np.array_equal(coeff,self.start_coeff) and name.startswith("held-"):
            i = int(name.split("-")[-1])
            saved = self.old_summary["held"][i]["geometry"]
            return dict(saved,unchanged_physical_geometry_read_restored=True,
                        new_target_metric_is_read_separately=True)
        return super().geometry(coeff,layout,label,all_pairs)

    def run(self):
        state = self.evaluate(self.start_coeff.copy(), "unchanged-world-with-new-true-frame-reference",
                              restore=True, with_adjoint=False)
        self.initial_read = state["read"]
        expected = [row for row in self.old_summary["evaluations"]
                    if row["serial"] == self.cfg["selected_evaluation_serial"]]
        if len(expected) != 1:
            raise ArithmeticError("The selected old world receipt is ambiguous")
        anchor_error = state["read"]["frames"][self.reference.anchor_index]["maximum_sampled_metric_error"]
        retaining = bool(self.cfg.get("retained_true_reference_directory"))
        if not retaining:
            self.reference.baseline_maximum_error = state["read"]["maximum_sampled_metric_error"]
        self.reference_comparison = dict(
            old_reference_error=expected[0]["maximum_sampled_metric_error"],
            current_reference_error=state["read"]["maximum_sampled_metric_error"],
            comparison_changes_the_reference_not_the_physical_world=not retaining,
            current_midpoint_error_against_the_fixed_reference=anchor_error,
            new_reference_equations_solved=0)
        previous.emit("TRUE_FRAME_REFERENCE_BASELINE",self.reference_comparison)
        if retaining:
            if abs(expected[0]["maximum_sampled_metric_error"]
                   -state["read"]["maximum_sampled_metric_error"])>3e-9:
                self.save_summary()
                raise ArithmeticError("The restored true-frame target does not match its prior read")
            self.initial_chart_certificate = dict(self.old_summary["final_chart_certificate"],
                restored_unchanged_selected_world_certificate=True)
            previous.emit("RETAINED_INITIAL_MATERIAL_CHART",self.initial_chart_certificate)
        else:
            if anchor_error>self.cfg["anchor_self_metric_tolerance"]:
                self.save_summary()
                raise ArithmeticError("The independent actual anchor evaluation is inconsistent")
            charts = []
            for frame in state["fields"]:
                chart = green.Chart(self.R.reg,frame["chart"]);chart.constant=frame["shift"]
                charts.append(chart)
            self.initial_chart_certificate = orientation.certify(
                charts,self.R.reg,self.cfg["orientation_sectors"])
            previous.emit("REFINED_INITIAL_MATERIAL_CHART",self.initial_chart_certificate)
        if not self.initial_chart_certificate["regular_everywhere"]:
            raise ArithmeticError("The initial chart proof is not positive")
        state["all_time_certificate"] = self.initial_chart_certificate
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
        self.certificate = state["all_time_certificate"]
        previous.emit("UNIFORM_CHART_CERTIFICATE",self.certificate)
        # Even without a new physical step, the new reference needs new metric
        # readings. The unchanged physical pair scans are then restored.
        for i,description in enumerate(self.cfg["held"]):
            lay = self.geometry_layout(np.linspace(0,1,17),description,"held-%d"%i)
            rec = self.held_read(state,lay,"true-frame-held-%d"%i)
            self.held.append(rec)
            self.save_summary()
            previous.emit("UNIFORM_HELD",dict(layout=i,
                maximum_sampled_metric_error=rec["maximum_sampled_metric_error"],
                maximum_sampled_curvature=rec["geometry"]["maximum_sampled_curvature"],
                maximum_ball_residual=rec["geometry"]["maximum_ball_residual"],
                initial_sampled_diameter=rec["geometry"]["initial_sampled_diameter"]))
        np.savez_compressed(self.out / "final_cartesian_world_and_two_global_charts.npz",
            physical_coefficients=state["physical_coeff"], charts=np.stack([f["chart"] for f in state["fields"]]),
            shifts=np.stack([f["shift"] for f in state["fields"]]), times=self.times,
            original_shape=self.R.data["shape"], reference=self.R.data["reference"],
            archived_unused_scalar=self.R.data["scalar"], reference_kind="one_actual_fixed_frame_induced_tensor",
            reference_file="fixed_true_frame_reference.npz",
            physical_basis=self.cfg["physical_basis"], cartesian_knots=self.basis.knots,
            cartesian_controls=self.basis.controls, fixed_spectral_temperature=self.spectral_temperature,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        self.save_summary()


if __name__ == "__main__":
    TrueFrameContinuation(json.load(open(sys.argv[1])),Path(sys.argv[2])).run()
