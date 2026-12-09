"""Build new high-order short-core data by evolving deviations directly.

Only z<=.02 is evolved, with genuinely new material/depth resolution.
The old .45 shoulder and its accepted physical worlds are not replayed.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft
from scipy.interpolate import PchipInterpolator,CubicSpline
from actual_local_world import ExactPrimitiveGamma
from fixed_material_gc_defects import cell_controls,derivative,evaluate,MidpointPrimitive,point_defects

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def amplitude(v):return float(np.max(np.linalg.norm(v,axis=-1)))
def angle_map(theta,ratio):
    return np.mod(np.arctan2(ratio*np.sin(theta),np.cos(theta)),2*np.pi)
def interpolate(values,xi):
    n=len(values);a=np.mod(xi,2*np.pi)*n/(2*np.pi);i=np.floor(a).astype(np.int64);t=a-i
    w=np.stack((-t*(t-1)*(t-2)/6,(t+1)*(t-1)*(t-2)/2,
                -(t+1)*t*(t-2)/2,(t+1)*t*(t-1)/6),axis=1)
    return np.einsum("ij,ijc->ic",w,values[(i[:,None]+np.arange(-1,3))%n])

def build_core(cfg,root,out):
    began=time.perf_counter()
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    with np.load(root/cfg["shared_member"],allow_pickle=False) as f:height=float(f["height"])
    n=int(cfg["gauss_angles"]);nu=int(cfg["material_angles"]);ratio=cfg["angle_ratio"]
    lam=cfg["lambda_numerator"]/cfg["lambda_denominator"];R=gamma.period/(2*np.pi)
    u=np.arange(nu)*2*np.pi/nu;s=R*u
    G0,E0,TT0=gamma(s);k0=np.linalg.norm(TT0,axis=1);N0=TT0/k0[:,None]
    V0=np.zeros_like(E0);V0[:,1]=1
    Es0=k0[:,None]*N0;Ns0=-k0[:,None]*E0
    mat=np.unwrap(np.arctan2(-N0[:,2],-N0[:,0]))
    if abs(mat[0])>1e-8 or mat[-1]<=6:raise ArithmeticError("The original closed waist phase changed")
    xi=np.arange(n)*2*np.pi/n
    theta=np.mod(np.arctan2(np.sin(xi),ratio*np.cos(xi)),2*np.pi)
    jmap=(np.cos(theta)**2+ratio**2*np.sin(theta)**2)/ratio
    wave=1j*np.arange(n//2+1);wave[-1]=0
    inv=np.zeros(len(wave),complex);inv[1:-1]=1/wave[1:-1]
    filt=np.exp(-20*np.maximum(0.,(np.arange(len(wave))/(n/2)-.7)/.3)**8)
    samples=np.linspace(0,gamma.period,100001)
    _,_,sampleN=gamma(samples)
    angles=np.unwrap(np.arctan2(-sampleN[:,2],-sampleN[:,0]));angles[0]=0.;angles[-1]=2*np.pi
    if np.min(np.diff(angles))<=0:raise ArithmeticError("The actual initial Gauss angle is not monotone")
    xp=PchipInterpolator(angles,samples)(theta)
    for _ in range(3):
        _,_,NN=gamma(xp);here=np.arctan2(-NN[:,2],-NN[:,0])
        delta=np.arctan2(np.sin(here-theta),np.cos(here-theta))
        xp=np.clip(xp-delta/np.linalg.norm(NN,axis=1),0,gamma.period)
    pp=1/np.linalg.norm(gamma(xp)[2],axis=1)
    # The eight vector ray slots are ALL deviations from the true initial
    # waist frame and the exact vertical primitive. In particular position
    # never stores Gamma + a tiny correction and subtracts it afterwards.
    rays=np.column_stack((mat,np.zeros((nu,24))))
    state=np.r_[pp,np.zeros(n),1.,rays.ravel()]
    nodes=np.linspace(0,cfg["depth_end"],cfg["depth_intervals"]+1)
    def split(y):return y[:n],y[n:2*n],y[2*n],y[2*n+1:].reshape(nu,25)
    def fields(z,y):
        p,q,L,rr=split(y);J=np.sqrt(1+lam*lam*z**4/6);j=lam*lam*z**3/3;d=lam*z
        C=q*q-(d*p)**2;avg=np.mean(C*jmap)
        primitive=irfft(rfft((C-avg)*jmap)*inv,n=n)
        B=j/J*(primitive-primitive[0])
        return p,q,L,rr,J,j,d,C,avg,B
    def rhs(z,y):
        p,q,L,rr,J,j,d,C,avg,B=fields(z,y)
        flux=np.stack((B*p+q/L,B*q+d*d*p/L))
        div=irfft(rfft(flux,axis=1)*wave,n=n,axis=1)/jmap
        fp=-div[0]+j/J*p*(1-avg);fq=-div[1]-j/J*q*(1+avg)
        mg=q/p;ng=q*mg-d*d*p
        ms,ns=irfft(rfft(np.stack((mg,ng)),axis=1)*wave,n=n,axis=1)*J/(L*p*jmap)
        pr,qr,br,ms,ns=interpolate(np.column_stack((p,q,B,ms,ns)),angle_map(rr[:,0],ratio)).T
        m=(qr/pr)[:,None];nn=(qr*qr/pr-d*d*pr)[:,None]
        dX,dE,dV,dN,dXs,dEs,dVs,dNs=np.split(rr[:,1:],8,axis=1)
        E=E0+dE;V=V0+dV;N=N0+dN;Es=Es0+dEs;Vs=dVs;Ns=Ns0+dNs
        ray=np.column_stack((br+qr/(L*pr),dV,m*N,nn*N,-m*E-nn*V,Vs,
            ms[:,None]*N+m*Ns,ns[:,None]*N+nn*Ns,
            -ms[:,None]*E-m*Es-ns[:,None]*V-nn*Vs))
        return np.r_[fp,fq,j/J*L*avg,ray.ravel()]/J
    def snapshot(z,y):
        p,q,L,rr,J,j,d,C,avg,B=fields(z,y)
        pr,qr=interpolate(np.column_stack((p,q)),angle_map(rr[:,0],ratio)).T
        k=1/pr;m=qr/pr;nn=qr*qr/pr-d*d*pr
        dX,dE,dV,dN,dXs,dEs,dVs,dNs=np.split(rr[:,1:],8,axis=1)
        E=E0+dE;V=V0+dV;N=N0+dN
        Jminus=(lam*lam*z**4/6)/(J+1);dk=(1-k0*pr)/pr
        correction=np.stack((dX,R*(Jminus*E0+J*dE),dV/J,
            R*R*(((lam*lam*z**4/6)*k0+J*J*dk)[:,None]*N0+
                 (J*J*k)[:,None]*dN-J*j*V),
            R*((j/J)*E+m[:,None]*N),
            (nn/J**2)[:,None]*N-j*dV/J**3))
        actual_x_error=amplitude(dXs-(Jminus*E0+J*dE))
        actual_xx_error=amplitude(J*(Es0+dEs)-
             ((J*J*k)[:,None]*N-J*j*V))
        actual_xl_error=amplitude(dVs-(j*E+(J*m)[:,None]*N))
        report=dict(z=float(z),period_defect=float(2*np.pi*L*np.mean(p*jmap)/J-gamma.period),
            first_material_variation_defect=actual_x_error,
            second_material_variation_defects=[actual_xx_error,actual_xl_error],
            maximum_position_correction=amplitude(dX),minimum_mass_reciprocal=float(np.min(p)),
            maximum_frame_orthogonality_defect=float(np.max(abs(np.stack((E,V,N),axis=1)@
                       np.stack((E,V,N),axis=1).swapaxes(1,2)-np.eye(3)))))
        return correction,report
    saved=[];history=[];z=0.;steps=0;initial_projection=None
    for index,stop in enumerate(nodes):
        while z<stop-1e-15:
            p,q,L,rr,J,j,d,C,avg,B=fields(z,state)
            speed=max(.001,float(np.max((abs(B)+d/L)/(J*jmap))))
            dt=min(cfg["maximum_step"],.58*(2*np.pi/n)/speed,float(stop-z))
            a=rhs(z,state);b=rhs(z+dt/2,state+dt*a/2)
            c=rhs(z+dt/2,state+dt*b/2);e=rhs(z+dt,state+dt*c)
            state+=dt*(a+2*b+2*c+e)/6
            value=state[:2*n].reshape(2,n)*jmap
            state[:2*n]=(irfft(rfft(value,axis=1)*filt,n=n,axis=1)/jmap).ravel()
            z+=dt;steps+=1
            if not np.all(np.isfinite(state)) or np.min(state[:n])<.25:
                raise ArithmeticError("The actual new short core lost its positive reciprocal state")
        corr,report=snapshot(float(stop),state)
        if index==0:
            initial_projection=np.max(abs(corr),axis=(1,2)).tolist();corr[:]=0.
        saved.append(corr);history.append(report)
        if index%20==0 or index==len(nodes)-1:
            np.savez_compressed(out/"actual-new-short-core-integrator-state.npz",state=state,
                depth=np.asarray(z),completed_depth_index=np.asarray(index),steps=np.asarray(steps),
                original_waist_sha256=np.asarray(cfg["primitive_sha256"]))
            np.savez_compressed(out/"actual-new-short-core-direct-correction-six-jets.npz",
                z=nodes[:len(saved)],material_angle=u,direct_correction_six_u_z=np.asarray(saved),
                R=np.asarray(R),lambda_area=np.asarray(lam),height=np.asarray(height))
            save(out/"actual-new-short-core-progress.json",dict(steps=steps,history=history,
                no_original_full_depth_Cauchy_evolution_replayed=True))
            emit("ACTUAL_NEW_SHORT_CORE_DIRECT_CORRECTION",depth_index=index,steps=steps,**report)
    delta=np.asarray(saved)
    def angular(v,order):
        full=np.concatenate((v,v[:,:1]),axis=1)
        return CubicSpline(np.r_[u,2*np.pi],full,axis=1,bc_type="periodic")(u,order)
    shared=np.empty((len(nodes),nu,3,3,3))
    shared[:,:,0,0]=delta[:,0];shared[:,:,0,1]=delta[:,1];shared[:,:,0,2]=delta[:,3]
    shared[:,:,1,0]=delta[:,2];shared[:,:,1,1]=delta[:,4];shared[:,:,1,2]=angular(delta[:,4],1)
    shared[:,:,2,0]=delta[:,5];shared[:,:,2,1]=angular(delta[:,5],1);shared[:,:,2,2]=angular(delta[:,5],2)
    if np.any(shared[0]!=0):raise ArithmeticError("The incoming exact correction two-jet changed")
    path=out/"actual-new-direct-deviation-shared-C2-core.npz"
    np.savez_compressed(path,shared_correction_jets=shared,exact_binary_z_nodes=nodes,
        angular_node_count=np.asarray(nu),angular_nodes_are_exact_two_pi_k_over_N=np.asarray(True),
        exact_initial_correction_twojet_is_zero=np.asarray(True),
        exact_waist_primitive_sha256=np.asarray(cfg["primitive_sha256"]),height=np.asarray(height),
        direct_deviation_evolution=np.asarray(True),maximum_depth=np.asarray(cfg["depth_end"]))
    return shared,nodes,dict(actual_new_shared_member=path.name,actual_new_shared_sha256=sha(path),
        Gauss_angles=n,material_angles=nu,depth_intervals=cfg["depth_intervals"],actual_steps=steps,
        original_incoming_interpolation_twojet_projected_to_exact_zero=initial_projection,
        maximum_original_material_variation=float(max(v["first_material_variation_defect"] for v in history)),
        maximum_original_second_variation=np.max([v["second_material_variation_defects"] for v in history],axis=0).tolist(),
        maximum_period_defect=float(max(abs(v["period_defect"]) for v in history)),
        evolution_seconds=time.perf_counter()-began)

def measure_new_core(shared,nodes,cfg,root,out):
    began=time.perf_counter();nu=shared.shape[1];hu=2*np.pi/nu
    curve=MidpointPrimitive(root/cfg["primitive_member"]);R=curve.R
    lam=cfg["lambda_numerator"]/cfg["lambda_denominator"]
    angular=[(off,(np.arange(nu)+off)*hu) for off in cfg["diagnostic_angular_offsets"]]
    bases=[curve.evaluate(u) for _,u in angular]
    orders=[(oz,ou) for oz in range(4) for ou in range(4-oz)]
    maximum={};witnesses={};profiles=[];total=0;minimum=math.inf;maxvalue=0.;auditmax=0.
    keys=("r","s","r_x","s_x","residual_r","residual_s","frame_residual","position_z_residual",
          "first_x_residual","second_xx_residual","second_xz_residual","second_zz_residual")
    for iz in range(len(nodes)-1):
        hz=nodes[iz+1]-nodes[iz];C=cell_controls(shared,iz,hz,hu)
        controls={p:derivative(C,*p,hz,hu) for p in orders};profile={}
        for tz in cfg["diagnostic_depth_offsets"]:
            z=float(nodes[iz]+hz*tz)
            for (tu,u),base in zip(angular,bases):
                jets={p:evaluate(net,tz,tu) for p,net in controls.items()}
                values,audit=point_defects(jets,base,z,R,lam);auditmax=max(auditmax,audit);total+=nu
                minimum=min(minimum,float(np.min(values["r"])),float(np.min(values["s"])))
                maxvalue=max(maxvalue,float(np.max(values["r"])),float(np.max(values["s"])))
                for key in keys:
                    absolute=abs(values[key]);which=int(np.argmax(absolute));v=float(absolute[which])
                    profile[key]=max(profile.get(key,0.),v)
                    if v>maximum.get(key,-1.):
                        maximum[key]=v
                        witnesses[key]=dict(depth_cell=iz,angular_cell=which,depth_offset=tz,angular_offset=tu,
                            z=z,u=float(u[which]),value=float(values[key][which]),
                            all_quantities={name:float(value[which]) for name,value in values.items()})
        profiles.append(dict(depth_cell=iz,left=float(nodes[iz]),right=float(nodes[iz+1]),maxima=profile))
        if (iz+1)%10==0:emit("ACTUAL_NEW_SHORT_CORE_GC_DEFECT_PROGRESS",depth_cells=iz+1,
            material_points=total,maximum_GC_residual=max(maximum["residual_r"],maximum["residual_s"]),
            maximum_frame_residual=maximum["frame_residual"],maximum_zz_defect=maximum["second_zz_residual"])
    save(out/"actual-new-short-core-complete-finite-defect-profiles.json",profiles)
    save(out/"actual-new-short-core-each-worst-defect-material-address.json",witnesses)
    return dict(actual_material_evaluations=total,all_new_angular_cells=nu,all_new_depth_cells=len(nodes)-1,
        minimum_measured_reciprocal=minimum,maximum_measured_reciprocal=maxvalue,
        finite_maxima=maximum,maximum_normalized_singular_cancellation_audit=auditmax,
        worst_defect_addresses_sha256=sha(out/"actual-new-short-core-each-worst-defect-material-address.json"),
        full_finite_profiles_sha256=sha(out/"actual-new-short-core-complete-finite-defect-profiles.json"),
        no_continuous_residual_or_true_GC_error_enclosure_claimed=True,diagnostic_seconds=time.perf_counter()-began)

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    started=time.perf_counter()
    for key in ("primitive","shared"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("The actual unchanged input changed")
    if cfg["depth_end"]!=.02:raise ArithmeticError("This run is only the new short core")
    shared,nodes,evolution=build_core(cfg,root,out)
    measured=measure_new_core(shared,nodes,cfg,root,out)
    result=dict(status="completed",evolution=evolution,new_actual_defects=measured,
        new_material_depth_and_position_representation=True,
        old_1024_angle_point_defects_not_repeated=True,original_point45_evolution_not_replayed=True,
        any_running_outer_world_and_original_core_unchanged=True,
        new_shared_polynomial_is_not_the_exact_GC_solution=True,no_completion_claimed=True,
        wall_seconds=time.perf_counter()-started)
    save(out/"actual-new-direct-deviation-short-core-summary.json",result)
    emit("ACTUAL_NEW_DIRECT_DEVIATION_SHORT_CORE_RESULT",**result)

if __name__=="__main__":main()
