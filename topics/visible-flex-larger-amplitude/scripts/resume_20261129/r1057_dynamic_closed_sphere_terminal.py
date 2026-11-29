"""Whole bonded sphere with one copy of each rim. Terminal files remain on the public runner."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree,ConvexHull
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"resume_20261128"))
import closed_body_mesh_geometry as geom
import closed_body_mesh_terminal as common
import r1028_elliptic_grip_and_registered_caps as caps
from r1028_registered_two_height_annulus import A,B,TAU,rot_y,rot_z
from r1028_two_frame_static_measurements import grid,true_charts,meridians
from r1028_two_chart_gram_inverse import physical,relop


from r1028_whole_registered_static_sphere import Topology, planar_jet, field_note
from r1057_fixed_metric_physical_variation import Metric, dot


def angular_nonplanarity(points,q):
    offset=points-points.mean(axis=1,keepdims=True)
    cov=np.einsum("rqi,rqj->rij",offset,offset)/len(q)
    eig,V=np.linalg.eigh(cov)
    deviation=np.max(abs(np.einsum("rqi,ri->rq",offset,V[:,:,0])),axis=1)
    ids=np.array([0,len(q)//4,len(q)//2,3*len(q)//4])
    p=points[:,ids]
    triple=abs(np.einsum("ri,ri->r",np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),p[:,3]-p[:,0]))
    # Expand the tetrahedron determinant along the column of signed distances to any plane.
    # Each of the four absolute cofactors is bounded by the squared maximum pair separation.
    d2=np.max(np.sum((p[:,:,None]-p[:,None,:])**2,axis=-1),axis=(1,2))
    lower=np.divide(triple,4*d2,out=np.zeros_like(triple),where=d2>0)
    return deviation,lower,ids


def terminal(folder,field,phases,mesh_phases,progress,nr=73,nq=96,cap_level=2,meshes=True,full=True):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    d,z=field.donor.d,field.donor.z
    old_d,old_z=d,z
    point=field.identity()
    t=grid(d,nr,nq);r,q=t.r,t.q
    tile=field.space.grid(r,q)
    frame=Metric(t.jets(z))
    inside,inn,outer,outn,pole,polen,caps_info=caps.rigid_rings(q,cap_level)
    topo=Topology(len(inside)+len(r)+len(outer),nq)
    g0=physical(t.jets(z))[3];original=physical(old_d.tile(r,q).jets(old_z))[3]
    _,_,E=t.profile(z);rr=r[:,None]
    design=np.stack(np.broadcast_arrays(E[:,None]+0*g0[...,0],0*g0[...,1],rr*rr+0*g0[...,2]),axis=-1)
    inn_Q=rot_y(d.theta);ing=np.vstack(([[0.,0.,0.]],inside.reshape(-1,3)))@inn_Q.T
    ingn=np.vstack(([[0.,0.,1.]],inn.reshape(-1,3)))@inn_Q.T
    outside=np.vstack((outer.reshape(-1,3),pole));oun=np.vstack((outn.reshape(-1,3),polen))
    index=dict(schema="r1057-time-dependent-true-fixed-initial-closed-sphere-v1",point_sha256=point,topology=topo.facts,
               grids=dict(radial=len(r),angular=nq,cap_level=cap_level),requests=len(phases),phases=[],meshes=[],detail_files=[],
               errors=[],actual_fixed_donor=field.donor.identity,macro=field.donor.macro,caps=caps_info,endpoint_lengths=field_note(lambda:meridians(d,z,r,q,(old_d,old_z))),static_donor_only_two_height=field_note(lambda:true_charts(t,z)),
               measurement_scope="All ordered normal chords and PL contacts use actual world points; numeric geometry is finite. Rigid cap jets/metric use the actual elliptic section, Fresnel rounded side, raised tip and four lower marks.")
    p0=tree0=edge0=d0=vol0=hull0=None;initial_tip=None
    marks=np.asarray(caps_info["mark_xyz"]);old_marks=marks.copy()
    for i,al in enumerate(phases):
        al=float(al);details=dict(phase=al);row=dict(phase=al)
        try:
            align,turn=field.donor.pose(al)
            base=field.donor.jets(r,q,al)
            j=base if al==0. else base+tile.apply(field.at(al))
            n,area,_,g,k,_=physical(j)
            points=np.vstack((ing,j[:,:,0].reshape(-1,3),outside@align.T))
            normals=np.vstack((ingn,n.reshape(-1,3),oun@align.T))
            op=relop(g,g0);ind=np.unravel_index(np.argmax(op),op.shape)
            tip=align@np.array([caps.TIP,0.,caps.LIFT])
            rigid_k=max(caps_info["top_hessian"],caps_info["side_principal"],caps_info["bottom_hessian"])
            u,v=frame.tangents(j)
            g3=np.stack((dot(u,u)-1,dot(u,v),dot(v,v)-1),axis=-1)
            plane,volume,labels=angular_nonplanarity(j[:,:,0],q)
            vp=int(np.argmax(volume));ip=int(np.argmax(plane))
            row.update(static_orbit_baseline_gram=float(np.max(relop(physical(base)[3],g0))),
                       rr_true_unit_error=float(np.max(abs(g3[...,0]))),mixed_true_unit_error=float(np.max(abs(g3[...,1]))),
                       angular_true_unit_error=float(np.max(abs(g3[...,2]))),three_unit_entries_at_worst=g3[ind].tolist(),
                       maximum_cartesian_phase_displacement_from_static_orbit=float(np.max(np.linalg.norm(j[:,:,0]-base[:,:,0],axis=-1))),
                       best_rms_plane_max_deviation=float(plane[ip]),best_rms_plane_material_radius=float(r[ip]),
                       tetrahedron_any_plane_lower=float(volume[vp]),tetrahedron_material=[float(r[vp]),q[labels].tolist()],
                       actual_initial_gram=float(np.max(op)),fixed_original_F0_gram=float(np.max(relop(g,original))),
                frozen_rotational_metric=float(np.max(relop(g,design))),principal_absmax=float(max(rigid_k,np.max(abs(k)))),
                annulus_area_min=float(np.min(area/(rr*np.sqrt(E[:,None])))),true_grip_max_motion=0.,
                worst_material=[float(r[ind[0]]),float(q[ind[1]])],actual_tip_z=float(tip[2]))
            jstart=planar_jet(A,q,inn_Q);jend=planar_jet(B,q,align)
            raw=field.jets(r,np.array([0.,TAU]),al)
            details["seams"]=dict(inner=np.max(np.linalg.norm(j[0]-jstart,axis=-1),axis=0).tolist(),
                                   outer=np.max(np.linalg.norm(j[-1]-jend,axis=-1),axis=0).tolist(),
                                   material_period=np.max(np.linalg.norm(raw[:,1]-raw[:,0],axis=-1),axis=0).tolist())
            row["sixjet_jump"]=max(max(v) for v in details["seams"].values())
            # Preserve a requested true complete mesh independently of subsequent diagnostics.
            if meshes and any(abs(al-x)<1e-13 for x in mesh_phases):
                mf=field_note(lambda:common.write_mesh(folder/("phase-%03d.ply.gz"%i),points,topo.faces,point,al))
                if "error" in mf:details["mesh_error"]=mf
                else:index["meshes"].append(dict(phase=al,**mf))
            if i==0:
                p0=points.copy();tree0=cKDTree(p0);initial_tip=float(np.max(points[:,2]))
            poly=field_note(lambda:common.triangle_geometry(points,normals,topo))
            diam=field_note(lambda:geom.diameter(points))
            chord=field_note(lambda:geom.ordered_chords(points,normals,topo.edges))
            contacts=field_note(lambda:geom.triangle_contacts(points,topo.faces)) if full else None
            hull=field_note(lambda:{"volume":float(ConvexHull(points).volume),"radius":float(np.max(np.linalg.norm(points,axis=1)))}) if full else None
            details.update(polyhedron=poly,diameter=diam,ordered_chords=chord,triangle_contacts=contacts,hull=hull)
            if i==0:
                edge0=poly.get("largest_edge");d0=diam.get("value");vol0=poly.get("signed_volume");hull0=hull
            if "largest_edge" in poly and edge0 is not None:
                held=field_note(lambda:common.held_distance(points,p0,tree0,poly["largest_edge"],edge0))
                details["held"]=held
            else:held={}
            support=max(0.,float(np.max(points[:,2]))-initial_tip) if initial_tip is not None else None
            lower=max(held.get("finite_mesh_lower",0.),support) if support is not None else None
            quotient=.5*abs(diam["value"]-d0) if "value" in diam and d0 is not None else None
            if hull and hull0 and "volume" in hull and "volume" in hull0:
                # For convex bodies embedded in radius R, volume grows under t-offset
                # by at most 4*pi*t*(R+t)^2, also after any rigid registration.
                R=max(hull["radius"],hull0["radius"]);dv=abs(hull["volume"]-hull0["volume"])
                candidate=min(R,dv/(16*np.pi*R**2)) if R else 0.
                quotient=max(quotient or 0.,candidate)
            row.update(diameter=diam.get("value"),inverse_normal_chord=chord.get("maximum"),
                coincident_material_points=chord.get("distinct_material_coincident_pairs"),
                possible_triangle_contacts=(sum(contacts["possible_contacts_by_shared_vertex_count"]) if isinstance(contacts,dict) and "possible_contacts_by_shared_vertex_count" in contacts else None),
                registered_support_gain=support,finite_PL_held_lower=lower,finite_PL_euclidean_lower=quotient,
                signed_volume_difference=(abs(poly["signed_volume"]-vol0) if "signed_volume" in poly and vol0 is not None else None),
                minimum_face_normal_alignment=poly.get("minimum_face_normal_alignment"),
                held_over_initial_D=(lower/d0 if lower is not None and d0 else None),grip_over_initial_D=2*A/d0 if d0 else None)
            details["outer_registered_marks"]=(old_marks@align.T).tolist()
            index["phases"].append(row)
        except Exception as exc:
            err=dict(phase=al,error=type(exc).__name__,message=str(exc))
            details["world_error"]=err;index["errors"].append(err)
        details["whole_metrics"]=row
        f=common.put_json(folder/("phase-%03d-geometry.json"%i),details)
        index["detail_files"].append(dict(phase=al,**f))
        if progress:progress(dict(phase=al,completed=i+1,count=len(phases),row=row,mesh_count=len(index["meshes"])))
    keys=("static_orbit_baseline_gram","rr_true_unit_error","mixed_true_unit_error","angular_true_unit_error",
          "maximum_cartesian_phase_displacement_from_static_orbit","best_rms_plane_max_deviation","tetrahedron_any_plane_lower","actual_initial_gram","fixed_original_F0_gram","frozen_rotational_metric","principal_absmax",
          "annulus_area_min","true_grip_max_motion","sixjet_jump","inverse_normal_chord","possible_triangle_contacts",
          "finite_PL_held_lower","finite_PL_euclidean_lower","held_over_initial_D","grip_over_initial_D","minimum_face_normal_alignment")
    index["extrema"]={}
    for key in keys:
        vals=[(a[key],a["phase"]) for a in index["phases"] if a.get(key) is not None]
        if vals:
            lo,hi=min(vals),max(vals)
            index["extrema"][key]=dict(minimum=lo[0],minimum_phase=lo[1],maximum=hi[0],maximum_phase=hi[1])
    index["completed_phases"]=len(index["phases"]);index["initial_mesh_D"]=d0
    index["index_file"]=common.put_json(folder/"closed-geometry-index.json",index)
    return index
