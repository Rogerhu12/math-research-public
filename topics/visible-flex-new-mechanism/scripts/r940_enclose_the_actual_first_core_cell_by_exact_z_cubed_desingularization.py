"""First actual whole-cell enclosure at z=0, using exact z^3 factorization."""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import ctx
from directed_waist_primitives import binary
from direct_core_certificate import TrueWaist,upper,lower
from directed_core_ring import fft_controls
from common_variable_core import I,T,Q,IND,INDEX,ai,sha,save,emit,prepare_depth_derivatives,correction_models,actual_waist_models,prices

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=cfg["precision_bits"]
    for key in ("primitive","position","waist_Taylor"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("Actual first-cell input mismatch: "+key)
    arclength=json.loads((root/"position_parent/receipt.json").read_text())
    if arclength["trigger"]!=cfg["position_parent_trigger"] or arclength["source_blob"]!=cfg["position_parent_source_blob"] or arclength["status"]!="completed":
        raise ArithmeticError("The actual frozen-position parent changed")
    parent=json.loads((root/"directed_parent/actual-common-variable-terminal-ring-summary.json").read_text())
    receipt=json.loads((root/"directed_parent/receipt.json").read_text())
    if receipt["trigger"]!=cfg["await_actual_parent"]["trigger"] or receipt["source_blob"]!=cfg["await_actual_parent"]["source_blob"] or receipt["status"]!="completed":
        raise ArithmeticError("The actual Taylor-waist producer changed")
    if parent["actual_position_sha256"]!=cfg["position_sha256"] or parent["true_waist_Taylor_sha256"]!=cfg["waist_Taylor_sha256"]:
        raise ArithmeticError("The actual same-position waist-cache binding changed")
    with np.load(root/cfg["position_member"],allow_pickle=False) as data:
        coeff=data["shared_depth_Fourier_coefficients"].copy();nodes=data["exact_binary_z_nodes"].copy()
        if coeff.shape!=(81,3,8193,3) or np.any(coeff[0]!=0) or nodes[0]!=0:
            raise ArithmeticError("The literal zero entrance twojet changed")
        if not bool(data["all_original_modes_retained"]) or not bool(data["exact_initial_correction_twojet_is_zero"]):
            raise ArithmeticError("The actual Fourier definition changed")
        if np.any(coeff[:,:,(0,-1),:].imag!=0):raise ArithmeticError("The real endpoint convention changed")
    with np.load(root/cfg["waist_Taylor_member"],allow_pickle=False) as data:
        wlo=data["low"].copy();whi=data["high"].copy();wrem=data["remainder"].copy()
        N=int(data["angular_cells"])
        if N!=16384 or int(data["total_degree"])!=Q or wlo.shape!=(4,3,Q+1,N):
            raise ArithmeticError("The actual common-variable waist cache changed")
    curve=TrueWaist(root/cfg["primitive_member"],N)
    emit("ACTUAL_DESINGULARIZED_FIRST_CORE_BEGIN",position=cfg["position_sha256"],
        actual_waist_Taylor_sha256=cfg["waist_Taylor_sha256"],entry_factor="exact z^3",
        prior_terminal_ring_or_DFT_not_repeated=True,new_Fourier_depth_cell=0)
    # This is the new first depth cell. The already paid terminal transform is not replayed.
    low,high,moments,h=fft_controls(coeff,nodes,0,N,4,out)
    # The first three exact Bernstein coefficients vanish by the actual saved
    # zero endpoint twojet. δX/z^3 has exactly these three degree-two controls.
    weights=I(np.array([10.,2.5,1.]))
    original=I(low[[3,4,5]],high[[3,4,5]])
    factor=original*weights[:,None,None,None]/(ai(h)**3)
    Fmoments=(I(moments[[3,4,5]])*weights[:,None,None]/(ai(h)**3)).hi
    nets=prepare_depth_derivatives(factor.lo,factor.hi,h)
    nz=cfg["depth_subdivisions"];batch=cfg["angular_batch"]
    done=np.zeros((nz,N),dtype=bool);arrays={};failures=[];profiles=[];budget=False
    for sz in range(nz):
        for left in range(0,N,batch):
            if time.perf_counter()-began>cfg["seconds_budget"]:budget=True;break
            right=min(left+batch,N);sl=slice(left,right)
            F,_=correction_models(nets,Fmoments,h,curve.R,N,nz,sz,sl)
            base=actual_waist_models(wlo,whi,wrem,sl)
            zc=[I(0) for _ in IND];zc[0]=ai(h*(2*sz+1)/(2*nz));zc[INDEX[(0,1)]]=ai(h/(2*nz))
            try:
                values=prices(F,base,T.poly(zc),curve.R,entry_mode=True)
                if any(not np.all(np.isfinite(v)) for v in values.values()):raise ArithmeticError("Nonfinite entrance enclosure")
                for key,value in values.items():
                    if key not in arrays:arrays[key]=np.full((nz,N),np.nan)
                    arrays[key][sz,sl]=value
                done[sz,sl]=True
            except ArithmeticError as error:
                failures.append(dict(depth_subcell=sz,angular_start=left,angular_stop=right,reason=str(error)))
            if right%2048==0:
                valid=done[sz,:right];mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
                bounds={key:float(np.min(v[sz,:right][valid]) if key in mini else np.max(v[sz,:right][valid]))
                        for key,v in arrays.items()} if np.any(valid) else {}
                emit("ACTUAL_DESINGULARIZED_FIRST_CORE_PROGRESS",depth_subcell=sz,angular_completed=right,
                    proved_rectangles=int(np.sum(done)),unresolved_batches=len(failures),bounds=bounds,seconds=time.perf_counter()-began)
        if budget:break
        valid=done[sz];mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
        profile={key:float(np.min(v[sz][valid]) if key in mini else np.max(v[sz][valid]))
                 for key,v in arrays.items()} if np.any(valid) else {}
        profile.update(depth_subcell=sz,proved_angles=int(np.sum(valid)),complete=bool(np.all(valid)))
        profiles.append(profile);emit("ACTUAL_DESINGULARIZED_FIRST_CORE_SUBRING",**profile)
    np.savez_compressed(out/"actual-desingularized-first-core-continuous-bounds.npz",
        **arrays,proved_mask=done,exact_binary_depth_nodes=nodes[:2],angular_cells=np.asarray(N),
        depth_subdivisions=np.asarray(nz),exact_entrance_twojet_is_zero=np.asarray(True))
    save(out/"actual-desingularized-first-core-profiles.json",profiles)
    save(out/"actual-desingularized-first-core-unresolved.json",failures)
    mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
    extrema={key:float(np.min(v[done]) if key in mini else np.max(v[done])) for key,v in arrays.items()} if np.any(done) else {}
    result=dict(status="complete_continuous_entrance_bounds" if np.all(done) else "unfinished",
        actual_position_sha256=cfg["position_sha256"],depth_cell=0,
        exact_binary_depth_interval=[float(nodes[0]),float(nodes[1])],angular_cells=N,
        depth_subdivisions=nz,proved_rectangles=int(np.sum(done)),unproved_rectangles=int(np.sum(~done)),
        unresolved_batches=failures,budget_stop=budget,extrema=extrema,
        exact_z_cubed_factorization_without_position_change=True,no_interval_division_by_z=True,
        complete_original_mode_set_retained=True,reused_actual_true_waist_Taylor_cache=True,
        no_old_PDE_terminal_ring_point_table_or_terminal_DFT_repeated=True,
        no_full_core_true_GC_error_or_closed_flex_claimed=True,
        first_cell_Fourier_cache_sha256=sha(out/"actual-certified-angular-Fourier-Taylor-controls.npz"),
        bounds_sha256=sha(out/"actual-desingularized-first-core-continuous-bounds.npz"),
        profile_sha256=sha(out/"actual-desingularized-first-core-profiles.json"),
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-desingularized-first-core-summary.json",result)
    emit("ACTUAL_DESINGULARIZED_FIRST_CORE_RESULT",**result)

if __name__=="__main__":main()
