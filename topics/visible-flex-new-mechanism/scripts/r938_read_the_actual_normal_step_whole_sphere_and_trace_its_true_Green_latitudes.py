"""Read the actual entire 2fa normal-step sphere in its own bipolar chart.

No geometry fit, Cauchy evolution, or former Green solve is repeated. Restore
the three actual new exterior maps and their original protected prefix. Solve
the reflected whole-sphere problem on its northern half. Trace actual PL
Green levels and integrate their conjugate flux to obtain new latitude seeds.
These meshes, contours, and gradient readings are finite-precision evidence.
"""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
import r938_separate_the_two_real_axis_peaks_and_take_one_clamped_physical_Hermite_step as physical
import r938_build_the_finite_spectrum_thick_whole_carrier_and_read_its_true_Green_metric as whole

green=whole.green
CUT=.30131541102249393

def meta(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def checked(folder,item):
    p=folder/item["name"]
    if meta(p)!=item:raise ValueError("Changed official member "+item["name"])
    return p

def mesh_of(pre,d):
    n=len(d["u"]);m=len(pre["u"])
    u=2*np.pi*np.arange(n)/n
    if m%n or n%4 or np.max(abs(u-d["u"]))>1e-13:
        raise ValueError("Native common material angles are unavailable")
    ix=np.arange(n)*(m//n)
    if np.max(abs(pre["u"][ix]-u))>1e-13 or pre["t"][68]!=CUT or d["t"][0]!=CUT:
        raise ValueError("Changed exact protected cut")
    j=pre["j"][:,:69,ix,:]
    q=d["j"]
    gap=np.linalg.norm(j[0,-1]-q[0,0],axis=1).max()
    if gap>1e-8:raise ValueError("Different physical maps at the clamped interface")
    eq=j[0,0].copy();eq[:,2]=0.
    nj=np.cross(j[2],j[1]);nj/=green.norm(nj)[...,None]
    nq=np.cross(q[2],q[1]);nq/=green.norm(nq)[...,None]
    ne=np.cross(j[2,0],np.array([0.,0.,1.]));ne/=green.norm(ne)[:,None]
    rings=np.concatenate((eq[None],j[0],q[0,1:]),axis=0)
    normals=np.concatenate((ne[None],nj,nq[1:]),axis=0)
    material=np.r_[-.01,pre["t"][:69],d["t"][1:]]
    if np.any(np.diff(material)<=0):raise ValueError("Repeated physical meridian")
    points=np.vstack((rings.reshape(-1,3),d["pole"]))
    normals=np.vstack((normals.reshape(-1,3),[0.,0.,1.]))
    faces=green.mesh_faces(len(rings),n)
    return dict(theta=u,X=rings,points=points,normals=normals,faces=faces,pole=d["pole"],
                material=material,geometry=dict(vertices=len(points),triangles=len(faces),
                rings=len(rings),angles=n,seam_position_max=float(gap),
                central_reflection=True,diameter_sampled_antipodal_lower=float(2*green.norm(points).max())))

def one_contour(mesh,H,Q,level,nout):
    """One complete level, with its cyclic topology checked before sampling."""
    points,faces=mesh["points"],mesh["faces"]
    n=len(mesh["theta"]);material=mesh["material"]
    vals=H[faces];active=np.flatnonzero((vals.min(axis=1)<level)&(vals.max(axis=1)>level))
    if not len(active):raise ValueError("Empty Green level")
    node={};adj={}
    for f in active:
        tri=faces[f];keys=[]
        for a,b in ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])):
            if (H[a]-level)*(H[b]-level)>=0:continue
            key=(int(min(a,b)),int(max(a,b)))
            if key not in node:
                a,b=key
                if a==len(points)-1 or b==len(points)-1:raise ValueError("Contour entered omitted polar fan")
                w=(level-H[a])/(H[b]-H[a])
                ua,ub=(a%n)*2*np.pi/n,(b%n)*2*np.pi/n
                if abs(ua-ub)>np.pi:
                    if ua<ub:ua+=2*np.pi
                    else:ub+=2*np.pi
                node[key]=(points[a]*(1-w)+points[b]*w,
                           (ua*(1-w)+ub*w)%(2*np.pi),
                           material[a//n]*(1-w)+material[b//n]*w)
            keys.append(key)
        if len(keys)!=2:raise ValueError("Contour hits a finite element vertex")
        a,b=keys
        adj.setdefault(a,[]).append((b,int(f)))
        adj.setdefault(b,[]).append((a,int(f)))
    if any(len(v)!=2 for v in adj.values()):raise ValueError("Green level has a boundary or branch")
    starts=[k for k in node if k[0]%n==0 and k[1]%n==0]
    if len(starts)!=1:raise ValueError("Green level does not meet the first mirror once")
    start=starts[0]
    choices=[z for z in adj[start] if 0<node[z[0]][1]<np.pi]
    if len(choices)!=1:raise ValueError("Cannot orient the true level")
    order=[start];face_ids=[];previous=None;current=start;following=choices[0]
    for _ in range(len(node)+1):
        nex,f=following
        face_ids.append(f)
        if nex==start:break
        if nex in order:raise ValueError("Green level closes on the wrong branch")
        order.append(nex)
        prior=current;current=nex
        opts=[z for z in adj[current] if z[0]!=prior]
        if len(opts)!=1:raise ValueError("Unresolved Green continuation")
        following=opts[0]
    if len(order)!=len(node) or len(face_ids)!=len(order):
        raise ValueError("Green level is not one complete circle")
    X=np.array([node[k][0] for k in order])
    u=np.array([node[k][1] for k in order])
    t=np.array([node[k][2] for k in order])
    step=green.norm(np.roll(X,-1,axis=0)-X)*np.sqrt(Q[face_ids])
    if np.min(step)<=0 or not np.isfinite(step).all():raise ValueError("Nonpositive conjugate flux")
    total=float(step.sum())
    phase=np.r_[0.,np.cumsum(step)]*(2*np.pi/total)
    uu=np.unwrap(np.r_[u,u[0]])
    if abs(uu[-1]-uu[0]-2*np.pi)>1e-8:raise ValueError("Incorrect full material winding")
    target=np.arange(nout)*2*np.pi/nout
    coords=np.column_stack([np.interp(target,phase,np.r_[X[:,i],X[0,i]]) for i in range(3)])
    labels=np.interp(target,phase,uu)
    mt=np.interp(target,phase,np.r_[t,t[0]])
    q=np.asarray(Q)[face_ids]
    return dict(level=float(level),segments=len(order),flux=total,
                flux_error=float(abs(total-2*np.pi)),
                piecewise_log_Q_range=float(np.log(q.max()/q.min())),
                original_t_range=[float(t.min()),float(t.max())],
                native_latitude_variation=float(np.ptp(t))),coords,labels,mt

def contours(mesh,path,opt,out,level):
    with np.load(path,allow_pickle=False) as z:
        H=z["H"];Q=z["face_Q"];cut=float(z["face_band"])
    depth=-cut
    if depth<=0:raise ValueError("No resolved Green band")
    samples=np.unique(np.r_[-np.linspace(depth*(1-1e-6),1e-6,opt["contour_levels"]),
                 -np.geomspace(1e-5,min(.35,depth/2),24)])[::-1]
    records=[];failed=[];X=[];U=[];T=[];levels=[]
    for h in samples:
        try:
            row,x,u,t=one_contour(mesh,H,Q,float(h),opt["contour_angles"])
            records.append(row);X.append(x);U.append(u);T.append(t);levels.append(h)
        except (ValueError,ArithmeticError) as exc:
            failed.append(dict(H=float(h),error=str(exc)))
    if not records:raise ValueError("No complete new Green latitude was resolved")
    name=out/f"normal-step-true-Green-latitudes-{level}.npz"
    np.savez_compressed(name,H=np.array(levels),theta=np.arange(opt["contour_angles"])*2*np.pi/opt["contour_angles"],
         X=np.array(X),original_u=np.array(U),original_t=np.array(T),
         scope=np.array("PL level curves of one archived whole sphere; flux coordinates are finite-element seeds, not an exact metric or a C2 replacement"))
    return dict(complete_levels=len(records),failed_levels=failed,
            maximum_flux_error=max(r["flux_error"] for r in records),
            widest_native_latitude=max(records,key=lambda r:r["native_latitude_variation"]),
            file=meta(name),levels=records)

def main():
    ap=argparse.ArgumentParser()
    for key in ("config","prefix","shape","out"):ap.add_argument("--"+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns()
    doc=dict(status="entered",old_PDE=0,old_fits=0,old_Green_solves=0,new_scalar_Green_solves=0,
         actual_whole_shape=cfg["shape_parent"]["state"],levels=[],strict_global_uniformization=False)
    def save():
        doc["contained_ns"]=time.perf_counter_ns()-tic;green.save_json(out/"summary.json",doc)
    save()
    try:
        p=json.loads(checked(args.prefix,cfg["prefix_parent"]["summary"]).read_bytes())
        s=json.loads(checked(args.shape,cfg["shape_parent"]["summary"]).read_bytes())
        if s["state"]!=cfg["shape_parent"]["state"] or not s["accepted"]["nonzero"]:
            raise ValueError("Not the actual nonzero normal step")
        checked(args.shape,cfg["shape_parent"]["state"])
        if [v["data"] for v in s["held"]]!=cfg["shape_parent"]["maps"]:
            raise ValueError("Different actual three returned maps")
        pre=physical.original(checked(args.prefix,p["prefix_native_fields"]))
        for i,f in enumerate(cfg["shape_parent"]["maps"]):
            d=physical.original(checked(args.shape,f));mesh=mesh_of(pre,d)
            row=dict(index=i,source=f,geometry=mesh["geometry"],status="entered")
            doc["levels"].append(row);save()
            position=out/f"actual-normal-step-whole-upper-position-{i}.npz"
            np.savez_compressed(position,points=mesh["points"],faces=mesh["faces"],normals=mesh["normals"],
                  u=mesh["theta"],material_t=mesh["material"],mirrors=np.array(["x","y","z"]))
            row["position"]=meta(position);save()
            reading=whole.reading(mesh,out,i,cfg)
            old=out/reading["fields"]["name"];new=out/f"actual-normal-step-whole-Green-{i}.npz"
            old.rename(new);reading["fields"]=meta(new)
            row["Green"]=reading;doc["new_scalar_Green_solves"]+=1;save()
            row["true_latitudes"]=contours(mesh,new,cfg,out,i);row["status"]="complete";save()
            c=row["true_latitudes"]
            brief=dict(index=i,geometry=row["geometry"],
                 full_recovered=reading["projected_area_gradient_readings_at_sampled_levels"]["full_resolved_band"],
                 full_piecewise=reading["piecewise_flat_FE_level_sweep"]["full_resolved_band"],
                 forward_H_max=reading["maximum_forward_parameter_H_difference"],
                 free_equation_residual=reading["free_equation_max_residual"],flux_error=reading["flux_error"],
                 full_H_band=reading["full_resolved_H_range"],position=row["position"],fields=reading["fields"],
                 true_latitudes={k:c[k] for k in ("complete_levels","failed_levels","maximum_flux_error","widest_native_latitude","file")})
            print("ACTUAL_NORMAL_STEP_WHOLE_GREEN",json.dumps(brief,allow_nan=False),flush=True)
            del mesh
        doc["status"]="three new whole Green charts and actual conjugate-flux latitude seeds completed";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=="__main__":main()
