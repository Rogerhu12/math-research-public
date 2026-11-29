"""Complete four-piece material torus diagnostics for the R834 macro sheets and both moving lips."""
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull, cKDTree
import closed_body_mesh_geometry as geom
import closed_body_mesh_terminal as body
from closed_torus_mesh_terminal import Torus

TAU = 2*np.pi
PIECES = ("upper-sheet", "outer-lip", "lower-sheet", "inner-lip")


def six(reader, x, psi, *args):
    x, psi = np.broadcast_arrays(np.asarray(x, dtype=float), np.asarray(psi, dtype=float))
    v = np.asarray(reader(x.ravel(), psi.ravel(), *args), dtype=float)
    if v.shape != (x.size, 6, 3) or not np.isfinite(v).all():
        raise FloatingPointError("The world evaluator did not return six finite Cartesian jets.")
    return v


def seam_measurements(read, chart_read, mesh, phase):
    psi = mesh.nodes[1]
    values = {}
    for i in range(4):
        before, after = (i-1) % 4, i
        if chart_read is not None:
            left = six(lambda x,p:chart_read(before,x,p,phase), np.ones_like(psi), psi)
            right = six(lambda x,p:chart_read(after,x,p,phase), np.zeros_like(psi), psi)
            method = "independent exact endpoints of the two world charts"
        else:
            edge = float(i)
            left = six(read, np.full_like(psi,np.nextafter(edge if i else 4.,0.)),psi,phase)
            right = six(read, np.full_like(psi,np.nextafter(edge,4.)),psi,phase)
            method = "nearest representable material interiors beside the seam"
        values[PIECES[before]+"/"+PIECES[after]] = {
            "method": method, "maxima": np.linalg.norm(left-right,axis=-1).max(axis=0).tolist()}
    x = mesh.nodes[0]
    p0 = six(read,x,np.zeros_like(x),phase)
    p1 = six(read,x,np.full_like(x,TAU),phase)
    a = six(read,x,np.full_like(x,np.nextafter(TAU,0.)),phase)
    b = six(read,x,np.full_like(x,np.nextafter(0.,TAU)),phase)
    values["angular-period"] = {"method":"endpoints and nearest interiors of the angular loop",
        "maxima":np.maximum(np.linalg.norm(p0-p1,axis=-1).max(axis=0),
                            np.linalg.norm(a-b,axis=-1).max(axis=0)).tolist()}
    return values


def distance_to_whole_mesh(point, points, faces):
    """Distance from an actual fixed material point to all current closed triangles."""
    a,b,c = points[faces].transpose(1,0,2)
    normal = np.cross(b-a,c-a)
    nn = geom.rowdot(normal,normal)
    best = np.full(len(faces),np.inf)
    inside = nn > 0
    for e,f in ((a,b),(b,c),(c,a)):
        ed = f-e
        uv = geom.rowdot(ed,ed)
        t = np.divide(geom.rowdot(point-e,ed),uv,out=np.zeros_like(uv),where=uv>0)
        delta = point-(e+np.clip(t,0,1)[:,None]*ed)
        best = np.minimum(best,geom.rowdot(delta,delta))
        inside &= geom.rowdot(np.cross(ed,point-e),normal) >= 0
    plane = np.divide(geom.rowdot(point-a,normal)**2,nn,out=np.full_like(nn,np.inf),where=inside)
    best = np.minimum(best,plane)
    idx = int(np.argmin(best))
    return {"distance":float(np.sqrt(max(0.,best[idx]))),"closest_triangle":idx,
            "triangle_vertices":faces[idx].tolist(),"all_triangles":len(faces)}


def intrinsic_volumes(points):
    hull = ConvexHull(points)
    faces, adj = hull.simplices, hull.neighbors
    normals = hull.equations[:,:3]
    normals = normals/np.linalg.norm(normals,axis=1)[:,None]
    total = 0.
    for k in range(3):
        f = np.flatnonzero(adj[:,k]>np.arange(len(adj)))
        g = adj[f,k]
        side = points[faces[f,(k+1)%3]]-points[faces[f,(k+2)%3]]
        angle = np.arctan2(np.linalg.norm(np.cross(normals[f],normals[g]),axis=1),
                           geom.rowdot(normals[f],normals[g]))
        total += np.linalg.norm(side,axis=1)@angle
    return {"volume":float(hull.volume),"area":float(hull.area),
            "integrated_mean_curvature":float(.5*total),"mean_width":float(total/(4*np.pi))}


def shape_bounds(initial, current, d0, d):
    # The convex-hull map is 1-Lipschitz for Hausdorff distance. Steiner's
    # formula and the variation of mean width are invariant under reflections.
    small, big = sorted((initial,current),key=lambda v:v["volume"])
    delta = big["volume"]-small["volume"]
    low, high = 0., max(d0,d)
    for _ in range(60):
        t = (low+high)/2
        gain = t*(small["area"]+t*(small["integrated_mean_curvature"]+4*np.pi*t/3))
        if gain < delta:
            low = t
        else:
            high = t
    small_a,big_a = sorted((initial,current),key=lambda v:v["area"])
    gap = big_a["area"]-small_a["area"]
    M = small_a["integrated_mean_curvature"]
    area_lower = gap/(M+np.sqrt(M*M+4*np.pi*gap)) if gap else 0.
    bounds={"diameter":abs(d-d0)/2,"hull_volume":low,"hull_area":float(area_lower),
            "mean_width":abs(initial["mean_width"]-current["mean_width"])/2}
    bounds["maximum"] = max(bounds.values())
    return bounds


def support_directions():
    k = np.arange(64)
    z = 1-2*(k+.5)/len(k)
    a = np.pi*(3-np.sqrt(5))*k
    ring = np.sqrt(1-z*z)
    return np.vstack((np.eye(3),-np.eye(3),np.stack((ring*np.cos(a),ring*np.sin(a),z),axis=1)))


def open_patch_samples(patch):
    left,right,a,b = map(float,patch)
    if not 0 <= left < right <= 4 or not 0 < b-a < TAU:
        raise ValueError("The specified open grip patch must have positive material widths.")
    # All points lie strictly inside the supplied open patch.
    q = np.r_[1e-6,np.linspace(.05,.95,11),1-1e-6]
    x,p = np.meshgrid(left+(right-left)*q,a+(b-a)*q,indexing="ij")
    return x.ravel(),np.mod(p.ravel(),TAU)


def export(out, pointsha, phase_values, mesh_times, read, initial, *, progress=None,
           hold_patch=None, material_witness=None, chart_read=None, section_extra=(), longitude_extra=()):
    if len(pointsha)!=64 or any(x not in "0123456789abcdef" for x in pointsha):
        raise ValueError("A complete lowercase SHA256 must identify this frozen torus.")
    out=Path(out)
    folder=out/"closed-body-mesh"
    folder.mkdir(parents=True,exist_ok=True)
    selected=set(map(float,mesh_times))
    phases=sorted(selected|set(map(float,phase_values))|{0.})
    if phases[0]!=0. or phases[-1]>1. or not np.isfinite(phases).all():
        raise ValueError("The actual R834 homotopy parameter ranges from zero to one.")
    stations=set(map(float,section_extra))|{0.,1.,2.,3.,4.}
    longitudes={float(a)%TAU for a in longitude_extra}
    if material_witness is not None:
        wx,wp=map(float,material_witness)
        stations.add(wx%4.)
        longitudes.add(wp%TAU)
    mesh=Torus((4.,TAU),(stations,longitudes),1)
    base=mesh.jets(initial)
    reference=body.metric_data(base)
    p0=base[:,0].copy()
    tree0=cKDTree(p0)
    d0=geom.diameter(p0)["value"]
    edge0=float(np.linalg.norm(p0[mesh.edges[:,0]]-p0[mesh.edges[:,1]],axis=1).max())
    init_hull=intrinsic_volumes(p0)
    dirs=support_directions()
    support0=np.max(p0@dirs.T,axis=0)
    gx,gp=open_patch_samples(hold_patch) if hold_patch is not None else (None,None)
    fixed=six(initial,gx,gp) if gx is not None else None
    fixed_diam=geom.diameter(fixed[:,0]) if fixed is not None else None
    if material_witness is not None:
        witness=six(initial,[wx%4.],[wp%TAU])[0,0]
    columns=("phase","relative_gram_op","abs_principal_curvature","minimum_relative_area",
             "area_density_min","maximum_ordered_inverse_normal_chord","diameter",
             "finite_mesh_hausdorff_lower","sampled_held_lower_over_D0_mesh",
             "finite_euclidean_hull_lower","finite_euclidean_lower_over_D0_mesh",
             "maximum_fixed_direction_support_difference","old_material_point_to_entire_current_mesh",
             "fixed_grip_sample_max_position_change","possible_extra_contact_pairs",
             "zero_area_triangles","all_material_seams_maximum_sixjet_jump","signed_volume",
             "centred_polar_volume_moment")
    result={"schema":"r834-two-macro-sheets-and-two-physical-lips-torus-v1",
            "point_sha256":pointsha,"topology":mesh.topology,"grid":mesh.grid,
            "phase_unit":"physical homotopy parameter from 0 to 1","phase_detail_columns":list(columns),
            "initial_mesh_diameter":d0,"initial_convex_hull":init_hull,
            "open_grip_patch":None if hold_patch is None else list(map(float,hold_patch)),
            "open_grip_interior_sample_diameter":fixed_diam,
            "grip_open_sample_diameter_lower_over_D0_mesh":fixed_diam["value"]/d0 if fixed_diam else None,
            "material_witness":None if material_witness is None else [wx,wp],
            "scope":"The true initial six-jets give the fixed reference Gram in identical material coordinates. Mesh support, point-to-all-triangles distance and rigid-registration lower bounds concern the measured finite polyhedra. Smooth reach and continuous whole-image bounds require their corresponding analytic arguments.",
            "phases":[],"details":[],"meshes":[],"errors":[]}
    for i,t in enumerate(phases):
        report={"phase":t,"point_sha256":pointsha}
        try:
            jets=mesh.jets(read,t)
            points=jets[:,0]
            normals,metric=body.metric_curvature(jets,reference,mesh)
            current=body.metric_data(jets)
            ratios=np.divide(current[3],reference[3],out=np.full(mesh.n,np.nan),where=reference[3]>0)
            local={}
            gram=body.max_relative_form(reference,tuple(current[j]-reference[j] for j in (0,1,2)))
            kappa=body.max_relative_form(current,tuple(geom.rowdot(normals,jets[:,j]) for j in (3,4,5)))
            for k,name in enumerate(PIECES):
                mask=(mesh.u>=k)&(mesh.u<k+1)
                def val(values,maximum=True):
                    ids=np.flatnonzero(mask & np.isfinite(values))
                    if not len(ids):return None
                    pos=ids[np.argmax(values[ids]) if maximum else np.argmin(values[ids])]
                    return {"value":float(values[pos]),"x":float(mesh.u[pos]),"psi":float(mesh.v[pos])}
                local[name]={"points":int(mask.sum()),"relative_gram":val(gram),
                             "absolute_curvature":val(kappa),"relative_area":val(ratios,False)}
            poly=body.triangle_geometry(points,normals,mesh)
            if t in selected:
                file=body.write_mesh(folder/("phase-%03d.ply.gz"%i),points,mesh.faces,pointsha,t)
                result["meshes"].append({"phase":t,**file})
            diam=geom.diameter(points)
            chord=(geom.ordered_chords(points,normals,mesh.edges) if not metric["singular_physical_coordinates"]
                   else {"maximum":None,"scope":"unit normal undefined at a sampled material point"})
            contact=geom.triangle_contacts(points,mesh.faces)
            held=body.held_distance(points,p0,tree0,poly["largest_edge"],edge0)
            actual_support=np.max(points@dirs.T,axis=0)
            support=np.abs(actual_support-support0)
            ks=int(np.argmax(support))
            held.update(fixed_direction_support_lower=float(support[ks]),direction=dirs[ks].tolist())
            if material_witness is not None:
                held["old_material_point_against_all_current_triangles"]=distance_to_whole_mesh(witness,points,mesh.faces)
                exact_w=held["old_material_point_against_all_current_triangles"]["distance"]
                # Both initial material coordinates were inserted in the mesh.
                ix=int(np.argmin((mesh.u-wx%4.)**2+(mesh.v-wp%TAU)**2))
                registration_error=float(np.linalg.norm(witness-p0[ix]))
                held["old_point_to_initial_vertex_error"]=registration_error
                old_lower=max(0.,exact_w-registration_error)
            else:
                exact_w=None
                old_lower=0.
            held_lower=max(held["finite_mesh_lower"],float(support[ks]),old_lower)
            hull=intrinsic_volumes(points)
            quotient=shape_bounds(init_hull,hull,d0,diam["value"])
            grip={}
            if fixed is not None:
                observed=six(read,gx,gp,t)
                grip["sixjet_max_change"]=np.linalg.norm(observed-fixed,axis=-1).max(axis=0).tolist()
            seams=seam_measurements(read,chart_read,mesh,t)
            jump=max(max(z["maxima"]) for z in seams.values())
            report.update(metrics=metric,four_pieces=local,polyhedron=poly,diameter=diam,
                          ordered_normal_chords=chord,triangle_contacts=contact,held=held,
                          convex_hull=hull,finite_euclidean_registration=quotient,open_grip=grip,seam_jumps=seams)
            vals=[t,metric["relative_gram_operator_max"]["value"],metric["absolute_principal_curvature_max"]["value"],
                  body.extrema(ratios,mesh,False)["value"],metric["area_density_min"]["value"],chord["maximum"],
                  diam["value"],held_lower,held_lower/d0,quotient["maximum"],quotient["maximum"]/d0,float(support[ks]),
                  exact_w,grip.get("sixjet_max_change",[None])[0],sum(contact["possible_contacts_by_shared_vertex_count"]),
                  poly["zero_area_triangles"],jump,poly["signed_volume"],poly["centred_polar_volume_moment"]]
            for name, row in local.items():
                saved=result.setdefault("four_piece_extrema",{}).setdefault(name,{})
                for key in ("relative_gram","absolute_curvature","relative_area"):
                    item=row[key]
                    if item is None:
                        continue
                    prior=saved.get(key)
                    if (prior is None or (item["value"] < prior["value"] if key=="relative_area" else
                                          item["value"] > prior["value"])):
                        saved[key]={**item,"phase":t}
            best=result.get("finite_shape_distance_witness")
            if best is None or quotient["maximum"]>best["maximum"]:
                result["finite_shape_distance_witness"]={**quotient,"phase":t}
            best=result.get("finite_held_witness")
            if best is None or held_lower>best["maximum"]:
                result["finite_held_witness"]={"phase":t,"maximum":held_lower,
                    "fixed_direction_support":float(support[ks]),"direction":dirs[ks].tolist(),
                    "vertex_distance_less_covering_edge":held["finite_mesh_lower"],
                    "old_point_against_all_current_triangles":exact_w,
                    "old_point_to_initial_vertex_error":held.get("old_point_to_initial_vertex_error")}
            result["phases"].append(vals)
        except Exception as exc:
            report["exception"]={"type":type(exc).__name__,"message":str(exc)}
            result["errors"].append({"phase":t,**report["exception"]})
        detail=body.put_json(folder/("phase-%03d-geometry.json"%i),report)
        result["details"].append({"phase":t,**detail})
        result["completed_phases"]=i+1
        result["phase_count"]=len(phases)
        if progress is not None:
            progress({"point_sha256":pointsha,"completed_phases":i+1,"phase_count":len(phases),
                      "phase":t,"last_phase_values":result["phases"][-1] if "exception" not in report else None,
                      "last_error":report.get("exception"),"detail":detail})
    result["complete_requested_meshes"]=len(result["meshes"])==len(selected)
    result["all_phase_measurements_returned"]=len(result["phases"])==len(phases)
    result["finite_extrema"]={}
    for i,key in enumerate(columns[1:],1):
        values=[(row[i],row[0]) for row in result["phases"] if row[i] is not None and np.isfinite(row[i])]
        if values:
            lo,hi=min(values),max(values)
            result["finite_extrema"][key]={"min":lo[0],"min_phase":lo[1],"max":hi[0],"max_phase":hi[1]}
    result["index_file"]=body.put_json(folder/"index.json",result)
    return result
