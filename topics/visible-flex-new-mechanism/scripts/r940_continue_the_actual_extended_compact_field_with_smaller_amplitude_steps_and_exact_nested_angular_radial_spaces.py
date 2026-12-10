"""Continue only the accepted decimal 0.075 field, with smaller steps and exact nested enrichment."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
import r940_correct_the_actual_compact_integral_field_with_extended_defining_quadrature_and_full_linear_refinement as parent

LD=parent.LD
CD=parent.CD

def write(out,name,value):
    (out/(name+".json")).write_text(json.dumps(value,default=parent.py,indent=2,allow_nan=False)+"\n")

def all_mode_diagnostic(P,z):
    y=(1-np.cos(np.pi*(np.arange(2*P.N+43)+.381)/(2*P.N+43)))/2
    Q=parent.ExtendedProblem(P.controlled.base,P.K,P.N,P.controlled.controls,str(P.amplitude),y)
    physical=Q.physical_rows(z,True)
    peaks=np.max(abs(physical),axis=1)
    at=np.unravel_index(np.argmax(abs(physical)),physical.shape)
    return {"retained_physical_weighted_peak":float(peaks[:P.K+1].max()),
            "omitted_physical_weighted_peak":float(peaks[P.K+1:].max()),
            "physical_weighted_by_mode":[float(v) for v in peaks],
            "maximum_mode_y":[int(at[0]),float(y[at[1]])],
            "kind":"complete weighted defining equations at independent radial addresses; not a tube or whole-domain bound"}

def pad_state(old,z,K,N):
    if K<old.K or N<old.N:raise ValueError("only algebraically nested coefficient spaces are allowed")
    coeff=np.zeros((K+1,N),dtype=LD)
    coeff[:old.K+1,:old.N]=z[:-1].reshape(old.K+1,old.N)
    return np.r_[coeff.ravel(),z[-1]]

def nested_gate(old,z,new,expanded):
    y=np.r_[0.,1e-7,.000037,.017,(1-np.cos(np.pi*(np.arange(121)+.417)/121))/2,1.]
    old_B=parent.basis(y,old.N);new_B=parent.basis(y,new.N)
    a=z[:-1].reshape(old.K+1,old.N);b=expanded[:-1].reshape(new.K+1,new.N)
    error=[]
    for B,C in zip(old_B,new_B):
        v=a@B.T;w=b@C.T
        error.append(float(np.max(abs(v-w[:old.K+1]))/max(LD(1),abs(v).max())))
        if np.any(w[old.K+1:]!=0):raise ArithmeticError("new angular modes are not initially zero")
    if max(error)>2e-18:raise ArithmeticError(("the exact nested polynomial embedding changed its jets",error))
    return {"old":[old.K,old.N],"new":[new.K,new.N],"relative_V_Vy_Vyy_roundoff":error,
            "embedding":"same integral Chebyshev polynomials with only zero padding"}

def correct(P,start,cfg,out,label,audit=False):
    z=np.asarray(start,dtype=LD).copy();history=[]
    tolerance=LD(str(cfg["construction_tolerance"]))
    for iteration in range(cfg["corrector_steps"]):
        v=P.physical_rows(z);nv=parent.norm(v);peak=abs(v).max()
        item={"iteration":iteration,"physical_peak":float(peak),"rms":float(nv/np.sqrt(len(v))),"beta":str(z[-1])}
        history.append(item);parent.emit("NESTED_CORRECTOR",dict(label=label,**item))
        if peak<tolerance:return z,True,history
        J=P.physical_jacobian(z)
        if audit:
            scale=np.maximum(abs(J).max(axis=0),LD("1e-240"))
            direction=np.cos(np.arange(len(z),dtype=LD)*LD(".413"))/scale
            direction/=parent.norm(J@direction);expected=J@direction
            h=LD("1e-28")/max(LD(1),abs(direction).max())
            exact=P.physical_rows(z.astype(CD)+CD(1j)*h*direction).imag/h
            item["complete_directional_error"]=float(parent.norm(exact-expected))
            if item["complete_directional_error"]>1e-20:raise ArithmeticError(("new-space full Jacobian",item))
            audit=False
        proposals,linear=parent.mixed_steps(J,v);item["linear"]=linear
        choices=[];attempts=[]
        def trial(step,method,extra=None):
            data={"method":method}
            if extra:data.update(extra)
            for power in range(cfg["line_halvings"]):
                alpha=LD(2)**(-power);q=z+alpha*step
                if not np.isfinite(q).all() or abs(q[-1])>60:continue
                with np.errstate(over="ignore",invalid="ignore",divide="ignore"):value=P.physical_rows(q)
                if not np.isfinite(value).all():continue
                merit=parent.norm(value)
                if merit<nv*(1-LD("1e-5")*alpha):
                    data.update(fraction=float(alpha),physical_peak=float(abs(value).max()),relative_merit=float(merit/nv))
                    attempts.append(data);choices.append((merit,q,data));return data
            data["rejected"]=True;attempts.append(data);return data
        for method,step in proposals:trial(step,method)
        weak=not choices or choices[0][2]["fraction"]<.125 or choices[0][2]["relative_merit"]>.85
        if weak:
            # A tiny accepted Newton fraction no longer suppresses every complete
            # physical least-squares alternative. Selection still uses all true
            # nonlinear rows in the same extended arithmetic.
            column=np.sqrt(np.sum(J*J,axis=0));scale=1/np.maximum(column,LD("1e-240"))
            A=np.asarray(J*scale[None,:],float);rhs=np.asarray(-v,float)
            for cutoff in cfg["qr_cutoffs"]:
                u,_,rank,_=lstsq(A,rhs,cond=cutoff,lapack_driver="gelsy",check_finite=True)
                step=scale*u.astype(LD)
                trial(step,"complete-physical-pivoted-QR",{"rank":int(rank),"cutoff":cutoff,
                      "linear_relative":float(parent.norm(J@step+v)/max(nv,LD("1e-280")))})
                if choices and min(q[0] for q in choices)<LD(".45")*nv:break
            del A
        item["attempts"]=attempts
        if not choices:
            item["stop"]="no full nonlinear decrease"
            write(out,label+"-progress",history)
            return z,False,history
        merit,z,selected=min(choices,key=lambda q:q[0]);item["selected"]=selected
        item["actual_state"]=parent.save(out,label+"-iteration-"+str(iteration),P,z)
        write(out,label+"-progress",history)
        parent.emit("NESTED_STEP",{"label":label,"iteration":iteration,"selected":selected,"linear_best":min((r.get("physical_relative",1e99) for r in linear),default=1e99),"actual_state":item["actual_state"]})
        del J
    return z,bool(abs(P.physical_rows(z)).max()<tolerance),history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=Path(cfg["restored_state"])
    if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg["restored_state_sha256"]:raise ArithmeticError("wrong actual decimal parent")
    a=np.load(f,allow_pickle=False)
    if not np.array_equal(a["integral_parameters_decimal"].ravel(),a["state_decimal"][:-1]):
        raise ArithmeticError("canonical decimal integral parameter mismatch")
    z=a["state_decimal"].astype(LD);K,N=int(a["K"]),int(a["N"]);controls=a["controls"].copy()
    amplitude=LD(str(a["amplitude"]));P=parent.ExtendedProblem(parent.Profile(),K,N,controls,str(amplitude))
    if str(amplitude)!=cfg["expected_amplitude"]:raise ArithmeticError(("unexpected accepted amplitude",str(amplitude)))
    initial={"parent":cfg["restored_state_sha256"],"K":K,"N":N,"amplitude":str(amplitude),
             "beta":str(z[-1]),"physical_peak":float(abs(P.physical_rows(z)).max()),
             "held_all_modes":all_mode_diagnostic(P,z)}
    parent.emit("NESTED_INITIAL",initial);parent.save(out,"actual-decimal-accepted-start",P,z,initial)
    accepted=[];failed=[];began=time.monotonic();nested=[]
    for stage in cfg["stages"]:
        same=(stage["K"]==P.K and stage["N"]==P.N)
        if not same:
            old=P;oldz=z.copy()
            P=parent.ExtendedProblem(old.controlled.base,stage["K"],stage["N"],controls,str(amplitude))
            z=pad_state(old,oldz,P.K,P.N);gate=nested_gate(old,oldz,P,z);nested.append(gate)
            parent.emit("ACTUAL_NESTED_EMBEDDING",gate);parent.save(out,"nested-K"+str(P.K)+"-exact-start",P,z,gate)
            targets=[str(amplitude)]+[str(t) for t in stage["targets"] if LD(str(t))>amplitude]
        else:
            targets=[str(t) for t in stage["targets"] if LD(str(t))>amplitude]
        certified_new_space=same
        for index,target in enumerate(targets):
            previous=z.copy();previous_amp=amplitude;P.amplitude=LD(target)
            label="K"+str(P.K)+"-N"+str(P.N)+"-q"+target.replace(".","p")
            actual,ok,history=correct(P,previous,cfg,out,label,audit=(not same and index==0))
            geometry=parent.actual_geometry(P,actual)
            held=all_mode_diagnostic(P,actual)
            good=ok and geometry["closed"] is not None
            good=good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
            good=good and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
            row={"K":P.K,"N":P.N,"target":target,"corrector_closed":ok,"accepted":bool(good),
                 "physical_peak":float(abs(P.physical_rows(actual)).max()),"geometry":geometry,
                 "held_all_modes":held,"history":history,"state":parent.save(out,label+"-actual-final",P,actual)}
            write(out,label+"-result",row)
            parent.emit("NESTED_TARGET",{k:v for k,v in row.items() if k!="history"})
            if not good:
                failed.append(row);P.amplitude=previous_amp
                if not certified_new_space:P=old;z=oldz
                else:z=previous
                amplitude=previous_amp
                break
            z=actual;amplitude=P.amplitude;accepted.append(row);certified_new_space=True
            parent.save(out,"actual-last-accepted-nested-integral",P,z)
        if not certified_new_space:break
    final=parent.save(out,"actual-final-nested-integral",P,z)
    result={"input":initial,"nested_gates":nested,"accepted":[{"K":r["K"],"N":r["N"],"q":r["target"],"state":r["state"]} for r in accepted],
            "failed":[{"K":r["K"],"N":r["N"],"q":r["target"],"state":r["state"]} for r in failed],
            "final":final,"elapsed":time.monotonic()-began,
            "scope":"actual free-beta construction with the same six controls; no fixed-g time or full tube claim"}
    write(out,"complete-nested-integral-continuation",result);parent.emit("NESTED_FINAL",result)

if __name__=="__main__":main()
