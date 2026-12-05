"""Continue the single retained unsolved quadratic with a bounded original-KKT solve.

The older ten and newer six completed models are restored, never solved again.
If the still-pending problem has no checked numerical solution, retain that
failure and test the last checked direction only by the actual physical gates.
This does not claim a completed affine separation.
"""
import contextlib
import hashlib
import io
import json
import shutil
import signal
import time
import sys
from pathlib import Path

import numpy as np

import r939_continue_all_column_uniform_tensor_steps_on_one_true_frame_metric_and_a_refined_whole_time_chart_proof as source

previous=source.previous
import r939_solve_the_unchanged_physical_quadratic_by_sparse_splitting_and_check_every_original_primal_dual_equation as qp


def saved_record(file,tag):
    records=[json.loads(line[len(tag)+1:]) for line in file.read_text().splitlines()
             if line.startswith(tag+" ")]
    if not records:
        raise ArithmeticError("No retained original-KKT record in "+str(file))
    return records[-1]


def bounded_solve(out,tag,H,C,upper,hard_count,cfg):
    stream=io.StringIO();started=time.perf_counter()
    old_handler=signal.getsignal(signal.SIGALRM)
    old_timer=signal.getitimer(signal.ITIMER_REAL)
    def expired(signum,frame):
        raise TimeoutError("The previously unsolved original quadratic reached its bounded wall time")
    signal.signal(signal.SIGALRM,expired)
    signal.setitimer(signal.ITIMER_REAL,float(cfg["pending_quadratic_wall_seconds"]))
    result=None;error=None
    try:
        with contextlib.redirect_stdout(stream):
            result=qp.solve_many_curvature_qp(H,np.zeros(len(H)),C,upper,hard_count,
                feasibility_tolerance=5e-8,stationarity_tolerance=3e-6,
                maximum_iterations=cfg["quadratic_iterations"])
    except (ArithmeticError,ValueError,TimeoutError,np.linalg.LinAlgError) as exc:
        error=repr(exc)
    finally:
        signal.setitimer(signal.ITIMER_REAL,0.)
        signal.signal(signal.SIGALRM,old_handler)
        if old_timer[0]>0:
            signal.setitimer(signal.ITIMER_REAL,max(.001,old_timer[0]-(time.perf_counter()-started)),old_timer[1])
        file=out/(tag+".txt");file.write_text(stream.getvalue())
    read=dict(tag=tag,accepted_original_KKT=result is not None,error=error,
        wall_seconds=time.perf_counter()-started,stdout_bytes=file.stat().st_size,
        stdout_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
        no_completed_old_model_resolved=True)
    (out/(tag+"-attempt.json")).write_text(json.dumps(read)+"\n")
    previous.emit("BOUNDED_PENDING_QUADRATIC",read)
    return result,read


class BoundedRetainedSeparation(source.TrueFrameContinuation):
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
        partial=Path(self.cfg["retained_partial_directory"])
        master=partial/self.cfg["pending_master_file"]
        saved_direction=partial/self.cfg["last_checked_direction_file"]
        checked_master=partial/self.cfg["last_checked_master_file"]
        checked_stdout=partial/self.cfg["last_checked_stdout_file"]
        with np.load(master) as z:
            H=z["H"].copy();C=z["C"].copy();upper=z["upper"].copy()
            hard_count=int(z["hard_rows"])
            requested=float(z["requested_error"])
            pending_prior=z["prior_direction"].copy()
        with np.load(saved_direction) as z:
            direction=z["physical_direction"].copy()
            rho=float(z["model_slack"])
            if requested!=float(z["requested_error"]):
                raise ArithmeticError("The retained finite target changed")
        if not np.array_equal(direction,pending_prior):
            raise ArithmeticError("The pending matrix does not retain the last checked direction")
        checked=saved_record(checked_stdout,"WHITENED_QP_KKT")
        with np.load(checked_master) as z:
            oldH,oldC,oldb=z["H"].copy(),z["C"].copy(),z["upper"].copy()
            old_hard=int(z["hard_rows"])
        if not np.array_equal(oldH,H) or not checked["solver_success"]:
            raise ArithmeticError("The retained completed model changed")
        multipliers=np.asarray(checked["multipliers"],dtype=float)
        relaxed=oldb+rho*(np.arange(len(oldb))>=old_hard)
        residual=oldC@direction-relaxed
        gradient=H@direction;dualgrad=oldC.T@multipliers
        prior_check=dict(maximum_inequality_violation=max(0.,float(residual.max())),
            maximum_hard_boundary_violation=max(0.,float((oldC@direction-oldb)[:old_hard].max())),
            stationarity_relative_error=float(np.linalg.norm(gradient+dualgrad))/max(
                1.,float(np.linalg.norm(gradient)),float(np.linalg.norm(dualgrad))),
            complementarity_relative_error=float(np.max(abs(multipliers*residual)))/max(
                1.,abs(float(direction@gradient)),abs(float(multipliers@relaxed))),
            dual_nonnegativity_error=max(0.,float(-multipliers.min())))
        if (prior_check["maximum_inequality_violation"]>5e-8*max(1.,float(abs(relaxed).max()))
            or prior_check["maximum_hard_boundary_violation"]>5e-8*max(1.,float(abs(oldb[:old_hard]).max()))
            or max(prior_check[k] for k in ["stationarity_relative_error",
                "complementarity_relative_error","dual_nonnegativity_error"])>3e-6):
            raise ArithmeticError("The retained last completed original KKT no longer checks")
        qp._WARM.clear()
        qp._WARM.update(identity=hashlib.sha256(H.tobytes()+np.zeros(len(H)).tobytes()).hexdigest(),
                        physical_direction=direction.copy())
        previous.emit("RESTORED_SIXTH_COMPLETED_MODEL",prior_check)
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
        for file in [master,saved_direction,checked_master,checked_stdout]:
            shutil.copy2(file,folder/file.name)
            files.append(dict(name=file.name,bytes=file.stat().st_size,
                sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
        old=self.old_summary["new_uniform_models"][-1]
        self.retained_separation=dict(
            source_run=self.cfg["selected_input_run"],
            source_iteration=self.cfg["retained_iteration"],
            retained_hard_rows=hard_count,retained_metric_rows=len(upper)-hard_count,
            requested_error=requested,restored_phase_metric_slack=rho,
            original_quadratics_not_repeated=len(old["exchanges"]),
            subsequent_checked_quadratics_not_repeated=6,
            resumed_partial_run=self.cfg["retained_partial_run"],
            prior_checked_KKT_reassessed=prior_check,
            retained_files=files)
        previous.emit("RETAINED_UNFINISHED_SEPARATION",self.retained_separation)
        exchanges,final_scan=[],None
        solved,attempt=bounded_solve(self.out,"resumed-original-pending-model",H,C,upper,hard_count,self.cfg)
        self.retained_separation["pending_original_attempt"]=attempt
        if solved is not None:
            direction,kkt=solved;rho=float(kkt["minimum_common_curvature_shortfall"])
            np.savez_compressed(self.out/"resumed-original-pending-direction.npz",
                physical_direction=direction,model_slack=rho,requested_error=requested)
            exchanges.append(dict(exchange="retained-pending",kkt=kkt,phase_metric_slack=rho))
        self.save_summary()
        # An unresolved model is not silently solved a second time under a new name.
        # The earlier checked direction may still be physically tested, with its
        # genuine unseparated rows printed below and all actual gates unchanged.
        for exchange in range(self.cfg["maximum_uniform_exchanges"] if solved is not None else 0):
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
            solved,attempt=bounded_solve(self.out,"uniform-master-%02d-%02d"%(iteration,exchange),
                H,C,upper,len(bh),self.cfg)
            if solved is None:
                exchanges.append(dict(exchange=exchange,added_hard_rows=added_h,
                    added_metric_rows=added_m,attempt=attempt,preceding_scan=final_scan,
                    returned_direction_belongs_to_the_previous_checked_model=True))
                break
            direction,kkt=solved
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
    BoundedRetainedSeparation(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()
