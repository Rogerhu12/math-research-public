"""Same-label whole-sphere metrics, two exact rigid sleeves, and the actual free central chord graph."""
import numpy as np
from r1070_poisson_clock_and_bishop_frame import A,B,TAU
from r1036_wide_physical_rows import relative
import r1067_whole_mast_sphere_terminal as shell
from r1074_rigid_sleeve_chord_geometry import INNER,OUTER
from r1074_clamped_mast_world import FACTS

def metric(j):
    f=j[...,1:3,:]
    return f@np.swapaxes(f,-1,-2)

def extreme(z,r,q):
    i,k=np.unravel_index(np.argmax(z),z.shape)
    return dict(value=float(z[i,k]),r=float(r[i]),psi=float(q[k]))

def observe(errors,label,fn):
    try:return fn()
    except Exception as e:
        errors.append(dict(where=label,type=type(e).__name__,message=str(e)));return None

def maxrow(rows,key):
    vals=[(r[key],r["phase"]) for r in rows if isinstance(r.get(key),(float,int)) and np.isfinite(r[key])]
    if not vals:return None
    lo,hi=min(vals),max(vals)
    return dict(minimum=lo[0],minimum_phase=lo[1],maximum=hi[0],maximum_phase=hi[1])

def measure(world,target,cfg):
    rows=[];errors=[]
    mesh=shell.Mesh(world,cfg["world_radial"],cfg["world_angular"])
    original=observe(errors,"closed_original_actual_F0",lambda:shell.common.metric_data(mesh.jets(target,0.)))
    own=observe(errors,"closed_own_actual_F0",lambda:shell.common.metric_data(mesh.jets(world,0.)))
    r=np.linspace(A,B,cfg["validation_radial"]);q=TAU*np.arange(cfg["validation_angular"])/cfg["validation_angular"]
    r=np.unique(np.r_[r,np.linspace(A,INNER,11),1.113,np.linspace(OUTER,B,11)])
    q=np.unique(np.r_[q,np.pi/4])
    rr,qq=np.meshgrid(r,q,indexing="ij")
    g0=observe(errors,"active_fixed_native_F0",lambda:metric(target.active(rr,qq,0.)))
    extra=("active_original_gram","active_radial","active_mixed","active_angular","own_initial_relative_gram",
           "original_initial_relative_gram","principal_absmax","area_ratio_minimum","inverse_normal_chord",
           "active_inner_rigid_sleeve","active_outer_rigid_sleeve","active_central_free_graph",
           "minimum_original_projection","least_real_endpoint_projection","min_chord","max_chord",*FACTS)
    for alpha in np.linspace(0.,np.pi,cfg["validation_phases"]):
        a=float(alpha);issues=[];row=dict(phase=a)
        ray=observe(issues,"actual_positive_length_and_projections",lambda:world.phase(a)[1])
        if ray is not None:row.update(ray)
        def active():
            d=relative(metric(world.active(rr,qq,a)),g0)
            op=np.max(abs(np.linalg.eigvalsh(d)),axis=-1)
            inner=r<=INNER;outer=r>=OUTER;central=(r>INNER)&(r<OUTER)
            return dict(active_original_gram=extreme(op,r,q),
                        active_inner_rigid_sleeve=extreme(op[inner],r[inner],q),
                        active_outer_rigid_sleeve=extreme(op[outer],r[outer],q),
                        active_central_free_graph=extreme(op[central],r[central],q),
                        active_radial=extreme(abs(d[...,0,0]),r,q),
                        active_mixed=extreme(abs(d[...,0,1]),r,q),active_angular=extreme(abs(d[...,1,1]),r,q))
        parts=observe(issues,"active_all_three_rows_and_addresses",active) if g0 is not None else None
        if parts is not None:
            row["active_rows"]=parts;row.update({k:v["value"] for k,v in parts.items()})
        jet=observe(issues,"all_three_charts_and_poles",lambda:mesh.jets(world,a))
        if jet is not None and original is not None and own is not None:
            result=observe(issues,"whole_fixed_and_own_forms",lambda:shell.material_forms(jet,own,original,mesh))
            if result is not None:
                n,forms=result;row["forms"]=forms
                for key in ("own_initial_relative_gram","original_initial_relative_gram","principal_absmax","area_ratio_minimum"):
                    row[key]=forms[key]["value"]
                if not forms["invalid_normals"]:
                    chk=observe(issues,"all_ordered_physical_normal_chords",lambda:shell.geom.ordered_chords(jet[:,0],n,mesh.edges))
                    if chk is not None:
                        row["inverse_normal_chord"]=chk["maximum"];row["coincident_pairs"]=chk["distinct_material_coincident_pairs"]
                        p=chk["ordered_vertices"]
                        row["ordered_addresses"]=None if p is None else [mesh.address(i) for i in p]
        row["joins"]=observe(issues,"independent_actual_clamped_seams",lambda:world.joins(mesh.q,a))
        row["geometry_scope"]=observe(issues,"finite_mast_support",lambda:world.continuous_bounds(a))
        row["errors"]=issues;rows.append(row)
    return dict(requested_phases=len(rows),completed_full_phase_forms=sum(
        isinstance(x.get("own_initial_relative_gram"),(int,float)) for x in rows),
        extremes={k:maxrow(rows,k) for k in extra},phases=rows,errors=errors,topology=mesh.facts,
        resolution=world.precision,donor_mass=world.donor.mass,donor_minimum_positive_density=world.donor.density_min,
        true_inner_frame_tilt=world.donor.tilt)
