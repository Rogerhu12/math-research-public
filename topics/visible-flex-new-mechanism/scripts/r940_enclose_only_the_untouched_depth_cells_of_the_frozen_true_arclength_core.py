"""Enclose only untouched depth cells of the same actual frozen Fourier core."""
import json,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from directed_waist_primitives import binary
from direct_core_certificate import TrueWaist
from directed_core_ring import fft_controls
from exact_depth_moments import differentiated_absolute_moments
from common_variable_core import I,T,Q,IND,INDEX,ai,sha,save,emit,prepare_depth_derivatives,correction_models,actual_waist_models,prices

MINIMUM_KEYS=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")

def enclose_new_cell(coeff,nodes,iz,curve,wlo,whi,wrem,cfg,out,started):
    out.mkdir(exist_ok=True);cell_started=time.perf_counter();N=16384
    emit("ACTUAL_NEW_CORE_CELL_BEGIN",depth_cell=iz,position=cfg["position_sha256"])
    low,high,original,h=fft_controls(coeff,nodes,iz,N,4,out)
    moments=differentiated_absolute_moments(coeff,nodes,iz,original,out)
    nets=prepare_depth_derivatives(low,high,h)
    nz=int(cfg["depth_subdivisions"]);batch=int(cfg["angular_batch"]);done=np.zeros((nz,N),dtype=bool)
    arrays={};failures=[];profiles=[];tails_all={};budget=False
    for sz in range(nz):
        for left in range(0,N,batch):
            if time.perf_counter()-started>cfg["seconds_budget"]:budget=True;break
            right=min(left+batch,N);sl=slice(left,right)
            models,tails=correction_models(nets,original,h,curve.R,N,nz,sz,sl,depth_moments=moments)
            for key,value in tails.items():tails_all[key]=max(tails_all.get(key,0.),value)
            base=actual_waist_models(wlo,whi,wrem,sl)
            zc=[I(0) for _ in IND];zc[0]=ai(binary(nodes[iz])+h*arb(2*sz+1)/(2*nz));zc[INDEX[(0,1)]]=ai(h/(2*nz))
            try:
                values=prices(models,base,T.poly(zc),curve.R)
                if any(not np.all(np.isfinite(v)) for v in values.values()):raise ArithmeticError("Nonfinite new-cell enclosure")
                for key,value in values.items():
                    if key not in arrays:arrays[key]=np.full((nz,N),np.nan)
                    arrays[key][sz,sl]=value
                done[sz,sl]=True
            except ArithmeticError as error:
                failures.append(dict(depth_subcell=sz,angular_start=left,angular_stop=right,reason=str(error)))
        if budget:break
        valid=done[sz]
        profile={key:float(np.min(v[sz][valid]) if key in MINIMUM_KEYS else np.max(v[sz][valid])) for key,v in arrays.items()} if np.any(valid) else {}
        profile.update(depth_subcell=sz,proved_angles=int(np.sum(valid)),complete=bool(np.all(valid)))
        profiles.append(profile);emit("ACTUAL_NEW_CORE_CELL_SUBRING",depth_cell=iz,**profile)
    np.savez_compressed(out/"actual-continuous-core-cell-bounds.npz",
        **arrays,proved_mask=done,exact_binary_depth_nodes=nodes[iz:iz+2],angular_cells=np.asarray(N),
        depth_cell=np.asarray(iz),depth_subdivisions=np.asarray(nz),total_degree=np.asarray(Q))
    save(out/"actual-continuous-core-cell-profiles.json",profiles)
    save(out/"actual-continuous-core-cell-unresolved.json",failures)
    extrema={key:float(np.min(v[done]) if key in MINIMUM_KEYS else np.max(v[done])) for key,v in arrays.items()} if np.any(done) else {}
    result=dict(status="complete_continuous_bounds" if np.all(done) else "unfinished",
        actual_position_sha256=cfg["position_sha256"],depth_cell=iz,
        exact_binary_depth_interval=[float(nodes[iz]),float(nodes[iz+1])],angular_cells=N,depth_subdivisions=nz,
        proved_rectangles=int(np.sum(done)),unproved_rectangles=int(np.sum(~done)),unresolved_batches=failures,
        budget_stop=budget,extrema=extrema,maximum_input_Taylor_remainders=tails_all,
        original_mode_slots=8193,exact_Fourier_depth_differences_precede_absolute_values=True,
        this_depth_cell_not_previously_certified=True,no_old_PDE_DFT_or_finite_profile_repeated=True,
        Fourier_cache_sha256=sha(out/"actual-certified-angular-Fourier-Taylor-controls.npz"),
        exact_depth_moments_sha256=sha(out/"actual-exact-differentiated-Fourier-absolute-moments.npz"),
        bounds_sha256=sha(out/"actual-continuous-core-cell-bounds.npz"),
        profile_sha256=sha(out/"actual-continuous-core-cell-profiles.json"),
        wall_seconds=time.perf_counter()-cell_started)
    save(out/"actual-continuous-core-cell-summary.json",result);emit("ACTUAL_NEW_CORE_CELL_RESULT",**result)
    return result

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    depths=cfg["depth_cells"]
    if not depths or sorted(set(depths))!=depths or any(not 1<=i<=78 for i in depths):raise ArithmeticError("Only untouched depth cells 1 through 78 are permitted")
    if cfg["total_Taylor_degree"]!=Q:raise ArithmeticError("Taylor degree changed")
    for key in ("primitive","position","waist_Taylor"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("Actual retained input mismatch: "+key)
    pr=json.loads((root/"position_parent/receipt.json").read_text())
    if pr["trigger"]!=cfg["position_parent_trigger"] or pr["source_blob"]!=cfg["position_parent_source_blob"] or pr["status"]!="completed":raise ArithmeticError("Frozen-position producer changed")
    parent=json.loads((root/"directed_parent/actual-common-variable-terminal-ring-summary.json").read_text())
    receipt=json.loads((root/"directed_parent/receipt.json").read_text())
    if receipt["trigger"]!=cfg["await_actual_parent"]["trigger"] or receipt["source_blob"]!=cfg["await_actual_parent"]["source_blob"] or receipt["status"]!="completed":raise ArithmeticError("Actual waist producer changed")
    if parent["actual_position_sha256"]!=cfg["position_sha256"] or parent["true_waist_Taylor_sha256"]!=cfg["waist_Taylor_sha256"]:raise ArithmeticError("Waist/object binding changed")
    with np.load(root/cfg["position_member"],allow_pickle=False) as data:
        coeff=data["shared_depth_Fourier_coefficients"].copy();nodes=data["exact_binary_z_nodes"].copy()
        if coeff.shape!=(81,3,8193,3) or np.any(coeff[0]!=0) or nodes[0]!=0:raise ArithmeticError("Frozen position changed")
        if not bool(data["all_original_modes_retained"]) or not bool(data["exact_initial_correction_twojet_is_zero"]):raise ArithmeticError("Frozen Fourier convention changed")
        if np.any(coeff[:,:,(0,-1),:].imag!=0):raise ArithmeticError("Real endpoint convention changed")
    with np.load(root/cfg["waist_Taylor_member"],allow_pickle=False) as data:
        wlo=data["low"].copy();whi=data["high"].copy();wrem=data["remainder"].copy()
        if int(data["angular_cells"])!=16384 or int(data["total_degree"])!=Q or wlo.shape!=(4,3,Q+1,16384):raise ArithmeticError("Paid waist Taylor cache changed")
    curve=TrueWaist(root/cfg["primitive_member"],16384);results=[]
    emit("ACTUAL_UNTOUCHED_CORE_GROUP_BEGIN",group_index=cfg["group_index"],depth_cells=depths,
        actual_position_sha256=cfg["position_sha256"],actual_waist_Taylor_sha256=cfg["waist_Taylor_sha256"],
        no_previously_certified_depth_cell_repeated=True)
    for iz in depths:
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        result=enclose_new_cell(coeff,nodes,iz,curve,wlo,whi,wrem,cfg,out/("depth-%02d"%iz),began)
        results.append(result)
        save(out/"actual-depth-group-progress.json",results)
        if result["budget_stop"]:break
    processed=[r["depth_cell"] for r in results]
    completed=[r["depth_cell"] for r in results if r["status"]=="complete_continuous_bounds"]
    summary=dict(status="complete_depth_group" if completed==depths else "unfinished",
        group_index=cfg["group_index"],requested_depth_cells=depths,processed_depth_cells=processed,
        completed_depth_cells=completed,unstarted_depth_cells=[i for i in depths if i not in processed],
        unfinished_depth_cells=[i for i in processed if i not in completed],
        actual_position_sha256=cfg["position_sha256"],true_waist_Taylor_sha256=cfg["waist_Taylor_sha256"],
        proved_rectangles=sum(r["proved_rectangles"] for r in results),
        retained_new_DFT_caches_and_exact_depth_moments=True,no_old_PDE_point_table_or_certified_depth_cell_repeated=True,
        no_whole_core_error_integration_or_closed_flex_claimed=True,
        depth_results=results,wall_seconds=time.perf_counter()-began)
    save(out/"actual-untouched-core-depth-group-summary.json",summary)
    emit("ACTUAL_UNTOUCHED_CORE_GROUP_RESULT",**summary)

if __name__=="__main__":main()
