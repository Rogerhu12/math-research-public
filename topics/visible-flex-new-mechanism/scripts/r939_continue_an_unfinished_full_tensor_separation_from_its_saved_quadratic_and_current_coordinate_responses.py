"""Continue an unfinished finite separation without repeating paid models or coordinate responses.

The fixed true-frame metric and selected physical world stay unchanged
at entry. Restore the last quadratic, all its hard/metric rows, its
direction, and the already paid current coordinate responses. Add only
new separation rows. Actual finite geometry and tensor checks still
decide acceptance.
"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np

import r939_continue_all_column_uniform_tensor_steps_on_one_true_frame_metric_and_a_refined_whole_time_chart_proof as source

previous=source.previous
qp=source.parent.qp


class RetainedSeparation(source.TrueFrameContinuation):
    def save_summary(self):
        super().save_summary()
        if not hasattr(self,"retained_separation"):
            return
        file=self.out/"summary.json"
        data=json.loads(file.read_text())
        data["resumed_retained_separation"]=self.retained_separation
        file.write_text(json.dumps(previous.plain(data),indent=2,allow_nan=False)+"\n")

    def held_read(self,state,layout,label):
        if np.array_equal(state["physical_coeff"],self.start_coeff):
            i=int(layout["name"].split("-")[-1])
            previous.emit("RETAINED_UNCHANGED_HELD_READ",dict(layout=i,
                no_old_target_or_physical_read_repeated=True))
            return dict(self.old_summary["held"][i],unchanged_held_read_restored=True)
        return super().held_read(state,layout,label)

    def uniform_direction(self,state,groups,iteration):
        if iteration:
            return super().uniform_direction(state,groups,iteration)
        if not np.array_equal(state["physical_coeff"],self.start_coeff):
            raise ArithmeticError("The retained model belongs to a different world")
        master=self.selected/self.cfg["retained_master_file"]
        saved_direction=self.selected/self.cfg["retained_direction_file"]
        with np.load(master) as z:
            H=z["H"].copy();C=z["C"].copy();upper=z["upper"].copy()
            hard_count=int(z["hard_rows"])
            requested=float(z["requested_error"])
        with np.load(saved_direction) as z:
            direction=z["physical_direction"].copy()
            rho=float(z["model_slack"])
            if requested!=float(z["requested_error"]):
                raise ArithmeticError("The retained finite target changed")
        expected=self.cfg["requested_uniform_fraction"]*state["read"]["maximum_sampled_metric_error"]
        if abs(requested-expected)>2e-12:
            raise ArithmeticError("The retained world or fixed metric changed")
        n=self.basis.count
        if H.shape!=(n,n) or C.shape[1]!=n or len(direction)!=n:
            raise ArithmeticError("The retained physical column space changed")
        hard_C,hard_b=[C[:hard_count].copy()],[upper[:hard_count].copy()]
        metric_C,metric_b=[C[hard_count:].copy()],[upper[hard_count:].copy()]
        folder=self.out/"retained-unfinished-separation"
        folder.mkdir(exist_ok=True)
        files=[]
        for file in [master,saved_direction]:
            shutil.copy2(file,folder/file.name)
            files.append(dict(name=file.name,bytes=file.stat().st_size,
                sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
        old=self.old_summary["new_uniform_models"][-1]
        self.retained_separation=dict(
            source_run=self.cfg["selected_input_run"],
            source_iteration=self.cfg["retained_iteration"],
            retained_hard_rows=hard_count,retained_metric_rows=len(upper)-hard_count,
            requested_error=requested,restored_phase_metric_slack=rho,
            previous_quadratics_not_repeated=len(old["exchanges"]),
            retained_files=files)
        previous.emit("RETAINED_UNFINISHED_SEPARATION",self.retained_separation)
        for step in self.old_summary["steps"]:
            rows=[]
            for trial in step["trials"]:
                row={k:trial[k] for k in ["amplitude","accepted","rejection","evaluation_serial"] if k in trial}
                row["dense_bending_violations"]=sum(v["bending_violations"] for v in trial["dense_core"])
                row["dense_metric_violations"]=sum(v["metric_violations"] for v in trial["dense_core"])
                if "geometry" in trial:
                    row["geometry"]={k:trial["geometry"][k] for k in [
                        "maximum_sampled_curvature","maximum_ball_residual","initial_sampled_diameter"]}
                rows.append(row)
            previous.emit("RETAINED_OLD_PHYSICAL_TRIALS",dict(iteration=step["iteration"],trials=rows))
        exchanges,final_scan=[],None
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
        read = dict(iteration=iteration, resumed_retained_separation=self.retained_separation,
                    requested_error=requested, phase_metric_slack=rho,
                    exchanges=exchanges, final_metric_scans=all_reads,
                    maximum_sampled_position_step=actual_pos, coefficient_norm=norm,
                    all_columns=self.basis.count, quadratic_is_not_a_finite_shape_certificate=True)
        self.uniform_models.append(read)
        self.save_summary()
        if norm < 1e-13:
            raise ArithmeticError("The uniform metric program returned a zero physical direction")
        return direction, read



if __name__=="__main__":
    RetainedSeparation(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()
