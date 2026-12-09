"""Tighten the frozen terminal ring with exact Fourier depth moments.
The paid DFT and true-waist Taylor coefficients are restored unchanged.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,acb,ctx
from directed_waist_primitives import binary
from direct_core_certificate import TrueWaist,upper
from directed_core_ring import ac
from common_variable_core import I,T,Q,IND,INDEX,ai,sha,save,emit,prepare_depth_derivatives,correction_models,actual_waist_models,prices

def differentiated_absolute_moments(coeff,nodes,iz,original,out):
    """For each true depth derivative net, sum its full Fourier modulus moments."""
    began=time.perf_counter();h=binary(nodes[iz+1])-binary(nodes[iz])
    K=coeff.shape[2]-1;maximum_power=original.shape[1]-1
    # Only the previously missing orders one and two are newly computed.
    # The paid order-zero moments are copied exactly.
    values=np.zeros((3,6,maximum_power+1,3));values[0]=original
    sums={oz:[[[arb(0) for _ in range(3)] for p in range(maximum_power+1)] for j in range(6-oz)]
          for oz in (1,2)}
    for m in range(K+1):
        weights=[m**p for p in range(maximum_power+1)]
        factor=1 if m in (0,K) else 2
        for k in range(3):
            a,da,dda,b,db,ddb=[ac(coeff[side,o,m,k]) for side in (iz,iz+1) for o in range(3)]
            row=[a,a+h*da/5,a+2*h*da/5+h*h*dda/20,
                 b-2*h*db/5+h*h*ddb/20,b-h*db/5,b]
            for oz in (1,2):
                row=[(row[j+1]-row[j])*(6-oz)/h for j in range(len(row)-1)]
                for j,v in enumerate(row):
                    magnitude=factor*abs(v)
                    for p,w in enumerate(weights):sums[oz][j][p][k]+=magnitude*w
        if (m+1)%2048==0:
            emit("ACTUAL_EXACT_DEPTH_MOMENT_PROGRESS",retained_modes=m+1,total_modes=K+1,seconds=time.perf_counter()-began)
    for oz in (1,2):
        for j in range(6-oz):
            for p in range(maximum_power+1):
                for k in range(3):values[oz,j,p,k]=upper(sums[oz][j][p][k])
    if not np.all(np.isfinite(values)) or np.any(values<0):raise ArithmeticError("An invalid exact depth-moment upper bound")
    np.savez_compressed(out/"actual-exact-differentiated-Fourier-absolute-moments.npz",
        upper=values,depth_cell=np.asarray(iz),maximum_angular_power=np.asarray(maximum_power),
        exact_binary_depth_nodes=nodes[iz:iz+2],all_original_frequency_slots=np.asarray(K+1),
        original_zero_depth_order_reused=np.asarray(True))
    return values

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    for key in ("primitive","position","waist_Taylor","Fourier_cache"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("Actual retained input mismatch: "+key)
    position_receipt=json.loads((root/"position_parent/receipt.json").read_text())
    if position_receipt["trigger"]!=cfg["position_parent_trigger"] or position_receipt["source_blob"]!=cfg["position_parent_source_blob"] or position_receipt["status"]!="completed":
        raise ArithmeticError("The frozen-position producer changed")
    parent=json.loads((root/"directed_parent/actual-common-variable-terminal-ring-summary.json").read_text())
    receipt=json.loads((root/"directed_parent/receipt.json").read_text())
    if receipt["trigger"]!=cfg["await_actual_parent"]["trigger"] or receipt["source_blob"]!=cfg["await_actual_parent"]["source_blob"] or receipt["status"]!="completed":
        raise ArithmeticError("The actual waist producer changed")
    if parent["actual_position_sha256"]!=cfg["position_sha256"] or parent["true_waist_Taylor_sha256"]!=cfg["waist_Taylor_sha256"]:
        raise ArithmeticError("The actual waist/object binding changed")
    prior=json.loads((root/"fourier_parent/actual-complete-depth-ring-summary.json").read_text())
    prior_receipt=json.loads((root/"fourier_parent/receipt.json").read_text())
    if prior_receipt["trigger"]!=cfg["Fourier_parent_trigger"] or prior_receipt["source_blob"]!=cfg["Fourier_parent_source_blob"] or prior_receipt["status"]!="completed":
        raise ArithmeticError("The actual Fourier producer changed")
    if prior["exact_position_sha256"]!=cfg["position_sha256"] or prior["Fourier_Taylor_cache_sha256"]!=cfg["Fourier_cache_sha256"]:
        raise ArithmeticError("The actual Fourier/object binding changed")
    with np.load(root/cfg["position_member"],allow_pickle=False) as data:
        coeff=data["shared_depth_Fourier_coefficients"].copy();nodes=data["exact_binary_z_nodes"].copy()
        if coeff.shape!=(81,3,8193,3) or np.any(coeff[0]!=0) or nodes[0]!=0:raise ArithmeticError("Frozen position changed")
        if not bool(data["all_original_modes_retained"]) or not bool(data["exact_initial_correction_twojet_is_zero"]):raise ArithmeticError("Frozen Fourier convention changed")
        if np.any(coeff[:,:,(0,-1),:].imag!=0):raise ArithmeticError("Real endpoint convention changed")
    with np.load(root/cfg["Fourier_cache_member"],allow_pickle=False) as data:
        low=data["low"].copy();high=data["high"].copy();original=data["global_absolute_derivative_upper"].copy()
        N=int(data["angular_cells"]);iz=int(data["depth_cell"]);cached_nodes=data["exact_binary_depth_nodes"]
        if iz!=79 or N!=16384 or low.shape!=(6,8,3,N) or not np.array_equal(cached_nodes,nodes[iz:iz+2]):raise ArithmeticError("Paid Fourier cache layout changed")
    with np.load(root/cfg["waist_Taylor_member"],allow_pickle=False) as data:
        wlo=data["low"].copy();whi=data["high"].copy();wrem=data["remainder"].copy()
        if int(data["angular_cells"])!=N or int(data["total_degree"])!=Q or wlo.shape!=(4,3,Q+1,N):raise ArithmeticError("Paid waist Taylor cache changed")
    curve=TrueWaist(root/cfg["primitive_member"],N);h=binary(nodes[iz+1])-binary(nodes[iz])
    emit("ACTUAL_EXACT_DEPTH_MOMENT_CORE_BEGIN",position=cfg["position_sha256"],depth_cell=iz,
        paid_Fourier_cache=cfg["Fourier_cache_sha256"],paid_waist_Taylor=cfg["waist_Taylor_sha256"],
        new_moment_depth_orders=[1,2],no_old_DFT_or_PDE_repeated=True)
    moments=differentiated_absolute_moments(coeff,nodes,iz,original,out)
    nets=prepare_depth_derivatives(low,high,h)
    nz=int(cfg["depth_subdivisions"]);batch=int(cfg["angular_batch"]);done=np.zeros((nz,N),dtype=bool)
    arrays={};failures=[];profiles=[];max_tails={};budget=False
    for sz in range(nz):
        for left in range(0,N,batch):
            if time.perf_counter()-began>cfg["seconds_budget"]:budget=True;break
            right=min(left+batch,N);sl=slice(left,right)
            models,tails=correction_models(nets,original,h,curve.R,N,nz,sz,sl,depth_moments=moments)
            for key,value in tails.items():max_tails[key]=max(max_tails.get(key,0.),value)
            base=actual_waist_models(wlo,whi,wrem,sl)
            zc=[I(0) for _ in IND];zc[0]=ai(binary(nodes[iz])+h*arb(2*sz+1)/(2*nz));zc[INDEX[(0,1)]]=ai(h/(2*nz))
            try:
                values=prices(models,base,T.poly(zc),curve.R)
                if any(not np.all(np.isfinite(v)) for v in values.values()):raise ArithmeticError("Nonfinite exact-depth-moment enclosure")
                for key,value in values.items():
                    if key not in arrays:arrays[key]=np.full((nz,N),np.nan)
                    arrays[key][sz,sl]=value
                done[sz,sl]=True
            except ArithmeticError as error:
                failures.append(dict(depth_subcell=sz,angular_start=left,angular_stop=right,reason=str(error)))
            if right%2048==0:
                valid=done[sz,:right];mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
                bounds={key:float(np.min(v[sz,:right][valid]) if key in mini else np.max(v[sz,:right][valid])) for key,v in arrays.items()} if np.any(valid) else {}
                emit("ACTUAL_EXACT_DEPTH_MOMENT_CORE_PROGRESS",depth_subcell=sz,angular_completed=right,
                    proved_rectangles=int(np.sum(done)),unresolved_batches=len(failures),bounds=bounds,seconds=time.perf_counter()-began)
        if budget:break
        valid=done[sz];mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
        profile={key:float(np.min(v[sz][valid]) if key in mini else np.max(v[sz][valid])) for key,v in arrays.items()} if np.any(valid) else {}
        profile.update(depth_subcell=sz,proved_angles=int(np.sum(valid)),complete=bool(np.all(valid)))
        profiles.append(profile);emit("ACTUAL_EXACT_DEPTH_MOMENT_CORE_SUBRING",**profile)
    np.savez_compressed(out/"actual-exact-depth-moment-terminal-ring-bounds.npz",
        **arrays,proved_mask=done,exact_binary_depth_nodes=nodes[iz:iz+2],angular_cells=np.asarray(N),
        depth_subdivisions=np.asarray(nz),total_degree=np.asarray(Q))
    save(out/"actual-exact-depth-moment-terminal-ring-profiles.json",profiles)
    save(out/"actual-exact-depth-moment-terminal-ring-unresolved.json",failures)
    mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
    extrema={key:float(np.min(v[done]) if key in mini else np.max(v[done])) for key,v in arrays.items()} if np.any(done) else {}
    result=dict(status="complete_continuous_bounds" if np.all(done) else "unfinished",
        actual_position_sha256=cfg["position_sha256"],depth_cell=iz,angular_cells=N,depth_subdivisions=nz,
        proved_rectangles=int(np.sum(done)),unproved_rectangles=int(np.sum(~done)),unresolved_batches=failures,
        budget_stop=budget,extrema=extrema,maximum_input_Taylor_remainders=max_tails,
        exact_Fourier_depth_differences_precede_absolute_values=True,
        no_old_DFT_waist_Taylor_PDE_or_point_profile_repeated=True,
        no_full_core_true_GC_error_or_closed_flex_claimed=True,
        exact_depth_moments_sha256=sha(out/"actual-exact-differentiated-Fourier-absolute-moments.npz"),
        bounds_sha256=sha(out/"actual-exact-depth-moment-terminal-ring-bounds.npz"),
        profile_sha256=sha(out/"actual-exact-depth-moment-terminal-ring-profiles.json"),
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-exact-depth-moment-terminal-ring-summary.json",result)
    emit("ACTUAL_EXACT_DEPTH_MOMENT_CORE_RESULT",**result)

if __name__=="__main__":main()
