"""Keep the exact accepted global field and correct it in local clamped C6 splines.

No interpolation or fitting changes the parent. All angular products through
2K and oversampled radial equations enter the least-squares proposal. The
complete nonlinear defining equations are evaluated in 113-bit arithmetic.
This continuation also controls the waist connection by dividing the physical
row weight by y cubed; the explicitly unaccepted prior local field is only a
repair input, while the retained fallback remains the exact global background.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import lsmr
import r940_correct_the_actual_compact_integral_field_with_extended_defining_quadrature_and_full_linear_refinement as ext

LD=ext.LD
CD=ext.CD
original=ext.original

def local_knots(N,p=7):
    intervals=N-4
    q=(1-np.cos(np.pi*np.arange(1,intervals)/intervals))/2
    return np.r_[np.zeros(p+1),q,np.ones(p+1)].astype(LD)

def local_basis(y,kn,p=7):
    y=np.asarray(y,dtype=LD)
    if np.any(y<0) or np.any(y>1):raise ValueError("outside the actual radial disk")
    v=((y[:,None]>=kn[:-1])&(y[:,None]<kn[1:])).astype(LD)
    v[y==1,len(kn)-p-2]=1
    d=np.zeros_like(v);dd=np.zeros_like(v)
    for degree in range(1,p+1):
        count=len(kn)-degree-1
        a=kn[degree:degree+count]-kn[:count]
        b=kn[degree+1:degree+1+count]-kn[1:1+count]
        ai=np.divide(LD(1),a,out=np.zeros_like(a),where=a!=0)
        bi=np.divide(LD(1),b,out=np.zeros_like(b),where=b!=0)
        A=(y[:,None]-kn[None,:count])*ai
        B=(kn[None,degree+1:degree+1+count]-y[:,None])*bi
        vv=A*v[:,:count]+B*v[:,1:count+1]
        dv=A*d[:,:count]+B*d[:,1:count+1]+ai*v[:,:count]-bi*v[:,1:count+1]
        ddv=A*dd[:,:count]+B*dd[:,1:count+1]+2*ai*d[:,:count]-2*bi*d[:,1:count+1]
        v,d,dd=vv,dv,ddv
    result=[]
    for order,raw in enumerate((v,d,dd)):
        a=np.column_stack((raw[:,:4].sum(axis=1),raw[:,4:]))
        first=y<=kn[p+1]
        a[first,0]=(LD(1) if order==0 else LD(0))-a[first,1:].sum(axis=1)
        result.append(a)
    return tuple(result)

def quadrature(kn,order):
    edge=np.unique(kn);x,w=ext.wide_gauss(order)
    y=(edge[:-1,None]+(edge[1:]-edge[:-1])[:,None]*x).ravel()
    weight=((edge[1:]-edge[:-1])[:,None]*w).ravel()
    return y,weight

class HybridProblem(ext.chart.ControlledIntegralProblem):
    def __init__(self,base,K,N,controls,amplitude,background,kn,y):
        self.controlled=ext.chart.ControlledProfile(base,controls)
        original.FiniteProblem.__init__(self,self.controlled,K,N,np.asarray(y,float))
        self.y=np.asarray(y,dtype=LD);self.s=(1-self.y)*(1+self.y)*(1+self.y*self.y)
        self.base_m=self.base_m.astype(LD);self.base_Ms=self.base_Ms.astype(LD)
        self.kn=np.asarray(kn,dtype=LD);self.B,self.D,self.D2=local_basis(self.y,self.kn)
        self.pole=local_basis(np.array([1],dtype=LD),self.kn)[0][0]
        self.background=np.asarray(background,dtype=LD)
        self.oldN=self.background.shape[1]
        self.bg=[self.background@a.T for a in ext.basis(self.y,self.oldN)]
        self.bg_pole=self.background[1]@ext.basis(np.array([1],dtype=LD),self.oldN)[0][0]
        self.amplitude=LD(str(amplitude))
        if self.B.shape!=(len(self.y),N):raise ArithmeticError("inconsistent local spline dimension")

    def values(self,z):
        c=z[:-1].reshape(self.K+1,self.N)
        return tuple(c@B.T+b for B,b in zip((self.B,self.D,self.D2),self.bg))

    def pole_amplitude(self,z):
        return self.bg_pole+self.pole@z[self.N:2*self.N]

    def current_held(self,y):
        return type(self)(self.controlled.base,self.K,self.N,self.controlled.controls,
                          str(self.amplitude),self.background,self.kn,y)

    def all_rows(self,z):
        return self.physical_rows(z,True).ravel()

    def sparse_complete_jacobian(self,z):
        ny=len(self.y);K=self.K;N=self.N
        V,Vy,Vyy=self.values(z);m,Ms=self.material(z[-1])
        fields=original.coefficient_fields(self.y,V[:,:,None],Vy[:,:,None],Vyy[:,:,None])
        L0,L1,L2=self.linear_coefficients(Ms);weights=self.physical_weights(z,True)
        data=[];rr=[];cc=[]
        for mode in range(K+1):
            for begin in range(0,N,12):
                end=min(N,begin+12);cols=np.arange(mode*N+begin,mode*N+end)
                use=np.flatnonzero(np.any((self.B[:,begin:end]!=0)|(self.D[:,begin:end]!=0)|
                                         (self.D2[:,begin:end]!=0),axis=1))
                width=end-begin
                v=np.zeros((K+1,len(use),width),dtype=LD)
                vy=np.zeros_like(v);vyy=np.zeros_like(v)
                v[mode]=self.B[use,begin:end];vy[mode]=self.D[use,begin:end];vyy[mode]=self.D2[use,begin:end]
                other=original.coefficient_fields(self.y[use],v,vy,vyy)
                f=tuple(a[:,use] for a in fields)
                block=-original.nonlinear_bilinear(self.y[use],m[use],Ms[use],f,other)
                block-=original.nonlinear_bilinear(self.y[use],m[use],Ms[use],other,f)
                block[mode]+=(L0[mode,use,None]*v[mode]+L1[mode,use,None]*vy[mode]+L2[mode,use,None]*vyy[mode])
                block*=weights[:,use,None]
                rows=(np.arange(2*K+1)[:,None]*ny+use[None,:]).ravel()
                values=np.asarray(block.reshape(len(rows),width),float)
                i,j=np.nonzero(values)
                data.append(values[i,j]);rr.append(rows[i]);cc.append(cols[j])
        h=LD("1e-27");shift=np.asarray(z,dtype=CD);shift[-1]+=CD(1j)*h
        beta=np.asarray(self.all_rows(shift).imag/h,float)
        ids=np.flatnonzero(beta)
        data.append(beta[ids]);rr.append(ids);cc.append(np.full(len(ids),len(z)-1))
        return coo_matrix((np.concatenate(data),(np.concatenate(rr),np.concatenate(cc))),
                          shape=((2*K+1)*ny,len(z))).tocsr()

class HybridPosition(ext.Position):
    exact_waist_derivatives=True
    def __init__(self,P,z):
        self.P=P;self.local=np.asarray(z[:-1],dtype=LD).reshape(P.K+1,P.N)
        self.last_key=None;self.last_values=None
        co=ext.standard(P.background)
        self.bg_coefficients=(co,2*ext.ch.chebder(co,axis=1),4*ext.ch.chebder(co,m=2,axis=1))
        dummy=np.zeros(P.K+2);dummy[-1]=float(z[-1])
        super().__init__(P.controlled,dummy,P.K,1)

    def radial_values(self,y):
        y=np.asarray(y);key=(y.shape,y.tobytes())
        if key!=self.last_key:
            yy,inverse=np.unique(y,return_inverse=True)
            base=[ext.ch.chebval(2*yy.astype(LD)-1,c.T) for c in self.bg_coefficients]
            added=[self.local@B.T for B in local_basis(yy,self.P.kn)]
            self.last_values=[np.asarray((a+b)[:,inverse],float) for a,b in zip(base,added)]
            self.last_key=key
        return self.last_values

def actual_geometry(P,z):
    class Sampling:
        K=P.K;N=max(P.N,P.oldN)
        def current_held(self,y):return P.current_held(y)
    gauss=ext.independent_geometry(Sampling(),z)
    if not gauss["positive_horizontal_metric"]:return {"Gauss":gauss,"closed":None}
    n=max(P.N,P.oldN);modes=4*P.K+20
    closed=ext.HalfTurn(P.controlled,np.asarray(z,float),P.K,P.N,modes=modes,
                        samples=4*modes+64,position=HybridPosition(P,z))
    nr=3*n+29;nt=16*P.K+184
    y=(1-np.cos(np.pi*(np.arange(nr)+.451)/nr))/2
    info,values=closed.evaluate(np.r_[0.,y,1.],nt,8,centered=True)
    info["sample_radius_about_origin"]=float(np.linalg.norm(values["xyz"],axis=-1).max())
    return {"Gauss":gauss,"closed":info,"literal_height_precision_bits":np.finfo(LD).nmant+1}

def save(out,name,P,z,parent_sha):
    path=out/(name+".npz")
    dec=lambda v:np.array([np.format_float_scientific(x,precision=36,unique=False,trim="k") for x in v.ravel()]).reshape(v.shape)
    np.savez_compressed(path,local_state_decimal=dec(z),background_integral_parameters_decimal=getattr(P,"background_decimal",dec(P.background)),
        radial_knots_decimal=dec(P.kn),controls=P.controlled.controls,K=P.K,N=P.N,
        amplitude=str(P.amplitude),parent_sha256=parent_sha,mantissa_bits=np.finfo(LD).nmant+1,
        representation="exact unchanged global integral background plus local clamped degree-seven V correction; first four raw spline coefficients merged",
        state_role="proposal-direction" if "direction" in name else "actual-hybrid-field")
    return {"file":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}



def weighted(P,z,w):
    return P.all_rows(z)*np.tile(np.sqrt(w),2*P.K+1)

def write(out,name,value):
    (out/(name+".json")).write_text(json.dumps(value,default=ext.py,allow_nan=False,indent=2)+"\n")

def correct(P,z,quad,held,cfg,out,label,parent_sha):
    z=np.asarray(z,dtype=LD).copy();history=[]
    fixed=2*P.N-1;free=np.delete(np.arange(len(z)),fixed)
    z[fixed]=P.amplitude-P.bg_pole
    weight=np.tile(np.sqrt(quad)/P.y**3,2*P.K+1)
    angular=np.repeat(np.r_[1.,np.full(2*P.K,1/np.sqrt(2))],len(P.y)).astype(LD)
    weight*=angular
    hweight=np.repeat(np.r_[1.,np.full(2*P.K,1/np.sqrt(2))],len(held.y)).astype(LD)/np.sqrt(LD(len(held.y)))
    hweight/=np.tile(held.y**3,2*P.K+1)
    for iteration in range(cfg["steps"]):
        v=P.all_rows(z);hv=held.all_rows(z)
        merit=np.sqrt(ext.norm(v*weight)**2+LD(".2")*ext.norm(hv*hweight)**2)
        row={"iteration":iteration,"work_all_mode_peak":float(abs(v).max()),
             "independent_all_mode_peak":float(abs(hv).max()),"combined_merit":str(merit),
             "beta":str(z[-1]),"pole_error":str(P.pole_amplitude(z)-P.amplitude),
             "work_connection_scaled_peak":float(abs(v/np.tile(P.y**3,2*P.K+1)).max()),
             "independent_connection_scaled_peak":float(abs(hv/np.tile(held.y**3,2*P.K+1)).max())}
        history.append(row);ext.emit("HYBRID_CORRECTOR",dict(label=label,**row))
        if (max(abs(v).max(),abs(hv).max())<LD(str(cfg["all_mode_tolerance"]))
            and max(row["work_connection_scaled_peak"],row["independent_connection_scaled_peak"])<cfg["connection_tolerance"]):break
        J=P.sparse_complete_jacobian(z)
        if iteration==0:
            cn=np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel())
            d=np.sin(.371*np.arange(len(z)))/np.maximum(cn,1.e-100);d[fixed]=0.
            norm=max(np.linalg.norm(J@d),1.);d=(d/norm).astype(LD)
            h=LD("1e-25")/max(LD(1),abs(d).max())
            exact=P.all_rows(z.astype(CD)+CD(1j)*h*d).imag/h
            err=ext.norm(exact-(J@np.asarray(d,float)).astype(LD))/max(LD(1),ext.norm(exact))
            row["complete_all_mode_sparse_directional_error"]=str(err)
            if err>LD("2e-9"):raise ArithmeticError(("actual complete sparse derivative",str(err)))
        A=J[:,free].multiply(np.asarray(weight,float)[:,None]).tocsc()
        columns=np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1.e-200)
        A=(A@diags(1/columns)).tocsr()
        rhs=np.asarray(-v*weight,float)
        choices=[];attempts=[]
        for damping in cfg["dampings"]:
            answer=lsmr(A,rhs,damp=damping,atol=cfg["linear_tolerance"],btol=cfg["linear_tolerance"],
                        maxiter=cfg["linear_iterations"],conlim=cfg["linear_condition_limit"])
            step=np.zeros(len(z),dtype=LD);step[free]=answer[0].astype(LD)/columns.astype(LD)
            h=LD("1e-25")/max(LD(1),abs(step).max())
            linear=P.all_rows(z.astype(CD)+CD(1j)*h*step).imag/h
            record={"damping":damping,"lsmr_stop":int(answer[1]),"lsmr_iterations":int(answer[2]),"lsmr_condition_estimate":float(answer[6]),
                    "complete_linear_relative":float(ext.norm((v+linear)*weight)/max(ext.norm(v*weight),LD("1e-200")))}
            record["direction"]=save(out,label+"-direction-"+str(iteration)+"-"+str(damping),P,step,parent_sha)
            tested=[];record["nonlinear_trials"]=tested
            for half in range(cfg["halvings"]):
                fraction=LD(2)**(-half);q=z+fraction*step
                if not np.isfinite(q).all() or abs(q[-1])>60:continue
                q[fixed]=P.amplitude-P.bg_pole
                with np.errstate(over="ignore",divide="ignore",invalid="ignore"):
                    vv=P.all_rows(q);hh=held.all_rows(q)
                if not np.isfinite(vv).all() or not np.isfinite(hh).all():continue
                nextmerit=np.sqrt(ext.norm(vv*weight)**2+LD(".2")*ext.norm(hh*hweight)**2)
                cap=max(LD(str(cfg["held_peak_floor"])),LD("1.5")*abs(hv).max())
                tested.append({"fraction":float(fraction),"merit_ratio":float(nextmerit/merit),
                               "work_peak":float(abs(vv).max()),"independent_peak":float(abs(hh).max())})
                if nextmerit<merit*(1-LD("1e-5")*fraction) and abs(hh).max()<cap:
                    trial={**record,"fraction":float(fraction),"combined_merit_ratio":float(nextmerit/merit),
                           "work_all_mode_peak":float(abs(vv).max()),"independent_all_mode_peak":float(abs(hh).max())}
                    choices.append((nextmerit,q,trial));attempts.append(trial);break
            else:attempts.append({**record,"accepted":False})
        row["proposals"]=attempts
        if not choices:
            row["stop"]="no complete nonlinear decrease with independent all-mode control"
            write(out,label+"-history",history);break
        _,z,selected=min(choices,key=lambda a:a[0]);row["accepted"]=selected
        row["actual_state"]=save(out,label+"-iteration-"+str(iteration),P,z,parent_sha)
        ext.emit("HYBRID_ACCEPT",dict(label=label,iteration=iteration,selected=selected,state=row["actual_state"]))
        write(out,label+"-history",history)
        del J,A
    return z,history



def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=Path(cfg["restored_state"]);parent_sha=hashlib.sha256(f.read_bytes()).hexdigest()
    if parent_sha!=cfg["restored_state_sha256"]:raise ArithmeticError("wrong accepted parent")
    if np.finfo(LD).nmant<112:raise ArithmeticError("at least 113 real mantissa bits required")
    data=np.load(f,allow_pickle=False);oldK,oldN=int(data["K"]),int(data["N"])
    if not np.array_equal(data["integral_parameters_decimal"].ravel(),data["state_decimal"][:-1]):
        raise ArithmeticError("parent canonical coefficients disagree")
    if str(data["amplitude"])!=cfg["expected_amplitude"]:raise ArithmeticError("wrong accepted amplitude")
    K,N=cfg["K"],cfg["N"]
    if K<oldK:raise ArithmeticError("discarding parent angular coefficients is forbidden")
    background=np.zeros((K+1,oldN),dtype=LD);background[:oldK+1]=data["integral_parameters_decimal"].astype(LD)
    strings=np.full((K+1,oldN),"0",dtype=data["integral_parameters_decimal"].dtype)
    strings[:oldK+1]=data["integral_parameters_decimal"]
    kn=local_knots(N);y,w=quadrature(kn,cfg["radial_gauss_order"])
    P=HybridProblem(ext.Profile(),K,N,data["controls"],cfg["expected_amplitude"],background,kn,y)
    P.background_decimal=strings
    z=np.zeros((K+1)*N+1,dtype=LD);z[-1]=LD(data["state_decimal"][-1])
    nh=2*max(oldN,N)+61
    yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2
    held=P.current_held(yy)
    old=ext.ExtendedProblem(P.controlled.base,oldK,oldN,data["controls"],cfg["expected_amplitude"],yy)
    oz=data["state_decimal"].astype(LD)
    discrepancy=[]
    for a,b in zip(old.values(oz),held.values(z)):
        discrepancy.append(float(abs(a-b[:oldK+1]).max()/max(LD(1),abs(a).max())))
        if np.any(b[oldK+1:]!=0):raise ArithmeticError("new background modes are nonzero")
    if max(discrepancy)>LD("1e-28"):raise ArithmeticError(("exact parent changed",discrepancy))
    identity={"parent":parent_sha,"old_K_N":[oldK,oldN],"new_K_N":[K,N],
              "work_radial_points":len(y),"independent_radial_points":len(yy),
              "literal_V_Vy_Vyy_relative_transfer_errors":discrepancy,
              "initial_work_all_mode_peak":float(abs(P.all_rows(z)).max()),
              "initial_independent_all_mode_peak":float(abs(held.all_rows(z)).max()),
              "scope":"unchanged exact decimal background plus zero local correction; beta remains a construction variable"}
    ext.emit("HYBRID_INPUT",identity);save(out,"actual-exact-background-start",P,z,parent_sha)



    repaired_path=Path(cfg["unaccepted_repair_state"])
    repaired_sha=hashlib.sha256(repaired_path.read_bytes()).hexdigest()
    if repaired_sha!=cfg["unaccepted_repair_sha256"]:raise ArithmeticError("wrong unaccepted repair field")
    repaired=np.load(repaired_path,allow_pickle=False)
    if int(repaired["K"])!=K or int(repaired["N"])!=N:raise ArithmeticError("repair representation differs")
    if str(repaired["amplitude"])!=cfg["expected_amplitude"]:raise ArithmeticError("repair amplitude differs")
    if not np.array_equal(repaired["background_integral_parameters_decimal"],strings):raise ArithmeticError("repair background differs")
    if not np.array_equal(repaired["radial_knots_decimal"].astype(LD),kn):raise ArithmeticError("repair knots differ")
    repair_trial=repaired["local_state_decimal"].astype(LD)
    if repair_trial.shape!=z.shape:raise ArithmeticError("repair field dimension differs")
    rp=float(abs(held.all_rows(repair_trial)).max())
    if abs(rp-cfg["unaccepted_independent_physical_peak"])>1e-12:raise ArithmeticError(("restored repair field price differs",rp))
    old_position=ext.ExtendedPosition(P.controlled,oz,oldK,oldN)
    zero_position=HybridPosition(P,z)
    position_errors=[]
    for oldjet,newjet in zip(old_position.radial_values(yy),zero_position.radial_values(yy)):
        position_errors.append(float(abs(oldjet-newjet[:oldK+1]).max()/max(1,abs(oldjet).max())))
    if max(position_errors)>1e-13:raise ArithmeticError(("literal background position changed",position_errors))
    identity["unaccepted_repair_input"]={"sha256":repaired_sha,"independent_physical_peak":rp,
        "position_background_relative_errors":position_errors,"fallback":"zero local correction on retained cde301dd"}
    ext.emit("HYBRID_UNACCEPTED_REPAIR_INPUT",identity["unaccepted_repair_input"])
    save(out,"actual-unaccepted-repair-start",P,repair_trial,parent_sha)

    began=time.monotonic();accepted=[];trials=[];accepted_amp=LD(cfg["expected_amplitude"])
    baseline_held=LD(str(identity["initial_independent_all_mode_peak"]))
    for target_index,target in enumerate(cfg["targets"]):
        previous=z.copy();previous_amp=accepted_amp
        P.amplitude=LD(target);held.amplitude=P.amplitude
        start=repair_trial.copy() if target_index==0 else z.copy()
        start[P.N:2*P.N]+=P.amplitude-previous_amp
        label="K"+str(K)+"-N"+str(N)+"-q"+target.replace(".","p")
        actual,history=correct(P,start,w,held,cfg,out,label,parent_sha)
        geometry=actual_geometry(P,actual)
        wp=float(abs(P.all_rows(actual)).max());hp=float(abs(held.all_rows(actual)).max())
        connection_peak=float(max(abs(P.all_rows(actual)/np.tile(P.y**3,2*K+1)).max(),
                                  abs(held.all_rows(actual)/np.tile(held.y**3,2*K+1)).max()))
        per_mode=abs(held.all_rows(actual).reshape(2*K+1,-1))
        worst=np.unravel_index(per_mode.argmax(),per_mode.shape)
        closed_corrector=max(wp,hp)<=cfg["all_mode_tolerance"] and connection_peak<=cfg["connection_tolerance"]
        geometry_gate=geometry["closed"] is not None
        geometry_gate=geometry_gate and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
        geometry_gate=geometry_gate and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"]
        progresses=(P.amplitude>previous_amp or hp<float(baseline_held)*(1-1e-6))
        good=bool(geometry_gate and progresses and abs(P.pole_amplitude(actual)-P.amplitude)<LD("1e-27"))
        row={"target":target,"complete_all_mode_corrector_closed":bool(closed_corrector),
             "independent_finite_geometry_gate":bool(geometry_gate),
             "retained_as_new_construction_candidate":good,"work_all_mode_peak":wp,
             "independent_all_mode_peak":hp,"connection_scaled_peak":connection_peak,
             "independent_physical_by_mode":np.asarray(per_mode.max(axis=1),float).tolist(),
             "worst_physical_mode_y":[int(worst[0]),float(held.y[worst[1]])],
             "beta":str(actual[-1]),"geometry":geometry,
             "actual_state":save(out,label+"-actual-final",P,actual,parent_sha),
             "scope":"all-mode finite construction candidate; numerical geometry gate does not assert an exact PDE, a frozen-g time family, refinement convergence, or a normal tube"}
        trials.append(row);write(out,label+"-result",dict(**row,history=history))
        ext.emit("HYBRID_TARGET",row)
        if not good:
            P.amplitude=previous_amp;held.amplitude=previous_amp;z=previous
            break
        z=actual;accepted_amp=P.amplitude;baseline_held=LD(str(hp));accepted.append(row)
        save(out,"actual-last-retained-hybrid",P,z,parent_sha)
    final=save(out,"actual-final-hybrid",P,z,parent_sha)
    result={"input":identity,"new_candidates":[dict(target=r["target"],state=r["actual_state"],
             complete_all_mode_corrector_closed=r["complete_all_mode_corrector_closed"]) for r in accepted],
            "trials":trials,"final":final,"elapsed_seconds":time.monotonic()-began,
            "scope":"unchanged accepted parent plus explicit local corrections, all true equations included; no claim that README completion criteria have been reached"}
    write(out,"complete-hybrid-correction",result);ext.emit("HYBRID_FINAL",result)

if __name__=="__main__":main()
