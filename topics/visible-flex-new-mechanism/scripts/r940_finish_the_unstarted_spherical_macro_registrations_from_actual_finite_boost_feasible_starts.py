"""Perform only the previously unstarted macro-constrained sphere registrations.

The positive endpoint charts, physical images and old unconstrained fit are
restored. Feasible starts are constructed by finite boosts toward the exact
coalescence limit of the eight labels. All actual Procrustes minima are checked;
the limit is not substituted for any finite trial.
"""
from pathlib import Path
import json,math,sys,time
import numpy as np
from scipy.optimize import minimize
import original_uniformize as U
from positive_spherical import stable_sphere_area
from reference_build import named

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    saved=[np.load(named(root,"latest-positive-spherical-endpoint-"+str(i)+".npz")) for i in (0,1)]
    F=np.asarray(saved[0]["faces"],int)
    if not np.array_equal(F,saved[1]["faces"]):raise ArithmeticError("The retained topology changed")
    Q=[np.asarray(x["sphere"]) for x in saved];X=[np.asarray(x["physical_vertices"]) for x in saved]
    U.sphere_area=stable_sphere_area
    for q in Q:
        omega=stable_sphere_area(q,F)
        if omega.min()<=0 or abs(omega.sum()/(4*np.pi)-1)>1e-8:raise ArithmeticError("A restored chart folded")
    previous=json.loads(named(root,"spherical-Mobius-registration-summary.json").read_text())
    U.save(out/"retained-original-unconstrained-registration.json",previous)
    family=np.load(named(root,cfg["physical_family_member"]))
    labels=np.asarray(family["material_positions"])[0,-8:]
    marks,markererr=U.map_material_labels(X[0],F,Q[0],labels)
    I0=U.SphereInterpolation(Q[0],F,U.vertex_log_density(X[0],F,Q[0]))
    I1=U.SphereInterpolation(Q[1],F,U.vertex_log_density(X[1],F,Q[1]))
    world=U.SphereInterpolation(Q[1],F,X[1])
    sample=U.fibonacci(cfg["registration_points"]);target=I0(sample)
    held=U.fibonacci(cfg["registration_held_points"],.317);heldtarget=I0(held)
    def macro(p):
        q,_=U.mobius(p,marks)
        return U.procrustes(labels,world(q),cfg["macro_weights"])
    def residual(p,points=sample,values=target):
        q,logk=U.mobius(p,points)
        return I1(q)+2*logk-values
    def cost(p):
        r=residual(p);return .5*float(np.mean(r*r))
    variance=[]
    for row in cfg["macro_weights"]:
        w=np.asarray(row["weights"]);d=labels-w@labels
        variance.append(float(np.sum(w[:,None]*d*d)))
    limit=dict(initial_weighted_variances=variance,
        limiting_two_branch_macro=float(np.sqrt(min(variance))),
        target=cfg["macro_target"],finite_trial_still_required=True)
    U.save(out/"actual-coalescence-limit-and-label-variances.json",limit)
    U.emit("ACTUAL_SPHERICAL_COLLAPSE_LIMIT",limit)
    if min(variance)<=cfg["macro_target"]**2:
        raise ArithmeticError("This actual initial label set does not establish the proposed feasible-start limit")
    base=np.asarray(previous["unconstrained"]["parameters"])
    rot=base[:3];rotated,_=U.mobius(np.r_[rot,np.zeros(3)],marks)
    directions=U.fibonacci(cfg["boost_directions"],.271)
    margin=np.min(1+directions@rotated.T,axis=1)
    order=np.argsort(-margin)
    trials=[];feasible=[]
    for ii in order:
        direction=directions[ii]
        for length in cfg["boost_lengths"]:
            p=np.r_[rot,length*direction]
            e=macro(p);lower=float(np.sqrt(max(0.,e.min())))
            row=dict(parameters=p.tolist(),boost_length=length,direction=direction.tolist(),
                antipodal_ray_margin=float(margin[ii]),squared_branch_minima=e.tolist(),finite_macro=lower)
            if lower>=cfg["macro_target"]+cfg["seed_macro_margin"]:
                row["work_density_cost"]=cost(p);feasible.append(row)
                trials.append(row);break
            trials.append(row)
    U.save(out/"actual-new-finite-boost-starts.json",trials)
    if not feasible:raise ArithmeticError("Configured finite boosts did not yet realize the proven limiting margin")
    feasible.sort(key=lambda x:x["work_density_cost"])
    selected=[]
    for row in feasible:
        a=np.asarray(row["parameters"])
        if all(np.linalg.norm(a-np.asarray(r["parameters"]))>.2 for r in selected):
            selected.append(row)
        if len(selected)>=cfg["constrained_registration_starts"]:break
    U.emit("ACTUAL_FEASIBLE_SPHERICAL_MACRO_STARTS",dict(limit=limit,trials=len(trials),
        feasible_directions=len(feasible),selected=selected))
    answers=[]
    for number,seed in enumerate(selected):
        iteration=[0]
        def checkpoint(p):
            iteration[0]+=1
            if iteration[0]==1 or iteration[0]%10==0:
                ee=macro(p)
                U.save(out/("latest-constrained-spherical-fit-"+str(number)+".json"),
                    dict(iteration=iteration[0],parameters=np.asarray(p).tolist(),
                    work_density_cost=cost(p),squared_branch_minima=ee.tolist()))
        answer=minimize(cost,np.asarray(seed["parameters"]),method="SLSQP",
            constraints=[dict(type="ineq",fun=lambda p:macro(p)-cfg["macro_target"]**2)],
            bounds=[(-np.pi,np.pi)]*3+[(-cfg["boost_component_bound"],cfg["boost_component_bound"])]*3,
            callback=checkpoint,options=dict(maxiter=cfg["constrained_registration_iterations"],
                ftol=1e-11,disp=False))
        p=answer.x;rr=residual(p,held,heldtarget);e=macro(p)
        row=dict(start=number,initial=seed,parameters=p.tolist(),success=bool(answer.success),
            message=str(answer.message),iterations=int(answer.nit),work_density_cost=cost(p),
            held_log_density_RMS=float(np.sqrt(np.mean(rr*rr))),
            maximum_held_absolute_log_density=float(np.max(abs(rr))),
            squared_branch_minima=e.tolist(),finite_macro=float(np.sqrt(max(0.,e.min()))),
            actual_macro_feasible=bool(e.min()>=cfg["macro_target"]**2-1e-8))
        answers.append(row);U.save(out/"completed-macro-constrained-spherical-fits.json",answers)
        U.emit("ACTUAL_MACRO_CONSTRAINED_SPHERICAL_DENSITY_FIT",row)
    result=dict(seconds=time.perf_counter()-began,coalescence_limit=limit,answers=answers,
        original_unconstrained_fit_recomputed=False,original_positive_coordinates_recomputed=False,
        original_physical_field_changed=False,initial_label_mesh_errors=markererr,
        maximum_interpolation_candidates=max(I0.max_candidates,I1.max_candidates,world.max_candidates),
        finite_conformal_chart_errors_still_unpaid=True,global_nonexistence_claimed=False,
        full_common_metric_proved=False,completion_claimed=False)
    U.save(out/"summary.json",result);U.emit("ACTUAL_COMPLETED_MACRO_CONSTRAINED_SPHERICAL_REGISTRATION",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
