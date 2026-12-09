"""Construct a larger compact carrier in the exact three-waist-derivative chart.
This run changes beta while constructing the metric. It is not a fixed-g time movie.
The declared construction tolerance is separate from the previous failed 3e-12 gate.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from r940_supply_the_integrated_waist_radial_chart_with_a_free_metric_beta_and_six_true_profile_and_physical_weight_derivatives import ControlledIntegralProblem
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as ib
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile,physical_score
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import Profile,FiniteProblem,independently_audit,lift_state,emit
from r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns import reconstruct

def save(out,name,z,controls,K,N,target):
    path=out/(name+".npz")
    np.savez_compressed(path,state=z,integral_parameters=z[:-1].reshape(K+1,N),controls=controls,K=K,N=N,
                        amplitude=target,representation="V_yy=y^2P; V(0) is the first parameter")
    return {"name":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}

def geometry(problem,z):
    standard,state=problem.standard_state(z)
    full=independently_audit(standard,state,1.)
    score=physical_score(standard,state,nr=193,nt=max(192,12*problem.K)) if full["positive_horizontal_metric"] else None
    return full,score

def position(problem,z):
    K,N=problem.K,problem.N;nr=3*N+25;nt=16*K+184
    y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(nr)+.437)/nr)),1.]
    world=ib.IntegratedPosition(problem.profile,z,K,N)
    _,raw=reconstruct(problem.profile,z,K,N,y,nt,axis_order=16,position=world)
    modes=4*K+20;samples=4*modes+64
    closed=ib.HalfTurn(problem.profile,z,K,N,modes=modes,samples=samples,position=world)
    true,values=closed.evaluate(y,nt,8)
    xyz=values["xyz"]
    true["sample_radius_about_origin"]=float(np.linalg.norm(xyz,axis=-1).max())
    true["sample_double_cap_pole_distance"]=float(2*xyz[-1,0,2])
    true["waist_box"]=[xyz[0].min(axis=0).tolist(),xyz[0].max(axis=0).tolist()]
    return {"unprojected_actual":raw,"literal_closed_actual":true,"turn_modes":modes,"turn_samples":samples,
            "waist_first_three_radial_derivatives_exactly_zero":True,"extra_waist_clamp":False,
            "scope":"finite independent audit of one actual C2 closed cap; no continuous tube, diameter, macro or common-time claim"}

def main():
    p=argparse.ArgumentParser();p.add_argument("config");p.add_argument("output");args=p.parse_args()
    cfg=json.loads(Path(args.config).read_text());out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    origin=Path(cfg["restored_state"]);assert hashlib.sha256(origin.read_bytes()).hexdigest()==cfg["restored_state_sha256"]
    with np.load(origin,allow_pickle=False) as data:
        old=data["state"].copy();oldK=int(data["K"]);oldN=int(data["N"]);controls=data["controls"].copy()
    assert (oldK,oldN)==tuple(cfg["expected_order"]) and old[-1]==cfg["expected_beta"]
    base=Profile();cp=ControlledProfile(base,controls)
    previous_full=independently_audit(FiniteProblem(cp,oldK,oldN),old,1.)
    emit("INTEGRAL_COMPACT_RESTORED_ACTUAL_TRIAL",{"K":oldK,"N":oldN,"beta":float(old[-1]),
          "original_gate_passed":False,"independent_full_previously_not_evaluated":previous_full})
    resolutions=cfg["resolutions"];stage=0;K,N=resolutions[stage]
    native=ib.encode(old[:-1].reshape(oldK+1,oldN),K,N);state=np.r_[native.ravel(),old[-1]]
    amplitude=float(np.sum(old[oldN:2*oldN]))
    conversion=ControlledIntegralProblem(base,K,N,controls,amplitude)
    full,score=geometry(conversion,state)
    converted={"restored_sha":cfg["restored_state_sha256"],"before":previous_full,"after":full,
        "pole_after":float(conversion.pole_amplitude(state)),"physical":score,
        "state_file":save(out,"converted-actual-K16-trial",state,controls,K,N,amplitude)}
    (out/"actual-integral-conversion.json").write_text(json.dumps(converted,indent=2,allow_nan=False)+"\n")
    emit("INTEGRAL_COMPACT_ACTUAL_CONVERSION",converted)
    targets=[amplitude]+[q for q in cfg["amplitudes"] if q>amplitude]
    records=[];started=time.monotonic();stop=False
    for index,target in enumerate(targets):
        while True:
            problem=ControlledIntegralProblem(base,K,N,controls,target)
            predictor=state.copy();predictor[:-1]*=target/float(problem.pole_amplitude(state))
            actual,ok,history=problem.newton(predictor,1.,cfg["construction_tolerance"],cfg["corrector_steps"])
            full,score=geometry(problem,actual)
            row={"target":target,"K":K,"N":N,"construction_tolerance":cfg["construction_tolerance"],
                 "closed_construction_corrector":ok,"history":history,"independent_full":full,
                 "physical":score,"beta":float(actual[-1]),"controls":controls.tolist()}
            label="integral-amplitude-"+str(index)+"-K-"+str(K)+"-N-"+str(N)
            row["state_file"]=save(out,label,actual,controls,K,N,target)
            positive=full["positive_horizontal_metric"] and score["minimum_height"]>0
            can_develop=positive and full["physical_Gauss_absolute_defect_max"]<.02
            if can_develop:row["Cartesian"]=position(problem,actual)
            admissible=bool(ok and positive and
                full["physical_Gauss_absolute_defect_max"]<=cfg["maximum_physical_gauss_defect"] and
                row.get("Cartesian",{}).get("literal_closed_actual",{}).get("Gram",1.e30)<=cfg["maximum_sample_cartesian_gram"])
            row["accepted_as_construction_input"]=admissible
            (out/(label+".json")).write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")
            records.append(row);emit("INTEGRAL_COMPACT_CONTINUATION_RESULT",row)
            if admissible:
                state=actual
                break
            if stage+1<len(resolutions):
                usable=positive and full["physical_Gauss_absolute_defect_max"]<.02
                seed=actual if usable else state
                stage+=1;newK,newN=resolutions[stage]
                state=lift_state(seed,K,N,newK,newN);K,N=newK,newN
                emit("INTEGRAL_COMPACT_RESOLUTION_CHANGE",{"next_K":K,"next_N":N,"same_target":target,
                     "unaccepted_actual_trial_used_only_as_predictor":bool(usable)})
                continue
            stop=True
            break
        if stop:break
    summary={"ancestor_sha256":cfg["restored_state_sha256"],"conversion":converted,"records":records,
        "elapsed_seconds":time.monotonic()-started,
        "scope":"metric construction with beta changing; literal C2 cap and full independent physical/Cartesian gates; previous 3e-12 failures remain failures"}
    (out/"integral-compact-continuation.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    emit("INTEGRAL_COMPACT_CONTINUATION_DONE",{"accepted":sum(r["accepted_as_construction_input"] for r in records),
        "attempts":len(records),"elapsed_seconds":summary["elapsed_seconds"]})
if __name__=="__main__":main()
