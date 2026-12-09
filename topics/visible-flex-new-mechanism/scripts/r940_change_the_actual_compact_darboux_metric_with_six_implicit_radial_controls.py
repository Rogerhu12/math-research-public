"""Change a compact input through additional smooth radial controls.
Every accepted candidate solves the full retained physical Darboux equation.
The construction changes g; none of those changes is called an isometric path.
"""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.linalg import lu_factor, lu_solve
from r940_solve_the_full_retained_darboux_equation_on_the_compact_free_waist import (
    Profile,FiniteProblem,real_height_jets,independently_audit,
    independent_differential_identity,emit)


def controls_basis(s):
    x=2*s-1;chi=s*(1-s);chip=1-2*s
    values=[chi*x,chi*(x*x-1/3)]
    deriv=[chip*x+2*chi,chip*(x*x-1/3)+4*chi*x]
    for j in [2,4,6]:
        t=j*np.pi*s
        values.append(chi*np.sin(t))
        deriv.append(chip*np.sin(t)+j*np.pi*chi*np.cos(t))
    values.append(np.ones_like(s));deriv.append(np.zeros_like(s))
    return np.asarray(values),np.asarray(deriv)


class ControlledProfile:
    def __init__(self,base,controls):
        self.base=base;self.controls=np.array(controls,copy=True)
        self.pj=base.pj
    def at(self,y):
        z=self.base.at(y).copy()
        chi,chip=controls_basis(z["s"])
        z["m"]=z["m"]*np.exp(np.einsum("j,j...->...",self.controls,chi))
        z["Ms"]=z["Ms"]+np.einsum("j,j...->...",self.controls,chip)
        return z
    def mass(self,y):
        y=np.asarray(y);s=(1-y)*(1+y)*(1+y*y)
        chi,_=controls_basis(s)
        return self.base.mass(y)*np.exp(np.einsum("j,j...->...",self.controls,chi))


class ControlledProblem(FiniteProblem):
    def __init__(self,base,K,N,controls,amplitude):
        self.controlled=ControlledProfile(base,controls)
        self.amplitude=float(amplitude)
        super().__init__(self.controlled,K,N)
    def set_controls(self,controls):
        self.controlled.controls=np.array(controls,copy=True)
        z=self.controlled.at(self.y)
        self.base_m=z["m"];self.base_Ms=z["Ms"]
    def residual(self,state,q=1.,all_channels=False):
        if q!=1.:
            raise ValueError("the physical direct-height convention has q=1")
        value=super().residual(state,1.,all_channels=all_channels)
        if not all_channels:
            value[-1]=np.sum(state[self.N:2*self.N])-self.amplitude
        return value
    def physical_weights(self,state):
        m,_=self.material(state[-1]);den=self.y**6+m*m*self.s
        factor=m*self.y**3/(4*den)
        weights=factor[None,:]*self.s[None,:]**np.arange(self.K+1)[:,None]
        return np.r_[weights.ravel(),1.]
    def newton(self,start,q,tol,maxiter):
        if q!=1.:
            raise ValueError("direct physical height requires q=1")
        state=np.array(start,copy=True);history=[]
        for iteration in range(maxiter):
            raw=self.residual(state)
            weighted=self.physical_weights(state)*raw
            row={"iteration":iteration,"raw_scaled_peak":float(np.max(np.abs(raw))),
                 "retained_physical_weighted_peak":float(np.max(np.abs(weighted))),
                 "weighted_rms":float(np.linalg.norm(weighted)/np.sqrt(len(raw))),
                 "pole_amplitude_error":float(raw[-1]),"beta":float(state[-1])}
            history.append(row)
            if row["retained_physical_weighted_peak"]<tol:
                return state,True,history
            try:
                step=lu_solve(lu_factor(self.jacobian(state,1.)),-raw)
            except Exception as error:
                row["failure"]=str(error);return state,False,history
            accepted=False
            for exponent in range(22):
                fraction=2.**(-exponent)
                trial=state+fraction*step
                if abs(trial[-1])>60:
                    continue
                trial_raw=self.residual(trial)
                trial_weighted=self.physical_weights(trial)*trial_raw
                if np.all(np.isfinite(trial_weighted)) and np.linalg.norm(trial_weighted)<np.linalg.norm(weighted)*(1-1e-4*fraction):
                    row["accepted_fraction"]=fraction
                    row["trial_retained_physical_peak"]=float(np.max(np.abs(trial_weighted)))
                    state=trial;accepted=True;break
            if not accepted:
                row["failure"]="no actual physically weighted Newton backtrack"
                return state,False,history
        return state,False,history
    def parameter_derivatives(self,state):
        original=self.controlled.controls.copy()
        columns=[]
        for j in range(len(original)):
            shifted=np.asarray(original,dtype=complex);shifted[j]+=1e-25j
            self.set_controls(shifted)
            columns.append(np.imag(self.residual(state,1.))/1e-25)
        self.set_controls(original)
        return np.column_stack(columns)


def physical_score(problem,state,nr=161,nt=128):
    y=(1-np.cos(np.pi*(np.arange(nr)+.5)/nr))/2
    p=FiniteProblem(problem.profile,problem.K,problem.N,y=y)
    jet=real_height_jets(p,state,nt)
    m,Ms=p.material(state[-1]);s=p.s;r=np.sqrt(s)
    ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3
    hy=2*m;hyy=-8*m*y**3*Ms
    ey=ry*ry+hy*hy;eyp=2*ry*ryy+2*hy*hyy
    zy=hy[:,None]+jet["uy"];zt=jet["ut"]
    Pyy=ry[:,None]**2-2*hy[:,None]*jet["uy"]-jet["uy"]**2
    Ptt=s[:,None]-zt*zt;Pyt=-zy*zt
    det=Pyy*Ptt-Pyt*Pyt
    if np.min(det)<=0 or np.min(Ptt)<=0:
        return {"score":1e30,"positive_projection":False}
    nu=np.sqrt(det/(ey*s)[:,None])
    Hyy=hyy[:,None]+jet["uyy"]-eyp[:,None]/(2*ey[:,None])*zy
    Hyt=jet["uyt"]-(ry/r)[:,None]*zt
    Htt=jet["utt"]+(r*ry/ey)[:,None]*zy
    a=Hyy/(ey[:,None]*nu);b=Hyt/(np.sqrt(ey*s)[:,None]*nu);c=Htt/(s[:,None]*nu)
    curvature=np.abs((a+c)/2)+np.hypot((a-c)/2,b)
    referenceK=m*m*(y**6*(1+2*s*Ms)+1.5*s*y*y)/(y**6+m*m*s)**2
    gauss=a*c-b*b-referenceK[:,None]
    retained,omitted=p.residual(state,1.,all_channels=True)
    all_rows=np.vstack([retained,omitted])
    modes=np.arange(len(all_rows))
    factor=m*y**3/(4*(y**6+m*m*s))
    physical_from_equation=-(factor[None,:]*s[None,:]**modes[:,None]*all_rows).T@np.cos(2*modes[:,None]*jet["theta"][None,:])
    projection_ratio=det/(ry*ry*s)[:,None]
    physical_from_equation/=projection_ratio
    identity_error=float(np.max(np.abs(physical_from_equation-gauss)))
    if identity_error/max(1.,float(np.max(np.abs(gauss))))>2e-8:
        raise ArithmeticError("exact Gauss residual conversion failed its independent spatial check")
    gy=np.linspace(0,1,2049);gs=(1-gy)*(1+gy)*(1+gy*gy)
    gm=problem.profile.mass(gy)*np.exp(state[-1]*gs*(1-gs))
    gh=.025+np.r_[0,cumulative_simpson(2*gm,x=gy)]
    height=np.interp(y,gy,gh)[:,None]+jet["u"]
    # Deliberately labeled as a steering proxy until the same field is rebuilt in XYZ.
    dproxy=2*np.sqrt(np.max(s[:,None]+height*height))
    witness=float(np.max(np.abs(np.abs(height[:,0])-np.abs(height[:,nt//4]))))
    kmax=float(np.max(curvature))
    score=float(np.log(kmax)+2*np.log(dproxy)-np.log(max(witness,1e-12)))
    idx=np.unravel_index(np.argmax(curvature),curvature.shape)
    return {"score":score,"positive_projection":True,"curvature_sample_max":kmax,
      "curvature_location":[float(y[idx[0]]),float(jet["theta"][idx[1]])],
      "diameter_steering_proxy":float(dproxy),"conditional_vertical_pair_witness":witness,
      "witness_over_diameter_proxy":float(witness/dproxy),
      "physical_gauss_sample_peak":float(np.max(np.abs(gauss))),
      "gauss_residual_conversion_absolute_error":identity_error,
      "minimum_height":float(np.min(height)),
      "minimum_projection_ratio":float(np.min(det/(ry*ry*s)[:,None])),
      "diameter_reach_or_macro_certificate":False}


def actual_parameter_gate(problem,state):
    original=problem.controlled.controls.copy()
    jac=problem.parameter_derivatives(state)
    direction=np.cos(.37*np.arange(len(original))+.2)
    direction/=np.linalg.norm(direction)
    rows=[]
    for step in [1e-4,1e-5,1e-6]:
        problem.set_controls(original+step*direction);plus=problem.residual(state)
        problem.set_controls(original-step*direction);minus=problem.residual(state)
        problem.set_controls(original)
        fd=(plus-minus)/(2*step);exact=jac@direction
        rows.append({"step":step,"relative_error":float(np.linalg.norm(fd-exact)/max(1.,np.linalg.norm(exact)))})
    if min(x["relative_error"] for x in rows)>2e-7:
        raise RuntimeError("physical radial-control derivative gate failed")
    return rows


def optimize_one_amplitude(problem,state,cfg,out,label):
    controls=problem.controlled.controls.copy()
    score=physical_score(problem,state)
    records=[]
    for iteration in range(cfg["shape_steps_per_amplitude"]):
        J=problem.jacobian(state,1.)
        Rb=problem.parameter_derivatives(state)
        sensitivity=lu_solve(lu_factor(J),-Rb)
        gradients=[]
        for epsilon in [1e-4,3e-5]:
            gradient=[]
            for j in range(len(controls)):
                direction=np.zeros_like(controls);direction[j]=epsilon
                problem.set_controls(controls+direction)
                plus=physical_score(problem,state+epsilon*sensitivity[:,j])
                problem.set_controls(controls-direction)
                minus=physical_score(problem,state-epsilon*sensitivity[:,j])
                gradient.append((plus["score"]-minus["score"])/(2*epsilon))
            problem.set_controls(controls)
            gradients.append(np.asarray(gradient))
        gradient=gradients[-1]
        row={"iteration":iteration,"before":score,"control_gradient":gradient.tolist(),
             "gradient_two_steps_relative":float(np.linalg.norm(gradients[0]-gradient)/max(1e-12,np.linalg.norm(gradient))),
             "trials":[]}
        norm=np.linalg.norm(gradient)
        if not np.isfinite(norm) or norm<1e-10:
            row["stop"]="no finite control descent";records.append(row);break
        direction=-gradient/norm
        accepted=False
        for length in cfg["shape_step_lengths"]:
            trial_controls=controls+length*direction
            if np.max(np.abs(trial_controls[:-1]))>8 or abs(trial_controls[-1])>.5:
                continue
            problem.set_controls(trial_controls)
            prediction=state+sensitivity@(trial_controls-controls)
            actual,ok,history=problem.newton(prediction,1.,cfg["nonlinear_tolerance"],
                                            cfg["shape_corrector_steps"])
            candidate=physical_score(problem,actual) if ok else {"positive_projection":False,"score":1e30}
            trial={"length":length,"controls":trial_controls.tolist(),"closed_equations":ok,
                   "history":history,"physical":candidate}
            row["trials"].append(trial)
            admissible=(ok and candidate["positive_projection"]
                  and candidate["physical_gauss_sample_peak"]<=cfg["maximum_physical_gauss_defect"]
                  and candidate["minimum_height"]>0
                  and candidate["score"]<score["score"]-1e-6)
            if admissible:
                full=independently_audit(problem,actual,1.)
                trial["independent_full"]=full
                admissible=(full["positive_horizontal_metric"] and
                    full["physical_Gauss_absolute_defect_max"]<=cfg["maximum_physical_gauss_defect"])
            if admissible:
                state=actual;controls=trial_controls;score=candidate;accepted=True
                row["accepted_length"]=length
                filename=label+"-shape-"+str(iteration)+".npz"
                np.savez_compressed(out/filename,state=state,controls=controls,K=problem.K,N=problem.N,
                                     amplitude=problem.amplitude)
                row["accepted_file"]={"name":filename,"sha256":hashlib.sha256((out/filename).read_bytes()).hexdigest()}
                break
        problem.set_controls(controls)
        records.append(row)
        emit("COMPACT_RADIAL_SHAPE_STEP",{"label":label,"iteration":iteration,"accepted":accepted,
             "physical":score,"controls":controls.tolist(),"actual_trials":len(row["trials"])})
        (out/(label+"-shape-"+str(iteration)+".json")).write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")
        if not accepted:
            break
    return state,controls,score,records


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("configuration");parser.add_argument("output")
    args=parser.parse_args()
    cfg=json.loads(Path(args.configuration).read_text())
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
    original=Path(cfg["restored_state"])
    actual_sha=hashlib.sha256(original.read_bytes()).hexdigest()
    if actual_sha!=cfg["restored_state_sha256"]:
        raise RuntimeError("restored physical state SHA mismatch")
    with np.load(original,allow_pickle=False) as data:
        state=data["state"].copy();K=int(data["K"]);N=int(data["N"])
        restored_controls=data["controls"].copy() if "controls" in data.files else np.zeros(6)
    if K!=12 or N!=224 or state[-1]!=cfg["expected_beta"]:
        raise RuntimeError("wrong original frozen field or metric")
    amplitude=float(np.sum(state[N:2*N]))
    controls=restored_controls;base=Profile()
    problem=ControlledProblem(base,K,N,controls,amplitude)
    gate=actual_parameter_gate(problem,state)
    emit("COMPACT_RADIAL_CONTROL_GATE",{"initial_amplitude":amplitude,"K":K,"N":N,"parameter_differences":gate})
    started=time.monotonic();records=[];stops=[]
    targets=[amplitude]+[x for x in cfg["amplitudes"] if x>amplitude]
    for index,target in enumerate(targets):
        problem.amplitude=float(target);problem.set_controls(controls)
        predictor=state.copy()
        current_amplitude=float(np.sum(state[N:2*N]))
        predictor[:-1]*=float(target)/current_amplitude
        candidate,ok,history=problem.newton(predictor,1.,cfg["nonlinear_tolerance"],cfg["continuation_steps"])
        before=physical_score(problem,candidate) if ok else {"positive_projection":False}
        before_full=independently_audit(problem,candidate,1.) if ok else {"positive_horizontal_metric":False}
        record={"index":index,"amplitude_target":target,"initial_corrector_closed":ok,
                "initial_corrector_history":history,"physical_before_shape":before,"independent_before_shape":before_full}
        if not ok or not before["positive_projection"] or not before_full["positive_horizontal_metric"] or before_full["physical_Gauss_absolute_defect_max"]>cfg["maximum_physical_gauss_defect"]:
            record["stop"]="the actual full retained corrector or independent physical Gauss gate did not close"
            records.append(record);stops.append(record)
            emit("COMPACT_RADIAL_CONTROL_STOP",record)
            break
        candidate,chosen,score,shape_records=optimize_one_amplitude(problem,candidate,cfg,out,"amplitude-"+str(index))
        record["shape_records"]=shape_records
        record["physical_after_shape"]=score
        record["controls"]=chosen.tolist()
        record["beta"]=float(candidate[-1])
        record["independent_full"]=independently_audit(problem,candidate,1.)
        record["raw_identity"]=independent_differential_identity(problem,candidate,1.)
        filename="accepted-amplitude-"+str(index)+".npz"
        np.savez_compressed(out/filename,state=candidate,controls=chosen,K=K,N=N,amplitude=target)
        record["state_file"]={"name":filename,"bytes":(out/filename).stat().st_size,
                           "sha256":hashlib.sha256((out/filename).read_bytes()).hexdigest()}
        records.append(record);state=candidate;controls=chosen
        (out/("accepted-amplitude-"+str(index)+".json")).write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
        emit("COMPACT_RADIAL_CONTROL_RESULT",{k:v for k,v in record.items() if k!="shape_records"})
    summary={"restored_state_sha256":actual_sha,"parameter_gate":gate,"records":records,
             "stops":stops,"elapsed_seconds":time.monotonic()-started,
             "scope":"construction with genuinely changed radial metrics; diameter is a steering proxy until same-field XYZ reconstruction; no isometric-time, tube, macro, delta_E or final-completion claim"}
    (out/"compact-radial-control-summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    emit("COMPACT_RADIAL_CONTROL_DONE",{"actual_accepted_amplitudes":len(records)-len(stops),
        "elapsed_seconds":summary["elapsed_seconds"]})


if __name__=="__main__":
    main()
