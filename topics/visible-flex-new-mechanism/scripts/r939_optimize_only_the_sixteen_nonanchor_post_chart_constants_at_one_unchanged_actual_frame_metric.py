"""Optimize only sixteen post-chart constants at one unchanged actual-frame metric.

The anchor constant is fixed. Every physical image, spatial chart Jacobian,
coordinate equation and physical two-jet is unchanged. New target queries
are actual queries of the same retained reference, never a fitted metric.
This is a material-registration calculation, not new image displacement.
"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

import r939_include_every_failed_independent_geometry_time_in_the_complete_actual_anchor_sphere_constraints as parent

emit=parent.emit
qp=parent.qp


class PostChartConstants(parent.ObservedActualAnchor):
    def __init__(self,cfg,out):
        self.shift_trials=[]
        self.shift_models=[]
        self.shift_steps=[]
        self.shift_baseline=None
        self.shift_final=None
        self.shift_held=None
        super().__init__(cfg,out)

    def save_summary(self):
        super().save_summary()
        file=self.out/"summary.json"
        data=json.loads(file.read_text())
        data.update(common_reference_kind="the unchanged actual 475040 middle frame with its original chart",
            common_metric_frozen=True,candidate_comparisons_change_the_reference=False,
            physical_images_and_all_their_jets_unchanged=True,
            new_physical_steps=0,new_coordinate_right_sides_for_constant_changes=0,
            original_material_motion_bound_not_transferred_to_new_labels=True,
            exact_cap_metric_for_shifted_maps_not_assumed=True,
            post_chart_baseline=self.shift_baseline,
            post_chart_trials=self.shift_trials,post_chart_models=self.shift_models,
            post_chart_steps=self.shift_steps,post_chart_final=self.shift_final,
            post_chart_independent_read=self.shift_held)
        file.write_text(json.dumps(parent.previous.plain(data),indent=2,allow_nan=False)+"\n")

    def regions(self,state):
        result=[]
        identity=np.eye(len(self.times))
        for it,(t,frame) in enumerate(zip(self.times,state["fields"])):
            for k,point in enumerate([frame["point"]]+list(frame["tails"])):
                result.append(dict(name="native-%02d-region-%d"%(it,k),
                    time=float(t),weights=identity[it],point=point,
                    original_coordinates=point["coordinates"].copy(),
                    original_metric=point["metric"],original_jacobian=point["map_gradient"],
                    native_time=it,native_region=k))
        for frame in state["observed_fields"]:
            point=frame["point"]
            result.append(dict(name="promoted-%d-time-%02d"%(frame["layout"],frame["layout_time"]),
                time=frame["time"],weights=frame["time_weights"],point=point,
                original_coordinates=point["coordinates"].copy(),
                original_metric=point["metric"],original_jacobian=point["map_gradient"],
                promoted_layout=frame["layout"],promoted_time=frame["layout_time"]))
        return result

    def read_regions(self,base,constants,tag):
        if np.any(constants[self.anchor]!=0):
            raise ArithmeticError("The one actual reference chart was moved")
        before_queries=self.reference.queries
        before_points=self.reference.physical_point_queries
        result=[];reads=[]
        for index,region in enumerate(base):
            delta=region["weights"]@constants
            coordinates=region["original_coordinates"]+delta
            point=self.point(region["original_metric"],coordinates,region["original_jacobian"])
            row=dict(name=region["name"],time=region["time"],
                maximum_sampled_metric_error=float(np.max(abs(
                    np.linalg.eigvalsh(point["relative_tensor"])-1))),
                minimum_sampled_jacobian=float(np.min(point["chart_jacobian"])))
            reads.append(row)
            result.append(dict(region,point=point))
            np.savez_compressed(self.out/("%s-region-%03d.npz"%(tag,index)),
                coordinates=coordinates,target_tensor=point["target_tensor"],
                target_tensor_gradient=point["target_tensor_gradient"],
                relative_tensor=point["relative_tensor"],time=region["time"],
                nodal_constants=constants,reference_definition_sha256=self.reference.definition_sha256)
        read=dict(label=tag,regions=reads,
            maximum_sampled_metric_error=max(v["maximum_sampled_metric_error"] for v in reads),
            minimum_sampled_jacobian=min(v["minimum_sampled_jacobian"] for v in reads),
            new_target_queries=self.reference.queries-before_queries,
            new_anchor_physical_point_queries=self.reference.physical_point_queries-before_points,
            reference_definition_sha256=self.reference.definition_sha256,
            physical_images_identical=True,all_spatial_map_gradients_identical=True,
            new_coordinate_or_physical_response_equations=0)
        emit("POST_CHART_ACTUAL_READ",{k:v for k,v in read.items() if k!="regions"})
        return result,read

    def scan(self,region,direction,epsilon,maximum_rows,slack):
        point=region["point"]
        G=point["target_tensor"];dG=point["target_tensor_gradient"]
        H=point["common_induced_tensor"]
        displacement=region["weights"][self.free]@direction.reshape(len(self.free),2)
        delta=np.einsum("nija,a->nij",dG,displacement)
        white=np.linalg.inv(np.linalg.cholesky(G))
        hard_C=[];hard_b=[];soft_C=[];soft_b=[];reads={}
        for kind,value,coefficient,basefactor,is_hard in [
                ("target_positive",(1-self.cfg["linear_target_floor"])*G+delta,
                    -1.,1-self.cfg["linear_target_floor"],True),
                ("upper",(1+epsilon)*(G+delta)-H,-(1+epsilon),None,False),
                ("lower",H-(1-epsilon)*(G+delta),1-epsilon,None,False)]:
            matrix=white@value@white.swapaxes(1,2)
            matrix=.5*(matrix+matrix.swapaxes(1,2))
            eigenvalue,eigenvector=np.linalg.eigh(matrix)
            tolerance=self.cfg["shift_cut_tolerance"]+(0. if is_hard else slack)
            violated=np.flatnonzero(eigenvalue[:,0]<-tolerance)
            ids=violated[np.argsort(eigenvalue[violated,0])[:int(maximum_rows)]]
            reads[kind+"_minimum_eigenvalue"]=float(eigenvalue[:,0].min())
            reads[kind+"_violations"]=len(violated)
            if not len(ids):continue
            rays=(white[ids].swapaxes(1,2)@eigenvector[ids,:,0,None])[...,0]
            gradient=np.einsum("ni,nija,nj->na",rays,dG[ids],rays)
            rows=coefficient*np.einsum("k,na->nka",region["weights"][self.free],gradient).reshape(len(ids),-1)
            g=np.einsum("ni,nij,nj->n",rays,G[ids],rays)
            h=np.einsum("ni,nij,nj->n",rays,H[ids],rays)
            bounds=(basefactor*g if is_hard else
                    ((1+epsilon)*g-h if kind=="upper" else h-(1-epsilon)*g))
            if is_hard:hard_C.append(rows);hard_b.append(bounds)
            else:soft_C.append(rows);soft_b.append(bounds)
        return hard_C,hard_b,soft_C,soft_b,reads

    def direction(self,regions,error,iteration):
        n=2*len(self.free);trust=float(self.cfg["shift_trust"])
        hard_C=[np.eye(n),-np.eye(n)]
        hard_b=[np.full(n,trust),np.full(n,trust)]
        soft_C=[];soft_b=[]
        direction=np.zeros(n);slack=0.
        epsilon=float(self.cfg["shift_target_fraction"])*error
        exchanges=[]
        for exchange in range(self.cfg["shift_exchanges"]):
            added_h=added_s=0;scans=[]
            for region in regions:
                ch,bh,cs,bs,read=self.scan(region,direction,epsilon,
                    self.cfg["shift_rays_per_region"],slack)
                hard_C.extend(ch);hard_b.extend(bh);soft_C.extend(cs);soft_b.extend(bs)
                added_h+=sum(len(v) for v in bh);added_s+=sum(len(v) for v in bs)
                scans.append(dict(name=region["name"],**read))
            if added_h+added_s==0:
                exchanges.append(dict(exchange=exchange,no_new_rows=True,scans=scans))
                break
            Ch=np.vstack(hard_C);bh=np.concatenate(hard_b)
            Cs=np.vstack(soft_C) if soft_C else np.empty((0,n))
            bs=np.concatenate(soft_b) if soft_b else np.empty(0)
            C=np.vstack([Ch,Cs]);upper=np.r_[bh,bs];H=np.eye(n)
            name="post-chart-master-%02d-%02d"%(iteration,exchange)
            np.savez_compressed(self.out/(name+".npz"),H=H,C=C,upper=upper,
                hard_rows=len(bh),requested_error=epsilon,
                current_nodal_constants=self.current_constants,
                prior_direction=direction)
            stream=io.StringIO()
            try:
                with contextlib.redirect_stdout(stream):
                    proposal,kkt=qp.solve_many_curvature_qp(H,np.zeros(n),C,upper,len(bh),
                        feasibility_tolerance=5e-8,stationarity_tolerance=3e-6,
                        maximum_iterations=400)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                exchanges.append(dict(exchange=exchange,error=repr(err),
                    no_new_checked_quadratic=True,scans=scans))
                emit("POST_CHART_QUADRATIC_REJECTION",dict(iteration=iteration,exchange=exchange,error=repr(err)))
                break
            finally:
                (self.out/(name+".txt")).write_text(stream.getvalue())
            direction=proposal;slack=float(kkt["minimum_common_curvature_shortfall"])
            exchanges.append(dict(exchange=exchange,added_hard_rows=added_h,
                added_metric_rows=added_s,model_slack=slack,kkt=kkt))
            np.savez_compressed(self.out/(name+"-direction.npz"),
                direction=direction,requested_error=epsilon,model_slack=slack)
            emit("POST_CHART_QUADRATIC",dict(iteration=iteration,exchange=exchange,
                hard_rows=len(bh),metric_rows=len(bs),model_slack=slack,
                maximum_inequality_violation=kkt["maximum_inequality_violation"],
                stationarity=kkt["stationarity_relative_error"]))
            self.shift_models.append(dict(iteration=iteration,exchange=exchange,
                requested_error=epsilon,hard_rows=len(bh),metric_rows=len(bs),
                kkt=kkt))
            self.save_summary()
        final=[dict(name=region["name"],**self.scan(region,direction,epsilon,0,slack)[-1])
               for region in regions]
        read=dict(iteration=iteration,requested_error=epsilon,phase_metric_slack=slack,
            coefficient_norm=float(np.linalg.norm(direction)),exchanges=exchanges,
            final_affine_scans=final,actual_shifted_target_checks_still_required=True,
            fixed_reference_definition_sha256=self.reference.definition_sha256)
        return direction,read

    def run(self):
        state=self.evaluate(self.start_coeff.copy(),"unchanged-world-for-post-chart-constants",
                            restore=True,with_adjoint=False)
        self.initial_read=state["read"]
        self.initial_read["geometry"]=self.initial_geometry()
        self.promoted_final_geometry=[self.retained_geometry_by_name[v["name"]]
                                      for v in self.observation_specs]
        self.anchor=int(self.cfg["true_reference_frame"])
        self.free=np.delete(np.arange(len(self.times)),self.anchor)
        base=self.regions(state)
        baseline=float(state["read"]["maximum_sampled_metric_error"])
        expected=float(self.cfg["expected_joint_baseline"])
        if abs(baseline-expected)>3e-9:
            raise ArithmeticError("The unchanged world or fixed actual reference does not match")
        reference_hash=self.reference.definition_sha256
        if reference_hash!=self.cfg["expected_reference_sha256"]:
            raise ArithmeticError("The actual reference definition is not the registered input")
        if self.forward_solves or self.adjoint_solves:
            raise ArithmeticError("A post-chart constant must not cause a new coordinate equation")
        self.shift_baseline=dict(maximum_sampled_metric_error=baseline,regions=len(base),
            free_constants=2*len(self.free),actual_reference_sha256=reference_hash,
            restored_forward_fields=self.reused_forward_fields,
            original_reference_and_derivative_checks_not_repeated=True)
        emit("POST_CHART_BASELINE",self.shift_baseline)
        self.current_constants=np.zeros((len(self.times),2))
        current=base;current_read=dict(maximum_sampled_metric_error=baseline)
        self.save_summary()
        for iteration in range(self.cfg["shift_iterations"]):
            direction,model=self.direction(current,current_read["maximum_sampled_metric_error"],iteration)
            if np.linalg.norm(direction)<1e-12:
                self.shift_steps.append(dict(iteration=iteration,model=model,accepted=False,
                    zero_checked_direction=True))
                self.save_summary();break
            nodal=np.zeros_like(self.current_constants)
            nodal[self.free]=direction.reshape(len(self.free),2)
            trials=[];selected=None
            old_error=current_read["maximum_sampled_metric_error"]
            for amplitude in self.cfg["shift_amplitudes"]:
                constants=self.current_constants+float(amplitude)*nodal
                tag="post-chart-trial-%03d"%len(self.shift_trials)
                trial=dict(iteration=iteration,amplitude=amplitude,label=tag,accepted=False)
                try:
                    candidate,read=self.read_regions(base,constants,tag)
                    trial.update(read)
                    if read["maximum_sampled_metric_error"]<old_error-self.cfg["required_metric_decrease"]:
                        trial["accepted"]=True
                        selected=(candidate,read,constants)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    trial.update(error=repr(err),rejection="actual_same_reference_query")
                trials.append(trial);self.shift_trials.append(trial)
                self.save_summary()
                if selected is not None:break
            self.shift_steps.append(dict(iteration=iteration,model=model,trials=trials,
                accepted=selected is not None,physical_images_unchanged=True))
            if selected is None:
                self.save_summary();break
            current,current_read,self.current_constants=selected
            self.shift_final=dict(current_read,nodal_constants=self.current_constants.tolist())
            np.savez_compressed(self.out/("accepted-post-chart-%02d.npz"%iteration),
                physical_coefficients=state["physical_coeff"],nodal_constants=self.current_constants,
                charts=np.stack([f["chart"] for f in state["fields"]]),
                shifts=np.stack([f["shift"] for f in state["fields"]])+self.current_constants,
                times=self.times,reference_definition_sha256=reference_hash)
            emit("POST_CHART_STEP",dict(iteration=iteration,old_error=old_error,
                selected_error=current_read["maximum_sampled_metric_error"],
                reference_definition_sha256=reference_hash,new_physical_steps=0))
            self.save_summary()

        # Reuse the existing exact spatial/time determinant proof: adding a
        # spatial constant, interpolated by the same time spline, changes no J.
        self.certificate=dict(self.old_summary["final_chart_certificate"],
            unchanged_spatial_jacobian_after_smooth_post_chart_translation=True)
        self.reference.certificate=self.certificate
        self.shift_final=dict(current_read,nodal_constants=self.current_constants.tolist(),
            reference_definition_sha256=reference_hash,all_physical_images_unchanged=True,
            final_chart_certificate=self.certificate)
        shifts=np.stack([f["shift"] for f in state["fields"]])+self.current_constants
        final_fields=[]
        for it,f in enumerate(state["fields"]):
            with np.load(self.out/f["saved_field"]) as z:
                arrays={key:z[key].copy() for key in z.files}
            native=[r["point"] for r in current
                    if r.get("native_time")==it]
            arrays.update(chart_shift=shifts[it],coordinates=native[0]["coordinates"],
                relative_tensor=native[0]["relative_tensor"])
            for k,point in enumerate(native[1:]):
                arrays["tail%d_coordinates"%k]=point["coordinates"]
                arrays["tail%d_relative_tensor"%k]=point["relative_tensor"]
            name="field-post-chart-final-time-%02d.npz"%it
            np.savez_compressed(self.out/name,**arrays)
            final_fields.append(name)
        self.shift_final["field_pattern"]="field-post-chart-final-time-{it:02d}.npz"
        self.shift_final["unchanged_working_geometry"]=self.initial_read["geometry"]
        self.shift_final["unchanged_promoted_geometry"]=self.promoted_final_geometry
        self.shift_final["resumption_must_keep_canonical_zero_shifts_false"]=True

        # The independent layout has never entered a constant model. Its
        # physical geometry is the same world, so no old pair test is repeated.
        layout=self.geometry_layout(np.linspace(0,1,self.cfg["shift_validation_times"]),
            self.cfg["shift_validation_layout"],"post-chart-independent")
        CC=CubicSpline(self.times,np.stack([f["chart"] for f in state["fields"]]))(layout["times"])
        SS=CubicSpline(self.times,shifts)(layout["times"])
        independent=[];target_before=self.reference.queries;points_before=self.reference.physical_point_queries
        for it,(t,W0,cc,shift) in enumerate(zip(layout["times"],layout["base"],CC,SS)):
            W=W0+self.basis.jets(state["physical_coeff"],float(t),scalars=layout["scalars"])
            P=np.moveaxis(W[1:3],0,-1);I=P.swapaxes(1,2)@P
            chart=parent.green.Chart(self.R.reg,cc);chart.constant=shift
            pos,J=chart.get(layout["X"],layout["U"])
            point=self.point(I,pos.reshape(-1,2),J.reshape(-1,2,2))
            error=float(np.max(abs(np.linalg.eigvalsh(point["relative_tensor"])-1)))
            independent.append(dict(time=float(t),maximum_sampled_metric_error=error))
            np.savez_compressed(self.out/("post-chart-independent-time-%02d.npz"%it),
                world_six_jets=W,metric=I,coordinates=pos,coordinate_jacobian=J,
                relative_tensor=point["relative_tensor"],chart_coefficients=cc,chart_shift=shift,time=t)
        self.shift_held=dict(layout=self.cfg["shift_validation_layout"],frames=independent,
            maximum_sampled_metric_error=max(v["maximum_sampled_metric_error"] for v in independent),
            new_target_queries=self.reference.queries-target_before,
            new_anchor_physical_point_queries=self.reference.physical_point_queries-points_before,
            no_new_geometry_certificate_claimed=True,
            original_known_curvature_failure_is_not_repaired_by_material_labels=True)
        emit("POST_CHART_INDEPENDENT_READ",{k:v for k,v in self.shift_held.items() if k!="frames"})
        self.reference.save_manifest()
        for name in ["fixed_true_frame_reference.npz","fixed_true_frame_reference_manifest.json"]:
            shutil.copy2(self.reference.folder/name,self.out/name)
        manifest_file=self.out/"fixed_true_frame_reference_manifest.json"
        manifest=json.loads(manifest_file.read_text())
        manifest.update(reference_changes_between_joint_candidate_designs=False,
            entire_post_chart_search_uses_this_one_unchanged_reference=True,
            exact_cap_metric_for_shifted_maps_not_assumed=True)
        manifest_file.write_text(json.dumps(manifest,indent=2)+"\n")
        retained=self.out/"retained_true_frame_queries";retained.mkdir(exist_ok=True)
        for file in set(self.reference.query_files.values()):
            digest=hashlib.sha256(file.read_bytes()).hexdigest()
            shutil.copy2(file,retained/(digest+".npz"))
        np.savez_compressed(self.out/"final_cartesian_world_and_two_global_charts.npz",
            physical_coefficients=state["physical_coeff"],
            charts=np.stack([f["chart"] for f in state["fields"]]),shifts=shifts,times=self.times,
            original_shape=self.R.data["shape"],reference=self.R.data["reference"],
            archived_unused_scalar=self.R.data["scalar"],
            reference_kind="one unchanged actual middle frame throughout post-chart constant search",
            reference_file="fixed_true_frame_reference.npz",
            physical_basis=self.cfg["physical_basis"],cartesian_knots=self.basis.knots,
            cartesian_controls=self.basis.controls,fixed_spectral_temperature=0.,
            fixed_exponent_shift=self.cfg["exponent_shift"])
        if hashlib.sha256((self.out/"fixed_true_frame_reference.npz").read_bytes()).hexdigest()!=reference_hash:
            raise ArithmeticError("The saved fixed actual reference changed")
        self.final_reference_frozen=True
        self.save_summary()


if __name__=="__main__":
    PostChartConstants(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()
