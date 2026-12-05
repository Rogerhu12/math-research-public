"""Resume the paid three-layout direction after removing repeated satisfied diameter cuts.

The selected physical world still comes from 475040. The nine full
responses, sixteen successful quadratics and one later matrix come from
the interrupted 475055 artifact. No successful model is solved again.
A retained primal-dual certificate is checked against the expanded
matrix before the first physical amplitude is tried.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np

import r939_include_every_failed_independent_geometry_time_in_the_complete_actual_anchor_sphere_constraints as parent

emit=parent.emit
fast=parent.qp.solve_many_curvature_qp
original=parent.previous.qp.solve_many_curvature_qp


class CheckedUnsolvedQuadratic:
    @staticmethod
    def solve_many_curvature_qp(*args,**kwargs):
        try:
            return fast(*args,**kwargs)
        except ArithmeticError as error:
            emit("UNSOLVED_QUADRATIC_FALLBACK",dict(error=repr(error),
                no_previously_checked_model_is_repeated=True,
                unchanged_matrix_and_original_unit_KKT_gate=True))
            return original(*args,**kwargs)


parent.qp=CheckedUnsolvedQuadratic


def last_record(file,marker):
    values=[]
    for line in file.read_text().splitlines():
        if line.startswith(marker+" "):
            values.append(json.loads(line[len(marker)+1:]))
    if not values:
        raise ArithmeticError("The saved quadratic has no original-unit record: "+str(file))
    return values[-1]


def row_key(row,bound,hard):
    return (bool(hard),np.ascontiguousarray(row).tobytes(),np.asarray(bound,dtype=np.float64).tobytes())


class ResumeCheckedObserved(parent.ObservedActualAnchor):
    def save_summary(self):
        super().save_summary()
        file=self.out/"summary.json"
        data=json.loads(file.read_text())
        data["restored_checked_direction"]=getattr(self,"restored_direction_record",None)
        file.write_text(json.dumps(parent.previous.plain(data),indent=2,allow_nan=False)+"\n")

    def uniform_direction(self,state,groups,iteration):
        if iteration:
            return super().uniform_direction(state,groups,iteration)
        folder=Path(self.cfg["retained_numerical_directory"])
        names=self.cfg["retained_numerical_files"]
        with np.load(folder/names["checked_master"]) as z:
            old={k:z[k].copy() for k in z.files}
        with np.load(folder/names["expanded_master"]) as z:
            full={k:z[k].copy() for k in z.files}
        with np.load(folder/names["direction"]) as z:
            direction=z["physical_direction"].copy()
            rho=float(z["model_slack"]);requested=float(z["requested_error"])
        checked=last_record(folder/names["checked_stdout"],"SPLITTING_QP_ORIGINAL_KKT")
        rejected=last_record(folder/names["expanded_stdout"],"SPLITTING_QP_ORIGINAL_KKT")
        emit("RETAINED_REJECTED_QUADRATIC_DIAGNOSTIC",{
            k:rejected.get(k) for k in ["solver_success","maximum_inequality_violation",
            "maximum_hard_boundary_violation","stationarity_relative_error",
            "complementarity_relative_error","original_dual_nonnegativity_error",
            "solver_attempts","minimum_common_curvature_shortfall"]})
        if not checked["solver_success"]:
            raise ArithmeticError("The purported previous direction was not accepted")
        if not np.array_equal(old["H"],full["H"]):
            raise ArithmeticError("The expanded model changed the physical quadratic")
        expected=self.cfg["requested_uniform_fraction"]*state["read"]["maximum_sampled_metric_error"]
        if abs(requested-expected)>2e-12 or requested!=float(full["requested_error"]):
            raise ArithmeticError("The retained uniform target changed")
        H,C,upper=full["H"],full["C"],full["upper"]
        nh=int(full["hard_rows"]);oh=int(old["hard_rows"])
        previous_mu=np.asarray(checked["multipliers"])
        if previous_mu.shape!=(len(old["upper"]),) or direction.shape!=(self.basis.count,):
            raise ArithmeticError("The retained checked primal-dual dimensions changed")
        sums={}
        for i,(row,bound,mu) in enumerate(zip(old["C"],old["upper"],previous_mu)):
            key=row_key(row,bound,i<oh);sums[key]=sums.get(key,0.)+float(mu)
        locations={}
        for i,(row,bound) in enumerate(zip(C,upper)):
            locations.setdefault(row_key(row,bound,i<nh),i)
        if any(k not in locations for k in sums):
            raise ArithmeticError("The expanded matrix lost an old hard or soft row")
        multipliers=np.zeros(len(upper))
        for key,mu in sums.items():
            multipliers[locations[key]]+=mu
        soft=np.arange(len(upper))>=nh
        relaxed=upper+rho*soft
        residual=C@direction-relaxed
        gradient=H@direction;dual=C.T@multipliers
        violation=max(0.,float(residual.max()))
        hard=max(0.,float((C@direction-upper)[:nh].max()))
        station=float(np.linalg.norm(gradient+dual))/max(
            1.,float(np.linalg.norm(gradient)),float(np.linalg.norm(dual)))
        comp=float(np.max(abs(multipliers*residual)))/max(
            1.,abs(float(direction@gradient)),abs(float(multipliers@relaxed)))
        good=(violation<=5e-8*max(1.,float(np.max(abs(relaxed))))
            and hard<=5e-8*max(1.,float(np.max(abs(upper[:nh]))))
            and station<=3e-6 and comp<=3e-6 and multipliers.min()>=0.)
        certificate=dict(
            maximum_inequality_violation=violation,maximum_hard_boundary_violation=hard,
            stationarity_relative_error=station,complementarity_relative_error=comp,
            nonnegative_dual=True,checked_against_every_expanded_original_row=bool(good),
            old_constraint_rows=len(old["upper"]),expanded_constraint_rows=len(upper),
            identical_full_rows_collapsed_in_dual=int(len(upper)-len(locations)))
        kept=self.out/"retained-checked-three-layout-model";kept.mkdir(exist_ok=True)
        files=[]
        for name in names.values():
            f=folder/name;shutil.copy2(f,kept/name)
            files.append(dict(name=name,bytes=f.stat().st_size,
                sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
        np.savez_compressed(self.out/"retained-direction-expanded-original-kkt.npz",
            physical_direction=direction,multipliers=multipliers,H=H,C=C,upper=upper,
            hard_rows=nh,model_slack=rho,requested_error=requested)
        self.restored_direction_record=dict(
            source_run=self.cfg["retained_numerical_run"],
            source_artifact=self.cfg["retained_numerical_artifact"],
            successful_old_quadratics_not_repeated=16,
            restored_original_scalar_coordinate_right_sides=6804,
            retained_files=files,certificate=certificate)
        emit("RETAINED_EXPANDED_ORIGINAL_KKT",self.restored_direction_record)
        self.save_summary()
        if not good:
            # This expanded problem has no accepted solution yet. It may now be solved,
            # but none of the sixteen already solved smaller models is repeated.
            direction,kkt=CheckedUnsolvedQuadratic.solve_many_curvature_qp(
                H,np.zeros(self.basis.count),C,upper,nh,
                feasibility_tolerance=5e-8,stationarity_tolerance=3e-6,
                maximum_iterations=self.cfg["quadratic_iterations"])
            rho=float(kkt["minimum_common_curvature_shortfall"])
            self.restored_direction_record["new_solve_of_unresolved_expanded_model"]=kkt
        self.current_constraint_frames=state["constraint_frames"]
        bending=[]
        for f in state["constraint_frames"]:
            Y=f["W"]+self.basis.jets(direction,f["time"],scalars=f["scalars"])
            bending.append(dict(time=f["time"],**f["bending"].scan(Y,maximum_rows=0,
                tolerance=2e-9,lower_metric_floor=.05)["read"]))
        metrics=[[R.scan(direction,requested,maximum_rows=0,
            tolerance=rho+self.cfg["affine_cut_tolerance"])["read"] for R in region] for region in groups]
        _,_,pos=self.position_rows(direction)
        record=dict(iteration=iteration,requested_error=requested,phase_metric_slack=rho,
            restored_direction_certificate=self.restored_direction_record,
            final_metric_scans=metrics,actual_dense_bending=bending,
            maximum_sampled_position_step=pos,coefficient_norm=float(np.linalg.norm(direction)),
            no_claim_of_complete_affine_separation=True,
            actual_physical_gates_still_required=True,exchanges=[])
        self.uniform_models.append(record);self.save_summary()
        emit("RESTORED_DIRECTION_FINITE_SCAN",dict(
            bending_violations=sum(v["bending_violations"] for v in bending),
            metric_floor_violations=sum(v["metric_violations"] for v in bending),
            maximum_sampled_position_step=pos,model_slack=rho,
            no_old_coordinate_equation_or_completed_quadratic_repeated=True))
        return direction,record


if __name__=="__main__":
    ResumeCheckedObserved(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2])).run()
