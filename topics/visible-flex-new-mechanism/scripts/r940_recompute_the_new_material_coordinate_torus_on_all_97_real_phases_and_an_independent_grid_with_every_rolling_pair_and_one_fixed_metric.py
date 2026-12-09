"""Independent common-metric and rolling-ball evaluation of one frozen material-coordinate update."""
from fractions import Fraction
from pathlib import Path
import json
import os

import numpy as np
from flint import ctx
import r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart as surface
import r940_move_the_complete_torus_in_material_coordinates_by_the_true_log_gram_normal_equations_and_both_finite_curvature_cones as physics

tr=lambda a:a.swapaxes(-1,-2)


def full_pairs(w, normal):
    x=w[:,0]
    best=np.array([-1.,0.,0.])
    pairs=np.zeros((3,2),dtype=int)
    for i in range(0,len(w),80):
        stop=min(i+80,len(w))
        d=x[None]-x[i:stop,None]
        dd=np.einsum("abd,abd->ab",d,d)
        own=np.arange(stop-i)
        tang=np.einsum("abd,ad->ab",d,normal[i:stop])
        for j,table in enumerate((dd,2*tang/np.where(dd>0,dd,1.),-2*tang/np.where(dd>0,dd,1.))):
            if j:
                table[own,own+i]=-np.inf
            h,k=np.unravel_index(table.argmax(),table.shape)
            if table[h,k]>best[j]:
                pairs[j]=[i+h,k]
                best[j]=table[h,k]
    best[0]=np.sqrt(best[0])
    if min(best[1:])<=0:
        raise ArithmeticError("missing one signed rolling direction")
    return best,pairs


def norms(H,der):
    T=np.linalg.solve(np.linalg.cholesky(H),der)
    e=np.linalg.eigvalsh(T@tr(T))
    if e.min()<=0:
        raise ArithmeticError("singular updated material metric")
    return np.log(e)


def payload(artifact,summary,centered):
    keys=artifact.files
    use="accepted_world_six" in keys
    if use!=bool(summary["accepted"]):
        raise ValueError("the scientific decision and exact saved parent disagree")
    if not np.array_equal(artifact["material"],centered["material"]) or len(centered["phase"])!=49:
        raise ValueError("inconsistent authentic centered physical field")
    if not use:
        return np.zeros((13,135,3)),np.zeros((54,3)),centered["registered_six"],False
    return artifact["physical_material_coefficients"],artifact["shared_metric_coefficients"],artifact["accepted_world_six"],True


def geometrically_selected_materials(model, centered, saved):
    """Locate certified initial curvature stations in the actual global material chart."""
    from scipy.spatial import cKDTree

    with np.load(saved) as archive:
        rows = archive["integer_stations"]
        radii = archive["focal_bounds"]
        denom = int(archive["coordinate_denominator"])
        unit = int(archive["focal_radius_unit"])
    midpoints = (rows[:, 5:11:2] + rows[:, 6:11:2]) / (2 * denom)
    station_ids = []
    for i in np.argsort(radii[:, 1], kind="stable"):
        if all(np.linalg.norm(midpoints[i] - midpoints[k]) > .085 for k in station_ids):
            station_ids.append(int(i))
            if len(station_ids) == 16:
                break
    desired = midpoints[station_ids]
    reference = centered["registered_six"][0]
    labels = centered["material"]
    tree = cKDTree(reference[:, 0])
    initial = tree.query(desired, k=3)[1]
    trials = labels[initial].reshape(-1, 2).copy()
    targets = np.repeat(desired, 3, axis=0)
    best_error = np.full(len(trials), np.inf)
    best = trials.copy()
    for _ in range(15):
        shape, tangent, _ = model.at(Fraction(0), trials)
        delta = shape[:, 0] - targets
        error = np.linalg.norm(delta, axis=1)
        improved = error < best_error
        best[improved] = trials[improved]
        best_error[improved] = error[improved]
        if np.max(best_error.reshape(-1, 3).min(axis=1)) < 6e-8:
            break
        rhs = np.einsum("nij,nj->ni", tangent, delta)
        step = np.linalg.solve(tangent @ tr(tangent), rhs[:, :, None])[:, :, 0]
        scale = np.maximum(1., np.linalg.norm(step, axis=1) / .035)
        trials = (trials - step / scale[:, None]) % 1.
    chosen = 3 * np.arange(len(station_ids)) + np.argmin(best_error.reshape(-1, 3), axis=1)
    distances = best_error[chosen]
    labeling = best[chosen]
    if distances.max() > 2e-6:
        raise ArithmeticError(("failed true registered-point match", station_ids, distances.tolist()))
    details = dict(station_rows=station_ids, raw_labels=rows[station_ids, :5].tolist(),
                   point_radius_uppers=(radii[station_ids, 1] / unit).tolist(),
                   material_labels=labeling.tolist(), world_center_residuals=distances.tolist())
    return labeling, details


def main():
    ctx.prec=144
    part=int(os.environ.get("PHASE_PART","0"));parts=int(os.environ.get("PHASE_PARTS","1"))
    if not 0<=part<parts<=16:raise ValueError("invalid independent time partition")
    ix=np.arange(part,97,parts)
    f=np.load(next(Path(".").rglob("true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz")))
    receipt=json.loads(next(Path(".").rglob("full-matrix-normal-equation-material-coordinate-torus-step.json")).read_text())
    centered=np.load(next(Path(".").rglob("genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz")))
    co,shared,prior,accepted_update=payload(f,receipt,centered)
    if co.shape!=(13,135,3) or shared.shape!=(54,3):raise ValueError("saved geometry or common metric was reparametrized")
    model=surface.Model()
    domains=surface.global_controls(model)
    targets=surface.complete_target_jet(model,f["material"])
    targets=surface.metric_correction(targets,f["material"],shared.reshape(9,6,3),True)
    final_log=np.max(abs(norms(targets[None,:,0],prior[:,:,1:3])),axis=-1)
    # Include the worst old tensor and focal stations as well as every published
    # nonzero witness. Independent rectangular material stations occupy the tail.
    focal=np.zeros(final_log.shape)
    for j,y in enumerate(prior):
        focal[j]=np.max(abs(physics.curvature_frame(y)[5]),axis=1)
    ids=np.unique(np.r_[0,1,receipt["weighted_markers"]["stations"],
                        np.argsort(-final_log.max(axis=0))[:32],np.argsort(-focal.max(axis=0))[:32]]).astype(int)
    grid=surface.family.chart.grid(49,31,(.2717,.8179))
    original_focal=np.max(abs(centered["curvatures"][24]),axis=-1)
    ids=np.unique(np.r_[ids,np.argsort(-original_focal)[:12]])
    source_net=next(Path("verified-initial-cover").rglob("directed-initial-position-normal-and-material-grid.npz"))
    contact_labels,contact_record=geometrically_selected_materials(model,centered,source_net)
    contact_record["base_intermediate_focal_labels"]=np.argsort(-original_focal)[:12].tolist()
    if len(contact_labels)!=16:raise ValueError("incomplete curvature-driven material selection")
    grid_start=len(ids)+len(contact_labels)
    z=np.vstack((f["material"][ids],contact_labels,grid))
    if len(np.unique(z,axis=0))!=len(z):raise ArithmeticError("duplicate physical material test")
    h=surface.complete_target_jet(model,z)
    h=surface.metric_correction(h,z,shared.reshape(9,6,3),True)
    K,area=surface.intrinsic_curvature(h);hx=h[:,0]
    positive=1+shared[:,[0,2]].min(axis=1)-abs(shared[:,1])/np.sqrt(2)
    if positive.min()<=0:raise ArithmeticError("failed global common correction positivity")
    B=surface.real.fit.spline_all(z,15,9)[:6]
    target_prefix=f"independent-97-phase-torus-{part:02d}"
    report=[];world=[];actual_t=[]
    saved=list(Path("verified-prefix").rglob(target_prefix+".npz"))
    if len(saved)>1:raise ValueError("ambiguous independent prefix")
    if saved:
        old=np.load(saved[0])
        if not np.array_equal(old["material"],z) or not np.array_equal(old["H_two"],h) or not np.array_equal(old["controls"],co):
            raise ValueError("the saved prefix uses a different material, metric, or physical surface")
        if list(old["indices"])!=list(ix[:len(old["indices"])]):
            raise ValueError("the saved times differ from this subdivision")
        report=list(json.loads(str(old["point_summaries"])))
        world.extend(old["registered_six"]);actual_t.extend(old["indices"].tolist())
    for j in ix[len(actual_t):]:
        t=Fraction(int(j),96);raw,d,rate=model.at(t,z)
        six,est=surface.registered_six(model,t,z,raw,d)
        U=sum(float(w)*co[k] for k,w in surface.real.time_weights(t,len(co)))
        y=six+np.stack([b@U for b in B],axis=1)
        oldcheck=None
        if j%2==0:
            oldcheck=float(np.max(abs(y[:len(ids)]-prior[j//2,ids])/(1+abs(prior[j//2,ids]))))
            if oldcheck>3.e-6:raise ArithmeticError(("original physics vs reconstructed fixed coefficients",int(j),oldcheck))
        T,N,jac,L,b,cur,axes=physics.curvature_frame(y)
        lg=norms(hx,T);pairs,pairids=full_pairs(y,N)
        active=np.unravel_index(abs(lg).argmax(),lg.shape)
        k=np.unravel_index(abs(cur).argmax(),cur.shape)
        computed=dict(j=int(j),time=float(t),log=float(abs(lg[active])),
              relative_gram=float(abs(np.expm1(lg)).max()),rms=float(np.mean(lg[grid_start:]**2)**.5),
              active_metric=[int(i) for i in active],curvature=float(cur[k]),focal_radius=float(1/abs(cur[k])),
              active_curvature=[int(i) for i in k],rolling_negative_radius=float(1/pairs[2]),rolling_positive_radius=float(1/pairs[1]),
              signed_rolling_pairs=pairids[1:].tolist(),diameter=float(pairs[0]),diameter_pair=pairids[0].tolist(),
              min_area_density=float(jac.min()),registered_oracle_level_speed=float(rate),registered_fwd_check=float(est),
              parent_reproduction=oldcheck)
        report.append(computed);world.append(y);actual_t.append(int(j))
        np.savez_compressed(target_prefix+".tmp.npz",controls=co,H_two=h,material=z,old_station_ids=ids,
             indices=actual_t,registered_six=world,point_summaries=json.dumps(report),parent_metric_K=K)
        Path(target_prefix+".tmp.npz").replace(target_prefix+".npz")
        print("HELD FULL-TIME TORUS",j,computed["log"],computed["focal_radius"],computed["rolling_positive_radius"],flush=True)
    out=dict(part=part,parts=parts,accepted_reduced_update=accepted_update,certified_source_controls=domains,indices=actual_t,independent_materials=len(grid),
        retained_old_labels=len(ids),retained_directed_initial_stations=contact_record,fitted_tensor_global_control_gershgorin=float(positive.min()),
        actual_target_curvature=[float(K.min()),float(K.max())],true_target_area_finite=float(area[grid_start:].mean()),
        max_log=max(a["log"] for a in report),max_relative=max(a["relative_gram"] for a in report),
        smallest_focal=min(a["focal_radius"] for a in report),
        smallest_rolling=min(min(a["rolling_positive_radius"],a["rolling_negative_radius"]) for a in report),
        positions_and_all_spatial_two_jets=target_prefix+".npz")
    Path(target_prefix+".json").write_text(json.dumps(out,indent=2))
    print("RESULT "+json.dumps(out,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
