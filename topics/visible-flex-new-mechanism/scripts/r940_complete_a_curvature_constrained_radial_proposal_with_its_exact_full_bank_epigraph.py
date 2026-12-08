"""Choose one actual pole-regular radial metric with a whole-curvature certificate.

The real body and its full Q64 map stay fixed. A linear inner approximation
of the exact curvature inequality proposes a new density; its entire radial
domain is then checked by directed arithmetic, and all saved physical jets
are repriced. Replacing an impossible target is not a qualified joint step.
"""
import hashlib,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from flint import arb,ctx
from actual_radial_target import ActualRadialTarget,exact,low,high,bounds


def radial_design(target,s,second=False):
    s=np.asarray(s,float);safe=np.maximum(s,1e-200)
    u=np.clip((-.5*np.log(safe)/target.sigma-target.extension)/target.transition,0.,1.)
    H=u**3*(10-15*u+6*u*u)
    base=-(1-H)*(2*np.log(target.sigma)+np.log(safe))
    raw=BSpline.design_matrix(s,target.knots,3,extrapolate=False).tocsr()
    design=raw.multiply(H[:,None]).tocsr()
    if not second:return base,design
    spline=BSpline(target.knots,np.eye(len(target.coefficients)),3,extrapolate=False)
    B=raw.toarray();Bp=spline(s,nu=1);Bpp=spline(s,nu=2)
    L=H[:,None]*(Bp+s[:,None]*Bpp);Lbase=np.zeros(len(s))
    active=(u>0)&(u<1)
    z=s[active];v=u[active]
    Hu=30*v*v*(1-v)**2;Huu=60*v*(1-v)*(1-2*v)
    C2=Huu/(4*target.sigma**2*target.transition**2*z)
    C1=-Hu/(target.sigma*target.transition)
    b=-2*np.log(target.sigma)-np.log(z)
    L[active]+=C2[:,None]*B[active]+C1[:,None]*Bp[active]
    Lbase[active]=-C2*b+C1/z
    return base,design,Lbase,sparse.csr_matrix(L)


def radial_samples(target,count):
    joins=[math.exp(-2*target.sigma*(target.extension+v*target.transition)) for v in (0,1)]
    extra=[np.linspace(a,b,17) for a,b in zip(target.knots[:-1],target.knots[1:]) if b>a]
    return np.unique(np.r_[np.linspace(0,1,count),np.geomspace(1e-12,1,2049),joins,*extra])


def metric_price(log_eigenvalues,h):
    difference=log_eigenvalues-h[:,None]
    return dict(maximum_absolute_log_gram_error=float(np.max(abs(difference))),
                maximum_relative_gram_error=float(np.max(abs(np.expm1(difference)))),
                RMS_log_gram_error=float(np.sqrt(np.mean(difference*difference))))


def certify_complete_target(target,cfg,out):
    started=time.perf_counter();limit=exact(cfg["certificate_curvature_ratio"])/exact(target.radius)**2
    joins=[math.exp(-2*target.sigma*(target.extension+v*target.transition)) for v in (0,1)]
    cuts=sorted(set([Fraction(0),Fraction(1)]+[Fraction(float(v)) for v in target.knots if 0<v<1]+[Fraction(v) for v in joins if 0<v<1]))
    todo=[(a,b) for a,b in zip(cuts[:-1],cuts[1:])];passed=[];pending=[];checks=0;maximum=0.
    while todo:
        a,b=todo.pop();checks+=1;values={}
        for variant in target.sigmas:
            try:_,K=target.directed(a,b,variant);values[variant]=K
            except ArithmeticError:values[variant]=None
        if all(K is not None and abs(K)<limit for K in values.values()):
            upper=max(high(abs(K)) for K in values.values());maximum=max(maximum,upper)
            passed.append([str(a),str(b),upper]);continue
        if checks>=cfg["maximum_interval_checks"] or time.perf_counter()-started>cfg["interval_seconds"]:
            pending.append([str(a),str(b)]);pending.extend([[str(c),str(d)] for c,d in todo]);todo.clear();break
        m=(a+b)/2;todo.extend([(a,m),(m,b)])
    report=dict(whole_radial_domain_certified=not pending,checks=checks,successful_intervals=len(passed),
                unresolved_intervals=len(pending),maximum_curvature_upper_on_all_successful_intervals=maximum,
                exact_requested_curvature_limit=bounds(limit),precision_bits=ctx.prec,
                both_binary_runtime_and_exact_two_pi_scales=True,seconds=time.perf_counter()-started)
    (out/"whole-actual-new-radial-curvature-cover.json").write_text(json.dumps(dict(report=report,passed=passed,unresolved=pending))+"\n")
    return report


def main():
    config_path,retained,out=map(Path,sys.argv[1:])
    cfg=json.loads(config_path.read_bytes());out.mkdir(exist_ok=True);began=time.perf_counter()
    ctx.prec=cfg["precision_bits"]
    with np.load(retained/cfg["parent_member"],allow_pickle=False) as data:
        parent={key:np.asarray(data[key]).copy() for key in data.files}
    target=ActualRadialTarget(parent);Q=np.asarray(parent["full_north_disk_material_chart_six"],float)
    with np.load(retained/cfg["physical_member"],allow_pickle=False) as physical:
        z=np.asarray(physical["z"]);W=np.asarray(physical["north_six"],float).copy()
        if not np.array_equal(z,parent["material_metric_check_points"]):raise ArithmeticError("The real physical and material banks differ")
        compared=("coefficients","cells","period","h","extension","transition","outward_sign","reflections",
                  "waist_parameters","diameter_bound","radius","supplementary_disk_points",
                  "retained_pair_north_count","retained_pair_full_disk_grid","retained_pair_waist_rows")
        for key in compared:
            if not np.array_equal(parent[key],physical[key]):raise ArithmeticError(("Different actual world-generating data",key))
    if len(W)!=710859 or Q.shape!=(len(W),6,2):raise ArithmeticError("The whole true bank must be retained")
    J=Q[:,1:3]
    tangent=np.linalg.solve(J,W[:,1:3])
    gram=tangent@tangent.swapaxes(1,2);eigenvalues=np.linalg.eigvalsh(gram)
    if np.any(eigenvalues<=0):raise ArithmeticError("The actual material-coordinate physical Gram lost rank")
    logeig=np.log(eigenvalues);s=np.sum(Q[:,0]**2,axis=1)
    if np.max(s)>1+5e-14:raise ArithmeticError("The true chart left its disk")
    s=np.clip(s,0,1);base,A=radial_design(target,s)
    old_coeff=target.coefficients.copy();old_h=base+A@old_coeff
    if np.max(abs(old_h-parent["full_north_disk_log_density"]))>2e-12:raise ArithmeticError("The full actual old density did not restore")
    initial=metric_price(logeig,old_h)
    if abs(initial["maximum_absolute_log_gram_error"]-cfg["expected_old_log_peak"])>2e-12:
        raise ArithmeticError(("The retained physical jets do not restore the real Q64 tensor",initial))
    dense=radial_samples(target,131073);h0,K0=target.floating(dense)
    old_target_curvature=dict(sampled_minimum=float(K0.min()),sampled_maximum=float(K0.max()))
    # Keep genuine actual points, choosing extremal representatives in each
    # radial bin; every proposal still faces the complete unchanged bank.
    bins=np.minimum((s*cfg["radial_work_bins"]).astype(int),cfg["radial_work_bins"]-1)
    upper_order=np.lexsort((logeig[:,1],bins));lower_order=np.lexsort((logeig[:,0],bins))
    upper_ids=upper_order[np.r_[bins[upper_order][1:]!=bins[upper_order][:-1],True]]
    lower_ids=lower_order[np.r_[True,bins[lower_order][1:]!=bins[lower_order][:-1]]]
    work=np.unique(np.r_[upper_ids,lower_ids,np.argsort(np.max(abs(logeig-old_h[:,None]),axis=1))[-512:]])
    curvature_s=radial_samples(target,cfg["initial_curvature_sites"])
    count=len(old_coeff)
    objective=np.r_[np.zeros(count),1.,np.full(count,cfg["coefficient_tie_break_weight"])]
    coefficient_bounds=[tuple(cfg["coefficient_bounds"])]*count+[(0,None)]+[(0,None)]*count
    Klimit=cfg["optimization_curvature_ratio"]/target.radius**2
    nlp=0;records=[];best=None;reference=old_coeff.copy();fallback=False
    for epoch in range(cfg["convex_reference_updates"]):
        accepted=False
        for exchange in range(cfg["exchange_rounds"]):
            cb,C,lb,L=radial_design(target,curvature_s,second=True)
            if fallback:
                smooth=np.log(4/target.sigma**2)-2*np.log1p(curvature_s)
                safe=np.maximum(curvature_s,1e-200)
                uu=np.clip((-.5*np.log(safe)/target.sigma-target.extension)/target.transition,0.,1.)
                HH=uu**3*(10-15*uu+6*uu*uu)
                href=-(1-HH)*(2*np.log(target.sigma)+np.log(safe))+HH*smooth
            else:href=cb+C@reference
            weight=(Klimit/2)*np.exp(href)
            upper=L-C.multiply(weight[:,None]);lower=-L-C.multiply(weight[:,None])
            common=weight*(1+cb-href)
            curvature_rhs=np.r_[common-lb,common+lb]
            curvature_rows=sparse.vstack([upper,lower],format="csr")
            curvature_rows=sparse.hstack([curvature_rows,sparse.csr_matrix((len(curvature_rhs),1))],format="csr")
            metric_rows=sparse.vstack([
                sparse.hstack([A[work],-np.ones((len(work),1))],format="csr"),
                sparse.hstack([-A[work],-np.ones((len(work),1))],format="csr")],format="csr")
            metric_rhs=np.r_[logeig[work,0]-base[work],base[work]-logeig[work,1]]
            pole_derivative=BSpline(target.knots,np.eye(count),3)(0.,nu=1)
            pole_row=sparse.csr_matrix(np.r_[-pole_derivative,0.][None])
            core=sparse.vstack([metric_rows,curvature_rows,pole_row],format="csr")
            core=sparse.hstack([core,sparse.csr_matrix((core.shape[0],count))],format="csr")
            identity=sparse.eye(count,format="csr");zero=sparse.csr_matrix((count,1))
            # A genuinely new tie-broken proposal, rather than replaying one
            # of the unexported old degenerate LP solutions.
            abs_upper=sparse.hstack([identity,zero,-identity],format="csr")
            abs_lower=sparse.hstack([-identity,zero,-identity],format="csr")
            rows=sparse.vstack([core,abs_upper,abs_lower],format="csr")
            rhs=np.r_[metric_rhs,curvature_rhs,-cfg["minimum_negative_pole_log_derivative"],old_coeff,-old_coeff]
            scales=np.maximum(1,np.asarray(abs(rows).max(axis=1).toarray()).ravel())
            fitted=linprog(objective,A_ub=rows.multiply((1/scales)[:,None]),b_ub=rhs/scales,
                bounds=coefficient_bounds,method="highs",
                options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
            nlp+=1
            record=dict(epoch=epoch,exchange=exchange,success=bool(fitted.success),
                        solver_message=fitted.message,real_metric_work_points=len(work),
                        radial_curvature_sites=len(curvature_s),reference="round_cap_fallback" if fallback else "saved_or_returned_actual_target")
            if not fitted.success:
                records.append(record)
                print("ACTUAL_CURVATURE_CONSTRAINED_RADIAL_PROPOSAL",json.dumps(record),flush=True)
                if epoch==0 and not fallback:
                    fallback=True;continue
                break
            candidate=np.asarray(fitted.x[:count],float)
            record["original_unscaled_linear_row_violation"]=float(np.max(rows@fitted.x-rhs,initial=0))
            proposed=dict(parent,radial_log_density_coefficients=candidate)
            trial=ActualRadialTarget(proposed);new_h=base+A@candidate;price=metric_price(logeig,new_h)
            hd,Kd=trial.floating(dense);absolute=np.abs(Kd)
            record.update(epigraph=float(fitted.x[count]),actual_complete_metric=price,
                          actual_dense_minimum_curvature=float(Kd.min()),actual_dense_maximum_curvature=float(Kd.max()),
                          maximum_actual_target_log_change=float(np.max(abs(new_h-old_h))))
            metric_residual=np.maximum(new_h-logeig[:,0],logeig[:,1]-new_h)-fitted.x[count]
            bad_metric=np.flatnonzero(metric_residual>cfg["working_exchange_tolerance"])
            bad_curvature=np.flatnonzero(absolute>Klimit+cfg["curvature_proposal_tolerance"])
            # The scalar epigraph is a variable, not an acceptance tolerance.
            # Move that one variable to the true full-bank peak. Coefficients,
            # physical jets, all target derivatives, and every gate stay fixed.
            actual_epigraph=float(np.nextafter(max(float(fitted.x[count]),
                price["maximum_absolute_log_gram_error"]),np.inf))
            actual_epigraph=float(np.nextafter(actual_epigraph,np.inf))
            full_corrected_violation=float(np.max(
                np.maximum(new_h-logeig[:,0],logeig[:,1]-new_h)-actual_epigraph,initial=0))
            if full_corrected_violation>0:raise ArithmeticError("The explicit full-bank epigraph is not feasible")
            np.savez_compressed(out/("actual-proposed-radial-target-%02d-%02d.npz"%(epoch,exchange)),
                radial_log_density_knots=target.knots,radial_log_density_coefficients=candidate,
                period=target.period,extension=target.extension,transition=target.transition,radius=target.radius,
                actual_complete_log_epigraph=actual_epigraph,
                original_solver_epigraph=float(fitted.x[count]))
            record.update(new_true_metric_violations_before_epigraph_correction=len(bad_metric),
                actual_corrected_complete_epigraph=actual_epigraph,
                exact_epigraph_variable_increase=actual_epigraph-float(fitted.x[count]),
                corrected_entire_bank_metric_row_violation=full_corrected_violation,
                every_actual_proposal_saved_before_any_rejection=True,
                new_true_radial_curvature_violations=len(bad_curvature))
            records.append(record)
            print("ACTUAL_CURVATURE_CONSTRAINED_RADIAL_PROPOSAL",json.dumps(record),flush=True)
            if len(bad_metric):work=np.unique(np.r_[work,bad_metric[np.argsort(metric_residual[bad_metric])[-512:]]])
            if len(bad_curvature):
                curvature_s=np.unique(np.r_[curvature_s,dense[bad_curvature[np.argsort(absolute[bad_curvature])[-512:]]]])
                continue
            accepted=True
            if best is None or price["maximum_relative_gram_error"]<best["price"]["maximum_relative_gram_error"]:
                best=dict(coefficients=candidate.copy(),price=price,h=new_h.copy(),sampled_minimum_K=float(Kd.min()),sampled_maximum_K=float(Kd.max()))
            gain=float(np.max(abs(candidate-reference)))
            reference=candidate;fallback=False
            if gain<cfg["minimum_reference_coefficient_change"]:epoch=cfg["convex_reference_updates"]
            break
        if not accepted:break
        if gain<cfg["minimum_reference_coefficient_change"]:break
    save=lambda path,value:path.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    save(out/"actual-linear-proposals.json",records)
    if best is None:
        result=dict(status="no_actual_proposal_reached_whole_curvature_certification",initial=initial,linear_programs=nlp,
                    old_actual_target_curvature=old_target_curvature,physical_field_changed=False,
                    common_metric_completion_claimed=False,seconds=time.perf_counter()-began)
        save(out/"summary.json",result);print("ACTUAL_NEW_CURVATURE_FEASIBLE_RADIAL_TARGET",json.dumps(result),flush=True);return
    proposed=dict(parent,radial_log_density_coefficients=best["coefficients"])
    final_target=ActualRadialTarget(proposed)
    certificate=certify_complete_target(final_target,cfg,out)
    proof_parameters=out/"actual-curvature-certified-radial-target.npz"
    np.savez_compressed(proof_parameters,radial_log_density_knots=final_target.knots,
        radial_log_density_coefficients=final_target.coefficients,period=final_target.period,
        extension=final_target.extension,transition=final_target.transition,radius=final_target.radius)
    with proof_parameters.open("rb") as stream:parameter_sha=hashlib.file_digest(stream,"sha256").hexdigest()
    certificate.update(parameter_member=proof_parameters.name,parameter_sha256=parameter_sha,
        final_target_selected_by_true_full_bank_metric=True,
        every_true_proposal_preserved=True,actual_epigraph_was_a_new_explicit_coordinate_not_a_relaxed_gate=True)
    save(out/"actual-full-radial-target-curvature-certificate.json",certificate)
    _,pole=final_target.directed(Fraction(0),Fraction(0),"actual_binary_runtime")
    result=dict(status="completed" if certificate["whole_radial_domain_certified"] else "candidate_has_unresolved_curvature_intervals",
        initial=initial,final=best["price"],real_north_points=len(s),linear_programs=nlp,
        old_actual_target_curvature=old_target_curvature,
        sampled_final_curvature=[best["sampled_minimum_K"],best["sampled_maximum_K"]],
        actual_pole_curvature=bounds(pole),whole_target_certificate=certificate,
        maximum_target_log_change=float(np.max(abs(best["h"]-old_h))),
        physical_coefficients_Q_and_all_contacts_unchanged=True,old_physical_geometry_violation=cfg["old_geometry_violation"],
        new_qualified_joint_steps=0,new_physical_steps=0,
        replacement_of_an_impossible_target_not_claimed_as_a_metric_descent_from_it=True,
        true_PDE_world_jets_normal_foot_or_old_inverse_computations_repeated=False,
        completion_claimed=False,seconds=time.perf_counter()-began)
    if certificate["whole_radial_domain_certified"]:
        values=dict(parent)
        values.update(radial_log_density_coefficients=best["coefficients"],
            full_north_disk_log_density=best["h"],
            full_north_disk_pulled_back_common_metric=parent["full_north_disk_pulled_back_common_metric"]*np.exp(best["h"]-old_h)[:,None,None],
            actual_radial_curvature_certificate_json=np.asarray(json.dumps(certificate,separators=(",",":"))),
            actual_radial_curvature_certified=True,
            curvature_feasible_target_replacement_count=int(parent.get("curvature_feasible_target_replacement_count",0))+1,
            new_curvature_feasible_target_replacements=1,
            prior_joint_steps=int(parent["total_joint_steps"]),new_joint_steps=0,new_accepted_steps=0,
            material_only_steps_accepted=0,common_metric_not_yet_frozen=True)
        np.savez_compressed(out/"latest-actual-C2-complete-field-with-one-curvature-certified-radial-target.npz",**values)
    save(out/"summary.json",result)
    print("ACTUAL_NEW_CURVATURE_FEASIBLE_RADIAL_TARGET",json.dumps(result,allow_nan=False),flush=True)


if __name__=="__main__":main()
