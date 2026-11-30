"""Whole R1067 mast, fitted annulus, fixed housing and marked floor, with common seam rings and physical Cartesian polar jets."""
from pathlib import Path
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull, cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "resume_20261128"))
import closed_body_mesh_geometry as geom
import closed_body_mesh_terminal as common


import r1067_rigid_mast_and_fixed_housing as mast
TAU = 2 * np.pi


def read(world, chart, u, q, phase):
    u, q = np.broadcast_arrays(u, q)
    out = []
    for start in range(0, u.size, 384):
        us = u.ravel()[start:start + 384]
        qs = q.ravel()[start:start + 384]
        val = np.asarray(getattr(world, chart)(us, qs, float(phase)), dtype=float)
        if val.shape != (len(us), 6, 3) or not np.all(np.isfinite(val)):
            raise ValueError("invalid actual " + chart + " paired six-jet")
        out.append(val)
    return np.concatenate(out).reshape(u.shape + (6, 3))


def pole(world, chart, phase):
    # Each actual pole lies in its own Cartesian polar cap. Near u=0, its
    # genuine planar radius is u times the indicated material chart scale.
    # Three actual first/second radial derivatives determine both Cartesian jets.
    q = np.array([0., np.pi / 2, np.pi / 4])
    j = read(world, chart, np.zeros(3), q, phase)
    width = np.full(3,mast.TOP_SCALE if chart=="top" else mast.BOTTOM_RADIUS)
    first = j[:, 1] / width[:, None]
    second = j[:, 3] / width[:, None] ** 2
    cross = second[2] - .5 * (second[0] + second[1])
    return np.stack((j[0, 0], first[0], first[1], second[0], cross, second[1]))


class Mesh:
    def __init__(self, world, nr, nq):
        landmarks = {str(k): (str(v[0]), float(v[1]), float(v[2]) % TAU)
                     for k, v in world.landmark_parameters().items()}
        self.landmarks = landmarks
        self.q = common.nodes(0., TAU, nq, [m[2] for m in landmarks.values()], True)
        charts, names, us = [], [], []
        top = mast.top_breaks()
        side = mast.side_breaks()
        pieces = (
            ("top",top,("crown-disk","crown-offset","cylinder-upper","shaft","foot","active-annulus"),
             (max(5,nr//12),max(14,nr//3),max(6,nr//9),max(24,nr//2),max(16,nr//3),nr)),
            ("side",side,("upper-flat","upper-offset","wall","lower-offset"),
             (max(5,nr//12),max(14,nr//3),max(16,nr//3),max(14,nr//3))))
        for chart,edges,piece_names,counts in pieces:
            marks = [u for name,u,_ in landmarks.values() if name==chart]
            for name,lo,hi,num in zip(piece_names,edges[:-1],edges[1:],counts):
                samples=common.nodes(lo,hi,num,[m for m in marks if lo<m<hi])
                for t in samples[1:]:
                    charts.append(chart)
                    names.append(chart+"-"+name)
                    us.append(np.full(len(self.q),t))
        marks = [u for chart,u,_ in landmarks.values() if chart=="bottom"]
        for t in common.nodes(0.,1.,max(32,nr//2),marks)[-2:0:-1]:
            charts.append("bottom")
            names.append("bottom")
            us.append(np.full(len(self.q),t))
        self.ring_names = np.asarray(names)
        self.ring_charts = np.array(charts)
        self.u = np.stack(us)
        self.psi = np.broadcast_to(self.q, self.u.shape)
        rings = 1 + np.arange(self.u.size, dtype="<i4").reshape(self.u.shape)
        nxt = np.roll(rings, -1, axis=1)
        count = self.u.size + 2
        self.faces = np.vstack((np.column_stack((np.zeros(len(self.q)), rings[0], nxt[0])),
            np.stack((rings[:-1], rings[1:], nxt[1:]), axis=-1).reshape(-1, 3),
            np.stack((rings[:-1], nxt[1:], nxt[:-1]), axis=-1).reshape(-1, 3),
            np.column_stack((rings[-1], np.full(len(self.q), count-1), nxt[-1])))).astype("<i4")
        directed = np.vstack((self.faces[:, :2], self.faces[:, 1:], self.faces[:, [2, 0]]))
        self.edges, inverse, ct = np.unique(np.sort(directed, axis=1), axis=0,
                                            return_inverse=True, return_counts=True)
        balance = np.bincount(inverse, weights=np.sign(directed[:, 1] - directed[:, 0]))
        graph = coo_matrix((np.ones(len(self.edges), dtype=np.uint8), self.edges.T),
                           shape=(count, count)).tocsr()
        self.facts = dict(vertices=count, edges=len(self.edges), faces=len(self.faces),
            components=int(connected_components(graph, directed=False, return_labels=False)),
            euler=count-len(self.edges)+len(self.faces), wrong_edge_incidence=int(np.sum(ct != 2)),
            wrong_edge_orientation=int(np.count_nonzero(balance)),
            face_i32_sha256=common.digest(self.faces.tobytes()), angular_nodes=len(self.q),
            radial_rings={k: int(np.sum(self.ring_charts == k)) for k in ("top","side","bottom")},
            angular_f64_sha256=common.digest(self.q.astype("<f8").tobytes()),
            top_material_seams=top.tolist(), side_material_seams=side.tolist(),
            piece_rings={name:int(np.sum(self.ring_names==name)) for name in np.unique(self.ring_names)},
            radial_f64_sha256=common.digest(self.u.astype("<f8").tobytes()))
        self.labels = np.concatenate((np.array(["top-pole"]), np.repeat(self.ring_names, len(self.q)),
                                      np.array(["bottom-pole"])))
        self.sign = np.where(np.char.startswith(self.labels, "bottom"), -1., 1.)

    def address(self, i):
        i = int(i)
        if i in (0, self.u.size+1):
            return dict(vertex=i, chart=str(self.labels[i]), cartesian=[0., 0.])
        a, b = divmod(i-1, len(self.q))
        return dict(vertex=i, chart=str(self.ring_charts[a]), piece=str(self.ring_names[a]), u=float(self.u[a,b]), psi=float(self.q[b]))

    def jets(self, world, phase):
        rings = np.empty(self.u.shape + (6, 3))
        for chart in ("top", "side", "bottom"):
            ids = self.ring_charts == chart
            rings[ids] = read(world, chart, self.u[ids], self.psi[ids], phase)
        return np.concatenate((pole(world,"top",phase)[None], rings.reshape(-1,6,3),
                               pole(world,"bottom",phase)[None]))


def material_forms(j, own, other, mesh):
    g = common.metric_data(j)
    normals = g[4] * mesh.sign[:, None] / np.where(g[3] > 0, g[3], 1.)[:, None]
    second = tuple(geom.rowdot(normals, j[:, i]) for i in (3,4,5))
    k = common.max_relative_form(g, second)
    def relative(target):
        diff = tuple(g[i] - target[i] for i in range(3))
        return common.max_relative_form(target, diff)
    cur, orig = relative(own), relative(other)
    ratio = np.divide(g[3], own[3], out=np.full_like(g[3], np.nan), where=own[3] > 0.)
    def at(values, ids, largest=True):
        valid = ids[np.isfinite(values[ids])]
        if not len(valid):
            return dict(value=None, address=None, undefined=len(ids))
        i = int(valid[np.argmax(values[valid]) if largest else np.argmin(values[valid])])
        return dict(value=float(values[i]), address=mesh.address(i), undefined=int(len(ids)-len(valid)))
    def subset(ids):
        return dict(own_initial_relative_gram=at(cur,ids), original_initial_relative_gram=at(orig,ids),
                    principal_absmax=at(k,ids), area_ratio_minimum=at(ratio,ids,False))
    report = subset(np.arange(len(j)))
    report["pieces"] = {chart: subset(np.flatnonzero(mesh.labels == chart))
                        for chart in np.unique(mesh.labels)}
    i = report["own_initial_relative_gram"]["address"]
    if i is not None:
        k0 = i["vertex"]
        a,b,c = (g[m][k0]-own[m][k0] for m in range(3))
        uu,uq,_,area,_ = (v[k0] for v in own)
        q0 = uq / uu
        report["worst_own_gram_in_radial_orthonormal_frame"] = [
            float(a/uu), float((b-q0*a)/area),float((c-2*q0*b+q0*q0*a)*uu/area**2)]
    report["invalid_normals"] = int(np.sum(g[3] <= 0))
    return normals, report


def nearest_other(tree, queries):
    distances, ids = tree.query(queries, k=2)
    k = np.where(ids[:,0] == np.arange(len(queries)), 1, 0)
    idx = np.arange(len(queries))
    return distances[idx,k], ids[idx,k]


def balls(p, n, tree, radius, mesh):
    plus, minus = p+radius*n, p-radius*n
    def record(dist, ids, target):
        i = int(np.argmin(dist))
        return dict(min_distance=float(dist[i]), required=float(target),
                    shortfall=float(max(0., target-dist[i])),
                    center=mesh.address(i), other=mesh.address(ids[i]),
                    centers_with_strict_shortfall=int(np.sum(dist < target)))
    def query(tr, queries, target):
        d, ids = nearest_other(tr,queries)
        return record(d, ids, target)
    return dict(radius=float(radius), positive_center_to_surface=query(tree,plus,radius),
                negative_center_to_surface=query(tree,minus,radius),
                positive_to_negative_centers=query(cKDTree(minus),plus,2*radius))


def quotient(p, p0, d, d0, h0):
    x, y = p-p.mean(axis=0), p0-p0.mean(axis=0)
    u, _, vt = np.linalg.svd(x.T@y)
    rot = u@vt
    upper = float(np.max(np.linalg.norm(x@rot-y, axis=1)))
    hull = float(ConvexHull(p).volume)
    # Steiner volume on convex hulls applies for every rigid isometry, including reflection.
    bound_radius = max(float(np.linalg.norm(x,axis=1).max()),h0[1])
    vol_lower = min(bound_radius, abs(hull-h0[0])/(16*np.pi*bound_radius**2))
    return dict(diameter_lower=.5*abs(d-d0), convex_volume_lower=vol_lower,
        finite_PL_lower=max(.5*abs(d-d0),vol_lower), actual_corresponding_triangles_upper=upper,
        orthogonal_fit_determinant=float(np.linalg.det(rot)), convex_hull_volume=hull)


def attempt(fn, errors, name):
    try:
        return fn()
    except Exception as exc:
        errors.append(dict(where=name, type=type(exc).__name__,message=str(exc)))
        return None


def json_ready(v, problems, path=()):
    if isinstance(v,dict):
        return {str(k):json_ready(x,problems,path+(str(k),)) for k,x in v.items()}
    if isinstance(v,(list,tuple)):
        return [json_ready(x,problems,path+(i,)) for i,x in enumerate(v)]
    if isinstance(v,np.ndarray):
        return json_ready(v.tolist(),problems,path)
    if isinstance(v,np.generic):
        return json_ready(v.item(),problems,path)
    if isinstance(v,float) and not np.isfinite(v):
        kind = "NaN" if np.isnan(v) else ("+Infinity" if v>0 else "-Infinity")
        problems.append(dict(path=list(path), ieee_class=kind))
        return None
    return v


def export(out_dir, pointsha, phase_values, mesh_phases, world, initial_world, *, progress=None,
           nr=73, nq=96):
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    mesh = Mesh(world,nr,nq)
    own = mesh.jets(world,0.)
    old = mesh.jets(initial_world,0.)
    own_g, old_g = common.metric_data(own), common.metric_data(old)
    p0 = own[:,0]; tree0 = cKDTree(p0)
    d0 = geom.diameter(p0)
    n0, _ = material_forms(own,own_g,old_g,mesh)
    edge0 = common.triangle_geometry(p0,n0,mesh)["largest_edge"]
    base_errors=[]
    h0 = attempt(lambda:(float(ConvexHull(p0).volume),float(np.linalg.norm(
        p0-p0.mean(axis=0),axis=1).max())),base_errors,"initial_convex_hull")
    grip0 = np.asarray(world.grip_pair(0.))
    index = dict(schema="r1067-mast-fixed-housing-whole-sphere-v1",point_sha256=pointsha,
        topology=mesh.facts, initial_mesh_D=d0["value"], initial_diameter_witness=d0,
        requested_phases=len(phase_values),requested_meshes=len(mesh_phases),phases=[],meshes=[],
        detail_files=[],errors=[],initial_diagnostic_errors=base_errors,landmarks=mesh.landmarks,
        measurement_scope="Actual finite whole images and six jets. Normal comparisons include all material vertices. PL Hausdorff and Euclidean quotient bounds refer to the closed triangulated images.")
    for i, alpha in enumerate(phase_values):
        a = float(alpha); errors=[]; row=dict(phase=a); detail=dict(phase=a)
        try:
            j = own if a == 0. else mesh.jets(world,a)
            p = j[:,0]
            if any(abs(a-t)<1e-13 for t in mesh_phases):
                m = attempt(lambda:common.write_mesh(folder/("phase-%03d.ply.gz"%i),p,mesh.faces,pointsha,a),
                            errors,"complete_binary_mesh")
                if m is not None:
                    index["meshes"].append(dict(phase=a,**m))
            n, forms = material_forms(j,own_g,old_g,mesh)
            detail["six_jet_geometry"] = forms
            for key in ("own_initial_relative_gram","original_initial_relative_gram","principal_absmax",
                        "area_ratio_minimum"):
                row[key]=forms[key]["value"]
            poly = attempt(lambda:common.triangle_geometry(p,n,mesh),errors,"polyhedron")
            d = attempt(lambda:geom.diameter(p),errors,"diameter")
            tree = cKDTree(p)
            detail.update(polyhedron=poly,diameter=d,
                          joins=attempt(lambda:world.joins(mesh.q,a),errors,"actual_join_jets"))
            if not forms["invalid_normals"]:
                chord = attempt(lambda:geom.ordered_chords(p,n,mesh.edges),errors,"ordered_normal_chords")
                detail["ordered_chords"] = chord
                if chord is not None:
                    row["inverse_normal_chord"] = chord["maximum"]
                    row["coincident_material_pairs"] = chord["distinct_material_coincident_pairs"]
                    detail["ordered_chord_witness"] = ([mesh.address(v) for v in chord["ordered_vertices"]]
                        if chord["ordered_vertices"] is not None else None)
                detail["normal_balls"] = attempt(lambda:balls(p,n,tree,.03*d0["value"],mesh),
                                                 errors,"whole_material_normal_balls")
            contacts = attempt(lambda:geom.triangle_contacts(p,mesh.faces),errors,"triangle_contacts")
            detail["contacts"] = contacts
            if contacts is not None:
                row["possible_triangle_contacts"] = sum(contacts["possible_contacts_by_shared_vertex_count"])
            if d is not None:
                row["diameter"] = d["value"]
                row["diameter_quotient_lower"] = .5*abs(d["value"]-d0["value"])
                if h0 is not None:
                    q = attempt(lambda:quotient(p,p0,d["value"],d0["value"],h0),errors,"reflection_quotient")
                    detail["euclidean_quotient"] = q
                    if q is not None:
                        row["finite_PL_euclidean_lower"] = q["finite_PL_lower"]
                        row["finite_PL_euclidean_upper"] = q["actual_corresponding_triangles_upper"]
            if poly is not None:
                held = attempt(lambda:common.held_distance(p,p0,tree0,poly["largest_edge"],edge0),
                               errors,"held_whole_images")
                detail["held"] = held
                if held is not None:
                    row["finite_PL_held_lower"] = held["finite_mesh_lower"]
                    row["finite_PL_held_upper"] = held["finite_mesh_upper"]
                    row["held_over_initial_D"] = held["finite_mesh_lower"]/d0["value"]
            grip = attempt(lambda:np.asarray(world.grip_pair(a)),errors,"actual_grip_pair")
            if grip is not None:
                row["grip_pair_diameter"]=float(np.linalg.norm(grip[0]-grip[1]))
                row["grip_over_initial_D"]=row["grip_pair_diameter"]/d0["value"]
                row["grip_pair_material_motion"]=float(np.max(np.linalg.norm(grip-grip0,axis=-1)))
            detail["tip"] = attempt(lambda:np.asarray(world.tip(a)).tolist(),errors,"tip")
            # Linear support extrema over a triangle occur at its vertices.
            tip0 = np.asarray(world.tip(0.))
            directions = list(np.eye(3))
            if detail["tip"] is not None:
                directions.append(np.asarray(detail["tip"])-tip0)
            if detail["tip"] is not None:
                axis0=tip0/np.linalg.norm(tip0)
                axis=np.asarray(detail["tip"])/np.linalg.norm(detail["tip"])
                perpendicular=axis-np.dot(axis,axis0)*axis0
                if np.linalg.norm(perpendicular)>1e-14:
                    directions.append(perpendicular)
            dirs = np.stack([v/np.linalg.norm(v) for v in directions if np.linalg.norm(v)>0])
            dirs = np.concatenate((dirs,-dirs))
            pat, oldat = p@dirs.T, p0@dirs.T
            gain = pat.max(axis=0)-oldat.max(axis=0)
            k = int(np.argmax(np.abs(gain)))
            detail["whole_PL_support_difference"] = dict(direction=dirs[k].tolist(),
                signed_difference=float(gain[k]),current=mesh.address(np.argmax(pat[:,k])),
                initial=mesh.address(np.argmax(oldat[:,k])))
            row["finite_PL_support_held_lower"]=float(abs(gain[k]))
            row["finite_PL_held_lower"]=max(row.get("finite_PL_held_lower",0.),float(abs(gain[k])))
            row["held_over_initial_D"]=row["finite_PL_held_lower"]/d0["value"]
            detail["landmark_world_points"] = attempt(lambda:{k:read(world,name,u,q,a)[0].tolist()
                for k,(name,u,q) in mesh.landmarks.items()},errors,"actual_marked_points")
            if hasattr(world,"continuous_bounds"):
                detail["continuous_bounds"] = attempt(lambda:world.continuous_bounds(a),errors,
                                                       "continuous_physical_certificate")
            index["phases"].append(row)
        except Exception as exc:
            errors.append(dict(where="physical_field",type=type(exc).__name__,message=str(exc)))
        detail.update(whole_metrics=row,errors=errors)
        invalid = []
        clean = json_ready(detail,invalid)
        if invalid:
            errors.append(dict(where="nonfinite_observations",fields=invalid))
            clean["errors"] = errors
        if errors:
            index["errors"].append(dict(phase=a,errors=errors))
        saved = common.put_json(folder/("phase-%03d-geometry.json"%i),clean)
        index["detail_files"].append(dict(phase=a,**saved))
        if progress:
            progress(dict(phase=a,completed_phases=len(index["phases"]),completed_meshes=len(index["meshes"]),
                          detail_file=saved,row=clean["whole_metrics"],errors=errors))
    index["completed_phases"]=len(index["phases"])
    index["extrema"]={}
    for key in sorted({k for row in index["phases"] for k in row} - {"phase"}):
        vals=[(row[key],row["phase"]) for row in index["phases"] if row.get(key) is not None]
        if vals:
            lo,hi=min(vals),max(vals)
            index["extrema"][key]=dict(minimum=lo[0],minimum_phase=lo[1],maximum=hi[0],maximum_phase=hi[1])
    invalid=[]
    clean=json_ready(index,invalid)
    if invalid:
        clean["nonfinite_index_fields"]=invalid
    clean["index_file"]=common.put_json(folder/"closed-geometry-index.json",clean)
    return clean
