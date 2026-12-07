"""Fill only the 48 unstored fixed-grid states of an already completed material map.

The exact reference, all 64 Gaussian steps, all 17 stored states and their
certified constants are reused. No source sphere, marker foot, cardinal solve,
old time state or original derivative audit is recomputed.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from entropy_field import EntropyWells
from material_map import TrueNearestProjection,gaussian_map,named,first_only_container
from metric_jacobian import CommonMetricResidual


def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2)+"\n")


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    d=np.load(named(root,cfg["material_map_member"]))
    original_times=np.asarray(d["material_times"])
    full_times=np.asarray(d["fixed_grid_times"])
    original_points=np.asarray(d["material_points"])
    original_first=np.asarray(d["material_first"])
    original_means=np.asarray(d["material_field_means"])
    old_ids=np.rint(original_times/full_times[-1]*(len(full_times)-1)).astype(int)
    if len(full_times)!=65 or len(original_times)!=17 or not np.array_equal(old_ids,np.arange(0,65,4)):
        raise ValueError("This refinement expects the registered 64-piece, 17-state input")
    if np.max(abs(original_times-full_times[old_ids]))>1e-14:raise ValueError("Actual fixed time grid changed")
    n=original_points.shape[1]
    Y=np.full((65,n,3),np.nan);U=np.full((65,n,2,3),np.nan);means=np.full((65,n,3),np.nan)
    Y[old_ids]=original_points;U[old_ids]=original_first;means[old_ids]=original_means
    field=EntropyWells(d["centers"],float(d["R"]),float(d["U"]),float(d["epsilon"]),
        mean_tolerance=cfg["mean_tolerance"],max_iterations=cfg["entropy_iterations"])
    projection=TrueNearestProjection(field,cfg["certified_reach"],
        tolerance=cfg["projection_tolerance"],max_iterations=cfg["projection_iterations"])
    P=np.asarray(d["fixed_marker_points"]);C=np.asarray(d["fixed_gaussian_coefficients"])
    sigma=float(d["fixed_gaussian_sigma"])
    reports=[]
    for block in range(16):
        base=4*block
        x=Y[base].copy();tangent=U[base].copy();mean=means[base].copy()
        for offset in (1,2,3):
            j=base+offset-1
            z,DQ=gaussian_map(x,P[j],C[j],sigma)
            nextx,a,Dpi,rec=projection(z,start=x,warm_mean=mean)
            tangent=np.einsum("nij,njk,nak->nai",Dpi,DQ,tangent)
            x=nextx;mean=a["mean"]
            Y[j+1]=x;U[j+1]=tangent;means[j+1]=mean
            row=dict(new_node=j+1,time=float(full_times[j+1]),
               marker_error=float(np.max(np.linalg.norm(x[-8:]-P[j+1],axis=1))),
               projection=rec)
            reports.append(row)
        # The fourth state already exists and is reused exactly, not integrated
        # again to repeat an old result.
        save(out/"new-node-projection-reports.json",reports)
        np.savez_compressed(out/"partial-new-fixed-grid-material-states.npz",
             material_times=full_times,material_points=Y,material_first=U,
             material_field_means=means,original_reused_ids=old_ids)
        print("NEW_FIXED_GRID_MATERIAL_NODES",json.dumps(dict(block=block,
             newly_evaluated_states=len(reports),original_states_reused=len(old_ids),
             seconds=time.perf_counter()-began)),flush=True)
    if not np.isfinite(Y).all() or not np.isfinite(U).all():raise ArithmeticError("Incomplete new fixed grid")
    if not np.array_equal(Y[old_ids],original_points) or not np.array_equal(U[old_ids],original_first):
        raise ArithmeticError("An original stored material state was modified")
    metric=CommonMetricResidual(first_only_container(Y,U)).diagnostics()
    gram=U@np.swapaxes(U,-1,-2);ev=np.linalg.eigvalsh(gram)
    np.savez_compressed(out/"all-fixed-grid-material-states-with-original-seventeen-preserved.npz",
        material_times=full_times,material_points=Y,material_first=U,
        material_field_means=means,original_reused_ids=old_ids)
    (out/"partial-new-fixed-grid-material-states.npz").unlink()
    summary=dict(seconds=time.perf_counter()-began,whole_points=n,
        original_material_states_reused_exactly=17,new_material_states_evaluated=48,
        all_fixed_step_knots=65,underlying_map_definition_changed=False,
        original_marker_roots_or_cardinal_constants_recomputed=False,
        original_derivative_audit_repeated=False,
        maximum_new_marker_error=max(a["marker_error"] for a in reports),
        maximum_new_level_error=max(a["projection"]["maximum_level"] for a in reports),
        maximum_new_normal_equation_error=max(a["projection"]["maximum_normal_equation"] for a in reports),
        minimum_actual_material_gram=float(ev.min()),maximum_actual_material_gram=float(ev.max()),
        common_metric_of_geometry_preserving_seed_at_all_knots=metric,
        purpose="Allow independent continuous piecewise time coefficients at every pre-existing map junction, and check all those actual times.",
        seed_delta_E=0,common_metric_family_claimed=False)
    save(out/"summary.json",summary)
    print("ALL_FIXED_GRID_MATERIAL_STATES",json.dumps(summary),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
