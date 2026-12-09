"""Continue only the accepted changed compact field at higher resolved angular orders.
The radial controls are fixed during this run; beta still selects new metrics.
Actual Cartesian coordinates and all three induced Gram entries are audited.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import (
    Profile,ControlledProblem,physical_score,independently_audit,emit)
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import lift_state
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import reconstruct

def save_state(out,label,state,controls,K,N,amplitude):
    path=out/(label+".npz")
    np.savez_compressed(path,state=state,controls=controls,K=K,N=N,amplitude=amplitude)
    return {"name":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}

def position_audit(problem,state):
    nr=3*problem.N+25;nt=16*problem.K+184
    interior=(1-np.cos(np.pi*(np.arange(nr)+.41)/nr))/2
    y=np.r_[0.,interior,1.]
    values,info=reconstruct(problem.profile,state,problem.K,problem.N,y,nt,axis_order=16)
    xyz=values["xyz"]
    info["sample_maximum_distance_from_origin"]=float(np.max(np.linalg.norm(xyz,axis=-1)))
    info["sample_closed_double_cap_pole_distance"]=float(2*xyz[-1,0,2])
    info["maximum_coordinate_magnitude"]=float(np.max(np.abs(xyz)))
    info["waist_bounding_box_sample"]=[xyz[0].min(axis=0).tolist(),xyz[0].max(axis=0).tolist()]
    info["scope"]="one actual unprojected position with measured returns; no whole-domain diameter, closure, C2 seam, tube, exact metric or macroscopic claim"
    return info

def main():
    pa=argparse.ArgumentParser();pa.add_argument("configuration");pa.add_argument("output");ar=pa.parse_args()
    cfg=json.loads(Path(ar.configuration).read_text());out=Path(ar.output);out.mkdir(parents=True,exist_ok=True)
    original=Path(cfg["restored_state"]);assert hashlib.sha256(original.read_bytes()).hexdigest()==cfg["restored_state_sha256"]
    for path in sorted(original.parent.glob("amplitude-*-shape-*.json")):
        record=json.loads(path.read_text())
        brief={"file":path.name,"gradient":record.get("control_gradient"),"gradient_agreement":record.get("gradient_two_steps_relative"),
               "trials":[{k:t.get(k) for k in ("length","closed_equations","physical")}|
                         {"last_corrector":t.get("history",[{}])[-1]} for t in record["trials"]]}
        emit("ACTUAL_PREVIOUS_CONTROL_TRIALS",brief)
    with np.load(original,allow_pickle=False) as z:
        state=z["state"].copy();controls=z["controls"].copy();K=int(z["K"]);N=int(z["N"])
    if state[-1]!=cfg["expected_beta"] or K!=12 or N!=224:
        raise ArithmeticError("incorrect actual continuation ancestor")
    amplitude=float(np.sum(state[N:2*N]));base=Profile()
    original_problem=ControlledProblem(base,K,N,controls,amplitude)
    original_xyz=position_audit(original_problem,state)
    emit("ACTUAL_COMPACT_ANCESTOR_CARTESIAN",original_xyz)
    (out/"ancestor-cartesian.json").write_text(json.dumps(original_xyz,indent=2)+"\n")
    records=[];stage=0;started=time.monotonic()
    resolutions=cfg["resolutions"]
    state=lift_state(state,K,N,*resolutions[stage]);K,N=resolutions[stage]
    targets=[amplitude]+[q for q in cfg["amplitudes"] if q>amplitude]
    stop=False
    for ti,target in enumerate(targets):
        while True:
            problem=ControlledProblem(base,K,N,controls,target)
            predictor=state.copy()
            predictor[:-1]*=target/float(np.sum(state[N:2*N]))
            actual,ok,history=problem.newton(predictor,1.,cfg["nonlinear_tolerance"],cfg["corrector_steps"])
            full=independently_audit(problem,actual,1.) if ok else {"positive_horizontal_metric":False}
            label="amplitude-"+str(ti)+"-K-"+str(K)+"-N-"+str(N)
            row={"target":target,"K":K,"N":N,"closed_retained_equations":ok,"corrector_history":history,
                 "independent_full":full,"beta":float(actual[-1]),"controls":controls.tolist(),
                 "state_file":save_state(out,label,actual,controls,K,N,target)}
            admissible=bool(ok and full["positive_horizontal_metric"] and
                 full["physical_Gauss_absolute_defect_max"]<=cfg["maximum_physical_gauss_defect"])
            if ok and full["positive_horizontal_metric"]:
                row["physical"]=physical_score(problem,actual,nr=193,nt=max(192,12*K))
            if admissible:
                row["Cartesian"]=position_audit(problem,actual)
                admissible=bool(row["physical"]["minimum_height"]>0)
            row["accepted_as_construction_input"]=admissible
            records.append(row)
            (out/(label+".json")).write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")
            emit("ACTUAL_COMPACT_HIGHER_ORDER_RESULT",row)
            if admissible:
                state=actual
                break
            if stage+1<len(resolutions):
                # A retained-equation solution with an unresolved outer residual
                # can seed the next Galerkin order, but is never accepted by that fact.
                seed=actual if ok and full.get("positive_horizontal_metric") else state
                stage+=1;newK,newN=resolutions[stage]
                state=lift_state(seed,K,N,newK,newN);K,N=newK,newN
                emit("ACTUAL_COMPACT_RESOLUTION_CHANGE",{"next_K":K,"next_N":N,"same_requested_amplitude":target,
                    "used_unaccepted_retained_solution_as_predictor":bool(ok and full.get("positive_horizontal_metric"))})
                continue
            stop=True
            break
        if stop:
            break
    summary={"ancestor_sha256":cfg["restored_state_sha256"],"ancestor_cartesian":original_xyz,
         "records":records,"elapsed_seconds":time.monotonic()-started,
         "scope":"actual construction with changing beta, fixed six added controls; every failed outer gate retained; not an isometric time path"}
    (out/"higher-order-compact-continuation.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    emit("ACTUAL_COMPACT_HIGHER_ORDER_DONE",{"accepted":sum(r["accepted_as_construction_input"] for r in records),
         "attempts":len(records),"elapsed_seconds":summary["elapsed_seconds"]})
if __name__=="__main__":main()
