"""New weighted defects and a directed point enclosure for the actual arclength core."""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.fft import irfft
from scipy.ndimage import maximum_filter1d
import flint
from flint import arb,acb,ctx
from natural_cross_form_gc_defects import blend,bernstein,MidpointPrimitive,point_defects
from direct_core_certificate import TrueWaist,upper,lower,interval,hull
from directed_waist_primitives import binary,jet

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def adot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))
def anorm(a):
    squared=sum((x**2 for x in a),arb(0))
    if squared>=0:return squared.sqrt()
    # The exact sum of squares is nonnegative. A symmetric ball can
    # straddle zero; bound the norm from component upper magnitudes.
    upper_squared=sum((arb(abs(x).upper())**2 for x in a),arb(0))
    return interval(arb(0),upper_squared.sqrt().upper())
def across(a,b):return np.array((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),dtype=object)
def abar(v):
    return dict(lower=lower(v),upper=upper(v),arb=str(v))
def point_waist(curve,numerator,denominator):
    q=(4*numerator)//denominator
    phase=arb(numerator)/denominator
    localphase=(phase,arb(1)/2-phase,phase-arb(1)/2,1-phase)[q]
    local=curve.period*localphase
    start=max(0,int(np.searchsorted(curve.high,lower(local),side="left"))-1)
    stop=min(len(curve.ends),int(np.searchsorted(curve.low,upper(local),side="right"))+1)
    values=[]
    for i in range(start,stop):
        aa,bb=curve.ends[i];left=max(local.lower(),aa.lower());right=min(local.upper(),bb.upper())
        if left>right:continue
        lo=max(arb(0),(left-aa).lower());hi=min((bb-aa).upper(),(right-aa).upper())
        if lo>hi:continue
        t=interval(lo,hi)
        values.append([[jet(curve.cf[i][k],curve.error[i][k],t,order)
                        for k in range(2)] for order in range(4)])
    if not values:raise ArithmeticError("The directed true waist does not cover the exact witness")
    sx=-1 if q in (1,2) else 1;sz=-1 if q>=2 else 1;ds=1 if q in (0,2) else -1
    result=[]
    for order in range(4):
        x=hull(v[order][0] for v in values);z=hull(v[order][1] for v in values)
        result.append(np.array((ds**order*sx*x,arb(0),ds**order*sz*z),dtype=object))
    return result

def directed_fourier_point(coeff,nodes,iz,tn,td,un,ud):
    h=binary(nodes[iz+1])-binary(nodes[iz]);t=arb(tn)/td
    z=binary(nodes[iz])+h*t;u=2*arb.pi()*un/ud
    # Each Fourier phase is enclosed independently; repeated rectangular
    # interval rotations would accumulate exponential wrapping.
    orders=[(oz,ou) for oz in range(3) for ou in range(4-oz)]
    delta={order:np.array([arb(0) for _ in range(3)],dtype=object) for order in orders}
    nf=coeff.shape[2]
    weights={n:[arb(math.comb(n,k))*t**k*(1-t)**(n-k) for k in range(n+1)] for n in (3,4,5)}
    for mode in range(nf):
        angle=u*mode;cm=angle.cos();sm=angle.sin()
        factor=1 if mode in (0,nf-1) else 2
        for component in range(3):
            rows=[]
            for part in ("real","imag"):
                v=[binary(getattr(coeff[side,order,mode,component],part))
                   for side in (iz,iz+1) for order in range(3)]
                a,da,dda,b,db,ddb=v
                net=[a,a+h*da/5,a+2*h*da/5+h*h*dda/20,
                     b-2*h*db/5+h*h*ddb/20,b-h*db/5,b]
                jets=[]
                for oz in range(3):
                    jets.append(sum((v*w for v,w in zip(net,weights[5-oz])),arb(0)))
                    if oz<2:net=[(net[k+1]-net[k])*(5-oz)/h for k in range(len(net)-1)]
                rows.append(jets)
            for oz in range(3):
                re,im=rows[0][oz],rows[1][oz]
                even=re*cm-im*sm;odd=re*sm+im*cm
                for ou in range(4-oz):
                    value=(even,-odd,-even,odd)[ou]*(mode**ou)
                    delta[(oz,ou)][component]+=factor*value
    return delta,z

def directed_point_defects(delta,base,z,R,scaled_proxy=False):
    G,T0,TT0,TTT0=base;lam=arb(3)/25
    dx=delta[(0,1)]/R;dz=delta[(1,0)]
    dxx=delta[(0,2)]/R**2;dxz=delta[(1,1)]/R;dzz=delta[(2,0)]
    dxxx=delta[(0,3)]/R**3;dxxz=delta[(1,2)]/R**2;dxzz=delta[(2,1)]/R
    c=lam**2/6;J=(1+c*z**4).sqrt();Jz=2*c*z**3/J;j=J*Jz;d=lam*z;beta=Jz/J
    ellz=1/J;ellzz=-2*c*z**3/J**3
    ey=np.array((arb(0),arb(1),arb(0)),dtype=object)
    Xx=T0+dx;Xz=ey*ellz+dz;Xxx=TT0+dxx;Xxz=dxz;Xzz=ey*ellzz+dzz
    Xxxx=TTT0+dxxx;Xxxz=dxxz;Xxzz=dxzz
    raw=across(Xx,Xz);length=anorm(raw)
    if not length>0:
        emit("ACTUAL_UNRESOLVED_DIRECTED_TANGENTS",Xx=[str(v) for v in Xx],
             Xz=[str(v) for v in Xz],cross=[str(v) for v in raw],length=str(length))
        raise ArithmeticError("The exact witness immersion is undecided")
    N=raw/length
    rawx=across(Xxx,Xz)+across(Xx,Xxz);rawz=across(Xxz,Xz)+across(Xx,Xzz)
    Nx=(rawx-N*adot(N,rawx))/length;Nz=(rawz-N*adot(N,rawz))/length
    speed=anorm(Xx);T=Xx/speed;Tz=(Xxz-T*adot(T,Xxz))/speed
    V=across(N,T);Vz=across(Nz,T)+across(N,Tz)
    k=adot(Xxx,N)/J**2
    kx=(adot(Xxxx,N)+adot(Xxx,Nx))/J**2
    kz=(adot(Xxxz,N)+adot(Xxx,Nz))/J**2-2*Jz*k/J
    m=adot(Xxz,N);mx=adot(Xxxz,N)+adot(Xxz,Nx);mz=adot(Xxzz,N)+adot(Xxz,Nz)
    if scaled_proxy:
        m/=J;mx/=J;mz=mz/J-Jz*m/J
    if not k>0:raise ArithmeticError("The exact witness approximate k is undecided")
    p=1/k;px=-kx/k**2;pz=-kz/k**2
    t=m*p/d;tx=(mx*p+m*px)/d;r=p+t;s=p-t;rx=px+tx;sx=px-tx
    common=(mz*p+m*pz)/d
    rho_r=pz+common+(d/J**2)*s*rx-beta*s*(1+d*d*r*r)
    rho_s=pz-common-(d/J**2)*r*sx-beta*r*(1+d*d*s*s)
    n=(m*m-d*d)/k
    RT=Tz-N*(m/J);RV=Vz-N*(n/J);RN=Nz+T*(m/J)+V*(n/J)
    frame=anorm(np.r_[RT,RV,RN])
    kappa_squared=adot(TT0,TT0)
    return {key:abar(value) for key,value in dict(r=r,s=s,k=k,m=m,n=n,
        residual_r=rho_r,residual_s=rho_s,
        residual_r_divided_by_initial_weight=abs(rho_r)*kappa_squared,
        residual_s_divided_by_initial_weight=abs(rho_s)*kappa_squared,
        frame_residual=frame,
        first_x_residual=anorm(Xx-T*J),position_z_residual=anorm(Xz-V/J),
        second_xx_residual=anorm(Xxx-N*(J*J*k)+V*(J*j)),
        second_xz_residual=anorm(Xxz-T*Jz-N*m),
        second_zz_residual=anorm(Xzz-N*(n/J**2)+V*(j/J**3)),
        initial_weight=1/kappa_squared).items()}

def finite_weighted_profile(coeff,nodes,cfg,root,out):
    began=time.perf_counter();nu=(coeff.shape[2]-1)*2;hu=2*np.pi/nu;lam=3/25
    curve=MidpointPrimitive(root/cfg["primitive_member"]);R=curve.R
    offsets=cfg["diagnostic_angular_offsets"]
    if offsets!=[.25,.75]:raise ArithmeticError("The interleaved finite weight grid changed")
    angular=[(off,(np.arange(nu)+off)*hu,np.exp(1j*np.arange(nu//2+1)*off*hu)) for off in offsets]
    bases=[curve.evaluate(u) for _,u,_ in angular]
    kappa_squared=[np.sum(base[2]**2,axis=1) for base in bases]
    weight0=np.column_stack([1/v for v in kappa_squared]).ravel()
    modes=np.arange(nu//2+1);orders=[(oz,ou) for oz in range(3) for ou in range(4-oz)]
    M=cfg["trial_reciprocal_envelope"];F=0.;frame=np.zeros(2*nu);position=np.zeros(2*nu)
    profiles=[];total=0;applicable=True;first_failure=None;minmargin=math.inf
    minimum=math.inf;maximum=0.;max_physical={"position":0.,"first_x":0.,"first_z":0.,"second_xx":0.,"second_xz":0.,"second_zz":0.,"relative_Gram_transfer":0.}
    quantities=("frame_residual","position_z_residual","first_x_residual","second_xx_residual",
                "second_xz_residual","second_zz_residual","k","m","n")
    global_source=0.;global_raw=0.;global_B=0.
    for iz in range(len(nodes)-1):
        hz=nodes[iz+1]-nodes[iz]
        Cnet=blend((coeff[iz,0],coeff[iz,1],coeff[iz,2],coeff[iz+1,0],coeff[iz+1,1],coeff[iz+1,2]),hz)
        controls={0:Cnet}
        for oz in (1,2):controls[oz]=np.diff(controls[oz-1],axis=1)*(6-oz)/hz
        per={name:np.zeros(2*nu) for name in quantities};pmin=np.full(2*nu,np.inf)
        source=0.;rawrho=0.;B=0.;row_maximum=0.;row_minimum=math.inf
        for tz in cfg["diagnostic_depth_offsets"]:
            z=float(nodes[iz]+hz*tz)
            frequency={oz:np.einsum("i,fic->fc",bernstein(net.shape[1]-1,tz),net) for oz,net in controls.items()}
            for offindex,((off,u,phase),base,kappa2) in enumerate(zip(angular,bases,kappa_squared)):
                jets={(oz,ou):irfft(nu*frequency[oz]*((1j*modes)**ou*phase)[:,None],n=nu,axis=0) for oz,ou in orders}
                values,audit=point_defects(jets,base,z,R,lam);total+=nu
                rho=np.maximum(abs(values["residual_r"]),abs(values["residual_s"]))
                source=max(source,float(np.max(rho*kappa2)));rawrho=max(rawrho,float(np.max(rho)))
                B=max(B,float(np.max(abs(values["r_x"]))),float(np.max(abs(values["s_x"]))))
                ids=np.arange(nu)*2+offindex
                pmin[ids]=np.minimum(pmin[ids],(values["r"]+values["s"])/2)
                for name in quantities:per[name][ids]=np.maximum(per[name][ids],abs(values[name]))
                row_minimum=min(row_minimum,float(np.min(values["r"])),float(np.min(values["s"])))
                row_maximum=max(row_maximum,float(np.max(values["r"])),float(np.max(values["s"])))
        zhi=float(nodes[iz+1]);d=lam*zhi;J=np.sqrt(1+lam*lam*zhi**4/6);j=lam*lam*zhi**3/3
        # The inequalities for a,beta are analytically conservative for
        # the chosen z interval; B and source are still finite samples.
        C=d*B+j*(1+3*d*d*M*M)
        if C>0:F=np.exp(C*hz)*F+source*np.expm1(C*hz)/C
        else:F+=source*hz
        reach=M*lam*zhi*zhi/2
        halfwidth=int(math.ceil(reach/(R*hu/2)))+1
        # This is a discrete prototype of the continuous reachable maximum,
        # not a certificate of the unsampled initial-curvature interval.
        weight=maximum_filter1d(weight0,size=2*halfwidth+1,mode="wrap")
        e=F*weight;margin=pmin-e
        mm=float(np.min(margin));minmargin=min(minmargin,mm)
        if mm<=0 or row_minimum<=0 or row_maximum>M:
            applicable=False
            if first_failure is None:first_failure=dict(depth_cell=iz,minimum_denominator=mm,minimum_reciprocal=row_minimum,maximum_reciprocal=row_maximum)
        if applicable:
            ke=e/(pmin*margin);me=d*e/margin;ne=2*d*d*e
            frame+=hz*(np.sqrt(2)*np.hypot(me,ne)+per["frame_residual"])
            position+=hz*(frame+per["position_z_residual"])
            bx=J*frame+per["first_x_residual"];bz=frame+per["position_z_residual"]
            bxx=per["second_xx_residual"]+J*J*ke+(J*J*per["k"]+J*j)*frame
            bxz=per["second_xz_residual"]+me+(j+per["m"])*frame
            bzz=per["second_zz_residual"]+ne+(per["n"]+j)*frame
            tangent_error=np.hypot(frame+per["first_x_residual"],frame+J*per["position_z_residual"])
            gram=2*tangent_error+tangent_error**2
            for key,arr in (("position",position),("first_x",bx),("first_z",bz),("second_xx",bxx),("second_xz",bxz),("second_zz",bzz),("relative_Gram_transfer",gram)):
                max_physical[key]=max(max_physical[key],float(np.max(arr)))
        global_source=max(global_source,source);global_raw=max(global_raw,rawrho);global_B=max(global_B,B)
        minimum=min(minimum,row_minimum);maximum=max(maximum,row_maximum)
        profiles.append(dict(depth_cell=iz,z_upper=zhi,finite_raw_residual_peak=rawrho,
            finite_residual_divided_by_initial_weight_peak=source,finite_B=B,
            prototype_C=C,prototype_F=F,reachable_radius_upper_from_trial_M=reach,
            discrete_weight_halfwidth=halfwidth,minimum_prototype_denominator=mm,
            prototype_still_applicable=applicable))
    save(out/"actual-natural-GC-finite-weighted-profiles.json",profiles)
    result=dict(actual_material_evaluations=total,natural_coordinate_cross_form_used=True,
        minimum_finite_reciprocal=minimum,maximum_finite_reciprocal=maximum,
        finite_raw_residual_peak=global_raw,finite_residual_divided_by_initial_weight_peak=global_source,
        finite_B=global_B,trial_reciprocal_envelope=M,final_prototype_weighted_error=F,
        minimum_prototype_denominator=minmargin,prototype_applicable_at_every_sampled_depth=applicable,
        first_prototype_failure=first_failure,
        finite_prototype_physical_bounds=max_physical if applicable else None,
        all_profile_sha256=sha(out/"actual-natural-GC-finite-weighted-profiles.json"),
        finite_samples_are_not_continuous_residual_envelopes=True,
        discrete_reachable_weights_are_not_continuous_interval_maxima=True,
        no_certified_true_GC_distance_or_completion_claimed=True,wall_seconds=time.perf_counter()-began)
    emit("ACTUAL_NATURAL_GC_FINITE_WEIGHTED_PROFILE",**result)
    return result

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("primitive","position"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("The actual frozen new core input changed: "+key)
    parent=json.loads((root/"receipt.json").read_text())
    summary=json.loads((root/"actual-arclength-Gauss-short-core-summary.json").read_text())
    if parent["trigger"]!=cfg["parent_trigger"] or parent["source_blob"]!=cfg["parent_source_blob"] or parent["status"]!="completed":
        raise ArithmeticError("The actual arclength parent changed")
    if summary["new_actual_position_defects"]["actual_new_position_sha256"]!=cfg["position_sha256"]:
        raise ArithmeticError("The actual same-position summary binding changed")
    with np.load(root/cfg["position_member"],allow_pickle=False) as f:
        coeff=f["shared_depth_Fourier_coefficients"].copy();nodes=f["exact_binary_z_nodes"].copy()
        nu=int(f["angular_node_count"])
        if not bool(f["all_original_modes_retained"]) or not bool(f["exact_initial_correction_twojet_is_zero"]):
            raise ArithmeticError("The actual frozen Fourier definition changed")
    if coeff.shape!=(81,3,nu//2+1,3) or nu!=16384 or np.any(coeff[0]!=0):
        raise ArithmeticError("The actual fixed core dimension or entrance changed")
    if np.any(coeff[:,:,(0,-1),:].imag!=0):raise ArithmeticError("The real endpoint convention changed")
    ctx.prec=int(cfg["precision_bits"])
    curve=TrueWaist(root/cfg["primitive_member"],nu)
    w=cfg["directed_point"];iz=w["depth_cell"];tn,td=w["depth_fraction"];un,ud=w["angular_turn_fraction"]
    emit("ACTUAL_NATURAL_GC_DIRECTED_POINT_STARTED",depth_cell=iz,angular_turn_fraction=[un,ud],precision_bits=ctx.prec)
    jets,z=directed_fourier_point(coeff,nodes,iz,tn,td,un,ud)
    base=point_waist(curve,un,ud)
    input_jets=dict(exact_material_address=w,depth=str(z),R=str(curve.R),
        true_waist_jets=[[str(x) for x in row] for row in base],
        correction_jets={str(order):[str(x) for x in row] for order,row in jets.items()})
    save(out/"actual-directed-point-input-jets.json",input_jets)
    emit("ACTUAL_DIRECTED_POINT_INPUT_JETS",**input_jets)
    emit("ACTUAL_PINNED_BALL_RUNTIME",python_flint_version=flint.__version__,
         has_acb_dft=hasattr(acb,"dft"))
    def absolute_lower(v):
        return -v["upper"] if v["upper"]<0 else v["lower"] if v["lower"]>0 else 0.
    try:
        natural=directed_point_defects(jets,base,z,curve.R,False)
        proxy=directed_point_defects(jets,base,z,curve.R,True)
        point=dict(status="enclosed",exact_material_address=w,depth=abar(z),precision_bits=ctx.prec,
            natural_coordinate_cross_form=natural,old_scaled_proxy_coefficients=proxy,
            natural_residual_s_absolute_lower=absolute_lower(natural["residual_s"]),
            old_scaled_proxy_residual_s_absolute_lower=absolute_lower(proxy["residual_s"]),
            all_actual_Fourier_modes_and_binary_coefficients_used=True,
            true_waist_primitive_and_third_jet_remainders_used=True,
            exact_quartic_lambda_is_three_over_twenty_five=True,directed_outward_float_endpoints=True,
            this_is_one_exact_material_point_not_a_full_cell_certificate=True)
    except ArithmeticError as error:
        point=dict(status="unresolved",exact_material_address=w,reason=str(error),
            input_jets_sha256=sha(out/"actual-directed-point-input-jets.json"),
            no_point_immersion_or_GC_certificate_claimed=True)
    save(out/"actual-natural-and-scaled-GC-directed-point.json",point)
    emit("ACTUAL_NATURAL_GC_DIRECTED_POINT_RESULT",**point)
    finite=(dict(not_repeated_here=True,original_finite_weighted_run=cfg["finite_weighted_run"])
            if cfg.get("only_directed_point") else finite_weighted_profile(coeff,nodes,cfg,root,out))
    result=dict(status="completed" if point["status"]=="enclosed" else "finite_profile_completed_with_unresolved_directed_point",actual_frozen_position_sha256=cfg["position_sha256"],
        directed_point=point,finite_weighted_profile=finite,
        directed_point_sha256=sha(out/"actual-natural-and-scaled-GC-directed-point.json"),
        no_PDE_evolution_or_saved_position_coefficients_changed=True,
        no_full_cell_GC_error_certificate_or_completion_claimed=True,
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-natural-GC-directed-point-and-finite-weighted-profile-summary.json",result)
    emit("ACTUAL_NATURAL_GC_WEIGHTED_VALIDATION_RESULT",**result)

if __name__=="__main__":main()
