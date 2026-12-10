"""Continue the literal 0a95 local compact field by direct complete sparse QR.

No old nonlinear steps are repeated. All true product modes stay in the
rectangular linear system. QR computes a proposal only; 113-bit complete
nonlinear and independently reconstructed position checks decide retention.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import diags
import sparseqr
import r940_correct_the_exact_0076_integral_background_with_local_complete_mode_spline_increments as prior
LD=prior.LD
CD=prior.CD
ext=prior.ext

def prices(P,z):
    a=abs(P.all_rows(z).reshape(2*P.K+1,-1));i=np.unravel_index(a.argmax(),a.shape)
    return {"physical":float(a.max()),"connection":float((a/P.y[None,:]**3).max()),
        "per_mode":np.asarray(a.max(axis=1),float).tolist(),"worst_mode_y":[int(i[0]),float(P.y[i[1]])]}

def correct(P,z,quad,held,cfg,out,label,ancestor):
    z=np.array(z,dtype=LD,copy=True);fixed=2*P.N-1
    free=np.array([k*P.N+i for i in range(P.N) for k in range(P.K+1) if k*P.N+i!=fixed]+[len(z)-1])
    if len(np.unique(free))!=len(z)-1:raise ArithmeticError("column permutation lost an actual variable")
    angular=np.r_[1.,np.full(2*P.K,1/np.sqrt(2))]
    weight=np.tile(np.sqrt(quad)/P.y**3,2*P.K+1)*np.repeat(angular,len(P.y))
    held_weight=np.tile(1/held.y**3,2*P.K+1)*np.repeat(angular,len(held.y))/np.sqrt(LD(len(held.y)))
    z[fixed]=P.amplitude-P.bg_pole
    history=[]
    for it in range(cfg["new_qr_steps"]):
        residual=P.all_rows(z);check=held.all_rows(z)
        merit=np.sqrt(ext.norm(weight*residual)**2+LD(".2")*ext.norm(held_weight*check)**2)
        row={"iteration":it,"work":prices(P,z),"independent":prices(held,z),"merit":str(merit),"beta":str(z[-1])}
        history.append(row);ext.emit("DIRECT_QR_ACTUAL_STATE",dict(label=label,**row))
        if max(row["work"]["physical"],row["independent"]["physical"])<cfg["all_mode_tolerance"] and max(row["work"]["connection"],row["independent"]["connection"])<cfg["connection_tolerance"]:break
        J=P.sparse_complete_jacobian(z)
        A=J[:,free].multiply(np.asarray(weight,float)[:,None]).tocsc()
        scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-200)
        A=(A@diags(1/scale)).tocoo()
        row["linear_system"]={"shape":list(A.shape),"nnz":int(A.nnz),"ordering":"radial interleaving, beta last, fixed SPQR column order","all_product_modes":2*P.K+1}
        rhs=np.asarray(-residual*weight,float);accepted=False;row["attempts"]=[]
        for tolerance in cfg["qr_rank_tolerances"]:
            began=time.monotonic()
            answer=sparseqr.solve(A,rhs,tolerance=tolerance,ordering=sparseqr.lib.SPQR_ORDERING_FIXED)
            attempt={"rank_tolerance":tolerance,"solve_seconds":time.monotonic()-began}
            row["attempts"].append(attempt)
            if answer is None or not np.isfinite(answer).all():
                attempt["failure"]="no finite complete QR proposal";continue
            step=np.zeros(len(z),dtype=LD);step[free]=np.asarray(answer,LD)/scale.astype(LD)
            h=LD("1e-25")/max(LD(1),abs(step).max())
            differential=P.all_rows(z.astype(CD)+CD(1j)*h*step).imag/h
            attempt["complete_linear_relative"]=float(ext.norm((residual+differential)*weight)/max(ext.norm(residual*weight),LD("1e-200")))
            attempt["double_matrix_relative"]=float(np.linalg.norm(A@answer-rhs)/max(np.linalg.norm(rhs),1e-200))
            attempt["direction"]=prior.save(out,label+"-qr-direction-"+str(it)+"-"+str(tolerance),P,step,ancestor)
            attempt["trials"]=[];ext.emit("DIRECT_QR_PROPOSAL",dict(label=label,iteration=it,**attempt))
            for half in range(cfg["halvings"]):
                fraction=LD(2)**(-half);candidate=z+fraction*step;candidate[fixed]=P.amplitude-P.bg_pole
                if not np.isfinite(candidate).all() or abs(candidate[-1])>60:continue
                with np.errstate(over="ignore",divide="ignore",invalid="ignore"):
                    actual=P.all_rows(candidate);independent=held.all_rows(candidate)
                if not np.isfinite(actual).all() or not np.isfinite(independent).all():continue
                trial_merit=np.sqrt(ext.norm(actual*weight)**2+LD(".2")*ext.norm(independent*held_weight)**2)
                trial={"fraction":float(fraction),"merit_ratio":float(trial_merit/merit),
                    "work_peak":float(abs(actual).max()),"independent_peak":float(abs(independent).max())}
                attempt["trials"].append(trial)
                cap=max(LD(str(cfg["held_peak_floor"])),LD("1.5")*abs(check).max())
                if trial_merit<merit*(1-LD("1e-5")*fraction) and abs(independent).max()<cap:
                    z=candidate;accepted=True;row["accepted"]=trial
                    row["actual_state"]=prior.save(out,label+"-qr-actual-"+str(it),P,z,ancestor)
                    ext.emit("DIRECT_QR_ACCEPT",dict(label=label,iteration=it,proposal=attempt,state=row["actual_state"]))
                    break
            if accepted:break
        prior.write(out,label+"-qr-progress",history)
        if not accepted:
            row["stop"]="no new complete QR proposal passed the unchanged full nonlinear and held gate";break
        del J,A
    return z,history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    if np.finfo(LD).nmant<112:raise ArithmeticError("113-bit defining equations required")
    f=Path(cfg["accepted_local_state"]);ancestor=hashlib.sha256(f.read_bytes()).hexdigest()
    if ancestor!=cfg["accepted_local_sha256"]:raise ArithmeticError("wrong retained local field")
    data=np.load(f,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    strings=data["background_integral_parameters_decimal"];kn=data["radial_knots_decimal"].astype(LD)
    y,w=prior.quadrature(kn,cfg["radial_gauss_order"])
    P=prior.HybridProblem(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings;z=data["local_state_decimal"].astype(LD)
    nh=cfg["independent_count"];yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2;held=P.current_held(yy)
    initial=prices(held,z)
    if abs(initial["physical"]-cfg["accepted_independent_peak"])>1e-12:raise ArithmeticError(("retained physical field was not restored",initial))
    identity={"literal_parent":ancestor,"K":K,"N":N,"initial":initial,
        "method":"sparseqr1.6.0 direct complete rectangular QR; 113-bit nonlinear equation evaluation",
        "old_nonlinear_steps_repeated":0,"old_background":str(data["parent_sha256"])}
    ext.emit("DIRECT_QR_INPUT",identity)
    retained=z.copy();amp=LD(str(data["amplitude"]));rows=[];accepted=[];baseline=initial["physical"]
    began=time.monotonic()
    for target in cfg["targets"]:
        P.amplitude=LD(target);held.amplitude=P.amplitude
        start=retained.copy();start[N:2*N]+=P.amplitude-amp
        label="K"+str(K)+"-N"+str(N)+"-q"+target.replace(".","p")
        result,history=correct(P,start,w,held,cfg,out,label,ancestor)
        work=prices(P,result);check=prices(held,result);geometry=prior.actual_geometry(P,result)
        new_y=(1-np.cos(np.pi*(np.arange(cfg["new_audit_count"])+.619)/cfg["new_audit_count"]))/2
        independent=prices(P.current_held(new_y),result)
        good=geometry["closed"] is not None and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        good=good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
        good=bool(good and (P.amplitude>amp or check["physical"]<baseline*(1-1e-6)))
        state=prior.save(out,label+"-direct-qr-final",P,result,ancestor)
        row={"target":target,"retained_candidate":good,"work":work,"held":check,"new_independent":independent,
            "beta":str(result[-1]),"geometry":geometry,"state":state,
            "all_mode_corrector_closed":max(work["physical"],check["physical"],independent["physical"])<=cfg["all_mode_tolerance"]
                and max(work["connection"],check["connection"],independent["connection"])<=cfg["connection_tolerance"]}
        rows.append(row);prior.write(out,label+"-direct-qr-result",dict(row,history=history));ext.emit("DIRECT_QR_TARGET",row)
        if not good:P.amplitude=amp;held.amplitude=amp;break
        retained=result;amp=P.amplitude;baseline=check["physical"];accepted.append(row)
        prior.save(out,"actual-last-retained-direct-qr",P,retained,ancestor)
    final=prior.save(out,"actual-final-direct-qr-compact",P,retained,ancestor)
    result={"input":identity,"accepted":[{"target":a["target"],"state":a["state"]} for a in accepted],
        "trials":rows,"final":final,"elapsed_seconds":time.monotonic()-began,
        "scope":"new full sparse QR correction of the literal retained compact field; no frozen metric family, macroscopic motion, convergence or continuous tube claimed"}
    prior.write(out,"complete-direct-qr-compact-result",result);ext.emit("DIRECT_QR_FINAL",result)

if __name__=="__main__":main()
