"""Joint actual-anchor and complete-sphere tensor design with every coordinate response.

The anchor is a genuine physical frame within each candidate. Both its
physical tensor and its globally solved coordinate map vary together
with the other frames. Candidate comparisons change the reference;
they are not reported as descent at the preceding fixed metric.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve

import r939_continue_all_column_uniform_tensor_steps_on_one_true_frame_metric_and_a_refined_whole_time_chart_proof as source
import r939_retain_one_actual_anchor_tensor_and_its_paired_physical_jets_for_each_joint_sphere_candidate as reference
import r939_couple_uniform_metric_rows_to_the_true_induced_tensor_of_one_moving_anchor_frame as coupled

previous,adj,bend,green=source.previous,source.previous.adj,source.previous.bend,source.green
orientation=source.orientation
emit=previous.emit


class JointActualAnchor(source.TrueFrameContinuation):
    def __init__(self,cfg,out):
        self.selected=Path(cfg["selected_field_directory"])
        self.old_summary=json.loads((self.selected/"summary.json").read_text())
        self.uniform_models=[]
        self.new_response_scalar_rhs=self.response_factors_reused=0
        self.geometry_bases_reused=[]
        self.restored_column_right_sides=0
        self.restored_column_records=[]
        self.reference_comparison=None
        self.candidate_references=[]
        self.coupled_reads=[]
        previous.Experiment.__init__(self,cfg,out)
        for field in self.saved_current_fields:
            if not np.array_equal(field["physical_coefficients"],self.start_coeff):
                raise ArithmeticError("A selected field belongs to another physical world")
        self.spectral_temperature=0.
        for file in self.selected.glob("geometry-base-*.npz"):
            shutil.copy2(file,self.out/file.name)
        self.save_summary()

    def save_summary(self):
        super().save_summary()
        file=self.out/"summary.json"
        data=json.loads(file.read_text())
        data.update(common_reference_kind="one actual moving anchor per joint candidate",
            common_metric_frozen=False,
            one_reference_within_each_candidate=True,
            candidate_comparisons_change_the_reference=True,
            candidate_reference_definitions=getattr(self,"candidate_references",[]),
            paired_actual_anchor_responses=getattr(self,"coupled_reads",[]),
            final_selected_reference_frozen_at_output=getattr(self,"final_reference_frozen",False))
        file.write_text(json.dumps(previous.plain(data),indent=2,allow_nan=False)+"\n")

    def evaluate(self, physical_coeff, label, restore=False, with_adjoint=False):
        if with_adjoint:
            raise ValueError("Joint-anchor design uses the complete column response, not the fixed-target adjoint")
        number = self.serial
        self.serial += 1
        tag = "%03d-%s" % (number, label)
        physical_coeff = np.asarray(physical_coeff, dtype=float)
        forward_fields = []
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
            forward_fields.append(dict(W=W,I=I,matrix=M,rhs=RHS,factor=factor,
                chart=c,shift=shift.copy(),coordinates=pos,jacobian=J,
                solve_kind=solve_kind,archived_residual=archived_residual))
        anchor=forward_fields[int(self.cfg["true_reference_frame"])]
        prior_certificate=(dict(self.old_summary["final_chart_certificate"],
            restored_existing_selected_world_certificate=True) if restore else None)
        self.reference=reference.CandidateActualReference(
            self,physical_coeff,anchor,number,label,prior_certificate)
        fields=[]
        for it,(t,wt,f0) in enumerate(zip(self.times,self.tw,forward_fields)):
            W,I=f0["W"],f0["I"]
            M,RHS,factor=f0["matrix"],f0["rhs"],f0["factor"]
            c,shift,pos,J=f0["chart"],f0["shift"],f0["coordinates"],f0["jacobian"]
            solve_kind,archived_residual=f0["solve_kind"],f0["archived_residual"]
            P=np.moveaxis(W[1:3],0,-1)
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
        read.update(actual_reference_definition_sha256=self.reference.definition_sha256,
                    reference_changes_between_joint_candidate_designs=True)
        self.reference.baseline_maximum_error=float(worst)
        self.reference.save_manifest()
        self.candidate_references.append(dict(serial=number,label=label,
            folder=self.reference.folder.name,definition_sha256=self.reference.definition_sha256))
        self.evaluations.append(read)
        result = dict(read=read, fields=fields, physical_coeff=physical_coeff.copy(),
                      gradient=gradient, riesz=Riesz, reference=self.reference)
        np.savez_compressed(self.out / ("state-%s.npz" % tag),
                            physical_coefficients=physical_coeff,
                            charts=np.stack([v["chart"] for v in fields]),
                            shifts=np.stack([v["shift"] for v in fields]), times=self.times,
                            original_shape=self.R.data["shape"], reference=self.R.data["reference"],
                            common_scalar=self.R.data["scalar"])
        self.save_summary()
        emit("SPHERE_TENSOR_EVALUATION", {k: read[k] for k in read if k != "frames"})
        return result



    def initial_geometry(self):
        saved=super().initial_geometry()
        old_radius=self.cfg.get("retained_geometry_radius",self.cfg["radius"])
        if self.cfg["radius"]>old_radius:
            raise ArithmeticError("A weaker saved ball test cannot certify a larger requested ball")
        return dict(saved,source_point_ball_radius=old_radius,
            requested_point_ball_radius=self.cfg["radius"],
            retained_residual_is_an_upper_bound_by_nested_tangent_balls=True,
            no_old_physical_pair_scan_repeated=True)

    def geometry(self,coeff,layout,label,all_pairs=True):
        if np.array_equal(coeff,self.start_coeff) and layout["name"].startswith("held-"):
            i=int(layout["name"].split("-")[-1])
            old_radius=self.cfg.get("retained_geometry_radius",self.cfg["radius"])
            if self.cfg["radius"]>old_radius:
                raise ArithmeticError("The retained held ball test has a smaller radius")
            return dict(self.old_summary["held"][i]["geometry"],
                source_point_ball_radius=old_radius,requested_point_ball_radius=self.cfg["radius"],
                retained_residual_is_an_upper_bound_by_nested_tangent_balls=True,
                no_old_physical_pair_scan_repeated=True)
        return super().geometry(coeff,layout,label,all_pairs)

    def held_read(self,state,layout,label):
        if (self.cfg.get("restore_current_actual_reference")
            and np.array_equal(state["physical_coeff"],self.start_coeff)):
            i=int(layout["name"].split("-")[-1])
            rec=dict(self.old_summary["held"][i],
                geometry=self.geometry(state["physical_coeff"],layout,label),
                unchanged_actual_reference_and_held_metric_read_restored=True)
            emit("RESTORED_UNCHANGED_JOINT_HELD_READ",dict(layout=i,
                zero_new_physical_and_metric_reads=True))
            return rec
        return super().held_read(state,layout,label)

    def complete_responses(self,state,iteration):
        self.reference=state["reference"]
        raw=super().complete_responses(state,iteration)
        anchor=raw[int(self.cfg["true_reference_frame"])][0]
        groups=[];records=[]
        for it,regions in enumerate(raw):
            pair=[]
            for region_number,R in enumerate(regions):
                data=self.reference.paired_query(R.point["coordinates"])
                x,u=data["original_coordinates"].T
                B0=self.R.reg.matrix(x,u).reshape(len(x),-1)
                Bx=self.R.reg.matrix(x,u,1,0).reshape(len(x),-1)
                Bu=self.R.reg.matrix(x,u,0,1).reshape(len(x),-1)
                scalars=self.basis.six_scalars(x,u)
                point=adj.general_tensor_terms(
                    data["anchor_original_metric"],data["coordinates"],
                    data["anchor_chart_jacobian"],R.G,R.dG,
                    spectral_temperature=0.,exponent_shift=self.cfg["exponent_shift"])
                A=anchor.on_other_points(data["anchor_world_six_jets"],point,B0,Bx,Bu,scalars)
                band=coupled.ActualFrameReferenceBand(R,A)
                pair.append(band)
                rec=dict(iteration=iteration,time_index=it,region=region_number,**band.read)
                records.append(rec)
                np.savez_compressed(self.out/(
                    "paired-anchor-%02d-time-%02d-region-%d.npz"%(iteration,it,region_number)),
                    current_coordinates=R.point["coordinates"],
                    anchor_original_coordinates=data["original_coordinates"],
                    anchor_chart_basis=B0,anchor_chart_dx=Bx,anchor_chart_du=Bu,
                    anchor_physical_scalar_jets=scalars,
                    anchor_query_sha256=data["query_sha256"],
                    reference_definition_sha256=self.reference.definition_sha256,
                    zero_additional_coordinate_right_sides=True)
            groups.append(pair)
        read=dict(iteration=iteration,paired_regions=len(records),
            maximum_paired_anchor_tensor_scaled_mismatch=max(
                r["paired_anchor_tensor_scaled_mismatch"] for r in records),
            additional_coordinate_response_equations=0,
            anchor_query_six_jets_reused_without_new_physical_reads=True,
            all_regions=records)
        self.coupled_reads.append(read);self.save_summary()
        emit("JOINT_ACTUAL_ANCHOR_RESPONSES",{k:v for k,v in read.items() if k!="all_regions"})
        return groups

    def response_difference(self,state,groups,direction):
        selected_reference=state["reference"]
        try:
            for h in self.cfg["finite_difference_steps"]:
                plus=self.evaluate(state["physical_coeff"]+h*direction,"joint-anchor-plus-%g"%h)
                minus=self.evaluate(state["physical_coeff"]-h*direction,"joint-anchor-minus-%g"%h)
                maxima=dict(chart=0.,induced_tensor=0.,moving_actual_anchor_tensor=0.)
                for it,regions in enumerate(groups):
                    cp,cm=plus["fields"][it]["chart"],minus["fields"][it]["chart"]
                    dc=regions[0].current.variations(direction)["chart_coefficients"]
                    maxima["chart"]=max(maxima["chart"],float(np.linalg.norm((cp-cm)/(2*h)-dc))
                        /max(1.,float(np.linalg.norm(dc))))
                    for region_number,R in enumerate(regions):
                        p=(plus["fields"][it]["point"] if region_number==0 else
                           plus["fields"][it]["tails"][region_number-1])
                        m=(minus["fields"][it]["point"] if region_number==0 else
                           minus["fields"][it]["tails"][region_number-1])
                        predicted=R.variations(direction)
                        Hp=p["inverse_map_gradient"].swapaxes(1,2)@p["metric"]@p["inverse_map_gradient"]
                        Hm=m["inverse_map_gradient"].swapaxes(1,2)@m["metric"]@m["inverse_map_gradient"]
                        for key,actual,value in [
                            ("induced_tensor",(Hp-Hm)/(2*h),predicted["common_induced_tensor"]),
                            ("moving_actual_anchor_tensor",(p["target_tensor"]-m["target_tensor"])/(2*h),
                             predicted["common_target_tensor"])]:
                            error=R.white@(actual-value)@R.white.swapaxes(1,2)
                            size=R.white@value@R.white.swapaxes(1,2)
                            relative=float(np.max(np.linalg.norm(error,axis=(1,2))/
                                np.maximum(1.,np.linalg.norm(size,axis=(1,2)))))
                            maxima[key]=max(maxima[key],relative)
                rec=dict(step=h,maximum_metric_scaled_matrix_errors=maxima,
                    plus_serial=plus["read"]["serial"],minus_serial=minus["read"]["serial"],
                    physical_and_inverse_chart_anchor_changes_included=True,
                    no_eigenvector_derivative=True)
                self.finite_difference.append(rec);self.save_summary()
                emit("JOINT_ACTUAL_ANCHOR_DIFFERENCE",rec)
                if max(maxima.values())>self.cfg["response_difference_tolerance"]:
                    raise ArithmeticError("The coupled actual-anchor response failed its physical difference")
        finally:
            self.reference=selected_reference
            self.save_summary()

    def run(self):
        state=self.evaluate(self.start_coeff.copy(),"new-joint-anchor-design-input",restore=True)
        self.initial_read=state["read"]
        expected=[row for row in self.old_summary["evaluations"]
                  if row["serial"]==self.cfg["selected_evaluation_serial"]]
        if len(expected)!=1:
            raise ArithmeticError("The selected previous physical world is ambiguous")
        anchor_error=state["read"]["frames"][self.reference.anchor_index]["maximum_sampled_metric_error"]
        if anchor_error>self.cfg["anchor_self_metric_tolerance"]:
            raise ArithmeticError("The actual moving anchor has an inconsistent self-reading")
        self.reference_comparison=dict(old_fixed_reference_error=expected[0]["maximum_sampled_metric_error"],
            new_current_anchor_reference_error=state["read"]["maximum_sampled_metric_error"],
            anchor_self_error=anchor_error,
                    same_physical_world_but_different_reference=not bool(self.cfg.get("restore_current_actual_reference")),
            comparison_is_not_a_decrease_at_the_old_fixed_metric=not bool(self.cfg.get("restore_current_actual_reference")),
            zero_reference_equations_beyond_the_current_anchor_forward=True)
        if self.cfg.get("restore_current_actual_reference"):
            if abs(expected[0]["maximum_sampled_metric_error"]-state["read"]["maximum_sampled_metric_error"])>3e-9:
                raise ArithmeticError("The restored current anchor target changed at the selected world")
            self.reference_comparison["exact_prior_metric_read_restored"]=True
        emit("JOINT_ACTUAL_ANCHOR_BASELINE",self.reference_comparison)
        self.initial_chart_certificate=dict(self.old_summary["final_chart_certificate"],
            restored_unchanged_physical_world_certificate=True)
        state["all_time_certificate"]=self.initial_chart_certificate
        layout=self.geometry_layout(self.times,self.cfg["geometry"],"working")
        geo=self.initial_geometry()
        self.initial_read["geometry"]=geo
        self.initial_read["working_geometry_restored_without_repeating_all_pairs"]=True
        self.save_summary()
        checked=not self.cfg.get("check_response_difference",True)
        for iteration in range(self.cfg["physical_iterations"]):
            self.reference=state["reference"]
            groups=self.complete_responses(state,iteration)
            direction,model=self.uniform_direction(state,groups,iteration)
            if not checked:
                self.response_difference(state,groups,direction);checked=True
            trials=[];selected=None
            old_error=state["read"]["maximum_sampled_metric_error"]
            for amplitude in self.cfg["amplitudes"]:
                coeff=state["physical_coeff"]+amplitude*direction
                scans=[f["bending"].scan(
                    f["W"]+amplitude*self.basis.jets(direction,t,scalars=self.scalars),
                    maximum_rows=0,tolerance=2e-9,lower_metric_floor=.05)["read"]
                    for t,f in zip(self.times,state["fields"])]
                trial=dict(amplitude=amplitude,dense_core=scans,accepted=False)
                if any(v["bending_violations"] or v["metric_violations"] for v in scans):
                    trial["rejection"]="dense_actual_bending_gate";trials.append(trial);continue
                label="joint-anchor-iteration-%02d-amplitude-%g"%(iteration,amplitude)
                g=self.geometry(coeff,layout,label)
                trial["geometry"]=g
                if (g["maximum_sampled_curvature"]>max(1/self.cfg["radius"],geo["maximum_sampled_curvature"])+1e-8
                    or g["maximum_ball_residual"]>max(self.cfg["ball_tolerance"],geo["maximum_ball_residual"]+1e-10)
                    or g["initial_sampled_diameter"]>self.cfg["initial_diameter_limit"]):
                    trial["rejection"]="complete_sampled_geometry";trials.append(trial);continue
                try:
                    candidate=self.evaluate(coeff,label)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    trial.update(rejection="actual_chart_or_anchor_read",error=repr(err))
                    trials.append(trial);continue
                trial.update(evaluation_serial=candidate["read"]["serial"],
                    maximum_sampled_metric_error=candidate["read"]["maximum_sampled_metric_error"],
                    objective=candidate["read"]["objective"],
                    actual_reference_definition_sha256=candidate["reference"].definition_sha256)
                if (candidate["read"]["maximum_sampled_metric_error"]<
                    old_error-self.cfg["required_metric_decrease"]
                    and candidate["read"]["minimum_sampled_jacobian"]>.04):
                    charts=[]
                    for frame in candidate["fields"]:
                        chart=green.Chart(self.R.reg,frame["chart"]);chart.constant=frame["shift"]
                        charts.append(chart)
                    certificate=orientation.certify(charts,self.R.reg,self.cfg["orientation_sectors"])
                    trial["all_time_material_chart_certificate"]=certificate
                    if not certificate["regular_everywhere"]:
                        trial["rejection"]="complete_time_material_chart";trials.append(trial);continue
                    candidate["all_time_certificate"]=certificate
                    candidate["reference"].certificate=certificate
                    candidate["reference"].save_manifest()
                    trial["accepted"]=True;trials.append(trial);selected=(candidate,g);break
                trial["rejection"]="actual_joint_anchor_tensor_merit";trials.append(trial)
            self.steps.append(dict(iteration=iteration,model_index=iteration,
                trials=trials,accepted=selected is not None,
                actual_reference_moves_with_the_physical_candidate=True))
            self.save_summary()
            emit("JOINT_ACTUAL_ANCHOR_STEP",dict(iteration=iteration,accepted=selected is not None,
                tried_amplitudes=len(trials),previous_joint_error=old_error,
                selected_joint_error=selected[0]["read"]["maximum_sampled_metric_error"] if selected else None))
            if selected is None:
                break
            state,geo=selected
            np.savez_compressed(self.out/("accepted-joint-anchor-world-%02d.npz"%iteration),
                physical_coefficients=state["physical_coeff"],
                charts=np.stack([f["chart"] for f in state["fields"]]),
                shifts=np.stack([f["shift"] for f in state["fields"]]),times=self.times,
                reference_definition_sha256=state["reference"].definition_sha256)
        self.reference=state["reference"]
        self.certificate=state["all_time_certificate"]
        self.reference.certificate=self.certificate
        self.reference.save_manifest()
        emit("JOINT_ACTUAL_ANCHOR_CHART_CERTIFICATE",self.certificate)
        for i,description in enumerate(self.cfg["held"]):
            lay=self.geometry_layout(np.linspace(0,1,17),description,"held-%d"%i)
            rec=self.held_read(state,lay,"joint-anchor-held-%d"%i)
            self.held.append(rec);self.save_summary()
            emit("JOINT_ACTUAL_ANCHOR_HELD",dict(layout=i,
                maximum_sampled_metric_error=rec["maximum_sampled_metric_error"],
                maximum_sampled_curvature=rec["geometry"]["maximum_sampled_curvature"],
                maximum_ball_residual=rec["geometry"]["maximum_ball_residual"],
                initial_sampled_diameter=rec["geometry"]["initial_sampled_diameter"]))
        for name in ["fixed_true_frame_reference.npz","fixed_true_frame_reference_manifest.json"]:
            shutil.copy2(self.reference.folder/name,self.out/name)
        retained=self.out/"retained_true_frame_queries";retained.mkdir(exist_ok=True)
        for file in set(self.reference.query_files.values()):
            digest=hashlib.sha256(file.read_bytes()).hexdigest()
            shutil.copy2(file,retained/(digest+".npz"))
        np.savez_compressed(self.out/"final_cartesian_world_and_two_global_charts.npz",
            physical_coefficients=state["physical_coeff"],
            charts=np.stack([f["chart"] for f in state["fields"]]),
            shifts=np.stack([f["shift"] for f in state["fields"]]),times=self.times,
            original_shape=self.R.data["shape"],reference=self.R.data["reference"],
            archived_unused_scalar=self.R.data["scalar"],
            reference_kind="final frozen actual anchor after joint candidate design",
            reference_file="fixed_true_frame_reference.npz",
            physical_basis=self.cfg["physical_basis"],cartesian_knots=self.basis.knots,
            cartesian_controls=self.basis.controls,fixed_spectral_temperature=0.,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        self.final_reference_frozen=True
        self.save_summary()


if __name__=="__main__":
    JointActualAnchor(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()
