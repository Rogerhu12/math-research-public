"""Exactly nest the saved collar-repaired local field before further correction."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r940_correct_the_exact_0076_integral_background_with_local_complete_mode_spline_increments as prior

LD=prior.LD
ext=prior.ext

def nested_local(old_kn,old_coefficients):
    """One exact-arithmetic Boehm insertion per old knot interval, in 113-bit evaluation."""
    U=np.asarray(old_kn,dtype=LD).copy();C=np.asarray(old_coefficients,dtype=LD)
    # Expand the merged first four clamped coefficients.
    C=np.column_stack((np.repeat(C[:,:1],4,axis=1),C[:,1:]))
    edge=np.unique(U);add=(edge[:-1]+edge[1:])/2
    for x in add:
        p=7;k=int(np.searchsorted(U,x,side="right")-1);s=int(np.count_nonzero(U==x))
        Q=np.empty((len(C),C.shape[1]+1),dtype=LD)
        Q[:,:k-p+1]=C[:,:k-p+1]
        Q[:,k-s+1:]=C[:,k-s:]
        for i in range(k-p+1,k-s+1):
            a=(x-U[i])/(U[i+p]-U[i])
            Q[:,i]=(1-a)*C[:,i-1]+a*C[:,i]
        U=np.insert(U,k+1,x);C=Q
    prefix=float(abs(C[:,:4]-C[:,:1]).max()/max(LD(1),abs(C[:,:1]).max()))
    if prefix>1e-28:raise ArithmeticError(("lost exact waist trace under knot insertion",prefix))
    C[:,:4]=C[:,:1]
    return U,np.column_stack((C[:,:1],C[:,4:])),prefix

def peak(P,z):
    a=abs(P.all_rows(z).reshape(2*P.K+1,-1));j=np.unravel_index(a.argmax(),a.shape)
    return {"physical":float(a.max()),"connection":float((a/P.y[None,:]**3).max()),
            "physical_by_mode":np.asarray(a.max(axis=1),float).tolist(),
            "worst_mode_y":[int(j[0]),float(P.y[j[1]])]}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic()
    if np.finfo(LD).nmant<112:raise ArithmeticError("113-bit evaluation required")
    base_path=Path(cfg["restored_state"]);base_sha=hashlib.sha256(base_path.read_bytes()).hexdigest()
    if base_sha!=cfg["restored_state_sha256"]:raise ArithmeticError("retained parent differs")
    data=np.load(base_path,allow_pickle=False);bK,bN=int(data["K"]),int(data["N"])
    if not np.array_equal(data["integral_parameters_decimal"].ravel(),data["state_decimal"][:-1]):
        raise ArithmeticError("original canonical decimal arrays differ")
    f=Path(cfg["unaccepted_repair_state"]);repair_sha=hashlib.sha256(f.read_bytes()).hexdigest()
    if repair_sha!=cfg["unaccepted_repair_sha256"]:raise ArithmeticError("wrong actual collar-repaired input")
    olddata=np.load(f,allow_pickle=False);oK,oN=int(olddata["K"]),int(olddata["N"])
    if str(olddata["amplitude"])!=cfg["expected_amplitude"]:raise ArithmeticError("repair amplitude differs")
    old_background=olddata["background_integral_parameters_decimal"]
    if not np.array_equal(old_background[:bK+1],data["integral_parameters_decimal"]):
        raise ArithmeticError("saved background no longer equals cde301dd")
    if np.any(old_background[bK+1:].astype(LD)!=0):raise ArithmeticError("unexpected old extra background modes")
    oz=olddata["local_state_decimal"].astype(LD);old_kn=olddata["radial_knots_decimal"].astype(LD)
    kn,lift,prefix=nested_local(old_kn,oz[:-1].reshape(oK+1,oN))
    K,N=cfg["K"],lift.shape[1]
    if K<oK or N!=cfg["N"]:raise ArithmeticError("incorrect nested dimensions")
    bg_strings=np.full((K+1,bN),"0",dtype=data["integral_parameters_decimal"].dtype)
    bg_strings[:bK+1]=data["integral_parameters_decimal"];background=bg_strings.astype(LD)
    y,w=prior.quadrature(kn,cfg["radial_gauss_order"])
    base=ext.Profile();P=prior.HybridProblem(base,K,N,data["controls"],cfg["expected_amplitude"],background,kn,y)
    P.background_decimal=bg_strings
    old_nh=2*max(bN,oN)+61;old_y=(1-np.cos(np.pi*(np.arange(old_nh)+.381)/old_nh))/2
    old=prior.HybridProblem(base,oK,oN,data["controls"],cfg["expected_amplitude"],old_background.astype(LD),old_kn,old_y)
    old_price=peak(old,oz)
    if abs(old_price["physical"]-cfg["unaccepted_independent_physical_peak"])>1e-12:
        raise ArithmeticError(("literal old field price differs",old_price))
    local=np.zeros((K+1,N),dtype=LD);local[:oK+1]=lift
    trial=np.r_[local.ravel(),oz[-1]]
    nh=cfg["independent_factor"]*max(bN,N)+61
    yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2;held=P.current_held(yy)
    test=np.unique(np.r_[yy,kn,[0.,1.]])
    before=old.current_held(test).values(oz);after=P.current_held(test).values(trial)
    errors=[]
    for a,b in zip(before,after):
        error=abs(a-b[:oK+1]).max(axis=1)/np.maximum(LD(1),abs(a).max(axis=1))
        errors.append(float(error.max()))
        if np.any(b[oK+1:]!=0):raise ArithmeticError("new angular fields are not zero")
    if max(errors)>1e-25:raise ArithmeticError(("exact local nesting failed",errors))
    identity={"retained_parent":base_sha,"unaccepted_repair_input":repair_sha,
              "old_K_N":[oK,oN],"new_K_N":[K,N],"complete_modes":2*K+1,
              "work_radii":len(y),"independent_radii":len(yy),
              "per_mode_V_Vy_Vyy_relative_embedding_errors":errors,"merged_waist_prefix_roundoff":prefix,
              "old_physical_peak_reproduced":old_price["physical"],"new_grid_initial":peak(held,trial),
              "scope":"literal saved failed field plus exact knot insertion and zero angular padding; cde301dd remains accepted fallback"}
    ext.emit("NESTED_LOCAL_INPUT",identity);prior.save(out,"actual-exactly-nested-unaccepted-start",P,trial,base_sha)
    retained=np.zeros_like(trial);retained[-1]=LD(data["state_decimal"][-1])
    retained_amp=LD(cfg["expected_amplitude"]);accepted=[];rows=[]
    baseline=peak(held,retained)["physical"]
    for index,target in enumerate(cfg["targets"]):
        P.amplitude=LD(target);held.amplitude=P.amplitude
        start=trial.copy() if index==0 else retained.copy()
        start[N:2*N]+=P.amplitude-retained_amp
        label="K"+str(K)+"-N"+str(N)+"-q"+target.replace(".","p")
        actual,history=prior.correct(P,start,w,held,cfg,out,label,base_sha)
        work=peak(P,actual);independent=peak(held,actual)
        geometry=prior.actual_geometry(P,actual)
        gate=geometry["closed"] is not None
        gate=gate and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        gate=gate and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
        good=bool(gate and (P.amplitude>retained_amp or independent["physical"]<baseline*(1-1e-6))
                  and abs(P.pole_amplitude(actual)-P.amplitude)<LD("1e-27"))
        closed=bool(max(work["physical"],independent["physical"])<=cfg["all_mode_tolerance"]
                    and max(work["connection"],independent["connection"])<=cfg["connection_tolerance"])
        row={"target":target,"retained_candidate":good,"complete_corrector_closed":closed,
             "work":work,"independent":independent,"geometry":geometry,
             "state":prior.save(out,label+"-actual-final",P,actual,base_sha)}
        rows.append(row);prior.write(out,label+"-result",dict(**row,history=history));ext.emit("NESTED_LOCAL_TARGET",row)
        if not good:
            P.amplitude=retained_amp;held.amplitude=P.amplitude;break
        retained=actual;retained_amp=P.amplitude;baseline=independent["physical"];accepted.append(row)
        prior.save(out,"actual-last-retained-nested-local",P,retained,base_sha)
    final=prior.save(out,"actual-final-nested-local",P,retained,base_sha)
    result={"input":identity,"accepted":[dict(target=r["target"],state=r["state"]) for r in accepted],
            "trials":rows,"final":final,"elapsed_seconds":time.monotonic()-began,
            "scope":"true new exact nested construction; no frozen-g movie, refinement convergence, or complete tube claim"}
    prior.write(out,"complete-nested-local-correction",result);ext.emit("NESTED_LOCAL_FINAL",result)

if __name__=="__main__":main()
