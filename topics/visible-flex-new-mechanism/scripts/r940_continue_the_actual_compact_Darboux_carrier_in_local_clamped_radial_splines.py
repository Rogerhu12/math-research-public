"""Actual local-spline continuation from the accepted native integral field."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as integral
from r940_use_a_local_clamped_radial_spline_chart_for_the_actual_compact_Darboux_equation import ControlledSplineProblem,SplinePosition,fit_actual_height,independent_geometry,spline_basis
from r940_change_the_actual_compact_darboux_metric_with_six_implicit_radial_controls import ControlledProfile
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import Profile,emit
from r940_close_the_actual_developed_frozen_waist_by_a_half_turn_and_match_both_cartesian_radial_jets_to_its_cylinder import HalfTurn

def report(out,name,value):
    (out/(name+".json")).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
    emit("LOCAL_SPLINE_COMPACT_"+name.upper().replace("-","_"),value)

def save(out,name,P,z):
    f=out/(name+".npz")
    np.savez_compressed(f,state=z,spline_parameters=z[:-1].reshape(P.K+1,P.N),
        controls=P.controlled.controls,K=P.K,N=P.N,degree=P.degree,amplitude=P.amplitude,
        representation="open degree-7 radial splines; first four raw controls tied; exact first three vanishing waist derivatives")
    return dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())

def closed_world(P,z,fine=False,derivative_check=False):
    K,N=P.K,P.N
    world=SplinePosition(P.profile,z,K,N,P.degree)
    modes=4*K+20;samples=4*modes+64
    closed=HalfTurn(P.profile,z,K,N,modes=modes,samples=samples,position=world)
    nr=4*N+57 if fine else 3*N+29;nt=16*K+(248 if fine else 184)
    yy=.5*(1-np.cos(np.pi*(np.arange(nr)+(.763 if fine else .451))/nr))
    info,values=closed.evaluate(np.r_[0.,yy,1.],nt,8,centered=True)
    info["sample_radius_about_origin"]=float(np.linalg.norm(values["xyz"],axis=-1).max())
    info["sample_double_cap_pole_distance"]=float(2*values["xyz"][-1,0,2])
    if derivative_check:
        # A distinct small grid checks the derivative of the actual angular primitive.
        y=.008+.984*.5*(1-np.cos(np.pi*(np.arange(31)+.531)/31))
        _,base=closed.evaluate(np.r_[y,1.],96,10,centered=True);checks=[]
        for h in (2e-6,5e-7):
            _,a=closed.evaluate(np.r_[y+h,1.],96,10,centered=True)
            _,b=closed.evaluate(np.r_[y-h,1.],96,10,centered=True)
            fd=(a["xyz"][:-1]-b["xyz"][:-1])/(2*h);exact=base["derivative_y"][:-1]
            checks.append(dict(step=h,relative_norm=float(np.linalg.norm(fd-exact)/max(1.,np.linalg.norm(exact)))))
        info["actual_cartesian_derivative_gate"]=checks
        if min(x["relative_norm"] for x in checks)>3e-5:raise ArithmeticError(("actual spline Cartesian derivative",checks))
    return dict(literal_closed_actual=info,exact_waist_three_derivatives=True,turn_modes=modes,turn_samples=samples,
       scope="finite actual centered C2 cap only; no continuous certificate or macroscopic flex")

def jacobian_gate(P,z):
    J=P.physical_jacobian(z);columns=np.maximum(abs(J).max(axis=0),1e-280)
    reports=[]
    for offset in (.219,.731):
        d=np.sin(.381*np.arange(len(z))+offset)/columns
        target=J@d;normal=np.linalg.norm(target)
        if not normal>1e-25:raise ArithmeticError("degenerate physical Jacobian probe")
        d/=normal;target/=normal
        h=1e-25/max(1.,float(abs(d).max()))
        exact=P.physical_rows(z.astype(complex)+1j*h*d).imag/h
        relative=float(np.linalg.norm(target-exact))
        reports.append(dict(relative_norm=relative,physical_direction_norm=float(np.linalg.norm(exact))))
        if relative>3e-8:raise ArithmeticError(("complete spline physical Jacobian",reports))
    return dict(directions=reports,unknowns=len(z),nonzero_fraction=float(np.count_nonzero(J)/J.size))

def pole_tangent(P,z):
    J=P.physical_jacobian(z);rhs=np.zeros(len(z));rhs[-1]=1
    from scipy.sparse import csc_matrix
    from scipy.sparse.linalg import splu
    rs=np.maximum(abs(J).max(axis=1),1e-280);A=J/rs[:,None];cs=np.maximum(abs(A).max(axis=0),1e-280)
    d=splu(csc_matrix(A/cs[None,:]),permc_spec="COLAMD").solve(rhs/rs)/cs
    residual=float(np.linalg.norm(J@d-rhs))
    return d,residual

def main():
    parser=argparse.ArgumentParser();parser.add_argument("config");parser.add_argument("out");args=parser.parse_args()
    cfg=json.loads(Path(args.config).read_text());out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    f=Path(cfg["restored_state"])
    if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg["restored_state_sha256"]:raise ArithmeticError("wrong saved native compact field")
    with np.load(f,allow_pickle=False) as a:
        old=a["state"].copy();K0=int(a["K"]);N0=int(a["N"]);controls=a["controls"].copy();amp=float(a["amplitude"])
        if not np.array_equal(a["integral_parameters"].ravel(),old[:-1]):raise ArithmeticError("inconsistent native integral coefficients")
    if [K0,N0]!=[16,256] or old[-1]!=cfg["expected_beta"]:raise ArithmeticError("wrong represented ancestor")
    base=Profile();oldprofile=ControlledProfile(base,controls);ancestor=integral.IntegratedPosition(oldprofile,old,K0,N0)
    started=time.monotonic();accepted=None;records=[]
    for order in cfg["orders"]:
        K,N=order
        P=ControlledSplineProblem(base,K,N,controls,amp,degree=cfg["degree"])
        parameters,transfer=fit_actual_height(ancestor,P);initial=np.r_[parameters.ravel(),old[-1]]
        state0=save(out,"transfer-K"+str(K)+"-N"+str(N),P,initial)
        transfer["state"]=state0;transfer["jacobian"]=jacobian_gate(P,initial)
        transfer["independent_geometry"]=independent_geometry(P,initial)
        if transfer["independent_geometry"]["positive_horizontal_metric"]:
            try:transfer["Cartesian"]=closed_world(P,initial,derivative_check=True)
            except ArithmeticError as error:transfer["Cartesian_failure"]=str(error)
        report(out,"transfer-K"+str(K)+"-N"+str(N),transfer)
        z,ok,history=P.newton(initial,1.,cfg["construction_tolerance"],cfg["corrector_steps"])
        geom=independent_geometry(P,z)
        record=dict(K=K,N=N,corrector_closed=ok,history=history,geometry=geom,
            state=save(out,"corrected-K"+str(K)+"-N"+str(N),P,z),elapsed=time.monotonic()-started)
        good=ok and geom["positive_horizontal_metric"] and geom["physical_Gauss_absolute_defect_max"]<=cfg["maximum_physical_gauss_defect"]
        if geom["positive_horizontal_metric"]:
            try:record["Cartesian"]=closed_world(P,z,derivative_check=True)
            except ArithmeticError as error:record["Cartesian_failure"]=str(error);good=False
            else:good=good and record["Cartesian"]["literal_closed_actual"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        record["accepted_as_construction_input"]=bool(good);records.append(record)
        report(out,"baseline-K"+str(K)+"-N"+str(N),record)
        if good:accepted=(P,z);break
    if accepted is None:
        report(out,"done",dict(accepted=False,records=records,scope="local spline representation has not passed its actual continuation gates"));return
    P,z=accepted;steps=[]
    for target in cfg["target_amplitudes"]:
        previous_amp=P.amplitude;direction,response_error=pole_tangent(P,z)
        P.amplitude=float(target);predictor=z+(target-previous_amp)*direction
        actual,ok,history=P.newton(predictor,1.,cfg["construction_tolerance"],cfg["corrector_steps"])
        geom=independent_geometry(P,actual)
        item=dict(target=target,previous_amplitude=previous_amp,response_residual=response_error,
           corrector_closed=ok,history=history,geometry=geom,state=save(out,"amplitude-"+str(target),P,actual))
        good=ok and geom["positive_horizontal_metric"] and geom["physical_Gauss_absolute_defect_max"]<=cfg["maximum_physical_gauss_defect"]
        if geom["positive_horizontal_metric"]:
            try:item["Cartesian"]=closed_world(P,actual)
            except ArithmeticError as error:item["Cartesian_failure"]=str(error);good=False
            else:good=good and item["Cartesian"]["literal_closed_actual"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        item["accepted"]=bool(good);steps.append(item);report(out,"amplitude-"+str(target).replace(".","p"),item)
        if not good:P.amplitude=previous_amp;break
        z=actual
    final=closed_world(P,z,fine=True,derivative_check=True)
    report(out,"done",dict(accepted=True,baseline_orders=records,steps=steps,unseen_cartesian=final,
        state=save(out,"actual-final-local-spline",P,z),elapsed=time.monotonic()-started,
        scope="true local C6 radial representation; beta is construction input; no fixed-g time family claimed"))
if __name__=="__main__":main()
