"""Continue the complete original sphere mesh calculation from a durable same-field phase."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from closed_body_mesh_terminal import (AtlasMesh,metric_data,metric_curvature,seam_jumps,triangle_geometry,
                                       write_mesh,held_distance,put_json,geom)

def export_final(journal,out, point_sha, times, period, half_width, end_length, evaluator, *,
                 target_evaluator, mesh_times, profile_extra=(), end_extra=(),
                 cap_center=(.595,0.), central_extra=(), progress=None):
    """Evaluate the same complete physical field and target as the parent, in world coordinates.

    times are actual phase values in radians. mesh_times adds any specifically requested
    export phases even if the independent scalar evaluation schedule did not contain them.
    Raw mesh and detailed finite diagnostic records stay under out on this same runner.
    """
    if len(point_sha)!=64 or any(x not in "0123456789abcdef" for x in point_sha):
        raise ValueError("a full actual lowercase point SHA256 is required")
    folder=Path(out)/"closed-body-mesh"
    folder.mkdir(parents=True,exist_ok=True)
    phases=sorted(set(map(float,times))|set(map(float,mesh_times))|{0.})
    selected=set(map(float,mesh_times))
    if not phases or phases[0]!=0. or not np.isfinite(phases).all():
        raise ValueError("phase-zero anchored finite times are required")
    mesh=AtlasMesh(float(period),float(half_width),float(end_length),
                   profile_extra,end_extra,central_extra,cap_center)
    target=metric_data(mesh.jets(target_evaluator))
    result={"schema":"whole-closed-material-mesh-v1","point_sha256":point_sha,
            "scope":"All material rings and both Cartesian poles. Reported finite-vertex, triangle and jet measurements use floating-point arithmetic.",
            "phase_unit":"radian","phase_detail_columns":
            ["phase","relative_gram_op","abs_principal_curvature","area_density_min","diameter",
             "maximum_ordered_inverse_normal_chord","vertex_hausdorff_vs_initial","finite_mesh_hausdorff_lower",
             "signed_volume","centred_polar_volume_moment","possible_extra_contact_pairs","zero_area_triangles","all_material_seams_maximum_sixjet_jump"],
            "topology":mesh.topology,"grid":mesh.grid,"phases":[],"details":[],"meshes":[],"errors":[]}
    key="terminal/"+point_sha
    p0=None
    if key in journal.state:
        result,p0,e0=journal.state[key]
        if p0 is not None:tree0=cKDTree(p0)
    else:e0=None
    for i,t in enumerate(phases):
        if i<result.get("completed_phases",0):continue
        measurements={"point_sha256":point_sha,"phase":t}
        try:
            jet=mesh.jets(evaluator,t)
            p=jet[:,0]
            n,metrics=metric_curvature(jet,target,mesh)
            seams=seam_jumps(evaluator,t,mesh.nodes["profile"],half_width,end_length)
            surface=triangle_geometry(p,n,mesh)
            if t==0.:
                p0=p.copy()
                tree0=cKDTree(p0)
                e0=surface["largest_edge"]
            if t in selected:
                file=write_mesh(folder/("phase-%03d.ply.gz"%i),p,mesh.faces,point_sha,t)
                result["meshes"].append({"phase":t,**file})
            diam=geom.diameter(p)
            chord=(geom.ordered_chords(p,n,mesh.edges) if not metrics["singular_physical_coordinates"]
                   else {"maximum":None,"scope":"unit smooth normal undefined at a singular material point"})
            contacts=geom.triangle_contacts(p,mesh.faces)
            held=(held_distance(p,p0,tree0,surface["largest_edge"],e0)
                  if p0 is not None else {"vertex_hausdorff":None,"finite_mesh_lower":None})
            measurements.update(metrics=metrics,polyhedron=surface,diameter=diam,
                                ordered_normal_chords=chord,triangle_contacts=contacts,held=held,seam_jumps=seams)
            row=[t,metrics["relative_gram_operator_max"]["value"],metrics["absolute_principal_curvature_max"]["value"],
                 metrics["area_density_min"]["value"],diam["value"],chord["maximum"],held["vertex_hausdorff"],
                 held["finite_mesh_lower"],surface["signed_volume"],surface["centred_polar_volume_moment"],
                 sum(contacts["possible_contacts_by_shared_vertex_count"]),surface["zero_area_triangles"],
                 max(max(j["maxima"]) for j in seams.values())]
            result["phases"].append(row)
        except Exception as exc:
            measurements["exception"]={"type":type(exc).__name__,"message":str(exc)}
            result["errors"].append({"phase":t,**measurements["exception"]})
        detail=put_json(folder/("phase-%03d-geometry.json"%i),measurements)
        result["details"].append({"phase":t,**detail})
        result["completed_phases"]=i+1
        result["phase_count"]=len(phases)
        result.setdefault("phase_origin_runs",[]).append({"phase":t,"run":journal.run,"attempt":journal.attempt})
        journal.state[key]=(result,p0,e0)
        journal.persist({"point":point_sha,"terminal_phase":i,"checked_phases":i+1})
        if progress is not None:
            progress({"point_sha256":point_sha,"completed_phases":i+1,"phase_count":len(phases),
                      "phase":t,"last_phase_values":result["phases"][-1] if "exception" not in measurements else None,
                      "last_error":measurements.get("exception"),"detail":detail})
    result["complete_requested_meshes"]=len(result["meshes"])==len(selected)
    result["all_phase_measurements_returned"]=len(result["phases"])==len(phases)
    result["finite_extrema"]={}
    for idx,key in enumerate(result["phase_detail_columns"][1:],1):
        finite=[(row[idx],row[0]) for row in result["phases"] if row[idx] is not None]
        if finite:
            lo,hi=min(finite),max(finite)
            result["finite_extrema"][key]={"min":lo[0],"min_phase":lo[1],"max":hi[0],"max_phase":hi[1]}
    journal.state.pop(key,None)
    result["index_file"]=put_json(folder/"index.json",result)
    return result
