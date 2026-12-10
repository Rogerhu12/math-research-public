"""Enrich the unchanged compact field and release its six true construction controls.

All 97 product modes, both nonlinear banks and the free radial material columns
enter one rectangular solve. Changing these controls changes the construction
metric; it is never represented as frozen-g refinement or an isometric movie.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,diags
import sparseqr
import r940_correct_the_exact_0076_integral_background_with_local_complete_mode_spline_increments as prior
LD=prior.LD
CD=prior.CD
ext=prior.ext

class ReleasedProblem(prior.HybridProblem):
    def set_controls(self,c):
        # Match the original literal profile point convention. The complete
        # exponential and all physical row weights are differentiated too.
        ext.ExtendedProblem.set_controls(self,c)
    def control_columns(self,z):
        c=self.controlled.controls.copy();columns=[]
        h=LD("1e-25")
        try:
            for j in range(len(c)):
                trial=c.astype(CD);trial[j]+=CD(1j)*h
                self.set_controls(trial)
                columns.append(np.asarray(self.all_rows(z).imag/h,float))
        finally:self.set_controls(c)
        return np.column_stack(columns)
    def actual_differential(self,z,dz,c,dc):
        h=LD("1e-25")/max(LD(1),abs(dz).max(),abs(dc).max())
        try:
            self.set_controls(c.astype(CD)+CD(1j)*h*dc)
            return self.all_rows(z.astype(CD)+CD(1j)*h*dz).imag/h
        finally:self.set_controls(c)

def prices(P,z):
    a=abs(P.all_rows(z).reshape(2*P.K+1,-1));i=np.unravel_index(a.argmax(),a.shape)
    return dict(physical=float(a.max()),connection=float((a/P.y[None,:]**3).max()),
                per_mode=np.asarray(a.max(axis=1),float).tolist(),
                worst_mode_y=[int(i[0]),float(P.y[i[1]])])

def partition(P,rows,weight):
    x=(rows*weight).reshape(2*P.K+1,-1)
    mode=np.sqrt(np.sum(x*x,axis=1,dtype=LD))
    edges=[0,.1,.4,.7,.9,.99,.999,1]
    bands=[]
    for a,b in zip(edges[:-1],edges[1:]):
        bands.append(dict(interval=[a,b],weighted_norm=float(ext.norm(x[:,(P.y>=a)&(P.y<b)].ravel()))))
    return dict(weighted_mode_norms=np.asarray(mode,float).tolist(),radial_bands=bands)

def control_gate(P,z):
    c=P.controlled.controls.copy();J=P.control_columns(z)
    direction=np.cos(.371*np.arange(len(c))+.29);direction/=np.linalg.norm(direction)
    errors=[]
    try:
        for h in (1e-5,1e-6):
            P.set_controls(c+h*direction);plus=P.all_rows(z)
            P.set_controls(c-h*direction);minus=P.all_rows(z)
            errors.append(float(ext.norm((plus-minus)/(2*h)-(J@direction).astype(LD))/max(LD(1),ext.norm((J@direction).astype(LD)))))
    finally:P.set_controls(c)
    if min(errors)>2e-7:raise ArithmeticError(("six true radial control derivative",errors))
    return errors

def correct(P,z,quad,held,cfg,out,label,ancestor):
    z=np.array(z,dtype=LD,copy=True);c=P.controlled.controls.copy()
    fixed=2*P.N-1;nz=len(z)
    free=np.array([k*P.N+i for i in range(P.N) for k in range(P.K+1) if k*P.N+i!=fixed]
                  +[nz-1]+list(range(nz,nz+len(c))))
    if len(np.unique(free))!=nz+len(c)-1:raise ArithmeticError("lost real variable")
    angular=np.r_[1.,np.full(2*P.K,1/np.sqrt(2))]
    ww=np.tile(np.sqrt(quad)/P.y**3,2*P.K+1)*np.repeat(angular,len(P.y))
    hw=np.tile(1/held.y**3,2*P.K+1)*np.repeat(angular,len(held.y))/np.sqrt(LD(len(held.y)))
    hw*=np.sqrt(LD(".2"))
    z[fixed]=P.amplitude-P.bg_pole;history=[]
    for it in range(cfg["new_steps"]):
        P.set_controls(c);held.set_controls(c)
        v=P.all_rows(z);hv=held.all_rows(z)
        merit=np.sqrt(ext.norm(v*ww)**2+ext.norm(hv*hw)**2)
        row=dict(iteration=it,work=prices(P,z),held=prices(held,z),merit=str(merit),
                 controls=np.asarray(c,float).tolist(),beta=str(z[-1]),
                 work_partition=partition(P,v,ww),held_partition=partition(held,hv,hw))
        history.append(row);ext.emit("RELEASED_ENRICHED_STATE",dict(label=label,**row))
        if max(row["work"]["physical"],row["held"]["physical"])<cfg["all_mode_tolerance"] and max(row["work"]["connection"],row["held"]["connection"])<cfg["connection_tolerance"]:break
        began=time.monotonic()
        Jw=hstack([P.sparse_complete_jacobian(z),csr_matrix(P.control_columns(z))],format="csc")
        Jh=hstack([held.sparse_complete_jacobian(z),csr_matrix(held.control_columns(z))],format="csc")
        A=vstack([Jw[:,free].multiply(np.asarray(ww,float)[:,None]),
                  Jh[:,free].multiply(np.asarray(hw,float)[:,None])],format="csc")
        del Jw,Jh
        scale=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-200)
        A=(A@diags(1/scale)).tocoo()
        rhs=np.r_[np.asarray(-v*ww,float),np.asarray(-hv*hw,float)]
        row["system"]=dict(shape=list(A.shape),nnz=int(A.nnz),all_modes=2*P.K+1,
                           build_seconds=time.monotonic()-began,actual_profile_columns=len(c),
                           includes_both_nonlinear_banks=True)
        ext.emit("RELEASED_ENRICHED_SYSTEM",dict(label=label,iteration=it,**row["system"]))
        began=time.monotonic()
        answer=sparseqr.solve(A,rhs,tolerance=cfg["qr_tolerance"],ordering=sparseqr.lib.SPQR_ORDERING_FIXED)
        if answer is None or not np.isfinite(answer).all():
            row["stop"]="no finite full enriched proposal";prior.write(out,label+"-progress",history);break
        direction=np.zeros(nz+len(c),dtype=LD)
        direction[free]=np.asarray(answer,LD)/scale.astype(LD)
        dz,dc=direction[:nz],direction[nz:]
        actual_w=P.actual_differential(z,dz,c,dc);actual_h=held.actual_differential(z,dz,c,dc)
        full_rel=np.sqrt(ext.norm((v+actual_w)*ww)**2+ext.norm((hv+actual_h)*hw)**2)/merit
        proposal=dict(solve_seconds=time.monotonic()-began,
            complete_113_linear_relative=float(full_rel),
            double_matrix_relative=float(np.linalg.norm(A@answer-rhs)/np.linalg.norm(rhs)),
            control_direction=np.asarray(dc,float).tolist(),beta_direction=str(dz[-1]))
        row["proposal"]=proposal;row["trials"]=[]
        # A finite real construction trust bound, applied to the entire direction.
        fraction0=min(LD(1),LD(str(cfg["maximum_profile_step"]))/max(LD("1e-100"),abs(dc).max()))
        prior.save(out,label+"-physical-direction-"+str(it),P,dz,ancestor)
        (out/(label+"-control-direction-"+str(it)+".json")).write_text(json.dumps(proposal,indent=2)+"\n")
        ext.emit("RELEASED_ENRICHED_PROPOSAL",dict(label=label,iteration=it,**proposal))
        accepted=False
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
            trial=dict(fraction=float(fraction),merit_ratio=float(trial_merit/merit),
                       work_peak=float(abs(vv).max()),held_peak=float(abs(hh).max()))
            row["trials"].append(trial)
            cap=max(LD(str(cfg["held_peak_floor"])),LD("1.5")*abs(hv).max())
            if trial_merit<merit*(1-LD("1e-5")*fraction) and abs(hh).max()<cap:
                z=q;c=cc;accepted=True;row["accepted"]=trial
                row["actual_state"]=prior.save(out,label+"-actual-"+str(it),P,z,ancestor)
                ext.emit("RELEASED_ENRICHED_ACCEPT",dict(label=label,iteration=it,trial=trial,
                    state=row["actual_state"],controls=np.asarray(c,float).tolist()))
                break
        P.set_controls(c);held.set_controls(c)
        prior.write(out,label+"-progress",history)
        if not accepted:
            row["stop"]="no full joint-bank nonlinear decrease";break
        del A
    P.set_controls(c);held.set_controls(c)
    return z,c,history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    if np.finfo(LD).nmant<112:raise ArithmeticError("113-bit defining equations required")
    f=Path(cfg["accepted_local_state"]);ancestor=hashlib.sha256(f.read_bytes()).hexdigest()
    if ancestor!=cfg["accepted_local_sha256"]:raise ArithmeticError("wrong actual retained parent")
    data=np.load(f,allow_pickle=False);oldK,N=int(data["K"]),int(data["N"]);K=cfg["new_K"]
    if K<=oldK:raise ArithmeticError("this successor must add new angular directions")
    oldbg=data["background_integral_parameters_decimal"]
    strings=np.full((K+1,oldbg.shape[1]),"0",dtype=oldbg.dtype);strings[:oldK+1]=oldbg
    kn=data["radial_knots_decimal"].astype(LD);y,w=prior.quadrature(kn,cfg["radial_gauss_order"])
    P=ReleasedProblem(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=np.zeros((K+1)*N+1,dtype=LD)
    z[:-1].reshape(K+1,N)[:oldK+1]=data["local_state_decimal"][:-1].astype(LD).reshape(oldK+1,N)
    z[-1]=LD(data["local_state_decimal"][-1])
    nh=cfg["held_count"];yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2
    held=P.current_held(yy)
    old=prior.HybridProblem(ext.Profile(),oldK,N,data["controls"],str(data["amplitude"]),oldbg.astype(LD),kn,yy)
    oz=data["local_state_decimal"].astype(LD);errors=[]
    for a,b in zip(old.values(oz),held.values(z)):
        errors.append(float(abs(a-b[:oldK+1]).max()/max(LD(1),abs(a).max())))
        if np.any(b[oldK+1:]!=0):raise ArithmeticError("new angular padding changed the physical parent")
    if max(errors)>1e-28:raise ArithmeticError(("literal unchanged physical transfer",errors))
    gate=control_gate(P,z)
    identity=dict(parent=ancestor,old_K=oldK,new_K=K,N=N,unchanged_height_jet_relative_errors=errors,
                  radial_control_derivative_errors=gate,old_nonlinear_steps_repeated=0,
                  scope="same actual initial field; six real radial construction controls now free, not a fixed-g continuation")
    ext.emit("RELEASED_ENRICHED_INPUT",identity)
    retained=z.copy();controls=P.controlled.controls.copy();amp=P.amplitude
    baseline=prices(held,z)["physical"];results=[];accepted=[];began=time.monotonic()
    for target in cfg["targets"]:
        P.amplitude=LD(target);held.amplitude=P.amplitude;P.set_controls(controls);held.set_controls(controls)
        start=retained.copy();start[N:2*N]+=P.amplitude-amp
        label="K"+str(K)+"-N"+str(N)+"-q"+target.replace(".","p")
        actual,cc,history=correct(P,start,w,held,cfg,out,label,ancestor)
        work=prices(P,actual);check=prices(held,actual)
        aa=(1-np.cos(np.pi*(np.arange(cfg["independent_count"])+.619)/cfg["independent_count"]))/2
        audit=prices(P.current_held(aa),actual);geometry=prior.actual_geometry(P,actual)
        good=geometry["closed"] is not None and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        good=good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
        good=bool(good and (P.amplitude>amp or check["physical"]<baseline*(1-1e-6)))
        row=dict(target=target,retained_as_construction_candidate=good,work=work,held=check,independent=audit,
                 controls=np.asarray(cc,float).tolist(),beta=str(actual[-1]),geometry=geometry,
                 state=prior.save(out,label+"-final",P,actual,ancestor),
                 complete_corrector_closed=max(work["physical"],check["physical"],audit["physical"])<cfg["all_mode_tolerance"]
                     and max(work["connection"],check["connection"],audit["connection"])<cfg["connection_tolerance"])
        results.append(row);prior.write(out,label+"-result",dict(row,history=history));ext.emit("RELEASED_ENRICHED_TARGET",row)
        if not good:
            P.amplitude=amp;held.amplitude=amp;P.set_controls(controls);held.set_controls(controls);break
        retained=actual;controls=cc;amp=P.amplitude;baseline=check["physical"];accepted.append(row)
        prior.save(out,"actual-last-retained-released-profile",P,retained,ancestor)
    P.set_controls(controls)
    final=prior.save(out,"actual-final-released-profile-enriched-field",P,retained,ancestor)
    report=dict(input=identity,accepted=[dict(target=a["target"],state=a["state"]) for a in accepted],
                trials=results,final=final,elapsed_seconds=time.monotonic()-began,
                scope="true angular enrichment and radial metric construction changes; no common-g movie, frozen refinement, complete tube or macroscopic success")
    prior.write(out,"complete-released-profile-enriched-result",report);ext.emit("RELEASED_ENRICHED_FINAL",report)

if __name__=="__main__":main()
