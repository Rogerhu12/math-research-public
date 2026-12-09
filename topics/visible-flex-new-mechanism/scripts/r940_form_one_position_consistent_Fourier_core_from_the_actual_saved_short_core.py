"""Use one saved position primitive for every angular derivative.

No Cauchy evolution is repeated. The new object is a periodic Fourier
position correction with shared quintic depth jets at the saved nodes.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft
from fixed_material_gc_defects import blend,bernstein,MidpointPrimitive,point_defects

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def save(path,v):Path(path).write_text(json.dumps(v,indent=2,allow_nan=False)+"\n")
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    if sha(root/cfg["primitive_member"])!=cfg["primitive_sha256"]:
        raise ArithmeticError("The true unchanged closed waist changed")
    receipt=json.loads((root/"receipt.json").read_text())
    previous=json.loads((root/"actual-new-direct-deviation-short-core-summary.json").read_text())
    if (receipt["source_blob"]!=cfg["original_source_blob"] or receipt["trigger"]!=cfg["original_trigger"]
        or receipt["config_sha256"]!=cfg["original_config_sha256"] or receipt["status"]!="completed"):
        raise ArithmeticError("The actual new short-core parent changed")
    if previous["evolution"]["actual_new_shared_sha256"]!=cfg["original_shared_sha256"]:
        raise ArithmeticError("The exact actual parent result changed")
    path=root/cfg["direct_data_member"]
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
            emit("ACTUAL_POSITION_CONSISTENT_CORE_PROGRESS",depth_cells=iz+1,material_points=total,
                maximum_GC_residual=max(maximum["residual_r"],maximum["residual_s"]),
                maximum_frame_residual=maximum["frame_residual"],maximum_zz_defect=maximum["second_zz_residual"])
    save(out/"actual-position-consistent-core-complete-finite-defect-profiles.json",profiles)
    save(out/"actual-position-consistent-core-worst-defect-material-addresses.json",witnesses)
    oldw=json.loads((root/"actual-new-short-core-each-worst-defect-material-address.json").read_text())
    def short(w):
        return {key:{k:v for k,v in w[key].items() if k!="all_quantities"}
                for key in ("residual_r","residual_s","frame_residual","second_zz_residual")}
    ratios={key:maximum[key]/previous["new_actual_defects"]["finite_maxima"][key] for key in keys
            if previous["new_actual_defects"]["finite_maxima"][key]>0}
    result=dict(status="completed",actual_new_position_member=target.name,actual_new_position_sha256=sha(target),
        original_direct_six_jets_sha256=sha(path),all_original_Fourier_modes_retained=True,
        all_angular_derivatives_from_the_same_actual_position=True,
        exact_shared_depth_C2_and_exact_angular_periodicity_by_definition=True,
        exact_initial_correction_twojet_is_zero=True,actual_material_evaluations=total,
        angular_nodes=nu,depth_intervals=nz,minimum_measured_reciprocal=minimum,maximum_measured_reciprocal=maxvalue,
        finite_maxima=maximum,new_to_previous_finite_peak_ratios=ratios,
        actual_new_worst_addresses=short(witnesses),previous_polynomial_worst_addresses=short(oldw),
        maximum_normalized_singular_cancellation_audit=auditmax,
        finite_profiles_sha256=sha(out/"actual-position-consistent-core-complete-finite-defect-profiles.json"),
        worst_addresses_sha256=sha(out/"actual-position-consistent-core-worst-defect-material-addresses.json"),
        no_Cauchy_evolution_or_previous_point_defect_calculation_repeated=True,
        no_continuous_residual_or_exact_GC_distance_certificate_claimed=True,
        old_Gram_certificate_does_not_automatically_transfer_to_this_new_object=True,
        no_outer_world_changed=True,no_completion_claimed=True,wall_seconds=time.perf_counter()-began)
    save(out/"actual-position-consistent-Fourier-core-summary.json",result)
    emit("ACTUAL_POSITION_CONSISTENT_FOURIER_CORE_RESULT",**result)

if __name__=="__main__":main()
