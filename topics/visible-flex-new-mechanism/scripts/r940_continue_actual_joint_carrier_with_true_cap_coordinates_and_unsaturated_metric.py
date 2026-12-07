"""Continue the saved real physical carrier with an unsaturated joint log metric.

The original three accepted physical updates are restored exactly and never
repeated. The new complete cap-angle coordinate chart is a construction
initializer. Target density remains free until a genuinely selected candidate
is frozen. All accepted trials reconstruct the entire original 290050-point
physical mesh and its true six-jets.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.spatial import cKDTree
import joint_carrier_solve as S
from joint_log_metric import JointRotationalMetric,audit
from joint_rotational_metric import FlatCollarRadialDensity
from reference_build import named
S.JointRotationalMetric=JointRotationalMetric

def direction(state,cfg):
    n=state.view.master.size;m=len(state.r);l=len(state.a)
    J=LinearOperator((m,n),matvec=state.metric_jvp,rmatvec=state.metric_vjp,dtype=float)
    if state.phase=="restore":
        ans=lsmr(J,-state.r,damp=cfg["restoration_damping"],atol=cfg["krylov_tolerance"],
                 btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"]*2)
        return ans[0],dict(restoration=True,krylov_iterations=int(ans[2]),stop=int(ans[1]))
    rawA=LinearOperator((l,n),matvec=state.inequality_jvp,rmatvec=state.inequality_vjp,dtype=float)
    norm=np.sqrt(l)
    A=LinearOperator((l,n),matvec=lambda x:rawA.matvec(x)/norm,
                     rmatvec=lambda y:rawA.rmatvec(y/norm),dtype=float)
    bound=-cfg["linear_slack_fraction"]*state.a/norm
    initial=lsmr(J,-state.r,damp=cfg["metric_damping"],atol=cfg["krylov_tolerance"],
                 btol=cfg["krylov_tolerance"],maxiter=cfg["krylov_iterations"])
    d=initial[0];ad=A.matvec(d)
    first_violation=float(max(0.,np.max(state.a+ad*norm)))
    firstpred=state.r+J.matvec(d);firstcost=.5*float(firstpred@firstpred)
    if first_violation<=cfg["linear_geometry_tolerance"]:
        return d,dict(restoration=False,unconstrained_step_was_actually_feasible=True,
                      krylov_iterations=int(initial[2]),raw_linear_violation=first_violation,
                      predicted_metric_cost=firstcost,history=[])
    rho=cfg["initial_admm_penalty"];z=np.minimum(ad,bound);u=np.zeros(l)
    history=[];candidates=[];gradient0=float(np.linalg.norm(J.rmatvec(state.r)))
    for k in range(cfg["admm_rounds"]):
        sr=np.sqrt(rho)
        damping=cfg["metric_damping"]
        op=LinearOperator((m+l+n,n),
            matvec=lambda x:np.r_[J.matvec(x),sr*A.matvec(x),damping*x],
            rmatvec=lambda y:J.rmatvec(y[:m])+sr*A.rmatvec(y[m:m+l])+damping*y[m+l:],dtype=float)
        ans=lsmr(op,np.r_[-state.r,sr*(z-u),np.zeros(n)],damp=0.,
                 atol=cfg["krylov_tolerance"],btol=cfg["krylov_tolerance"],
                 maxiter=cfg["krylov_iterations"],x0=d)
        d=ans[0];ad=A.matvec(d);oldz=z.copy();z=np.minimum(ad+u,bound)
        primal=ad-z;u+=primal
        dual=rho*A.rmatvec(z-oldz)
        pn=float(np.linalg.norm(primal));dn=float(np.linalg.norm(dual))
        violation=float(max(0.,np.max(state.a+ad*norm)))
        linear=state.r+J.matvec(d);pred=.5*float(linear@linear)
        ptol=cfg["scaled_primal_tolerance"]*(1+max(np.linalg.norm(ad),np.linalg.norm(z)))
        dtol=cfg["scaled_dual_tolerance"]*(1+gradient0)
        row=dict(round=k,krylov_iterations=int(ans[2]),penalty=rho,
            raw_linear_violation=violation,predicted_metric_cost=pred,
            scaled_primal_norm=pn,dual_parameter_norm=dn,
            primal_tolerance=float(ptol),dual_tolerance=float(dtol))
        history.append(row);candidates.append((violation,pred,d.copy()))
        if violation<=cfg["linear_geometry_tolerance"] and pn<=ptol and dn<=dtol:
            row["both_admm_residuals_converged"]=True;break
        oldrho=rho
        if pn>10*dn:rho=min(2*rho,1e5)
        elif dn>10*pn:rho=max(rho/2,1e-7)
        if rho!=oldrho:u*=oldrho/rho
    feasible=[v for v in candidates if v[0]<=cfg["linear_geometry_tolerance"]]
    chosen=min(feasible,key=lambda v:v[1]) if feasible else min(candidates,key=lambda v:(v[0],v[1]))
    return chosen[2],dict(restoration=False,unconstrained_initial_violation=first_violation,
        uniform_constraint_scale=float(norm),history=history,chosen_linear_violation=chosen[0],
        chosen_predicted_cost=chosen[1],both_residuals_required_for_convergence=True)

def area_weights(V,F):
    a=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2
    w=np.zeros(len(V))
    for j in range(3):np.add.at(w,F[:,j],a/3)
    return w

def weighted_view(model,ids):
    ids=np.asarray(ids,int);view=model.view(ids)
    # Aggregate every full-mesh source-area weight to its actual nearest
    # retained physical point. Extra axis samples therefore cannot silently
    # change the represented area measure.
    owner=cKDTree(model.W[ids,0]).query(model.W[:,0],k=1)[1]
    view.weights=np.bincount(owner,weights=model.weights,minlength=len(ids))
    if abs(view.weights.sum()-model.weights.sum())>1e-10*model.weights.sum():
        raise ArithmeticError("Full material area was not preserved in aggregation")
    return view

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    previous=np.load(named(root,cfg["previous_checkpoint_member"]))
    original=np.load(named(root,"original-new-physical-and-flat-collar-coordinate-jets.npz"))
    cap=np.load(named(root,cfg["new_coordinate_member"]))
    W=np.asarray(original["physical_six"]);mask=np.asarray(original["mask_six"])
    Q=np.asarray(cap["coordinate_six"]);faces=np.asarray(original["faces"],int)
    if W.shape!=Q.shape or np.max(abs(cap["physical_vertices"]-W[:,0]))>1e-12:
        raise ArithmeticError("The new coordinate chart belongs to a different physical carrier")
    orbits=np.asarray(previous["basis_orbit_centers"]);radius=float(previous["basis_radius"])
    basis=S.SymmetricMaskedBasis(W,mask,orbits,radius)
    C0=np.asarray(previous["physical_coefficients"]);D0=np.asarray(previous["coordinate_coefficients"])
    restoredF=W+basis.eval(C0);restoredY=Q+basis.eval(D0)
    previous_ids=np.asarray(previous["held_ids"],int)
    old_error=float(np.max(abs(restoredF[previous_ids]-previous["actual_held_physical_six"])))
    if old_error>2e-12:raise ArithmeticError(("The three-step physical checkpoint did not restore",old_error))
    weights=area_weights(W[:,0],faces)
    radial=FlatCollarRadialDensity(float(previous["period"]),cfg["hard_halfwidth"],cfg["radial_coefficients"])
    newQ=S.sphere_six(restoredY)[0]
    G=restoredF[:,1:3]@restoredF[:,1:3].swapaxes(1,2)
    H=newQ[:,1:3]@newQ[:,1:3].swapaxes(1,2)
    target=.5*(np.linalg.slogdet(G)[1]-np.linalg.slogdet(H)[1])
    base,_,design=radial.evaluate(newQ[:,0,1],np.zeros(radial.count))
    sw=np.sqrt(weights/weights.sum())
    a0=np.linalg.lstsq(np.vstack([sw[:,None]*design,np.diag(.0002*(1+radial.degrees)**2)]),
        np.r_[sw*(target-base),np.zeros(radial.count)],rcond=None)[0]
    model=S.Model(W,Q,mask,basis,radial,a0,weights,cfg)
    Z=np.zeros(model.size)
    Z[:model.nf]=(C0/model.scales).ravel()
    Z[model.nf:2*model.nf]=(D0/(model.scales*cfg["coordinate_parameter_scale"])).ravel()
    ids=np.unique(np.r_[previous_ids,np.asarray(previous["work_ids"],int)])
    view=weighted_view(model,ids)
    state=S.State(view,Z)
    full,active,allQ=S.full_finite_geometry(restoredF,restoredY,model.baseline_sphere_area,cfg)
    fullmetric=JointRotationalMetric(restoredF,restoredY,radial,a0,weights)
    fullreport=fullmetric.diagnostics()
    om=S.sphere_area(allQ[:,0],faces)
    if om.min()<=0 or abs(om.sum()/(4*np.pi)-1)>1e-8:
        raise ArithmeticError("The saved physical coefficients plus new coordinate chart are not positive degree one")
    if len(active):
        ids=np.unique(np.r_[ids,active]);view=weighted_view(model,ids);state=S.State(view,Z)
    selected=np.linspace(0,len(ids)-1,min(127,len(ids)),dtype=int)
    local=audit(state.F[selected],state.Y[selected],radial,state.coeff,view.weights[selected])
    chain=S.audit_state(state)
    S.save(out/"actual-log-joint-chain-audits.json",dict(local=local,parameter=chain))
    S.emit("ACTUAL_CONTINUED_LOG_JOINT_CHAIN_AUDIT",dict(local=local,parameter=chain))
    hard=mask[:,0,0]==0
    herr=JointRotationalMetric(restoredF[hard],restoredY[hard],radial,a0,weights[hard]).diagnostics()["relative_error_to_actual_radial_target"]
    if herr>2e-8:raise ArithmeticError(("Hard collar no longer matches",herr))
    report=dict(vertices=len(W),faces=len(faces),optimization_points=len(ids),
        physical_parameters=model.nf,coordinate_parameters=model.nf,radial_parameters=radial.count,
        old_physical_steps_repeated=0,previous_physical_steps_restored=3,
        restored_held_six_jet_maximum_error=old_error,
        initial_full_geometry=full,initial_full_log_metric=fullreport,
        hard_flat_relative_metric_error=float(herr),metric_coefficients_not_frozen=True,
        initial_optimization_report=state.report())
    S.save(out/"actual-log-joint-model.json",report);S.emit("ACTUAL_CONTINUED_LOG_JOINT_INITIAL",report)
    history=[];accepted=0;stop="outer iteration budget";rescue=0
    def checkpoint(label):
        C,D,a=model.split(Z)
        np.savez_compressed(out/"latest-continued-joint-complete-carrier.npz",
            parameters=Z,physical_coefficients=C,coordinate_coefficients=D,radial_coefficients=a,
            basis_orbit_centers=orbits,basis_radius=radius,basis_parameter_scales=model.scales,
            source_chart_transform=original["source_chart_transform"],coordinate_baseline_six=Q,
            work_ids=ids,held_ids=ids,actual_held_physical_six=state.F,actual_held_coordinate_six=state.Y,
            hard_halfwidth=cfg["hard_halfwidth"],period=float(previous["period"]),faces=faces,
            previous_physical_steps_restored=3,new_physical_steps_accepted=accepted)
        S.save(out/"actual-continued-log-joint-history.json",history)
        S.save(out/"latest-continued-log-joint-summary.json",dict(label=label,optimization=state.report(),
            full_geometry=full,full_log_metric=fullreport))
    checkpoint("restored physical three-step field with new cap coordinates")
    for outer in range(cfg["outer_iterations"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:stop="configured actual solve budget";break
        step,linear=direction(state,cfg)
        trust,change=model.trust(step,view);step*=trust
        attempts=[];used=None;newactive=[];newmetricpoints=[];old=state.report()
        for j in range(cfg["line_search_steps"]):
            scale=2.**(-j)
            try:
                trial=S.State(view,Z+scale*step,phase=state.phase)
                tr=trial.report()
                if state.phase=="restore":
                    feasible=tr["maximum_actual_inequality_violation"]<old["maximum_actual_inequality_violation"]*(1-1e-5*scale)
                    better=trial.cost<state.cost
                else:
                    feasible=tr["maximum_actual_inequality_violation"]<=cfg["actual_geometry_tolerance"]
                    better=trial.cost<state.cost-cfg["minimum_metric_decrease"]*scale
                row=dict(scale=scale,sampled_geometry_feasible=bool(feasible),
                    same_quadrature_metric_decreasing=bool(better),sampled_log_cost=trial.metric.value(),
                    sampled_actual_violation=tr["maximum_actual_inequality_violation"])
                attempts.append(row)
                if not(feasible and better):continue
                C,D,a=model.split(Z+scale*step)
                allF=W+basis.eval(C);allY=Q+basis.eval(D)
                details,bad,tq=S.full_finite_geometry(allF,allY,model.baseline_sphere_area,cfg)
                newactive.extend(bad.tolist());row["full_actual_geometry"]=details
                if state.phase=="metric" and details["maximum_actual_inequality_violation"]>cfg["actual_geometry_tolerance"]:continue
                if state.phase=="restore" and details["maximum_actual_inequality_violation"]>=full["maximum_actual_inequality_violation"]*(1-1e-7*scale):continue
                area=S.sphere_area(tq[:,0],faces)
                if area.min()<=0 or abs(area.sum()/(4*np.pi)-1)>1e-8:
                    row["full_spherical_degree_or_positive_faces_failed"]=True;continue
                allmetric=JointRotationalMetric(allF,allY,radial,a,weights)
                mr=allmetric.diagnostics();row["full_actual_log_metric"]=mr
                if state.phase=="metric" and mr["objective"]>=fullreport["objective"]-cfg["minimum_metric_decrease"]*scale:
                    # The full actual area measure is the final objective;
                    # a coarse quadrature cannot overrule this check.
                    row["full_actual_area_metric_failed_decrease"]=True
                    point=np.sum(allmetric.common.loge**2,axis=1)
                    newmetricpoints.extend(np.argsort(point)[-cfg["maximum_new_active_points"]:].tolist())
                    continue
                Z+=scale*step;state=S.State(view,Z);full=details;fullreport=mr
                accepted+=1;used=scale;break
            except (ArithmeticError,np.linalg.LinAlgError,ValueError,FloatingPointError) as error:
                attempts.append(dict(scale=scale,error=repr(error)))
        row=dict(outer=outer,new_accepted_physical_steps=accepted,trust_factor=trust,
            raw_changes=change,linear_solve=linear,trials=attempts,accepted_scale=used,
            optimization=state.report(),full_actual_geometry=full,full_actual_log_metric=fullreport)
        history.append(row);checkpoint("accepted" if used is not None else "rejected")
        S.emit("ACTUAL_CONTINUED_LOG_JOINT_UPDATE",row)
        if used is None:
            added=np.setdiff1d(np.asarray(newactive+newmetricpoints,int),ids)
            if len(added) and rescue<cfg["maximum_quadrature_rescues"]:
                ids=np.unique(np.r_[ids,added]);view=weighted_view(model,ids);state=S.State(view,Z)
                rescue+=1;row["new_actual_active_points"]=added.tolist();checkpoint("actual active point extension")
                continue
            stop="No accepted true full-area/geometry trial in this actual finite direction";break
    result=dict(seconds=time.perf_counter()-began,previous_physical_steps_restored=3,
        new_accepted_physical_steps=accepted,stop=stop,model=report,final_optimization=state.report(),
        final_full_actual_geometry=full,final_full_actual_log_metric=fullreport,
        continuous_reach_certified=False,common_metric_proved=False,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_CONTINUED_LOG_JOINT_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
