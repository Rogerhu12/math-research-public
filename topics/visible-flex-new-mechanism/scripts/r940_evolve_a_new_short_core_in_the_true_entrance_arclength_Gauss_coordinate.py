"""Evolve genuinely new short-core data in the true entrance-arclength Gauss coordinate."""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft
from actual_local_world import ExactPrimitiveGamma
from fixed_material_gc_defects import blend,bernstein,MidpointPrimitive,point_defects

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def amplitude(v):return float(np.max(np.linalg.norm(v,axis=-1)))
def interpolate(values,xi):
    n=len(values);a=np.mod(xi,2*np.pi)*n/(2*np.pi);i=np.floor(a).astype(np.int64);t=a-i
    w=np.stack((-t*(t-1)*(t-2)/6,(t+1)*(t-1)*(t-2)/2,
                -(t+1)*t*(t-2)/2,(t+1)*t*(t-1)/6),axis=1)
    return np.einsum("ij,ijc->ic",w,values[(i[:,None]+np.arange(-1,3))%n])


def build_arclength_core(cfg,root,out):
    began=time.perf_counter()
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    with np.load(root/cfg["shared_member"],allow_pickle=False) as f:height=float(f["height"])
    n=int(cfg["gauss_angles"]);nu=int(cfg["material_angles"])
    lam=cfg["lambda_numerator"]/cfg["lambda_denominator"];R=gamma.period/(2*np.pi)
    u=np.arange(nu)*2*np.pi/nu;s=R*u
    G0,E0,TT0=gamma(s);k0=np.linalg.norm(TT0,axis=1);N0=TT0/k0[:,None]
    V0=np.zeros_like(E0);V0[:,1]=1
    Es0=k0[:,None]*N0;Ns0=-k0[:,None]*E0
    xi=np.arange(n)*2*np.pi/n
    grid_curvature=np.linalg.norm(gamma(R*xi)[2],axis=1)
    jmap=R*grid_curvature
    if np.min(jmap)<=0:raise ArithmeticError("The actual entrance Gauss coordinate is not monotone")
    wave=1j*np.arange(n//2+1);wave[-1]=0
    inv=np.zeros(len(wave),complex);inv[1:-1]=1/wave[1:-1]
    filt=np.exp(-20*np.maximum(0.,(np.arange(len(wave))/(n/2)-.7)/.3)**8)
    # P=p*jmap is EXACTLY constant R at entry. The first state
    # block stores only P-R, and the first ray slot only xi-u.
    rays=np.zeros((nu,25))
    state=np.r_[np.zeros(n),np.zeros(n),1.,rays.ravel()]
    nodes=np.linspace(0,cfg["depth_end"],cfg["depth_intervals"]+1)
    def split(y):return y[:n],y[n:2*n],y[2*n],y[2*n+1:].reshape(nu,25)
    def fields(z,y):
        deltaP,Q,L,rr=split(y);p=(1+deltaP/R)/grid_curvature;q=Q/jmap
        J=np.sqrt(1+lam*lam*z**4/6);j=lam*lam*z**3/3;d=lam*z
        C=q*q-(d*p)**2
        avg=np.mean(C*jmap)/np.mean(jmap)
        primitive=irfft(rfft((C-avg)*jmap)*inv,n=n)
        B=j/J*(primitive-primitive[0])
        return deltaP,Q,p,q,L,rr,J,j,d,C,avg,B
    def sample_rays(deltaP,Q,B,rr,extra=None):
        phase=u+rr[:,0]
        kbase=np.linalg.norm(gamma(R*np.mod(phase,2*np.pi))[2],axis=1)
        jm=R*kbase
        columns=(deltaP,Q,B) if extra is None else (deltaP,Q,B,*extra)
        sampled=interpolate(np.column_stack(columns),phase)
        relative=sampled[:,0]/R
        pr=(1+relative)/kbase;qr=sampled[:,1]/jm;br=sampled[:,2]
        return pr,qr,br,kbase,relative,jm,sampled[:,3:]
    def rhs(z,y):
        deltaP,Q,p,q,L,rr,J,j,d,C,avg,B=fields(z,y);P=R+deltaP
        flux=np.stack((B*p+q/L,B*q+d*d*p/L))
        div=irfft(rfft(flux,axis=1)*wave,n=n,axis=1)
        fP=-div[0]+j/J*P*(1-avg);fQ=-div[1]-j/J*Q*(1+avg)
        mg=q/p;ng=q*mg-d*d*p
        ms,ns=irfft(rfft(np.stack((mg,ng)),axis=1)*wave,n=n,axis=1)*J/(L*P)
        pr,qr,br,kbase,relative,jm,deriv=sample_rays(deltaP,Q,B,rr,(ms,ns))
        ms,ns=deriv.T;m=(qr/pr)[:,None];nn=(qr*qr/pr-d*d*pr)[:,None]
        dX,dE,dV,dN,dXs,dEs,dVs,dNs=np.split(rr[:,1:],8,axis=1)
        E=E0+dE;V=V0+dV;N=N0+dN;Es=Es0+dEs;Vs=dVs;Ns=Ns0+dNs
        ray=np.column_stack(((br+qr/(L*pr))/jm,dV,m*N,nn*N,-m*E-nn*V,Vs,
            ms[:,None]*N+m*Ns,ns[:,None]*N+nn*Ns,
            -ms[:,None]*E-m*Es-ns[:,None]*V-nn*Vs))
        return np.r_[fP,fQ,j/J*L*avg,ray.ravel()]/J
    def snapshot(z,y):
        deltaP,Q,p,q,L,rr,J,j,d,C,avg,B=fields(z,y);P=R+deltaP
        pr,qr,br,kbase,relative,jm,unused=sample_rays(deltaP,Q,B,rr)
        k=kbase/(1+relative);m=qr/pr;nn=qr*qr/pr-d*d*pr
        dX,dE,dV,dN,dXs,dEs,dVs,dNs=np.split(rr[:,1:],8,axis=1)
        E=E0+dE;V=V0+dV;N=N0+dN
        Jminus=(lam*lam*z**4/6)/(J+1)
        dk=(kbase-k0-k0*relative)/(1+relative)
        correction=np.stack((dX,R*(Jminus*E0+J*dE),dV/J,
            R*R*(((lam*lam*z**4/6)*k0+J*J*dk)[:,None]*N0+
                 (J*J*k)[:,None]*dN-J*j*V),
            R*((j/J)*E+m[:,None]*N),
            (nn/J**2)[:,None]*N-j*dV/J**3))
        actual_x_error=amplitude(dXs-(Jminus*E0+J*dE))
        actual_xx_error=amplitude(J*(Es0+dEs)-((J*J*k)[:,None]*N-J*j*V))
        actual_xl_error=amplitude(dVs-(j*E+(J*m)[:,None]*N))
        report=dict(z=float(z),period_defect=float(2*np.pi*L*(R+np.mean(deltaP))/J-gamma.period),
            first_material_variation_defect=actual_x_error,
            second_material_variation_defects=[actual_xx_error,actual_xl_error],
            maximum_position_correction=amplitude(dX),
            minimum_mass_reciprocal=float(np.min(p)),maximum_mass_reciprocal=float(np.max(p)),
            maximum_conserved_density_deviation=float(np.max(abs(deltaP))),
            maximum_ray_coordinate_deviation=float(np.max(abs(rr[:,0]))),
            maximum_frame_orthogonality_defect=float(np.max(abs(np.stack((E,V,N),axis=1)@
                 np.stack((E,V,N),axis=1).swapaxes(1,2)-np.eye(3)))))
        return correction,report
    saved=[];history=[];z=0.;steps=0;initial_projection=None
    for index,stop in enumerate(nodes):
        while z<stop-1e-15:
            deltaP,Q,p,q,L,rr,J,j,d,C,avg,B=fields(z,state)
            speed=max(.001,float(np.max((abs(B)+d/L)/(J*jmap))))
            dt=min(cfg["maximum_step"],.58*(2*np.pi/n)/speed,float(stop-z))
            a0=rhs(z,state);b0=rhs(z+dt/2,state+dt*a0/2)
            c0=rhs(z+dt/2,state+dt*b0/2);e0=rhs(z+dt,state+dt*c0)
            state+=dt*(a0+2*b0+2*c0+e0)/6
            state[:2*n]=irfft(rfft(state[:2*n].reshape(2,n),axis=1)*filt,n=n,axis=1).ravel()
            z+=dt;steps+=1
            if not np.all(np.isfinite(state)) or np.min((1+state[:n]/R)/grid_curvature)<.25:
                raise ArithmeticError("The actual arclength Gauss state lost positivity")
        corr,report=snapshot(float(stop),state)
        if index==0:
            initial_projection=np.max(abs(corr),axis=(1,2)).tolist()
            if np.any(corr!=0):raise ArithmeticError(("The analytic entrance correction is not literally zero",initial_projection))
        saved.append(corr);history.append(report)
        if index%20==0 or index==len(nodes)-1:
            np.savez_compressed(out/"actual-arclength-Gauss-short-core-integrator-state.npz",state=state,
                depth=np.asarray(z),completed_depth_index=np.asarray(index),steps=np.asarray(steps),
                fixed_initial_Gauss_jacobian=jmap,original_waist_sha256=np.asarray(cfg["primitive_sha256"]),
                conserved_density_has_exact_constant_entrance=np.asarray(True),
                state_first_block_is_conserved_density_deviation=np.asarray(True),
                ray_coordinate_stores_only_its_deviation=np.asarray(True))
            np.savez_compressed(out/cfg["direct_data_member"],z=nodes[:len(saved)],material_angle=u,
                direct_correction_six_u_z=np.asarray(saved),R=np.asarray(R),lambda_area=np.asarray(lam),height=np.asarray(height))
            save(out/"actual-arclength-Gauss-short-core-progress.json",dict(steps=steps,history=history))
            emit("ACTUAL_ARCLENGTH_GAUSS_SHORT_CORE_PROGRESS",depth_index=index,steps=steps,**report)
    return dict(actual_direct_member=cfg["direct_data_member"],actual_direct_sha256=sha(out/cfg["direct_data_member"]),
        Gauss_angles=n,material_angles=nu,depth_intervals=cfg["depth_intervals"],actual_steps=steps,
        true_entrance_arclength_Gauss_coordinate=True,entrance_conserved_density_exactly_constant=True,
        no_interpolation_of_the_order_one_entrance_reciprocal_on_material_rays=True,
        exact_zero_incoming_correction_without_projection=True,entrance_correction_sixjets=initial_projection,
        fixed_Gauss_jacobian_mean=float(np.mean(jmap)),
        maximum_original_material_variation=max(v["first_material_variation_defect"] for v in history),
        maximum_original_second_variation=np.max([v["second_material_variation_defects"] for v in history],axis=0).tolist(),
        maximum_period_defect=max(abs(v["period_defect"]) for v in history),
        evolution_seconds=time.perf_counter()-began)

def measure_core(cfg,root,out):
    began=time.perf_counter()
    path=out/cfg["direct_data_member"]
    with np.load(path,allow_pickle=False) as f:
        delta=f["direct_correction_six_u_z"].copy();nodes=f["z"].copy()
        material=f["material_angle"].copy();height=float(f["height"])
        lam=float(f["lambda_area"]);stored_R=float(f["R"])
    nu=len(material);nz=len(nodes)-1
    if delta.shape!=(nz+1,6,nu,3) or nu!=cfg["material_angles"] or nz!=cfg["depth_intervals"]:
        raise ArithmeticError("The saved real position data shape changed")
    if nodes[0]!=0 or nodes[-1]!=.02 or np.min(np.diff(nodes))<=0 or lam!=3/25:
        raise ArithmeticError("The unchanged depth interval or area law changed")
    value=delta[:,[0,2,5],:,:]
    if np.any(value[0]!=0):raise ArithmeticError("The true initial correction twojet is not zero")
    # These stored binary complex numbers, not independently supplied
    # angular jets, define the new literal periodic function.
    coefficients=rfft(value,axis=2)/nu
    if np.any(coefficients[:,:,(0,-1),:].imag!=0):
        raise ArithmeticError("The real Fourier endpoint convention changed")
    target=out/"actual-position-consistent-Fourier-shared-depth-core.npz"
    np.savez_compressed(target,shared_depth_Fourier_coefficients=coefficients,
        exact_binary_z_nodes=nodes,angular_node_count=np.asarray(nu),
        Fourier_modes_are_exact_nonnegative_integers=np.asarray(True),
        real_series_endpoint_convention=np.asarray("c0+2Re(sum_{m=1}^{N/2-1} cm exp(i*m*u))+cN/2*cos(N*u/2)"),
        depth_jets_are_orders_zero_one_two_of_one_shared_quintic=np.asarray(True),
        all_angular_derivatives_from_the_same_position_coefficients=np.asarray(True),
        all_original_modes_retained=np.asarray(True),
        exact_initial_correction_twojet_is_zero=np.asarray(True),
        exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),
        original_direct_six_jets_sha256=np.asarray(sha(path)),
        height=np.asarray(height),lambda_numerator=np.asarray(3),lambda_denominator=np.asarray(25))
    del delta,value
    curve=MidpointPrimitive(root/cfg["primitive_member"]);R=curve.R
    if abs(R-stored_R)>4e-13:raise ArithmeticError("The material scale changed")
    hu=2*np.pi/nu;modes=np.arange(nu//2+1)
    angular=[(off,(np.arange(nu)+off)*hu,np.exp(1j*modes*off*hu))
             for off in cfg["diagnostic_angular_offsets"]]
    bases=[curve.evaluate(u) for _,u,_ in angular]
    orders=[(oz,ou) for oz in range(4) for ou in range(4-oz)]
    keys=("r","s","r_x","s_x","residual_r","residual_s","frame_residual","position_z_residual",
          "first_x_residual","second_xx_residual","second_xz_residual","second_zz_residual")
    maximum={};witnesses={};profiles=[];total=0;minimum=math.inf;maxvalue=0.;auditmax=0.
    # The construction is exact C2 by shared depth data and smooth periodic
    # in u. The following is floating evaluation, not a directed enclosure.
    for iz in range(nz):
        hz=nodes[iz+1]-nodes[iz]
        C=blend((coefficients[iz,0],coefficients[iz,1],coefficients[iz,2],
                 coefficients[iz+1,0],coefficients[iz+1,1],coefficients[iz+1,2]),hz)
        controls={0:C}
        for oz in range(1,4):controls[oz]=np.diff(controls[oz-1],axis=1)*(6-oz)/hz
        profile={}
        for tz in cfg["diagnostic_depth_offsets"]:
            z=float(nodes[iz]+hz*tz)
            frequency={oz:np.einsum("i,fic->fc",bernstein(net.shape[1]-1,tz),net)
                       for oz,net in controls.items()}
            for (tu,u,phase),base in zip(angular,bases):
                jets={}
                for oz,ou in orders:
                    frequency_derivative=frequency[oz]*((1j*modes)**ou*phase)[:,None]
                    jets[(oz,ou)]=irfft(nu*frequency_derivative,n=nu,axis=0)
                values,audit=point_defects(jets,base,z,R,lam)
                auditmax=max(auditmax,audit);total+=nu
                minimum=min(minimum,float(np.min(values["r"])),float(np.min(values["s"])))
                maxvalue=max(maxvalue,float(np.max(values["r"])),float(np.max(values["s"])))
                for key in keys:
                    absolute=abs(values[key]);which=int(np.argmax(absolute));v=float(absolute[which])
                    profile[key]=max(profile.get(key,0.),v)
                    if v>maximum.get(key,-1.):
                        maximum[key]=v
                        witnesses[key]=dict(depth_cell=iz,angular_cell=which,depth_offset=tz,angular_offset=tu,
                            z=z,u=float(u[which]),value=float(values[key][which]),
                            all_quantities={name:float(arr[which]) for name,arr in values.items()})
        profiles.append(dict(depth_cell=iz,left=float(nodes[iz]),right=float(nodes[iz+1]),maxima=profile))
        if (iz+1)%10==0:
            emit("ACTUAL_ARCLENGTH_GAUSS_POSITION_CORE_PROGRESS",depth_cells=iz+1,material_points=total,
                maximum_GC_residual=max(maximum["residual_r"],maximum["residual_s"]),
                maximum_frame_residual=maximum["frame_residual"],maximum_zz_defect=maximum["second_zz_residual"])
    save(out/"actual-position-consistent-core-complete-finite-defect-profiles.json",profiles)
    save(out/"actual-position-consistent-core-worst-defect-material-addresses.json",witnesses)
    oldw=cfg["previous_position_worst_addresses"]
    def short(w):
        return {key:{k:v for k,v in w[key].items() if k!="all_quantities"}
                for key in ("residual_r","residual_s","frame_residual","second_zz_residual")}
    ratios={key:maximum[key]/cfg["previous_position_finite_maxima"][key] for key in keys
            if cfg["previous_position_finite_maxima"][key]>0}
    result=dict(status="completed",actual_new_position_member=target.name,actual_new_position_sha256=sha(target),
        original_direct_six_jets_sha256=sha(path),all_original_Fourier_modes_retained=True,
        all_angular_derivatives_from_the_same_actual_position=True,
        exact_shared_depth_C2_and_exact_angular_periodicity_by_definition=True,
        exact_initial_correction_twojet_is_zero=True,actual_material_evaluations=total,
        angular_nodes=nu,depth_intervals=nz,minimum_measured_reciprocal=minimum,maximum_measured_reciprocal=maxvalue,
        finite_maxima=maximum,new_to_previous_finite_peak_ratios=ratios,
        actual_new_worst_addresses=short(witnesses),previous_position_worst_addresses=short(oldw),
        maximum_normalized_singular_cancellation_audit=auditmax,
        finite_profiles_sha256=sha(out/"actual-position-consistent-core-complete-finite-defect-profiles.json"),
        worst_addresses_sha256=sha(out/"actual-position-consistent-core-worst-defect-material-addresses.json"),
        no_previous_evolution_or_old_function_point_defects_repeated=True,
        no_continuous_residual_or_exact_GC_distance_certificate_claimed=True,
        old_Gram_certificate_does_not_automatically_transfer_to_this_new_object=True,
        no_outer_world_changed=True,no_completion_claimed=True,wall_seconds=time.perf_counter()-began)
    save(out/"actual-position-consistent-Fourier-core-summary.json",result)
    emit("ACTUAL_ARCLENGTH_GAUSS_POSITION_CORE_DEFECT_RESULT",**result)
    return result

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    started=time.perf_counter()
    for key in ("primitive","shared"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("The unchanged actual input changed: "+key)
    if cfg["depth_end"]!=.02:raise ArithmeticError("This is only the new short arclength-coordinate core")
    evolved=build_arclength_core(cfg,root,out)
    measured=measure_core(cfg,root,out)
    result=dict(status="completed",new_actual_evolution=evolved,new_actual_position_defects=measured,
        original_point45_shoulder_and_old_short_core_not_replayed=True,
        original_true_waist_and_area_law_unchanged=True,all_current_outer_worlds_unchanged=True,
        no_completion_claimed=True,wall_seconds=time.perf_counter()-started)
    save(out/"actual-arclength-Gauss-short-core-summary.json",result)
    emit("ACTUAL_ARCLENGTH_GAUSS_SHORT_CORE_RESULT",**result)

if __name__=="__main__":main()
