"""Terminal geometry of the R816 connector, the R655 grip, and the R680 eccentric outer shell."""
from pathlib import Path
import math
import numpy as np
from scipy.spatial import cKDTree, ConvexHull
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import closed_body_mesh_geometry as geom
import closed_body_mesh_terminal as common
import darboux_rigid_grip_and_eccentric_cap as caps


def rz(a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def ry(a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[c,0.,s],[0.,1.,0.],[-s,0.,c]])


class SphereMesh:
    def __init__(self,nring,nphi):
        self.n=2+nring*nphi
        ids=1+np.arange(nring*nphi,dtype=np.int32).reshape(nring,nphi)
        a,b=ids[:-1],ids[1:]
        nxt=lambda v:np.roll(v,-1,axis=-1)
        top=np.full(nphi,0,dtype=np.int32)
        bottom=np.full(nphi,self.n-1,dtype=np.int32)
        self.faces=np.ascontiguousarray(np.vstack((
            np.column_stack((top,ids[0],nxt(ids[0]))),
            np.stack((a,b,nxt(b)),axis=-1).reshape(-1,3),
            np.stack((a,nxt(b),nxt(a)),axis=-1).reshape(-1,3),
            np.column_stack((ids[-1],bottom,nxt(ids[-1]))))),dtype=np.int32)
        f=self.faces
        directed=np.vstack((f[:,:2],f[:,1:],f[:,[2,0]]))
        self.edges,inv,c=np.unique(np.sort(directed,axis=1),axis=0,return_inverse=True,return_counts=True)
        balance=np.bincount(inv,weights=np.sign(directed[:,1]-directed[:,0]))
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(self.n,self.n)).tocsr()
        self.topology=dict(material="two material disks with a common annulus; each rim appears once",
            vertices=self.n,edges=len(self.edges),triangles=len(f),euler=self.n-len(self.edges)+len(f),
            components=int(connected_components(graph,directed=False,return_labels=False)),
            edges_without_two_incident_faces=int(np.count_nonzero(c!=2)),
            edges_with_inconsistent_face_orientation=int(np.count_nonzero(balance)),
            faces_le_i32_sha256=common.digest(np.asarray(f,dtype="<i4").tobytes()))


class AnnulusNodes:
    def __init__(self,r,phi):
        a,b=np.meshgrid(r,phi,indexing="ij")
        self.r=a.ravel();self.phi=b.ravel()
        self.sign=np.ones(len(self.r))
    def address(self,i):
        return [int(i),"annulus",float(self.r[i]),float(self.phi[i])]


def rigid_jet(radius,angles):
    er=caps.direction(angles);ep=np.column_stack((-er[:,1],er[:,0],np.zeros(len(er))))
    return np.stack((radius*er,er,radius*ep,np.zeros_like(er),ep,-radius*er),axis=1)


def turn_jet(j,R,d):
    out=j@R
    out[:,0]+=d
    return out


def evaluate(annulus,rr,pp):
    pieces=[]
    for i in range(0,len(rr),384):
        block=np.asarray(annulus(rr[i:i+384],pp[i:i+384]),float)
        if block.shape!=(len(rr[i:i+384]),6,3) or not np.all(np.isfinite(block)):
            raise ValueError("nonfinite or incomplete material annulus six-jet")
        pieces.append(block)
    return np.concatenate(pieces)


def export_shell(out,point_sha,phases,mesh_times,annulus,target,theta,center,progress=None,radial_extra=()):
    folder=Path(out)/"closed-body-mesh";folder.mkdir(parents=True,exist_ok=True)
    phi=np.arange(96,dtype=float)*2*np.pi/96
    extras=np.asarray(radial_extra,dtype=float).ravel()
    rr=np.unique(np.r_[np.linspace(caps.A,caps.B,81),extras[(extras>caps.A)&(extras<caps.B)]])
    grid=AnnulusNodes(rr,phi);nphi=len(phi)
    rawE=np.asarray(target(grid.r),dtype=float)
    E=np.broadcast_to(rawE,grid.r.shape)
    if not np.all(np.isfinite(E)) or np.min(E)<=0:
        raise ValueError("fixed target fails the positive material metric condition")
    gu=(E,np.zeros_like(E),grid.r**2,grid.r*np.sqrt(E),None)
    inside,inside_n,gripinfo=caps.grip(phi)
    outer,outer_n,beta,outinfo=caps.outer(nphi)
    # The annulus owns both shared rims in the mesh. Report their numerical
    # world six-jet gaps to the actual rigid cap before using those vertices.
    pin=np.vstack((inside[-1,0],inside[-2:0:-1].reshape(-1,3)))
    nin=np.vstack((inside_n[-1,0],inside_n[-2:0:-1].reshape(-1,3)))
    pout=outer[nphi:];nout=outer_n[nphi:]
    nring=(len(pin)-1)//nphi+len(rr)+(len(pout)-1)//nphi
    mesh=SphereMesh(nring,nphi)
    C=np.asarray(center,dtype=float).ravel()
    if C.size==2:C=np.array([C[0],0.,C[1]])
    if C.size!=3 or not np.all(np.isfinite(C)):raise ValueError("invalid physical inner centre")
    tilt=ry(float(theta))
    phases=[float(t) for t in phases];selected=set(np.asarray(mesh_times,float).tolist())
    columns=["phase","relative_gram_op","abs_principal_curvature","minimum_annular_relative_area",
        "diameter","maximum_ordered_inverse_normal_chord","vertex_hausdorff_vs_initial",
        "finite_mesh_hausdorff_lower","signed_volume","centred_polar_volume_moment","possible_extra_contact_pairs",
        "zero_area_triangles","all_material_seams_maximum_sixjet_jump","fixed_negative_z_support_difference",
        "finite_mesh_euclidean_hausdorff_lower_from_diameter","finite_volume_difference",
        "finite_centered_polar_moment_difference","minimum_face_normal_alignment",
        "sampled_held_lower_over_D0_mesh","sampled_euclidean_lower_over_D0_mesh","relative_gram_op_vs_rotational_design_E",
        "convex_hull_volume","finite_mesh_euclidean_lower_from_hull_volume","hull_volume_roundoff_allowance"]
    result=dict(schema="r816-complete-physical-three-piece-sphere-v1",point_sha256=point_sha,
        phase_unit="radian",phase_detail_columns=columns,topology=mesh.topology,grid={
        "annular_radii":len(rr),"angles":nphi,"inner_nonpole_latitudes":len(inside)-1,
        "outer_nonpole_latitudes":len(beta)-1,"annular_radii_sha256":common.digest(np.asarray(rr,dtype="<f8").tobytes())},
        rigid_pieces=dict(grip=gripinfo,eccentric_convex_cap=outinfo),
        target=dict(primary="complete actual F0 metric at the same material radial and angular labels",
            design_rr="frozen positive E(r)",design_phiphi="r squared",design_cross=0,
            cap_reference="R655 and R680 material metrics transported by their exact respective rigid poses"),
        scope="The capped sphere, all contact and normal-chord tests, and both Hausdorff diagnostics use its actual Cartesian positions. Diameter and convex-hull volume comparisons give rigid-motion-independent bounds for exact polyhedra. The computed hull volume uses floating point and its stated allowance is heuristic. Smooth-surface enclosure and continuous-time reach require further bounds.",
        phases=[],details=[],meshes=[],errors=[])
    p0=tree0=edge0=D0=support0=vol0=mom0=initial_annular_metric=None
    hull0=ball0=None
    for i,t in enumerate(phases):
        details=dict(point_sha256=point_sha,phase=t)
        try:
            rot=rz(t);Q=rot@tilt@rot.T;d=rot@C
            # All row vectors are in the fixed inner grip frame. Material
            # angles advance by -t on the connector and retain both labels.
            j=turn_jet(evaluate(annulus,grid.r,np.mod(grid.phi-t,2*np.pi)),rot.T@Q,-d@Q)
            physical_metric=common.metric_data(j)
            if t==0.:
                initial_annular_metric=tuple(x.copy() for x in physical_metric)
            if initial_annular_metric is None:
                raise ValueError("initial material metric is unavailable at these labels")
            normals,metrics=common.metric_curvature(j,initial_annular_metric,grid)
            design_diff=tuple(physical_metric[k]-gu[k] for k in (0,1,2))
            design_error=common.extrema(common.max_relative_form(gu,design_diff),grid)
            p=np.vstack((pin,j[:,0],(pout-d)@Q));n=np.vstack((nin,normals,nout@Q))
            if len(p)!=mesh.n:raise ValueError("actual geometry and sphere topology disagree")
            z=j.reshape(len(rr),nphi,6,3)
            inner_expected=rigid_jet(caps.A,phi)
            outer_expected=turn_jet(rigid_jet(caps.B,phi),Q,-d@Q)
            seamangle=np.mod(-t,2*np.pi)
            seam=evaluate(annulus,rr,np.full_like(rr,seamangle))-evaluate(
                         annulus,rr,np.full_like(rr,seamangle+2*np.pi))
            gaps={key:np.max(np.linalg.norm(gap,axis=2),axis=0).tolist() for key,gap in (
                      ("inner_six_world_jets",z[0]-inner_expected),("outer_six_world_jets",z[-1]-outer_expected),
                      ("material_period",seam))}
            area=np.linalg.norm(np.cross(j[:,1],j[:,2]),axis=1)
            minarea=float(np.min(area/gu[3]))
            gram=metrics["relative_gram_operator_max"]["value"]
            annk=metrics["absolute_principal_curvature_max"]["value"]
            if gram is None or annk is None:
                raise ArithmeticError("actual annular metric or curvature undefined")
            curv=max(annk,gripinfo["exact_curvature_upper"],outinfo["maximum_sampled_offset_curvature"])
            poly=common.triangle_geometry(p,n,mesh)
            diam=geom.diameter(p)
            if metrics["singular_physical_coordinates"]:
                chord={"maximum":None,"scope":"the smooth normal at a sampled singular point is undefined"}
            else:
                chord=geom.ordered_chords(p,n,mesh.edges)
            contacts=geom.triangle_contacts(p,mesh.faces)
            support=-float(np.min(p[:,2]))
            hull_volume=float(ConvexHull(p).volume)
            ball_center=(p.max(axis=0)+p.min(axis=0))/2
            hull_ball=float(np.linalg.norm(p-ball_center,axis=1).max())
            if t==0.:
                p0=p.copy();tree0=cKDTree(p0);edge0=poly["largest_edge"];D0=diam["value"]
                support0=support;vol0=poly["signed_volume"];mom0=poly["centred_polar_volume_moment"]
                hull0=hull_volume;ball0=hull_ball
            if p0 is None:raise ValueError("initial phase has no whole-sphere measurement")
            held=common.held_distance(p,p0,tree0,poly["largest_edge"],edge0)
            supportdelta=abs(support-support0)
            heldlower=max(held["finite_mesh_lower"],supportdelta)
            diameter_lower=.5*abs(diam["value"]-D0)
            # Convex hull is 1-Lipschitz in Hausdorff distance. If K fits in a
            # ball of radius R, the surface area of K+tB is <=4*pi*(R+t)^2
            # by monotonicity for convex bodies. Integration bounds its volume
            # increment. Use the radius of the smaller-volume hull, after any
            # rigid motion, and solve the resulting cubic without cancellation.
            R=ball0 if hull0<=hull_volume else hull_ball
            pad=65536*np.finfo(float).eps*max(1.,abs(hull0),abs(hull_volume),R**3)
            delta=max(0.,abs(hull_volume-hull0)-pad)*3/(4*np.pi)
            root=float(np.cbrt(R**3+delta))
            hull_lower=delta/(root*root+root*R+R*R)
            euclidlower=max(diameter_lower,hull_lower)
            mom=poly["centred_polar_volume_moment"]
            mdiff=None if mom0 is None or mom is None else abs(mom-mom0)
            if t in selected:
                wrote=common.write_mesh(folder/("phase-%03d.ply.gz"%i),p,mesh.faces,point_sha,t)
                result["meshes"].append(dict(phase=t,**wrote))
            details.update(annulus=metrics,comparison_to_rotational_design=design_error,minimum_annular_relative_area=minarea,cap_metric_error=0.,
                max_sampled_or_explicit_principal_curvature=curv,polyhedron=poly,diameter=diam,
                ordered_normal_chords=chord,triangle_contacts=contacts,world_rim_and_period_gaps=gaps,
                held=held,negative_z_support=support,grip_open_axial_diameter_lower=.201,
                finite_mesh_frame_free_diameter_lower=diameter_lower,finite_mesh_frame_free_hull_volume_lower=hull_lower,
                hull_volume=hull_volume,hull_containing_radius=hull_ball,hull_difference_allowance=pad)
            result["phases"].append([t,gram,curv,minarea,diam["value"],chord["maximum"],
                held["vertex_hausdorff"],heldlower,poly["signed_volume"],mom,
                sum(contacts["possible_contacts_by_shared_vertex_count"]),poly["zero_area_triangles"],
                max(max(v) for v in gaps.values()),supportdelta,diameter_lower,
                abs(poly["signed_volume"]-vol0),mdiff,poly["minimum_face_normal_alignment"],
                heldlower/D0,euclidlower/D0,design_error["value"],hull_volume,hull_lower,pad])
        except Exception as exc:
            details["exception"]={"type":type(exc).__name__,"message":str(exc)}
            result["errors"].append({"phase":t,**details["exception"]})
        file=common.put_json(folder/("phase-%03d-geometry.json"%i),details)
        result["details"].append(dict(phase=t,**file));result["completed_phases"]=i+1
        result["phase_count"]=len(phases)
        if progress is not None:
            progress(dict(point_sha256=point_sha,completed_phases=i+1,phase_count=len(phases),phase=t,
                last_phase_values=result["phases"][-1] if "exception" not in details else None,
                last_error=details.get("exception"),detail=file))
    result["complete_requested_meshes"]=len(result["meshes"])==len(selected)
    result["all_phase_measurements_returned"]=len(result["phases"])==len(phases)
    result["finite_extrema"]={}
    for k,label in enumerate(columns[1:],1):
        vals=[(row[k],row[0]) for row in result["phases"] if row[k] is not None and np.isfinite(row[k])]
        if vals:
            lo,hi=min(vals),max(vals)
            result["finite_extrema"][label]=dict(min=lo[0],min_phase=lo[1],max=hi[0],max_phase=hi[1])
    if D0 is not None:
        result["initial_mesh_diameter"]=D0
        result["fixed_grip_diameter_lower_over_initial_mesh_D"]=.201/D0
    result["index_file"]=common.put_json(folder/"index.json",result)
    return result
