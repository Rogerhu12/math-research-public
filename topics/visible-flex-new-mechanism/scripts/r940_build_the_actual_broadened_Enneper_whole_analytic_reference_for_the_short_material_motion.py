"""Actual analytic whole reference for the broadened radius-43/40 Enneper body.

This restores the new independent complete body. It never reuses the old
two-axis-only initial metric, nor pretends that finite sites retain the
continuous analytic donor. Its later whole-family model leaves the hard patch
free and retains only explicitly declared material markers.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.spatial import cKDTree
from entropy_field import EntropyWells,reference_six,field_report
from ambient_basis import WholeAmbientBasis,ExactMarkerSpace,farthest_indices
from geometry_jacobian import CompleteGeometryResidual
from reference_build import sharp_oracle,named,macro_rms


class EnneperMotion:
    def __init__(self,q,angles):
        self.q=float(q);self.angles=np.asarray(angles,float)
    def points(self,times):
        q=self.q;v=np.asarray(times,float)[:,None]+self.angles[None]
        return np.stack([q*np.cos(v)-q**3*np.cos(3*v)/3,
                         q*np.sin(v)+q**3*np.sin(3*v)/3,q*q*np.cos(2*v)],axis=-1)
    def normals(self,times):
        q=self.q;v=np.asarray(times,float)[:,None]+self.angles[None]
        return np.stack([-2*q*np.cos(v),2*q*np.sin(v),np.zeros_like(v)+1-q*q],axis=-1)/(1+q*q)


def save(path,value):
    Path(path).write_text(json.dumps(value,indent=2)+"\n")


def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    body=np.load(named(root,"complete-positive-geometry-sites.npz"))
    mesh=np.load(named(root,"whole-physical-world-and-short-route-refinements.npz"))
    A=np.asarray(body["A"]);q=float(body["q"]);R=float(body["R"])
    if len(A)!=34000 or abs(q-43/40)>1e-13 or abs(R-.5)>1e-14:
        raise ValueError("The actual broadened input does not match its registered parameters")
    # The first 541 rows are separately projected material marks. Faces use
    # the full array and must be adjusted when selecting the actual closed mesh.
    whole=np.asarray(mesh["Y"]);V=whole[541:];F=np.asarray(mesh["F"],int)-541
    if len(V)!=32210 or F.min()<0 or F.max()>=len(V):raise ValueError("Real world-mesh indexing differs")
    area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1)/2
    mass=np.zeros(len(V))
    for j in range(3):np.add.at(mass,F[:,j],area/3)
    rng=np.random.default_rng(715431)
    ids=np.sort(rng.choice(len(V),min(cfg["sample_points"],len(V)),replace=False,p=mass/mass.sum()))
    end=float(cfg["phase_end"]);angles=-end/2+np.arange(8)*np.pi/4
    target=EnneperMotion(q,angles)
    original=np.vstack([V[ids],target.points([0.])[0]])
    sharp,sharp_record=sharp_oracle(A,R,R,original,out/"new-query-work",Path(cfg["oracle_executable"]).resolve())
    field=EntropyWells(A,R,R,cfg["epsilon"],mean_tolerance=cfg["mean_tolerance"])
    points,answer,projection=field.project(original,warm_mean=original-R*sharp[:,1:4],
                                           steps=cfg["projection_steps"])
    report=field_report(field,points,answer)
    report.update(projection_history=projection,sharp_warm_start=sharp_record,
       maximum_projection_displacement=float(np.max(np.linalg.norm(points-original,axis=1))),
       material_marker_projection_displacements=np.linalg.norm(points[-8:]-original[-8:],axis=1).tolist())
    if np.max(answer["mean_residual"])>2e-7:raise ArithmeticError("Actual reference means did not converge")
    W,N=reference_six(points,answer["gradient"],answer["hessian"])
    work=np.r_[farthest_indices(points[:-8],cfg["work_points"]),np.arange(len(points)-8,len(points))]
    center_ids=farthest_indices(points[:-8],cfg["centers"]);centers=points[center_ids]
    support=cfg["support_cover_multiplier"]*float(cKDTree(centers).query(points)[0].max())
    origin=points.mean(axis=0);scale=float(cfg["linear_scale"])
    common=dict(origin=origin,linear_scale=scale,background=cfg["background"])
    B=WholeAmbientBasis(W[work],centers,support,**common)
    markerB=WholeAmbientBasis(W[-8:],centers,support,**common)
    scales=np.r_[np.ones(4),np.full(len(centers)+1,max(.25,support)**2)]
    marker=ExactMarkerSpace(markerB,scales)
    geometry=CompleteGeometryResidual(W,np.ones(len(W)),np.zeros((0,3)),np.zeros((0,3)),
        radius=cfg["radius"],diameter_limit=cfg["diameter_limit"],outward_sign=1,
        weights=cfg["geometry_weights"])
    endpoints=target.points([0.,end])
    np.savez_compressed(out/"actual-analytic-broadened-Enneper-whole-reference.npz",
        centers=A,R=R,U=R,epsilon=cfg["epsilon"],reference_points=points,reference_six=W,
        reference_normal=N,field_gradient=answer["gradient"],field_hessian=answer["hessian"],
        field_mean=answer["mean"],source_vertex_ids=ids,work_ids=work,basis_centers=centers,
        basis_support=support,basis_origin=origin,basis_linear_scale=scale,
        basis_background=cfg["background"],coefficient_scales=scales,
        target_kind=np.array("enneper"),enneper_q=q,phase_end=end,
        material_marker_angles=angles,marker_reference=W[-8:],
        original_source_vertices=len(V),original_source_faces=len(F))
    result=dict(seconds=time.perf_counter()-began,reference=report,basis=B.report(),
        marker_condition=marker.condition,source_q=q,phase_end=end,actual_marker_angles=angles.tolist(),
        unprojected_eight_equal_weight_RMS=macro_rms(endpoints[0],endpoints[-1]),
        unprojected_two_orientation_branch_sup_marker_lower_bound=cfg["unprojected_macro_lower_bound"],
        branch_bound_proven_in="R940-two-orthogonal-alignment-branches-and-an-exact-all-time-chord-formula-shorten-the-required-Enneper-motion.md",
        initial_reference_geometry=geometry.diagnostics(),
        original_skin_recomputed=False,original_path_search_repeated=False,
        old_bad_initial_metric_restored=False,original_hard_patch_preserved=False,
        geometry_after_material_motion_not_yet_computed=True,
        continuous_zero_strip_gradient_certified=False,whole_isometric_family_claimed=False)
    save(out/"summary.json",result)
    print("ACTUAL_ANALYTIC_BROAD_ENNEPER_REFERENCE",json.dumps(result),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
