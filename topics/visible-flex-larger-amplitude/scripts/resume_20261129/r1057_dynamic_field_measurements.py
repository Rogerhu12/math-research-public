"""Original and doubled phase/spatial replay of one unmodified time-dependent surface."""
from pathlib import Path
import numpy as np
from r1028_two_frame_static_measurements import grid
from r1028_two_chart_gram_inverse import physical,relop
from r1028_run125_two_height_finite_static_spheres import attempt
from r1057_fixed_metric_physical_variation import Metric,dot
from r1057_dynamic_closed_sphere_terminal import terminal


def true_forms(field,nr,nq,phases,previous=None):
    donor=field.donor
    t=grid(donor.d,nr,nq)
    r,q=t.r,t.q
    tile=field.space.grid(r,q)
    j0=donor.jets(r,q,0.)
    g0=physical(j0)[3]
    unit=Metric(j0)
    rows=[]
    errors=[]
    for alpha in phases:
        try:
            alpha=float(alpha)
            j=field.jets(r,q,alpha,tile)
            n,ar,_,g,k,_=physical(j)
            op=relop(g,g0)
            i,s=np.unravel_index(np.argmax(op),op.shape)
            v,w=unit.tangents(j)
            u3=np.stack((dot(v,v)-1,dot(v,w),dot(w,w)-1),axis=-1)
            row=dict(phase=alpha,metric_operator=float(op[i,s]),true_material=[float(r[i]),float(q[s])],
                     actual_initial_gram=g0[i,s].tolist(),actual_phase_gram=g[i,s].tolist(),
                     three_initial_unit_errors=u3[i,s].tolist(),maxima_three_entries=np.max(abs(u3),axis=(0,1)).tolist(),
                     max_abs_principal=float(np.max(abs(k))),min_area_over_own=float(np.min(ar/np.sqrt(g0[...,0]*g0[...,2]-g0[...,1]**2))))
            if previous is not None:
                before=previous.jets(r,q,alpha)
                row["same_material_six_jet_movement"]=np.max(np.linalg.norm(j-before,axis=-1),axis=(0,1)).tolist()
            rows.append(row)
        except Exception as exc:
            errors.append(dict(phase=float(alpha),type=type(exc).__name__,message=str(exc)))
    return dict(radial=len(r),angular=len(q),requested=len(phases),returned=len(rows),rows=rows,errors=errors,
                worst_gram=max(rows,key=lambda t:t["metric_operator"]) if rows else None,
                worst_curvature=max(rows,key=lambda t:t["max_abs_principal"]) if rows else None,
                largest_six_jet_change=(np.max([x["same_material_six_jet_movement"] for x in rows],axis=0).tolist()
                                        if rows and previous is not None else None))


def measure(folder,field,cfg,phases,previous=None):
    out={}
    for name,scale in (("native",1),("doubled",2)):
        errors=[]
        nphase=(len(phases)-1)*scale+1
        pp=np.linspace(0.,np.pi,nphase)
        full=attempt(errors,"fixed-F0 six-jet grid "+name,lambda:true_forms(field,
              (cfg["validation_radial"]-1)*scale+1,cfg["validation_angular"]*scale,pp,previous))
        index=attempt(errors,"complete two-cap sphere and all ordered normal chords "+name,
              lambda:terminal(Path(folder)/name,field,pp,[],None,
                 nr=(cfg["world_radial"]-1)*scale+1,nq=cfg["world_angular"]*scale,
                 cap_level=cfg.get("cap_level",0),meshes=False,full=False))
        result=dict(requested=nphase,forms=full,world=None,errors=errors)
        if index:
            result["world"]={k:index[k] for k in ("completed_phases","grids","initial_mesh_D","extrema",
                                                   "detail_files","errors","index_file","topology") if k in index}
        out[name]=result
    return out
