"""Joint amplitude and six-control changes of the actual fifth K16 field, with complete Cartesian acceptance."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as ib
from r940_supply_the_integrated_waist_radial_chart_with_a_free_metric_beta_and_six_true_profile_and_physical_weight_derivatives import ControlledIntegralProblem
from r940_predict_the_pole_amplitude_and_six_radial_controls_jointly_by_the_complete_physical_curvature import optimize_joint_step as optimize_actual_step,scalar_price,tensor_samples
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import Profile,independently_audit,emit

def position(problem,z,fine=False):
    K,N=problem.K,problem.N;nr=(4*N+37 if fine else 3*N+25);nt=16*K+(248 if fine else 184)
    offset=.739 if fine else .437
    y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(nr)+offset)/nr)),1.]
    world=ib.IntegratedPosition(problem.profile,z,K,N)
    modes=4*K+20;samples=4*modes+64
    closed=ib.HalfTurn(problem.profile,z,K,N,modes=modes,samples=samples,position=world)
    info,values=closed.evaluate(y,nt,8,centered=True);xyz=values["xyz"]
    info["sample_radius_about_origin"]=float(np.linalg.norm(xyz,axis=-1).max())
    info["sample_double_cap_pole_distance"]=float(2*xyz[-1,0,2])
    info["waist_box"]=[xyz[0].min(axis=0).tolist(),xyz[0].max(axis=0).tolist()]
    return {"literal_closed_actual":info,"turn_modes":modes,"turn_samples":samples,
        "waist_first_three_radial_derivatives_exactly_zero":True,"extra_waist_clamp":False,
        "scope":"one actual centered C2 cap; finite grid only; no continuous normal tube, diameter or macroscopic certificate"}

def state_file(out,label,z,problem):
    f=out/(label+".npz")
    np.savez_compressed(f,state=z,integral_parameters=z[:-1].reshape(problem.K+1,problem.N),
        controls=problem.controlled.controls,K=problem.K,N=problem.N,amplitude=problem.amplitude,
        representation="V_yy=y^2P; V(0) is the first parameter")
    return {"name":f.name,"bytes":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()}

def report(out,name,value):
    (out/(name+".json")).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    emit("ACTUAL_COMPACT_JOINT_AMPLITUDE_"+name.upper().replace("-","_"),value)

def main():
    p=argparse.ArgumentParser();p.add_argument("config");p.add_argument("output");args=p.parse_args()
    cfg=json.loads(Path(args.config).read_text());out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    f=Path(cfg["restored_state"])
    if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg["restored_state_sha256"]:raise ArithmeticError("incorrect actual K16 trial")
    with np.load(f,allow_pickle=False) as a:
        z=a["state"].copy();K=int(a["K"]);N=int(a["N"]);controls=a["controls"].copy()
        parameters=a["integral_parameters"].copy();amplitude=float(a["amplitude"])
        if parameters.shape!=(K+1,N) or not np.array_equal(parameters.ravel(),z[:-1]):
            raise ArithmeticError("native integral coefficients do not match the saved actual state")
    if [K,N]!=cfg["expected_order"] or z[-1]!=cfg["expected_beta"]:raise ArithmeticError("wrong represented ancestor")
    problem=ControlledIntegralProblem(Profile(),K,N,controls,amplitude);started=time.monotonic()
    initial=z.copy();z,ok,history=problem.newton(z,1.,cfg["construction_tolerance"],cfg["baseline_corrector_steps"])
    std,st=problem.standard_state(z);full=independently_audit(std,st,1.)
    baseline={"old_3e_12_gate_passed":False,"initial_integral_parameters":state_file(out,"restored-corrected-integral-K16",initial,problem),
        "baseline_new_corrector_closed":ok,"baseline_history":history,"independent_full":full,
        "baseline_state":state_file(out,"minimax-baseline",z,problem),"beta":float(z[-1]),"controls":controls.tolist()}
    if full["positive_horizontal_metric"]:baseline["Cartesian"]=position(problem,z)
    report(out,"baseline",baseline);records=[]
    if not full["positive_horizontal_metric"] or full["physical_Gauss_absolute_defect_max"]>.02:
        report(out,"done",{"accepted":0,"reason":"the actual baseline is outside the projection or physical continuation neighborhood","baseline":baseline});return
    for step in range(cfg["shape_steps"]):
        candidate,record=optimize_actual_step(problem,z,cfg,position)
        if record["accepted"]:z=candidate
        record["step"]=step;record["beta"]=float(z[-1])
        record["state_file"]=state_file(out,"minimax-accepted-"+str(step) if record["accepted"] else "minimax-retained-"+str(step),z,problem)
        records.append(record);report(out,"step-"+str(step),record)
        if not record["accepted"]:break
    # This grid is evaluated after every control and acceptance decision is fixed.
    held=position(problem,z,fine=True)
    final={"baseline":baseline,"records":records,"unseen_cartesian":held,
         "accepted_steps":sum(r["accepted"] for r in records),"elapsed_seconds":time.monotonic()-started,
         "final_state":state_file(out,"actual-final-radial-minimax",z,problem),
         "final_unseen_ppm_gate":held["literal_closed_actual"]["Gram"]<=cfg["maximum_sample_cartesian_gram"],
         "scope":"different radial metrics selected through full finite corrections, not an isometric time path"}
    report(out,"done",final)
if __name__=="__main__":main()
