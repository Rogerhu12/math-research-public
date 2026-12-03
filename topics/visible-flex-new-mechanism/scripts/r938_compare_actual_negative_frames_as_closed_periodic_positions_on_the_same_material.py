"""Recover two actual negative Cauchy archives and reread each frozen physical map.

No curvature PDE, spectral fit, or new material is solved. Each archived C²
definition is evaluated at two quadrature accuracies. All six Cartesian jets
on the common fixed labels and each whole available outer circle are retained.
"""
import argparse
import hashlib
import io
import json
import time
import traceback
import zipfile
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from r938_recover_the_whole_negative_position_from_an_orthonormal_angular_frame import AngularPosition, norm


JET_NAMES=("X","Xt","Xu","Xtt","Xtu","Xuu")
CORE_NAMES=("t","e","T","N","shape","p")
INLET_NAMES=("u","true_waist","true_waist_u","controls")


def info(path):
    digest=hashlib.sha256()
    with path.open("rb") as handle:
        while chunk:=handle.read(2**20):
            digest.update(chunk)
    return dict(name=path.name,bytes=path.stat().st_size,sha256=digest.hexdigest())


def save_npz(path,arrays):
    tmp=path.with_suffix(".tmp.npz")
    np.savez_compressed(tmp,**arrays)
    tmp.replace(path)
    return info(path)


def restore(directory,parent):
    sf=directory/"summary.json";meta=parent["files"][0];af=directory/meta["name"]
    if (info(sf)!=dict(name=sf.name,bytes=parent["summary_bytes"],sha256=parent["summary_sha256"])
            or info(af)!=meta):
        raise ValueError("Wrong public negative-development summary or Cartesian field")
    summary=json.loads(sf.read_bytes())
    known=summary.get("checkpoint") or summary.get("recoverable_prefix")
    if (known!=meta or summary["level"]!=parent["level"] or
            summary["source_sha256"]!=parent["source_sha256"]):
        raise ValueError("The physical parent identity does not match its field")
    if summary.get("checkpoint"):
        with np.load(af,allow_pickle=False) as z:
            a={k:z[k] for k in (*CORE_NAMES,*INLET_NAMES,"X")}
    else:
        native=[]
        with zipfile.ZipFile(af) as z:
            expected=[f"ring-{i:04d}.npz" for i in range(summary["completed_rings"])]
            if z.namelist()!=expected:
                raise ValueError("Noncontiguous or unordered physical prefix")
            for index,name in enumerate(expected):
                with np.load(io.BytesIO(z.read(name)),allow_pickle=False) as row:
                    if index==0:initial={k:row[k] for k in INLET_NAMES}
                    native.append({k:row[k] for k in (*CORE_NAMES,"displacement")})
        a={k:np.asarray([q[k] for q in native]) for k in CORE_NAMES}
        a.update(initial);a["X"]=initial["true_waist"]+np.asarray([q["displacement"] for q in native])
    expected_t=np.asarray([row["t"] for row in summary["all_rings"]])
    settings=summary["settings"]
    if (not np.array_equal(a["t"],expected_t) or
            not np.array_equal(a["controls"],summary["controls"]) or
            len(a["u"])!=settings["angular"] or len(a["t"])<2):
        raise ValueError("Physical time, angle, or material control differs from its signed parent")
    return a,summary


def height_test(xyz,p,tolerance=1e-6):
    """Test all common vertical speeds on these same finite angular labels.

    An alternative height is a separate position candidate. The archived map
    and its genuine jets below always retain their originally prescribed center.
    All feasibility decisions in this function are numerical, not interval proofs.
    """
    _,xt,xu,*_=xyz
    E=xu/p;h_current=float(np.mean(xt[:,2]))
    V=xt.copy();V[:,2]-=h_current
    v=V[:,2];z=E[:,2];b0=np.einsum("ij,ij->i",V,E)
    a0=np.einsum("ij,ij->i",V,V)-1.
    def op(h):
        radial=a0+h*(2*v+h);mixed=b0+h*z
        return float(np.max((abs(radial)+np.hypot(radial,2*mixed))/2))
    target=-float(np.mean(a0))
    hmean=np.sqrt(target) if target>=0 else None
    read=dict(current=h_current,unit_mean_speed_square=target,tolerance=tolerance,
              mean_positive_op=None if hmean is None else op(hmean),
              mean_negative_op=None if hmean is None else op(-hmean),
              numerical_sampled_speed=None)
    if target+tolerance<0:return read
    hmin=np.sqrt(max(0.,target-tolerance));hmax=np.sqrt(target+tolerance)
    low=-hmax;high=hmax;holes=[(-hmin,hmin)] if hmin>0 else []
    # Spectral norm <= eta for [[A,B],[B,0]] iff B^2 +/- eta*A <= eta^2.
    # Positive leading coefficients intersect intervals; negative ones remove
    # open holes. A double root is retained at a closed boundary.
    for sign in (-1.,1.):
        eta=sign*tolerance
        a=z*z+eta;b=2*(b0*z+eta*v);c=b0*b0+eta*a0-tolerance*tolerance
        zero=a==0
        if np.any(zero & (b==0) & (c>0)):return read
        down=zero & (b<0);up=zero & (b>0)
        if np.any(down):low=max(low,float(np.max(-c[down]/b[down])))
        if np.any(up):high=min(high,float(np.min(-c[up]/b[up])))
        disc=b*b-4*a*c
        if np.any((a>0) & (disc<0)):return read
        mask=(~zero) & (disc>=0)
        aa,bb,cc,dd=a[mask],b[mask],c[mask],disc[mask]
        q=-.5*(bb+np.copysign(np.sqrt(dd),bb))
        x=q/aa;y=np.divide(cc,q,out=-bb/(2*aa),where=q!=0)
        left=np.minimum(x,y);right=np.maximum(x,y);convex=aa>0
        if np.any(convex):
            low=max(low,float(np.max(left[convex])))
            high=min(high,float(np.min(right[convex])))
        if low>high:return read
        concave=(aa<0) & (dd>0) & (right>low) & (left<high)
        holes.extend(zip(left[concave],right[concave],strict=True))
    h=low
    for a,b in sorted(holes):
        if a>=h:break
        if h<b:h=float(b)
        if h>high:return read
    read["numerical_sampled_speed"]=float(h)
    read["witness_rechecked_op"]=op(h)
    return read


def compact(rows):
    moment=lambda key:max(rows,key=lambda r:r[key])
    curvs=[r for r in rows if r["sampled_curvature"] is not None]
    worst=moment("true_Gram_op")
    return dict(max_relative_Gram=[float(max(r["Gram"][j] for r in rows)) for j in range(3)],
        true_Gram_op=worst["true_Gram_op"],worst_Gram_t=worst["t"],
        worst_Gram_angle=worst["worst_Gram_angle"],worst_Gram_position=worst["worst_Gram_position"],
        signed_entries_at_worst_Gram=worst["signed_entries_at_worst_Gram"],
        velocity_error=moment("velocity_error")["velocity_error"],
        min_singular=min(r["smallest_singular_value"] for r in rows),
        min_normalized_area=min(r["normalized_area_min"] for r in rows),
        sampled_principal_peak=max((r["sampled_curvature"] for r in curvs),default=None),
        upper_strip_half_turn_chord_lower=moment("upper_strip_half_turn_chord_lower")["upper_strip_half_turn_chord_lower"],
        two_reflected_shoulders_diameter_lower=moment("two_reflected_shoulders_diameter_lower")["two_reflected_shoulders_diameter_lower"],
        frame_pivots=[min(r["frame_pivots"][j] for r in rows) for j in range(2)])


def measure(ang,reading,samples,dest):
    count=ang.size
    if count%samples:
        raise ArithmeticError("The fixed physical comparison labels are missing")
    ids=np.arange(0,count,count//samples);native_ids=np.arange(0,count,count//ang.n)
    points,weights=leggauss(reading["radial_quadrature"]);cuts=np.linspace(0.,1.,reading["subintervals"]+1)
    rows=[];rings=[];jets={k:[] for k in JET_NAMES};center=.01
    def read_at(j,z,height):
        xyz,row=ang.field(j,z,height)
        F=xyz[1];E=xyz[2]/ang.prof.at(row["t"])[0]
        a=np.einsum("ij,ij->i",F,F)-1;b=np.einsum("ij,ij->i",F,E)
        c=np.einsum("ij,ij->i",E,E)-1
        i=int(np.argmax((abs(a)+np.hypot(a,2*b))/2))
        row["worst_Gram_angle"]=float(ang.bg.u[i])
        row["worst_Gram_position"]=xyz[0][i].tolist()
        row["signed_entries_at_worst_Gram"]=[float(a[i]),float(b[i]),float(c[i])]
        return xyz,row
    def retain(j,xyz,row):
        row["free_common_height_test"]=height_test(xyz,ang.prof.at(ang.t[j])[0])
        for k,v in zip(JET_NAMES,xyz,strict=True):jets[k].append(v[ids].copy())
        row["native_X_discrepancy"]=float(np.max(norm(xyz[0][native_ids]-ang.raw_X[j])))
        row["native_T_discrepancy"]=float(np.max(norm(xyz[1][native_ids]-ang.raw_T[j])))
        rings.append(dict(row))
    for j,(t0,t1) in enumerate(zip(ang.t[:-1],ang.t[1:],strict=True)):
        for k,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
            xyz,record=read_at(j,a,center);rows.append(record)
            if k==0:retain(j,xyz,record)
            q=(a+b)/2+(b-a)*points/2
            h=np.array([np.mean(ang.frame(j,z)[4][:,2]) for z in q])
            center+=(t1-t0)*(b-a)*(weights@h)/2
    xyz,record=read_at(len(ang.t)-2,1.,center);rows.append(record)
    retain(len(ang.t)-1,xyz,record)
    table={k:np.asarray(x) for k,x in jets.items()}
    table.update(t=ang.t,u=ang.bg.u[ids],outer_u=ang.bg.u,outer_t=np.array(ang.t[-1]))
    for k,v in zip(JET_NAMES,xyz,strict=True):table["outer_"+k]=v
    end=ang.prof.at(ang.t[-1]);p=end[0]
    X,Xt,Xu,Xtt,Xtu,Xuu=xyz
    e=Xu/p;gt=ang.frame(len(ang.t)-2,1.)[4];cross=np.cross(Xt,e)
    area=norm(cross);cut=area>1e-12;normal=np.full_like(cross,np.nan)
    normal[cut]=cross[cut]/area[cut,None]
    table.update(outer_p=np.asarray(end),outer_regularity_resolved=cut,
                 outer_transported_T_projected=gt,outer_true_normal=normal,
                 outer_axis_indices=ang.axes,outer_material_controls=np.asarray([ang.prof.T,ang.prof.peak]))
    mat=np.stack([np.einsum("ij,ij->i",normal,v) for v in (Xuu/p**2,Xtu/p,Xtt)],axis=-1)
    table["outer_actual_second_form_l_m_n_in_material_coordinates"]=mat
    path=save_npz(dest,table)
    return table,dict(settings=reading,sampled_full_strip=compact(rows),outer=dict(record),rings=rings,
                     comparison_jets=path,retained_rings_with_no_sampled_common_height_at_1eminus6=sum(
                         r["free_common_height_test"]["numerical_sampled_speed"] is None for r in rings),
                     sampled_space_time_locations=len(rows)*ang.size,
                     complete_circuit_per_read=True,whole_strip_uniform_error_certified=False)


def compare(a,b):
    if not np.array_equal(a["u"],b["u"]):
        raise ValueError("Mismatched material angle labels")
    idx=np.intersect1d(a["t"],b["t"],return_indices=True)
    if len(idx[0])!=min(len(a["t"]),len(b["t"])):
        raise ValueError("The genuine retained radial grids do not have a common prefix")
    common,ia,ib=idx
    fields={}
    for k in JET_NAMES:
        error=norm(a[k][ia]-b[k][ib]);ij=np.unravel_index(int(np.argmax(error)),error.shape)
        fields[k]=dict(maximum=float(error[ij]),t=float(common[ij[0]]),u=float(a["u"][ij[1]]),
                       every_common_ring=np.max(error,axis=1).tolist())
    return dict(common_t=common.tolist(),common_u=len(a["u"]),Cartesian=fields)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("config","parents","out"):
        ap.add_argument("--"+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    doc=dict(status="entered",source_sha256=info(Path(__file__))["sha256"],
             new_Cauchy_steps=0,new_material_fits=0,actual_global_sphere=False,
             fixed_material_uniform_tolerance_certified=False,levels=[])
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save();best=[];fixed=None
    try:
        for lev,parent in enumerate(cfg["parents"]):
            a,src=restore(args.parents/str(lev),parent)
            if fixed is None:fixed=a["controls"].copy()
            if parent["level"]!=lev or not np.array_equal(fixed,a["controls"]):
                raise ValueError("These are not the two requested fixed-material developments")
            angle_count=len(a["u"])
            item=dict(level=lev,parent=parent,parent_status=src["status"],parent_error=src.get("error"),
                      retained_rings=len(a["t"]),last_physical_t=float(a["t"][-1]),native_angles=angle_count,
                      genuine_requested_outlet=bool(src.get("checkpoint")) and a["t"][-1]==src["target_t"],readings=[])
            item["genuine_requested_outlet"]=bool(item["genuine_requested_outlet"])
            doc["levels"].append(item);doc["material_controls"]=fixed.tolist();save()
            raw=AngularPosition(a,1,waist_order=src["settings"]["waist_order"])
            defpath=out/f"fixed-angular-position-{lev}.npz"
            item["frozen_definition"]=save_npz(defpath,raw.definition());save()
            previous=None
            for j,reading in enumerate(cfg["readings"]):
                if info(defpath)!=item["frozen_definition"]:
                    raise ValueError("The finite position definition changed between quadratures")
                with np.load(defpath,allow_pickle=False) as definition:
                    ang=AngularPosition.frozen(definition,reading["angular_multiplier"],reading["waist_quadrature"])
                table,res=measure(ang,reading,cfg["common_angular_labels"],out/f"true-angular-jets-{lev}-{j}.npz")
                if previous is not None:res["same_definition_comparison"]=compare(previous,table)
                if j==len(cfg["readings"])-1:
                    best.append(table)
                previous=table
                item["readings"].append(res);save()
                print("ANGULAR_POSITION",lev,j,json.dumps(dict(last_t=item["last_physical_t"],
                    genuine_outlet=item["genuine_requested_outlet"],frozen=item["frozen_definition"],
                    jets=res["comparison_jets"],physical=res["sampled_full_strip"],outer=res["outer"]),allow_nan=False),flush=True)
        if len(best)!=2:raise ArithmeticError("Missing independently frozen physical field")
        doc["same_g_independent_Cauchy_discretizations"]=compare(*best)
        doc["status"]="returned both actual retained physical fields and two evaluations of each frozen map";save()
        print("FIXED_MATERIAL_CROSS",json.dumps({k:[v["maximum"],v["t"],v["u"]]
            for k,v in doc["same_g_independent_Cauchy_discretizations"]["Cartesian"].items()}),flush=True)
    except Exception as exc:
        doc.update(status="partial physical reconstruction",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
