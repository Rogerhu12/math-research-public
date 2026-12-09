"""New radial Codazzi-flux diagnostics of the one actually returned joint target.
The whole radial tensor and true D/r pair are restored together. Sampled
total variation remains a numerical diagnostic, never a directed upper bound.
No world proposal, full material-bank price or old PDE is repeated.
"""
import json,sys,time,hashlib
from pathlib import Path
import numpy as np
from actual_pole_path_restore import restore_same_pair
from free_complete_radial_comparison import curvature

def target_values(target,radii):
    r=np.asarray(radii,float);s=r*r;G=target.radial_jets(s)
    a=G[0,:,0,0];b=G[0,:,0,1];c=G[0,:,1,1]
    det=a*c-b*b
    if np.min(c)<=0 or np.min(det)<=0:raise ArithmeticError("The same full radial tensor lost positivity")
    C=r*np.sqrt(c);Ws=c+s*G[1,:,1,1]
    # The saved construction's outer cylindrical radial interval is exact.
    flat=s>=max(float(target.cutoff),float(target.base.density.sf))
    Ws[flat]=0.
    Cp=-Ws/np.sqrt(det)
    Cr=Ws/np.sqrt(c)
    K=curvature(s,G)
    return C,Cp,Cr,K,np.sqrt(det/c)

def variation_from_samples(value):
    increments=np.abs(np.diff(value));prefix=np.r_[0.,np.cumsum(increments)]
    return prefix,float(prefix[-1])-prefix

def one_grid(target,radius,count):
    breaks=np.r_[np.sqrt(np.clip(np.unique(target.knots),0,1)),
        np.sqrt(np.clip(np.unique(target.base.density.model.knots),0,1)),
        np.sqrt(float(target.base.density.sf)),np.sqrt(float(target.cutoff))]
    rr=np.unique(np.r_[np.linspace(0,1,count),breaks])
    C,Cp,Cr,K,Er=target_values(target,rr)
    tvp,tvw=variation_from_samples(C)
    B=(C*C/radius-radius*Cp*Cp)/2
    bvp,bvw=variation_from_samples(B)
    R=float(C[-1])
    estimates=np.stack((radius*radius*C*K-radius-tvw,
        radius*radius*C*K-tvp,
        radius*C*C*K-R-bvw,
        radius*C*C*K-bvp),axis=1)
    witnesses=[]
    for col,name in enumerate(("waist_Q","polar_Q","waist_Y","polar_Y")):
        i=int(np.argmax(estimates[:,col]))
        witnesses.append(dict(kind=name,comparison_radius=float(rr[i]),C=float(C[i]),
            derivative_in_inward_meridian_length=float(Cp[i]),K=float(K[i]),
            sampled_variation_excess_estimate=float(estimates[i,col]),
            C_variation_from_pole=float(tvp[i]),C_variation_from_waist=float(tvw[i]),
            B_variation_from_pole=float(bvp[i]),B_variation_from_waist=float(bvw[i])))
    report=dict(uniform_radial_count=count,actual_radial_count=len(rr),
        actual_radius=radius,waist_rotational_radius=R,
        pole_inward_radius_derivative=float(Cp[0]),waist_inward_radius_derivative=float(Cp[-1]),
        sampled_C_total_variation=float(tvp[-1]),sampled_B_total_variation=float(bvp[-1]),
        sampled_K_min=float(np.min(K)),sampled_K_max=float(np.max(K)),
        sampled_minimum_one_plus_radius_squared_K=float(np.min(1+radius*radius*K)),
        sampled_meridian_length=float(np.trapezoid(Er,rr)),
        four_new_flux_diagnostics=witnesses,
        no_sampled_total_variation_claimed_as_a_directed_upper_bound=True)
    return report,dict(comparison_radius=rr,C=C,C_inward_derivative=Cp,C_radius_derivative=Cr,
        K=K,radial_meridian_speed=Er,C_variation_from_pole=tvp,C_variation_from_waist=tvw,
        B=B,B_variation_from_pole=bvp,B_variation_from_waist=bvw,flux_excess_estimates=estimates)

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);began=time.perf_counter()
    actual=restore_same_pair(cfgpath,root,out);cfg=actual["cfg"]
    reports=[];last=None
    for count in cfg["flux_radial_point_counts"]:
        report,last=one_grid(actual["target"],actual["r"],int(count));reports.append(report)
        print("ACTUAL_RETURNED_TARGET_NEW_RADIAL_FLUX_GRID",json.dumps(report),flush=True)
    path=out/"actual-returned-complete-radial-target-and-four-flux-profiles.npz"
    np.savez_compressed(path,**last,actual_metric_parameter=actual["target"].parameter)
    with path.open("rb") as f:digest=hashlib.file_digest(f,"sha256").hexdigest()
    result=dict(status="new_whole_radial_flux_diagnostic_complete",
        actual_world_sha256=cfg["continued_world_sha256"],actual_comparison_sha256=cfg["comparison_bundle_sha256"],
        actual_joint_state_sha256=str(actual["parent"]["actual_joint_state_sha256"]),
        actual_normal_radius=actual["r"],actual_diameter_bound=actual["D"],actual_comparison_layers=len(actual["extra"]),
        actual_parent_run=cfg["await_actual_parent"]["run"],radial_grid_reports=reports,
        profile_sha256=digest,profile_bytes=path.stat().st_size,
        mathematical_quantities="C=rho*sqrt(H_theta_theta), C_ell=-(c+s*c_s)/sqrt(det H); Q=C*mean k_theta, Y=C*Q, B=(C^2/r-r*C_ell^2)/2.",
        necessary_exact_limits="On positive-K latitudes r^2*C*K <= r+TV_waist(C), r^2*C*K <= TV_pole(C), r*C^2*K <= R+TV_waist(B), r*C^2*K <= TV_pole(B).",
        status_scope="Only numerical diagnostics of the actual returned radial tensor. A directed total-variation upper bound is still required before excluding this target. The physical model and the target may both change during search.",
        no_old_world_optimization_or_complete_material_grid_or_PDE_repeated=True,
        wall_seconds=time.perf_counter()-began)
    (out/"actual-returned-whole-radial-target-flux-summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ACTUAL_RETURNED_TARGET_NEW_RADIAL_FLUX_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":main()
