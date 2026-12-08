"""Recover missing active witnesses from saved actual directions, never resolve them."""
import json,time
from pathlib import Path
import numpy as np
from actual_old_world_optimizer import invsqrt,prices

def hot(state):
    return np.unique(np.r_[np.argsort(state["focal"])[-512:],np.argsort(state["relative_error"])[-1024:],
        np.argsort(state["point"])[-128:],np.argsort(state["support"])[:128]])

def recover_saved_trial_witnesses(root,cfg,out,carrier,chart,target,arrays,r,D,orientation,ray):
    began=time.perf_counter();z=np.unique(np.concatenate(arrays))
    if len(z)!=cfg["original_trial_material_bank_points"]:
        raise ArithmeticError(("The exact historical full trial bank changed",len(z)))
    Q=chart.six(z);white=invsqrt(target.pullback(Q));original=carrier.field.coefficients.copy()
    history=json.loads((root/cfg["recovery_history_member"]).read_text())
    allpoints=[];allfocal=[];reports=[]
    for record in history:
        iteration=record["iteration"]
        member=cfg["recovery_direction_pattern"]%iteration
        with np.load(root/member,allow_pickle=False) as f:
            delta=np.asarray(f["world_coefficient_increment"])
            parent=np.asarray(f["parent_free_coefficients"])
            work=np.asarray(f["working_points"])
        ids=np.searchsorted(z,work)
        if np.any(ids>=len(z)) or not np.array_equal(z[ids],work):
            raise ArithmeticError("A saved trial's actual activity bank was not restored")
        for number,trial in enumerate(record["actual_trials"]):
            if record.get("accepted") and trial["step"]==record["accepted_step"]:continue
            carrier.field.coefficients=parent+trial["step"]*delta
            W=carrier.evaluate(z);state=prices(W,white,len(z),r,D,orientation,ray)
            if state is None:raise ArithmeticError("A recorded immersed rejected trial lost rank on restore")
            error=max(abs(state[key]-trial[key]) for key in
                ("maximum_focal_ratio","complete_relative_Gram_error","minimum_support","maximum_centered_point_diameter"))
            if error>cfg["maximum_saved_trial_reproduction_error"]:
                raise ArithmeticError(("The saved true trial did not reproduce",iteration,number,error))
            selected=hot(state);points=z[selected];allpoints.append(points);allfocal.append(1+state["focal"][selected])
            inwork=np.isin(points,work)
            worst=int(np.argmax(state["focal"]))
            report=dict(iteration=iteration,step=trial["step"],whole_bank_focal_maximum=state["maximum_focal_ratio"],
                active_bank_focal_maximum=float(1+np.max(state["focal"][ids])),
                selected_hot_feet=len(selected),selected_feet_absent_from_the_old_active_bank=int(np.sum(~inwork)),
                worst_focal_point_was_absent=bool(not np.any(work==z[worst])),
                original_scalar_reproduction_error=float(error))
            reports.append(report)
    carrier.field.coefficients=original;carrier.clear_cache()
    if allpoints:
        raw=np.concatenate(allpoints);points,inverse=np.unique(raw,return_inverse=True)
        focal=np.zeros(len(points));np.maximum.at(focal,inverse,np.concatenate(allfocal))
    else:points=np.zeros(0,complex);focal=np.zeros(0)
    np.savez_compressed(out/"actual-recovered-rejected-physical-trial-feet.npz",
        material_points=points,maximum_saved_trial_focal_ratio=focal,
        original_complete_trial_material_bank=z,
        old_actual_world_proposals_replayed=np.asarray(False))
    result=dict(original_full_material_points=len(z),saved_rejected_trials_repriced=len(reports),
        all_recovered_hot_material_feet=len(points),
        maximum_original_scalar_reproduction_error=max((x["original_scalar_reproduction_error"] for x in reports),default=0.),
        original_proposals_resolved_again=False,
        old_physical_coefficients_preserved_after_extraction=bool(np.array_equal(carrier.field.coefficients,original)),
        seconds=time.perf_counter()-began,trials=reports)
    (out/"actual-recovered-rejected-physical-trial-audit.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ACTUAL_MISSING_REJECTED_TRIAL_WITNESSES_RECOVERED",json.dumps(result),flush=True)
    return z,points,result
