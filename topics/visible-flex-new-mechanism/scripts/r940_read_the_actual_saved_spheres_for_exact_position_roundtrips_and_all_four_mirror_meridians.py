"""Read actual saved parents; audit position serialization and mirror meridians.

No scientific cone, parent PDE, hard-target solve or accepted step is rerun.
Polyline lengths are labelled finite diagnostics, not continuum bounds.
"""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.integrate import simpson

def clean(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    raise TypeError(type(value).__name__)

def dump(out,name,value):
    (out/name).write_text(json.dumps(value,indent=2,default=clean)+"\n")

def polyline(points):
    return float(np.linalg.norm(np.diff(points,axis=0),axis=1).sum())

def nested_polyline(points):
    answer=[]
    for stride in (8,4,2,1):
        ids=np.unique(np.r_[np.arange(0,len(points),stride),len(points)-1])
        answer.append(dict(stride=stride,vertices=len(ids),length=polyline(points[ids])))
    return answer

def ring_parent(data,root,item):
    rows=np.asarray(data["world_six_global_rows"]);nr,na=rows.shape[:2]
    raw=np.concatenate((rows[:,:,0].reshape(-1,3),np.asarray(data["pole_six"])[:,0]))
    V=np.asarray(data["V"])
    if V.shape!=raw.shape:raise ArithmeticError("Explicit accepted V and material rows have different stations")
    absolute=abs(raw-V);relative=absolute/np.maximum(1.,abs(V))
    bound=4*np.finfo(float).eps*np.maximum(1.,abs(V))
    mismatch=np.any(raw!=V,axis=1)
    top=np.argsort(relative.max(axis=1))[-12:][::-1]
    loads=[]
    for member in item.get("loads",[]):
        saved=np.load(root/member);ids=np.asarray(saved["parent_flat_ids"],np.int64)
        X=np.asarray(saved["physical_vertices"])
        loads.append(dict(member=member,stations=len(ids),
            exact_explicit_V_match=bool(np.array_equal(V[ids],X)),
            exact_exported_raw_position_match=bool(np.array_equal(raw[ids],X)),
            maximum_V_difference=float(np.max(abs(V[ids]-X))),
            maximum_raw_difference=float(np.max(abs(raw[ids]-X))),
            differing_raw_vertices=int(np.any(raw[ids]!=X,axis=1).sum())))
    mirror=[]
    center=nr//2;actual=V[:nr*na].reshape(nr,na,3)
    pole=V[-1] if V[-1,1]>=V[-2,1] else V[-2]
    for j in (0,na//4,na//2,3*na//4):
        points=np.vstack((actual[center:,j],pole))
        seq=nested_polyline(points)
        tangent=rows[center:,j,2];second=rows[center:,j,5]
        speed=np.linalg.norm(tangent,axis=1)
        curvature=np.linalg.norm(np.cross(tangent,second),axis=1)/np.maximum(speed,1e-300)**3
        plane=2 if j%(na//2)==0 else 0
        mirror.append(dict(angle_id=j,finite_lengths=seq,
            maximum_off_mirror_plane=float(np.max(abs(points[:,plane]))),
            sampled_curve_curvature_maximum=float(curvature.max()),
            material_equator=points[0],pole=points[-1]))
    lengths=np.asarray([q["finite_lengths"][-1]["length"] for q in mirror])
    one_dimensional_fields=[dict(name=k,length=len(data[k])) for k in data.files
        if np.asarray(data[k]).ndim==1 and len(data[k]) in (nr,nr//2+1)]
    return dict(name=item["name"],parent=item["member"],stations=len(V),
        position_roundtrip=dict(exact_raw_V_match=bool(np.array_equal(raw,V)),
            differing_vertices=int(mismatch.sum()),differing_coordinates=int((raw!=V).sum()),
            maximum_absolute_difference=float(absolute.max()),
            maximum_relative_difference=float(relative.max()),
            four_epsilon_coordinate_gate_passed=bool(np.all(absolute<=bound)),
            outside_four_epsilon_gate_coordinates=int((absolute>bound).sum()),
            largest_difference_stations=top,accepted_V_at_those=V[top],
            exported_raw_at_those=raw[top],saved_world_loads=loads),
        mirror_meridians=mirror,
        finite_polyline_long_short_ratio=float(lengths.max()/lengths.min()),
        finite_polyline_log_length_ratio=float(np.log(lengths.max()/lengths.min())),
        continuum_meridian_length_or_strain_lower_bound_claimed=False,
        matching_row_coordinate_metadata=one_dimensional_fields)

def disk_parent(data,item):
    z=np.asarray(data["z"]);W=np.asarray(data["north_six"])
    h=float(data["h"]);mirrors=[]
    for angle in (0.,np.pi/2,np.pi,3*np.pi/2):
        c=np.cos(angle);s=np.sin(angle)
        projected=z*np.exp(-1j*angle)
        ids=np.flatnonzero((abs(projected.imag)<1e-12)&(projected.real>=-1e-12))
        ids=ids[np.argsort(projected.real[ids])];r=projected.real[ids]
        T=c*W[ids,1]+s*W[ids,2];speed=np.linalg.norm(T,axis=1)
        seq=[]
        for stride in (8,4,2,1):
            take=np.unique(np.r_[np.arange(0,len(ids),stride),len(ids)-1])
            seq.append(dict(stride=stride,points=len(take),
                pole_to_equator_polyline=polyline(W[ids[take],0])+h,
                pole_to_equator_true_first_jet_simpson=float(simpson(speed[take],x=r[take]))+h))
        mirrors.append(dict(angle=angle,nested_lengths=seq,
            pole=W[ids[0],0],true_cylindrical_seat=W[ids[-1],0],added_exact_half_cylinder_length=h))
    lengths=np.asarray([m["nested_lengths"][-1]["pole_to_equator_true_first_jet_simpson"] for m in mirrors])
    return dict(name=item["name"],parent=item["member"],mirror_meridians=mirrors,
        finite_integral_long_short_ratio=float(lengths.max()/lengths.min()),
        finite_integral_log_length_ratio=float(np.log(lengths.max()/lengths.min())),
        continuum_quadrature_error_not_certified=True)

def main(cfg,root,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True);results=[]
    for item in cfg["parents"]:
        with np.load(root/item["member"]) as data:
            report=ring_parent(data,root,item) if item["kind"]=="ring" else disk_parent(data,item)
        results.append(report);dump(out,item["name"]+".json",report)
        print("ACTUAL_PARENT_SERIALIZATION_AND_MERIDIAN_AUDIT",json.dumps(report,default=clean),flush=True)
    result=dict(seconds=time.perf_counter()-started,parents=results,
        old_cones_repeated=0,old_parent_PDE_solves_repeated=0,old_hard_targets_repeated=0,
        actual_parent_fields_not_changed=True,completion_claimed=False)
    dump(out,"summary.json",result)
    print("ACTUAL_PARENT_AUDIT_RESULT",json.dumps(dict(seconds=result["seconds"],parents=len(results),
        old_cones_repeated=0,old_parent_PDE_solves_repeated=0,old_hard_targets_repeated=0,completion_claimed=False)),flush=True)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
