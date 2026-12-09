"""Continue the actual cap against the fixed physical512-layer tail.

Working shooting is followed by true-ODE backtracking and constrained true
corrections. Every proposed coefficient vector and violation is retained.
A numerical match is not a directed root or nonlinear isometry family.
"""
import hashlib,importlib.util,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize,LinearConstraint
from flint import arb,ctx
spec=importlib.util.spec_from_file_location("actual_cap_definition",
    Path(__file__).with_name("r940_match_the_actual_wide_morse_head_on_the_regular_polar_lid.py"))
match=importlib.util.module_from_spec(spec);spec.loader.exec_module(match)
def emit(tag,row):print("ACTUAL_FILTER_CAP_"+tag,json.dumps(row,allow_nan=False),flush=True)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ar(s):
    from fractions import Fraction
    q=Fraction(str(s));return arb(q.numerator)/q.denominator

def complete_budget():
    ctx.prec=256;rows=[]
    def check(name,v,upper):
        assert v.upper()<ar(upper).lower(),name
        rows.append(dict(name=name,enclosure=[str(v.lower()),str(v.upper())],upper=upper))
    check("upper to upper",(4*ar("1.52")**2+ar("2.59")**2).sqrt(),"3.994")
    check("shell to shell",2*(ar("1.52")+ar(".4")+ar(".001")),"3.843")
    check("first complete cross region",ar("49/60")+(ar("1.542")**2+(ar("2.59")-ar("1/150"))**2).sqrt(),"3.826")
    check("second complete cross region",ar(".4")+(ar("2.104")**2+ar("2.625")**2).sqrt(),"3.765")
    check("third complete cross region",ar(".4")+(ar("2.521")**2+ar("2.18")**2).sqrt(),"3.734")
    check("outer complete cross region",ar(".4")+(ar("3.041")**2+ar(".42")**2).sqrt(),"3.470")
    emit("COMPLETE_BUDGET",dict(rows=rows,conditional_reference_reach=".4",conditional_D_upper="3.994"))
    return rows

def geometry(s,a,cfg):
    n=s.cn[:,0]+s.cb@a;d=s.cn[:,1]+s.cdb@a
    try:h=s.exact_height(a)
    except (ValueError,OverflowError,ZeroDivisionError):h=None
    margins=[s.cfg["nu_max"]-float(n.max()),float(n.min())-s.cfg["nu_min"],
             s.cfg["meridian_curvature_cap"]-float(abs(d).max()),cfg["coefficient_bound"]-float(abs(a).max())]
    if h is not None:margins.append(s.cfg["height_cap"]-h)
    return dict(whole_height=h,working_nu_max=float(n.max()),working_nu_min=float(n.min()),
        working_meridian_curvature=float(abs(d).max()),maximum_coefficient=float(abs(a).max()),
        minimum_margin=float(min(margins)),physical_feasible=bool(h is not None and min(margins)>=-1e-10))
def actual(s,a,divisor=512):
    try:
        r,J,_=s.exact_transfer(a,divisor)
        if not np.all(np.isfinite(r)) or not np.all(np.isfinite(J)):return None
        return r,J
    except (ValueError,OverflowError,ZeroDivisionError):return None

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();budget=complete_budget();s,discarded=match.configure(cfg,path.parent)
    a=np.array(cfg["actual_start_coefficients"],dtype=float);stages=[];corrections=[]
    emit("BOUNDARY",dict(rows=s.boundary_report,cut=s.cut,discarded_old_tail_height=discarded,
        new_directed_tail_height_charge=cfg["directed_tail_height_upper"],actual_tail_parent=cfg["actual_tail_numerical_run"]))
    initial=actual(s,a,1024);assert initial is not None
    emit("INITIAL",dict(coefficients=a.tolist(),residual=initial[0].tolist(),geometry=geometry(s,a,cfg)))
    history=(out/"every-working-cap-control.jsonl").open("w");evaluations=0
    def objective(b):
        nonlocal evaluations
        r,J,_=s.transfer(b);evaluations+=1
        n=s.cn[:,0]+s.cb@b;d=s.cn[:,1]+s.cdb@b;hh=s.height_and_gradient(b)[0]
        history.write(json.dumps(dict(evaluation=evaluations,panels=s.N,coefficients=b.tolist(),
            working_residual=r.tolist(),working_height=float(hh),working_nu_max=float(n.max()),
            working_nu_min=float(n.min()),working_curvature=float(abs(d).max())),allow_nan=False)+"\n")
        history.flush();return float(r@r),2*r@J
    for panels,iterations in cfg["working_stages"]:
        s.make_grid(panels);before=actual(s,a,1024);assert before is not None
        opt=minimize(objective,a,jac=True,method="SLSQP",constraints=s.constraints(),
            bounds=[(-cfg["coefficient_bound"],cfg["coefficient_bound"])]*s.nc,
            options=dict(maxiter=iterations,ftol=1e-20,disp=False))
        proposal=np.array(opt.x);pg=geometry(s,proposal,cfg);pr=actual(s,proposal,1024)
        old=a.copy();trials=[];accepted_fraction=0.
        for k in range(25):
            fraction=2.**(-k);b=old+fraction*(proposal-old);geo=geometry(s,b,cfg)
            row=dict(fraction=fraction,coefficients=b.tolist(),geometry=geo)
            if not geo["physical_feasible"]:trials.append(row);continue
            result=actual(s,b,1024)
            if result is None:row["true_integration_failed"]=True;trials.append(row);continue
            row["true_residual"]=result[0].tolist();trials.append(row)
            if np.linalg.norm(result[0])<np.linalg.norm(before[0]):
                a=b;accepted_fraction=fraction;break
        final=actual(s,a,1024)
        row=dict(panels=panels,iterations=int(opt.nit),optimizer_success=bool(opt.success),message=str(opt.message),
            proposed_coefficients=proposal.tolist(),proposed_geometry=pg,
            proposed_true_residual=None if pr is None else pr[0].tolist(),all_backtracking_trials=trials,
            accepted_fraction=accepted_fraction,accepted_coefficients=a.tolist(),
            true_residual=final[0].tolist(),true_singular_values=np.linalg.svd(final[1],compute_uv=False).tolist(),
            geometry=geometry(s,a,cfg))
        stages.append(row);emit("STAGE",row)
        (out/"actual-filter-cap-partial.json").write_text(json.dumps(stages,indent=2)+"\n")
        if np.max(abs(final[0]))<cfg["true_residual_target"]:break
    # Use the actual physical linear faces and the actual height at every
    # true step, rather than an unconstrained pseudoinverse direction.
    s.make_grid(max(x[0] for x in cfg["working_stages"]))
    for iteration in range(cfg["maximum_true_corrections"]):
        true=actual(s,a,1536);assert true is not None;r,J=true
        if np.max(abs(r))<cfg["true_residual_target"]:break
        Aa=s.linear.A@a;face=LinearConstraint(s.linear.A,s.linear.lb-Aa,s.linear.ub-Aa)
        h=s.exact_height(a);_,dh=s.height_and_gradient(a)
        height_face=dict(type="ineq",fun=lambda d:s.cfg["height_cap"]-h-float(dh@d),
                         jac=lambda d:-dh)
        trust=cfg["true_step_component_bound"]
        bounds=[(max(-trust,-cfg["coefficient_bound"]-v),min(trust,cfg["coefficient_bound"]-v)) for v in a]
        reg=1e-10*min(1.,float(r@r))
        def qp(d):
            v=r+J@d
            return float(v@v+reg*(d@d)),2*J.T@v+2*reg*d
        opt=minimize(qp,np.zeros(s.nc),jac=True,method="SLSQP",constraints=[face,height_face],bounds=bounds,
                     options=dict(maxiter=160,ftol=1e-24,disp=False))
        delta=opt.x;old=a.copy();trials=[];accepted=False
        for k in range(25):
            fraction=2.**(-k);b=old+fraction*delta;geo=geometry(s,b,cfg)
            trial=dict(fraction=fraction,coefficients=b.tolist(),geometry=geo)
            if not geo["physical_feasible"]:trials.append(trial);continue
            result=actual(s,b,1536)
            if result is None:trial["true_integration_failed"]=True;trials.append(trial);continue
            trial["true_residual"]=result[0].tolist();trials.append(trial)
            if np.linalg.norm(result[0])<np.linalg.norm(r):
                a=b;accepted=True;break
        row=dict(iteration=iteration,quadratic_status=str(opt.message),proposed_direction=delta.tolist(),
            before=r.tolist(),accepted=accepted,all_trials=trials,accepted_coefficients=a.tolist())
        corrections.append(row);emit("TRUE_CORRECTION",row)
        if not accepted:break
    true=actual(s,a,2048);assert true is not None;r,J=true
    grid=np.unique(np.r_[np.linspace(0,s.cut,32769),np.linspace(s.l,s.u,32769),
        np.array(s.base.breakpoints)[np.array(s.base.breakpoints)<=s.cut],.03,.04])
    nd=np.array([s.nu(float(x),a) for x in grid])
    fields,arrays=match.price_upper(s,a,cfg)
    independent=dict(coefficients=a.tolist(),actual_tail_cut_targets=cfg["actual_wide_tail_cut_lines"],
        true_interior_residual=r.tolist(),true_singular_values=np.linalg.svd(J,compute_uv=False).tolist(),
        conservative_whole_height=s.exact_height(a),sampled_meridian_curvature_max=float(abs(nd[:,1]).max()),
        sampled_normal_slope_max=float(nd[:,0].max()),sampled_platform_normal_slope_min=float(
            min(s.nu(float(x),a)[0] for x in np.linspace(s.l,s.u,32769))),
        sampled_parallel_curvature_max=float(max(s.nu(float(x),a)[0]/x for x in grid if x>0)),
        upper_cap_fields=fields,numerical_root=bool(np.max(abs(r))<cfg["true_residual_target"]),
        continuous_cap_geometry=False,directed_root=False,all_angular_inverse=False,nonlinear_family=False)
    array=out/"actual-filter-matched-cap-fields.npz";np.savez_compressed(array,**arrays)
    history.close()
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),complete_reference_budget=budget,
        initial_coefficients=cfg["actual_start_coefficients"],stages=stages,corrections=corrections,
        independent=independent,evaluations=evaluations,history_sha256=digest(out/"every-working-cap-control.jsonl"),
        array_sha256=digest(array),array_bytes=array.stat().st_size,wall_seconds=time.perf_counter()-began)
    target=out/"actual-regular-cap-matching-to-the-physical-filter.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n");emit("INDEPENDENT",independent)
    emit("SUMMARY",dict(output_sha256=digest(target),config_sha256=report["config_sha256"],
        history_sha256=report["history_sha256"],array_sha256=report["array_sha256"],
        array_bytes=report["array_bytes"],evaluations=evaluations,wall_seconds=report["wall_seconds"]))
if __name__=="__main__":main()
