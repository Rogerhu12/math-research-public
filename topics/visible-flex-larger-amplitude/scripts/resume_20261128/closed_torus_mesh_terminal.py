"""Double-periodic material torus terminal. All sampled normals and chords use the final field."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
import closed_body_mesh_terminal as surface
import closed_body_mesh_geometry as geom

class Torus:
    def __init__(self, periods, extras, orientation):
        if orientation not in (-1,1):raise ValueError("orientation must be +1 or -1")
        self.periods=periods
        s,v=[surface.nodes(0.,p,n,ex,True) for p,n,ex in zip(periods,(160,64),extras)]
        self.nodes=(s,v)
        self.u,self.v=np.meshgrid(s,v,indexing="ij")
        self.u=self.u.ravel();self.v=self.v.ravel();self.n=len(self.u)
        self.sign=np.full(self.n,orientation)
        self.grid={k:{"n":len(axis),"period":period,"little_endian_f64_sha256":surface.digest(np.asarray(axis,dtype="<f8").tobytes())}
                   for k,axis,period in zip(("s","v"),self.nodes,periods)}
        ids=np.arange(self.n,dtype="<i4").reshape(len(s),len(v))
        east=np.roll(ids,-1,axis=0);north=np.roll(ids,-1,axis=1);corner=np.roll(east,-1,axis=1)
        f=np.vstack([np.stack((ids,east,corner),axis=-1).reshape(-1,3),
                     np.stack((ids,corner,north),axis=-1).reshape(-1,3)])
        if orientation<0:f=f[:,[0,2,1]]
        self.faces=np.ascontiguousarray(f,dtype="<i4");f=self.faces
        directed=np.vstack((f[:,:2],f[:,1:],f[:,[2,0]]))
        self.edges,index,counts=np.unique(np.sort(directed,axis=1),axis=0,return_inverse=True,return_counts=True)
        balance=np.bincount(index,weights=np.where(directed[:,0]<directed[:,1],1.,-1.))
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(self.n,self.n)).tocsr()
        self.topology={"material":"two periodic coordinates","vertices":self.n,"edges":len(self.edges),
                      "triangles":len(f),"euler":self.n-len(self.edges)+len(f),
                      "components":int(connected_components(graph,directed=False,return_labels=False)),
                      "edges_without_two_incident_faces":int(np.count_nonzero(counts!=2)),
                      "edges_with_inconsistent_face_orientation":int(np.count_nonzero(balance)),
                      "faces_le_i32_sha256":surface.digest(f.tobytes()),"orientation":orientation}
    def address(self,i):return [int(i),"torus",float(self.u[i]),float(self.v[i])]
    def jets(self,evaluator,*args):
        pack=[]
        for a in range(0,self.n,512):
            u=self.u[a:a+512];v=self.v[a:a+512]
            jet=np.asarray(evaluator(u,v,*args),dtype=np.float64)
            if jet.shape!=(len(u),6,3) or not np.all(np.isfinite(jet)):raise ValueError("Invalid torus six-jet")
            pack.append(jet)
        return np.concatenate(pack)
    def seams(self,f,t):
        ans={}
        for j,name in enumerate(("s_period","v_period")):
            x=self.nodes[1-j];a=np.zeros_like(x);b=np.full_like(x,self.periods[j])
            J=f(a,x,t)-f(b,x,t) if j==0 else f(x,a,t)-f(x,b,t)
            ans[name]={"maxima":np.max(np.linalg.norm(J,axis=-1),axis=0).tolist()}
        return ans

def export_final(out,point_sha,times,period_s,period_v,evaluator,*,target_evaluator,mesh_times,
                 profile_extra=(),section_extra=(),progress=None,orientation=1):
    if len(point_sha)!=64 or any(x not in "0123456789abcdef" for x in point_sha):
        raise ValueError("a full actual lowercase point SHA256 is required")
    folder=Path(out)/"closed-body-mesh"
    folder.mkdir(parents=True,exist_ok=True)
    phases=sorted(set(map(float,times))|set(map(float,mesh_times))|{0.})
    selected=set(map(float,mesh_times))
    if not phases or phases[0]!=0. or not np.isfinite(phases).all():
        raise ValueError("phase-zero anchored finite times are required")
    mesh=Torus((period_s,period_v),(profile_extra,section_extra),orientation)
    target=surface.metric_data(mesh.jets(target_evaluator))
    result={"schema":"two-periodic-closed-material-torus-v1","point_sha256":point_sha,
            "scope":"All sampled material meridians and section rings with both periodic identifications. Reported finite-vertex, triangle and jet measurements use floating-point arithmetic.",
            "phase_unit":"radian","phase_detail_columns":
            ["phase","relative_gram_op","abs_principal_curvature","area_density_min","diameter",
             "maximum_ordered_inverse_normal_chord","vertex_hausdorff_vs_initial","finite_mesh_hausdorff_lower",
             "signed_volume","centred_polar_volume_moment","possible_extra_contact_pairs","zero_area_triangles","all_material_seams_maximum_sixjet_jump"],
            "topology":mesh.topology,"grid":mesh.grid,"phases":[],"details":[],"meshes":[],"errors":[]}
    p0=None
    for i,t in enumerate(phases):
        measurements={"point_sha256":point_sha,"phase":t}
        try:
            jet=mesh.jets(evaluator,t)
            p=jet[:,0]
            n,metrics=surface.metric_curvature(jet,target,mesh)
            seams=mesh.seams(evaluator,t)
            poly=surface.triangle_geometry(p,n,mesh)
            if t==0.:
                p0=p.copy()
                tree0=cKDTree(p0)
                e0=poly["largest_edge"]
            if t in selected:
                file=surface.write_mesh(folder/("phase-%03d.ply.gz"%i),p,mesh.faces,point_sha,t)
                result["meshes"].append({"phase":t,**file})
            diam=geom.diameter(p)
            chord=(geom.ordered_chords(p,n,mesh.edges) if not metrics["singular_physical_coordinates"]
                   else {"maximum":None,"scope":"unit smooth normal undefined at a singular material point"})
            contacts=geom.triangle_contacts(p,mesh.faces)
            held=(surface.held_distance(p,p0,tree0,poly["largest_edge"],e0)
                  if p0 is not None else {"vertex_hausdorff":None,"finite_mesh_lower":None})
            measurements.update(metrics=metrics,polyhedron=poly,diameter=diam,
                                ordered_normal_chords=chord,triangle_contacts=contacts,held=held,seam_jumps=seams)
            row=[t,metrics["relative_gram_operator_max"]["value"],metrics["absolute_principal_curvature_max"]["value"],
                 metrics["area_density_min"]["value"],diam["value"],chord["maximum"],held["vertex_hausdorff"],
                 held["finite_mesh_lower"],poly["signed_volume"],poly["centred_polar_volume_moment"],
                 sum(contacts["possible_contacts_by_shared_vertex_count"]),poly["zero_area_triangles"],
                 max(max(j["maxima"]) for j in seams.values())]
            result["phases"].append(row)
        except Exception as exc:
            measurements["exception"]={"type":type(exc).__name__,"message":str(exc)}
            result["errors"].append({"phase":t,**measurements["exception"]})
        detail=surface.put_json(folder/("phase-%03d-geometry.json"%i),measurements)
        result["details"].append({"phase":t,**detail})
        result["completed_phases"]=i+1
        result["phase_count"]=len(phases)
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
    result["index_file"]=surface.put_json(folder/"index.json",result)
    return result
