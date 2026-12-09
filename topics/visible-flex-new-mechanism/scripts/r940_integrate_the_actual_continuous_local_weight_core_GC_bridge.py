"""Integrate the already proved local-weight GC bridge over actual full-cell bounds.
This never fills an unproved rectangle with a sample or a neighboring bound.
"""
import json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from directed_waist_primitives import binary
from direct_core_certificate import TrueWaist,upper,lower
from directed_core_ring import I,ai,sha,save,emit

MIN_KEYS=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
REQUIRED=("weighted_source","B","minimum_reciprocal","maximum_reciprocal","p_lower",
          "k_abs","m_abs","n_abs","frame","first_x","position_z","second_xx","second_xz","second_zz",
          "relative_Gram","kappa_lower","kappa_upper","determinant_lower")

def magnitude_norm(a,b):
    v=a.square()+b.square()
    return I(np.maximum(0,v.lo),v.hi).sqrt()

def periodic_maximum(values,radius):
    if 2*radius+1>=len(values):return np.full_like(values,np.max(values))
    result=values.copy()
    for shift in range(1,radius+1):
        result=np.maximum(result,np.roll(values,shift))
        result=np.maximum(result,np.roll(values,-shift))
    return result

def load_cell(root,entry,position):
    summary=json.loads((root/entry["summary_member"]).read_text())
    if summary["actual_position_sha256"]!=position:raise ArithmeticError("A cell belongs to another position")
    if summary["depth_cell"]!=entry["depth_cell"] or summary["unproved_rectangles"]!=0 or summary.get("unresolved_batches"):
        raise ArithmeticError("A cell is not completely certified")
    if summary["status"] not in ("complete_continuous_bounds","complete_continuous_entrance_bounds"):raise ArithmeticError("Unfinished cell")
    path=root/entry["bounds_member"]
    if sha(path)!=summary["bounds_sha256"]:raise ArithmeticError("Actual bound bytes changed")
    with np.load(path,allow_pickle=False) as data:
        N=int(data["angular_cells"]);nz=int(data["depth_subdivisions"]);nodes=data["exact_binary_depth_nodes"].copy()
        if N!=16384 or not np.all(data["proved_mask"]) or data["proved_mask"].shape!=(nz,N):raise ArithmeticError("Uncovered material rectangle")
        arrays={key:data[key].copy() for key in REQUIRED}
        if any(v.shape!=(nz,N) or not np.all(np.isfinite(v)) for v in arrays.values()):raise ArithmeticError("Invalid directed array")
        if entry["depth_cell"]==0 and not bool(data["exact_entrance_twojet_is_zero"]):raise ArithmeticError("The entrance trace is not exact")
    if summary["proved_rectangles"]!=N*nz:raise ArithmeticError("Coverage count mismatch")
    if np.any(arrays["minimum_reciprocal"]<=0) or np.any(arrays["p_lower"]<=0) or np.any(arrays["determinant_lower"]<=0):
        raise ArithmeticError("A positive whole-cell gate is unproved")
    return arrays,nodes,summary

def integrate(cfg,root,out):
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    if sha(root/cfg["primitive_member"])!=cfg["primitive_sha256"]:raise ArithmeticError("True waist changed")
    entries=sorted(cfg["actual_complete_cells"],key=lambda e:e["depth_cell"])
    if [e["depth_cell"] for e in entries]!=list(range(80)):raise ArithmeticError("The exact eighty-cell cover is incomplete")
    first,first_nodes,first_summary=load_cell(root,entries[0],cfg["position_sha256"])
    if first_nodes[0]!=0 or not first_summary["exact_z_cubed_factorization_without_position_change"]:
        raise ArithmeticError("The actual zero-depth factorization is missing")
    N=16384;curve=TrueWaist(root/cfg["primitive_member"],N)
    kappalow=np.min(first["kappa_lower"],axis=0)
    if np.any(kappalow<=0):raise ArithmeticError("The continuous initial weight is not positive")
    W0upper=(I(1)/I(kappalow).square()).hi
    # These are whole angular-cell bounds, not samples at the centers.
    kappamin=binary(float(np.min(kappalow)))
    M0=1/kappamin;lam=arb(3)/25;M=arb(cfg["comparison_M"])
    F=arb(0);frame=np.zeros(N);position=np.zeros(N);previous_end=0.
    profiles=[];maxima={};coverage=0;gate_failure=None
    initial_weight_sha=sha(root/entries[0]["bounds_member"])
    for entry in entries:
        arrays,nodes,summary=load_cell(root,entry,cfg["position_sha256"])
        if nodes[0]!=previous_end or not nodes[1]>nodes[0]:raise ArithmeticError("The binary depth cells do not join exactly")
        previous_end=float(nodes[1]);nz=arrays["weighted_source"].shape[0]
        if np.any(arrays["maximum_reciprocal"]>float(cfg["comparison_M"])):raise ArithmeticError("The chosen M does not bound the actual trial pair")
        left=binary(float(nodes[0]));h=(binary(float(nodes[1]))-left)/nz
        for sz in range(nz):
            za=left+h*sz;zb=left+h*(sz+1)
            J2=1+lam**2*zb**4/6;JU=upper(J2.sqrt());jU=upper(lam**2*zb**3/3)
            eta=1-M0**2*lam**4*zb**6/9
            if not lower(eta)>0 or not upper(M0*J2.sqrt()/eta.sqrt())<float(cfg["comparison_M"]):
                raise ArithmeticError("The exact-solution continuation bound does not fit M")
            B=binary(float(np.max(arrays["B"][sz])));S=binary(float(np.max(arrays["weighted_source"][sz])))
            # a<=lambda*z and beta<=lambda^2*z^3/3 are continuous bounds.
            C=lam*zb*B+(lam**2*zb**3/3)*(1+3*(lam*zb)**2*M**2)
            F=(F+S*h)*(C*h).exp()
            FU=upper(F)
            # chi(z)<=M*lambda*z^2/2, and P is the same true waist period.
            ratio=M*lam*zb**2*N/(2*curve.period)
            radius=int(math.ceil(upper(ratio)))+1
            weight=periodic_maximum(W0upper,radius)
            error=I(weight)*I(FU);p=I(arrays["p_lower"][sz]);gap=p-error
            if np.any(gap.lo<=0):
                gate_failure=dict(depth_cell=entry["depth_cell"],depth_subcell=sz,
                    nonpositive_local_denominators=int(np.sum(gap.lo<=0)),weighted_error_upper=FU,
                    minimum_denominator_lower=float(np.min(gap.lo)))
                break
            Ke=error/(p*gap);Me=I(upper(lam*zb))*error/gap;Ne=2*I(upper(lam*zb)).square()*error
            rate=I(2).sqrt()*magnitude_norm(Me,Ne)+I(arrays["frame"][sz])
            frame=(I(frame)+ai(h)*rate).hi
            position=(I(position)+ai(h)*(I(frame)+I(arrays["position_z"][sz]))).hi
            dx=(I(JU)*I(frame)+I(arrays["first_x"][sz])).hi
            dz=(I(frame)+I(arrays["position_z"][sz])).hi
            dxx=(I(arrays["second_xx"][sz])+I(upper(J2))*Ke+
                (I(upper(J2))*I(arrays["k_abs"][sz])+I(JU)*I(jU))*I(frame)).hi
            dxz=(I(arrays["second_xz"][sz])+Me+(I(jU)+I(arrays["m_abs"][sz]))*I(frame)).hi
            dzz=(I(arrays["second_zz"][sz])+Ne+(I(arrays["n_abs"][sz])+I(jU))*I(frame)).hi
            tangent1=I(frame)+I(arrays["first_x"][sz])
            tangent2=I(frame)+I(JU)*I(arrays["position_z"][sz])
            theta=magnitude_norm(tangent1,tangent2)
            relative=(2*theta+theta.square()).hi
            values=dict(position=position,first_x=dx,first_z=dz,second_xx=dxx,second_xz=dxz,second_zz=dzz,
                orthonormal_frame=frame,relative_Gram_transfer=relative,
                k_difference=Ke.hi,m_difference=Me.hi,n_difference=Ne.hi)
            bounds={key:float(np.max(v)) for key,v in values.items()}
            for key,value in bounds.items():maxima[key]=max(maxima.get(key,0.),value)
            profile=dict(depth_cell=entry["depth_cell"],depth_subcell=sz,
                lower=lower(za),upper=upper(zb),B=upper(B),weighted_source=upper(S),C=upper(C),
                weighted_error_upper=FU,reachable_cell_radius=radius,
                minimum_local_denominator_lower=float(np.min(gap.lo)),
                maximum_local_weight_upper=float(np.max(weight)),bounds=bounds)
            profiles.append(profile);coverage+=N
        if gate_failure:break
        emit("ACTUAL_CONTINUOUS_GC_BRIDGE_DEPTH",depth_cell=entry["depth_cell"],
            completed_depth_slabs=len(profiles),weighted_error_upper=upper(F),maxima=maxima)
    if gate_failure is None and previous_end!=cfg["expected_terminal_depth"]:raise ArithmeticError("The intended actual terminal depth changed")
    save(out/"actual-continuous-core-weighted-GC-bridge-profiles.json",profiles)
    np.savez_compressed(out/"actual-continuous-core-weighted-GC-endpoint-envelopes.npz",
        frame=frame,position=position,initial_weight_upper=W0upper,angular_cells=np.asarray(N))
    RU=upper(curve.R)
    angular_maxima=dict(maxima)
    for old,new,power in (("first_x","first_u",1),("second_xx","second_uu",2),("second_xz","second_uz",1)):
        if old in maxima:angular_maxima[new]=float((I(maxima[old])*I(RU)**power).hi)
    result=dict(status="complete_continuous_weighted_error_bridge" if gate_failure is None and len(profiles)==cfg["expected_depth_slabs"] else "unfinished",
        actual_position_sha256=cfg["position_sha256"],actual_waist_sha256=cfg["primitive_sha256"],
        initial_weight_bounds_sha256=initial_weight_sha,
        completed_depth_slabs=len(profiles),covered_material_rectangles=coverage,
        last_loaded_cell_upper=previous_end,certified_depth_upper=profiles[-1]["upper"] if profiles else 0.,
        weighted_error_upper=upper(F),maxima=maxima,original_angular_coordinate_bounds=angular_maxima,
        source_is_directly_certified_kappa_squared_times_rho=True,
        weight_upper_is_only_used_to_restore_local_error_not_to_divide_the_source=True,
        primary_derivative_coordinate="true physical waist arclength x",
        gate_failure=gate_failure,comparison_M=cfg["comparison_M"],
        initial_weight_is_whole_cell_curvature_inverse_square=True,
        reachable_circle_neighborhood_included=True,exact_entrance_error_zero=True,
        skew_frame_propagation_without_artificial_exponential=True,
        every_second_derivative_comes_from_the_actual_GC_and_frame_identities=True,
        no_finite_sample_promoted_to_a_continuous_bound=True,
        no_changed_position_or_PDE_rerun=True,no_closed_cap_tube_all_time_common_metric_or_completion_claimed=True,
        profile_sha256=sha(out/"actual-continuous-core-weighted-GC-bridge-profiles.json"),
        endpoint_envelopes_sha256=sha(out/"actual-continuous-core-weighted-GC-endpoint-envelopes.npz"),
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-continuous-core-weighted-GC-bridge-summary.json",result)
    emit("ACTUAL_CONTINUOUS_GC_BRIDGE_RESULT",**result)
    return result

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    integrate(cfg,root,out)

if __name__=="__main__":main()
