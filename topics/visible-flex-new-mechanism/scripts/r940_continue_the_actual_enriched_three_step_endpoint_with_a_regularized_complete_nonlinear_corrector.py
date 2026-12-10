"""Continue the actual failed K48 endpoint with a regularized complete correction.

No earlier nonlinear steps or QR tolerance sweep is repeated. The literal
background, 97 product modes and both full nonlinear banks are unchanged.
Radial material controls are construction variables, never a frozen metric.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,diags,eye
import sparseqr
import r940_enrich_the_actual_compact_field_and_release_six_true_radial_metric_controls_in_one_complete_corrector as released
prior=released.prior
ext=released.ext
LD=released.LD
PClass=released.ReleasedProblem

def correct(P,z,quad,held,cfg,out,label,ancestor):
    z=np.array(z,dtype=LD,copy=True);c=P.controlled.controls.copy()
    nz=len(z);fixed=2*P.N-1
    free=np.array([k*P.N+i for i in range(P.N) for k in range(P.K+1) if k*P.N+i!=fixed]
                  +[nz-1]+list(range(nz,nz+len(c))))
    if len(np.unique(free))!=nz+len(c)-1:raise ArithmeticError("missing true variable")
    angular=np.r_[1.,np.full(2*P.K,1/np.sqrt(2))]
    ww=np.tile(np.sqrt(quad)/P.y**3,2*P.K+1)*np.repeat(angular,len(P.y))
    hw=np.tile(1/held.y**3,2*P.K+1)*np.repeat(angular,len(held.y))/np.sqrt(LD(len(held.y)))
    hw*=np.sqrt(LD(".2"))
    z[fixed]=P.amplitude-P.bg_pole
    history=[];damping=float(cfg["initial_damping"])
    for iteration in range(cfg["new_steps"]):
        P.set_controls(c);held.set_controls(c)
        v=P.all_rows(z);hv=held.all_rows(z)
        merit=np.sqrt(ext.norm(v*ww)**2+ext.norm(hv*hw)**2)
        row=dict(iteration=iteration,work=released.prices(P,z),held=released.prices(held,z),
                 merit=str(merit),controls=np.asarray(c,float).tolist(),beta=str(z[-1]),proposals=[])
        history.append(row);ext.emit("DAMPED_COMPACT_STATE",dict(label=label,**row))
        if max(row["work"]["physical"],row["held"]["physical"])<cfg["all_mode_tolerance"] and max(row["work"]["connection"],row["held"]["connection"])<cfg["connection_tolerance"]:
            row["stop"]="both complete residual gates passed";break
        began=time.monotonic()
        Jw=hstack([P.sparse_complete_jacobian(z),csr_matrix(P.control_columns(z))],format="csc")
        Jh=hstack([held.sparse_complete_jacobian(z),csr_matrix(held.control_columns(z))],format="csc")
        A=vstack([Jw[:,free].multiply(np.asarray(ww,float)[:,None]),
                  Jh[:,free].multiply(np.asarray(hw,float)[:,None])],format="csc")
        del Jw,Jh
        scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-200)
        A=(A@diags(1/scale)).tocsc()
        rhs=np.r_[np.asarray(-v*ww,float),np.asarray(-hv*hw,float)]
        row["system"]=dict(shape=list(A.shape),nnz=int(A.nnz),build_seconds=time.monotonic()-began,
            all_modes=2*P.K+1,actual_profile_columns=len(c),includes_both_nonlinear_banks=True)
        ext.emit("DAMPED_COMPACT_SYSTEM",dict(label=label,iteration=iteration,**row["system"]))
        accepted=False
        for proposal_index in range(cfg["maximum_regularized_proposals"]):
            # This strictly positive normalized-coordinate penalty changes only
            # the step calculation. It does not change any defining equation.
            reg=float(np.clip(damping,1e-8,1.))
            aug=vstack([A,reg*eye(A.shape[1],format="csc")],format="coo")
            rr=np.r_[rhs,np.zeros(A.shape[1])]
            began=time.monotonic()
            answer=sparseqr.solve(aug,rr,tolerance=cfg["qr_tolerance"],ordering=sparseqr.lib.SPQR_ORDERING_FIXED)
            del aug,rr
            if answer is None or not np.isfinite(answer).all():
                row["proposals"].append(dict(damping=reg,stop="no finite regularized direction"))
                damping=reg*3;continue
            direction=np.zeros(nz+len(c),dtype=LD)
            direction[free]=np.asarray(answer,LD)/scale.astype(LD)
            dz,dc=direction[:nz],direction[nz:]
            dw=P.actual_differential(z,dz,c,dc);dh=held.actual_differential(z,dz,c,dc)
            relative=np.sqrt(ext.norm((v+dw)*ww)**2+ext.norm((hv+dh)*hw)**2)/merit
            proposal=dict(damping=reg,solve_seconds=time.monotonic()-began,
                full_113_linear_relative=float(relative),
                double_matrix_relative=float(np.linalg.norm(A@answer-rhs)/np.linalg.norm(rhs)),
                scaled_direction_norm=float(np.linalg.norm(answer)),
                maximum_profile_direction=float(abs(dc).max()),beta_direction=str(dz[-1]),
                control_direction_decimal=[str(x) for x in dc],trials=[])
            proposal["direction"]=prior.save(out,label+"-regularized-direction-"+str(iteration)+"-"+str(proposal_index),P,dz,ancestor)
            row["proposals"].append(proposal)
            ext.emit("DAMPED_COMPACT_PROPOSAL",dict(label=label,iteration=iteration,
                **{k:v for k,v in proposal.items() if k!="trials"}))
            fraction0=min(LD(1),LD(str(cfg["maximum_profile_step"]))/max(LD("1e-100"),abs(dc).max()),
                          LD(str(cfg["maximum_beta_step"]))/max(LD("1e-100"),abs(dz[-1])))
            for half in range(cfg["halvings"]):
                fraction=fraction0*LD(2)**(-half);q=z+fraction*dz;cc=c+fraction*dc
                q[fixed]=P.amplitude-P.bg_pole
                if not np.isfinite(q).all() or not np.isfinite(cc).all() or abs(q[-1])>60:continue
                if abs(cc[:-1]).max()>8 or abs(cc[-1])>.5:continue
                P.set_controls(cc);held.set_controls(cc)
                with np.errstate(over="ignore",divide="ignore",invalid="ignore"):
                    vv=P.all_rows(q);hh=held.all_rows(q)
                if not np.isfinite(vv).all() or not np.isfinite(hh).all():continue
                trial_merit=np.sqrt(ext.norm(vv*ww)**2+ext.norm(hh*hw)**2)
                predicted=np.sqrt(ext.norm((v+fraction*dw)*ww)**2+ext.norm((hv+fraction*dh)*hw)**2)
                agreement=(merit-trial_merit)/max(LD("1e-100"),merit-predicted)
                trial=dict(fraction=float(fraction),nonlinear_merit_ratio=float(trial_merit/merit),
                    full_linear_merit_ratio=float(predicted/merit),actual_model_agreement=float(agreement),
                    work_peak=float(abs(vv).max()),held_peak=float(abs(hh).max()))
                proposal["trials"].append(trial)
                cap=max(LD(str(cfg["held_peak_floor"])),LD("1.2")*abs(hv).max())
                if trial_merit<merit*(1-LD("1e-4")*fraction) and abs(hh).max()<cap:
                    z=q;c=cc;accepted=True;row["accepted"]=trial
                    row["actual_state"]=prior.save(out,label+"-actual-"+str(iteration),P,z,ancestor)
                    ext.emit("DAMPED_COMPACT_ACCEPT",dict(label=label,iteration=iteration,trial=trial,
                        state=row["actual_state"],controls=np.asarray(c,float).tolist(),beta=str(z[-1])))
                    if fraction>=LD(".25") and agreement>LD(".5"):damping=reg/3
                    elif agreement<LD(".2"):damping=reg*3
                    else:damping=reg
                    break
            P.set_controls(c);held.set_controls(c)
            if accepted:break
            # A nearly zero linear correction calls for less regularization;
            # a useful linear direction with no real decrease calls for more.
            damping=reg/10 if relative>LD(".9999") else reg*3
        prior.write(out,label+"-progress",history)
        if not accepted:
            row["stop"]="no actual nonlinear decrease in the regularized trust region";break
        del A
    P.set_controls(c);held.set_controls(c)
    return z,c,history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    if np.finfo(LD).nmant<112:raise ArithmeticError("113-bit defining equations required")
    f=Path(cfg["repair_state"]);ancestor=hashlib.sha256(f.read_bytes()).hexdigest()
    if ancestor!=cfg["repair_state_sha256"]:raise ArithmeticError("wrong actual three-step endpoint")
    data=np.load(f,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    if (K,N)!=(48,260):raise ArithmeticError("the retained actual basis changed")
    strings=data["background_integral_parameters_decimal"]
    kn=data["radial_knots_decimal"].astype(LD)
    y,w=prior.quadrature(kn,cfg["radial_gauss_order"])
    P=PClass(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=data["local_state_decimal"].astype(LD)
    if abs(P.pole_amplitude(z)-P.amplitude)>LD("1e-28"):raise ArithmeticError("actual amplitude not restored")
    nh=cfg["held_count"];yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2
    held=P.current_held(yy)
    identity=dict(actual_repair_input=ancestor,retained_good_baseline=cfg["retained_good_baseline"],
        K=K,N=N,old_nonlinear_steps_repeated=0,
        original_input_gate="the true three-step endpoint failed its Cartesian gate at 1.0900477421199559e-6",
        scope="literal endpoint repair with unchanged height chart and background; radial construction variables remain free")
    ext.emit("DAMPED_COMPACT_INPUT",identity);began=time.monotonic()
    actual,c,history=correct(P,z,w,held,cfg,out,"actual-K48-damped-repair",ancestor)
    work=released.prices(P,actual);check=released.prices(held,actual)
    aa=(1-np.cos(np.pi*(np.arange(cfg["independent_count"])+.619)/cfg["independent_count"]))/2
    audit=released.prices(P.current_held(aa),actual)
    geometry=prior.actual_geometry(P,actual)
    good=geometry["closed"] is not None and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
    good=bool(good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"])
    state=prior.save(out,"actual-final-damped-repair-state",P,actual,ancestor)
    report=dict(input=identity,new_internal_steps=sum("accepted" in a for a in history),
        work=work,held=check,independent=audit,geometry=geometry,
        controls=np.asarray(c,float).tolist(),beta=str(actual[-1]),final=state,
        construction_geometry_gate_passed=good,
        complete_corrector_closed=max(work["physical"],check["physical"],audit["physical"])<cfg["all_mode_tolerance"]
            and max(work["connection"],check["connection"],audit["connection"])<cfg["connection_tolerance"],
        elapsed_seconds=time.monotonic()-began,
        scope="The final file is always the actual last internally accepted field, even if the Cartesian gate fails. The external good baseline remains unchanged. No frozen common-g movie or macroscopic success.")
    prior.write(out,"actual-complete-damped-repair-result",dict(report,history=history))
    ext.emit("DAMPED_COMPACT_FINAL",report)
if __name__=="__main__":main()
