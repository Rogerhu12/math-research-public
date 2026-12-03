"""One saved H150 zero-harmonic field from L24 to L48, with audited transfer.

The source is an evaluation-only view. Only the destination compact Jacobian
is constructed. Independent original-span fields distinguish a position-fit
warm start from an exactly preserved surface or a converged destination state.
"""
import argparse
import hashlib
import io
import json
import os
import resource
import time
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import linalg
from scipy.sparse.linalg import splu

from amplitude_free_spline import FreeShell,_basis,_coordinates
from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_polish import polish_many
from amplitude_native_reference_c813950b import sparse_sha,state_sha
from amplitude_native_tangent import native_hessian_many
from amplitude_readback import _metrics,readback_many
from amplitude_stability import _border,_equilibrate,_rows,section_diagnostics
from resume_amplitude_native_c813950b import offload_compact,trim
from run_amplitude import provenance,save


ROOT=Path(__file__).resolve().parents[1]
NAMES=("X","Xq","Xu","Xqq","Xqu","Xuu")
ENERGY=("U_J","Um_J","Ub_J")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def write(path,data):
    tmp=path.with_suffix(".writing")
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)


def rss():
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*1024


def source(a,p):
    s=p["source"]
    path=ROOT/s["receipt"]
    if digest(path)!=s["receipt_sha256"] or digest(a.artifact)!=s["artifact_zip_sha256"]:
        raise ValueError("source receipt or raw artifact SHA-256 mismatch")
    d=json.loads(path.read_text())
    rows=[r for r in d["records"] if r["fraction"]==0]
    if (len(rows)!=1 or d["source_commit"]!=s["commit"] or str(d["run_id"])!=str(s["run"])
            or d["level"]!=s["level"] or d["size"]!=p["size"] or d["h_mm"]!=p["h_mm"]
            or d["continuation_direction"]!=s["direction"] or d["parameters"]["native_quadrature"]!=p["quadrature"]):
        raise ValueError("archived controls, equilibrium history or quadrature mismatch")
    r=rows[0]
    info=r["state"];n=r["native_readback"];au=r["native_polish"];iner=au["critical_tangent_inertia"]
    if (info["sha256"]!=s["state_sha256"] or Path(info["file"]).name!=info["file"]
            or n.get("state_sha256")!=info["sha256"] or au.get("state_sha256")!=info["sha256"]
            or au.get("hessian_quadrature_identity")!=s["integration_sha256"]
            or float(r["alpha_deg"])!=p["alpha_deg"] or not r["frame_proper"] or r.get("rigid_orbit_rank")!=6
            or not au["native_stationarity_pass"] or not iner.get("full_inertia_checked") or iner["negative"] or iner["near_zero"]
            or n["projected_gradient_dual_norm"]>p["tolerance"] or n["native_quadrature_identity"]!=s["integration_sha256"]):
        raise ValueError("source does not meet the single-point original-span equilibrium checks")
    with zipfile.ZipFile(a.artifact) as z:
        allowed={info["file"],"states/"+info["file"],"q151-states/"+info["file"]}
        paths=[q for q in z.infolist() if not q.is_dir() and q.filename in allowed]
        if len(paths)!=1 or paths[0].file_size>100000:
            raise ValueError("expected a single bounded coefficient member")
        b=z.read(paths[0])
    if hashlib.sha256(b).hexdigest()!=info["sha256"]:
        raise ValueError("source coefficient digest mismatch")
    x=np.load(io.BytesIO(b),allow_pickle=False)
    if x.shape!=(info["coefficients"],) or x.dtype!=np.float64 or not np.all(np.isfinite(x)):
        raise ValueError("invalid source coefficient array")
    for name,expected in d["input_sha256"].items():
        if Path(name).is_absolute() or ".." in Path(name).parts or digest(a.cache/name)!=expected:
            raise ValueError("physical input checksum differs")
    return d,r,x


def source_view(dst,mesh,n):
    v=SimpleNamespace(n=n,n_meridian=mesh["n_meridian"],n_angular=mesh["n_angular"],n_extra=dst.n_extra,
            geometry=dst.geometry,length=dst.length,frame=mesh["frame"],gauge_n_angle=mesh["gauge_n_angle"],
            control_n_angle=mesh["control_n_angle"],family_order=mesh["family_order"],meridian_nodes=None)
    if (v.n!=3*((v.n_meridian-1)*v.n_angular+6)+v.n_extra or v.frame!=dst.frame
            or v.gauge_n_angle!=dst.gauge_n_angle or v.control_n_angle!=dst.control_n_angle
            or v.family_order!=dst.family_order or v.family_order!=24):
        raise ValueError("source polar or enrichment representation differs")
    # Only the six collective cap rows and two equatorial observations are needed.
    FreeShell._build_polar_frame(v)
    u=2*np.pi*np.arange(v.control_n_angle)/v.control_n_angle
    nat,mats=FreeShell.evaluation_design(v,"shoulder",1,np.array([0.]),u)
    er=np.c_[np.cos(u),np.sin(u),np.zeros_like(u)]
    harmonics=2*np.array([np.cos(2*u),np.sin(2*u)])/len(u)
    w=(harmonics[:,:,None]*er).reshape(2,-1)
    v.A=w@mats[0];v.q0=w@nat[:,:,0].ravel()
    return v


def controls(m,x):
    return dict(rigid_gauge_mm=(m.G@x).tolist(),q_xy_mm=(m.q0+m.A@x).tolist())


def transfer_audit(dst,old,x,raw,projected,rule):
    plan=NativeQuadrature(dst.geometry,4,256,rule)
    labels=("position_fit","constraint_corrected")
    comp=[raw,projected]
    norms=np.zeros((2,6));maxima=np.zeros((2,6));ref_norm=np.zeros(6);disp_norm=np.zeros(6)
    energies=np.zeros((3,3));area=0.;points=0
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qs,ws,u,wu=plan.integration(chart,side)
            batch=max(1,2048//len(u))
            for i in range(0,len(qs),batch):
                q=qs[i:i+batch]
                w=np.outer(ws[i:i+batch],wu).ravel()
                natural,target=dst.evaluation_design(chart,side,q,u)
                nat=natural.reshape(-1,6,3)
                t,tq,tqq=_coordinates(chart,side,q)
                old_local=_basis(t,tq,tqq,u,old.n_meridian,old.n_angular)
                old_dis=np.stack([(b@x[:-old.n_extra]+z[:,-old.n_extra:]@x[-old.n_extra:]).reshape(-1,3)
                                  for b,z in zip(old_local,target)],axis=1)
                source=nat+old_dis
                wa=w*np.linalg.norm(np.cross(nat[:,1],nat[:,2]),axis=1)
                area+=float(wa.sum());points+=len(w)
                ref_norm+=np.einsum("i,ijk,ijk->j",wa,source,source)
                disp_norm+=np.einsum("i,ijk,ijk->j",wa,old_dis,old_dis)
                def energy(cur):
                    z,_=_metrics(nat,cur,w,dst.h_mm)
                    return [z[k] for k in ENERGY]
                energies[0]+=energy(source)
                for k,coeff in enumerate(comp):
                    delta=np.stack([(b@coeff).reshape(-1,3) for b in target],axis=1)-old_dis
                    norms[k]+=np.einsum("i,ijk,ijk->j",wa,delta,delta)
                    maxima[k]=np.maximum(maxima[k],np.max(np.linalg.norm(delta,axis=2),axis=0))
                    energies[k+1]+=energy(source+delta)
    def ratio(a,b):
        return [float(np.sqrt(v/z)) if z>0 else None for v,z in zip(a,b)]
    out=dict(positive_points=points,area_mm2=area,jet_order=list(NAMES),native_quadrature_identity=plan.metadata()["integration_sha256"],
             source_energy_J=dict(zip(ENERGY,energies[0].tolist())),source_controls=controls(old,x),
             source_field_rms_by_jet=np.sqrt(ref_norm/area).tolist(),source_displacement_rms_by_jet=np.sqrt(disp_norm/area).tolist(),
             role="positions-only least-squares transfer across nonnested polar trial spaces")
    for k,label in enumerate(labels):
        out[label]=dict(energy_J=dict(zip(ENERGY,energies[k+1].tolist())),
                energy_change_J=dict(zip(ENERGY,(energies[k+1]-energies[0]).tolist())),controls=controls(dst,comp[k]),
                rms_jet_error=np.sqrt(norms[k]/area).tolist(),max_pointwise_jet_error=maxima[k].tolist(),
                relative_rms_vs_whole_field=ratio(norms[k],ref_norm),relative_rms_vs_displacement=ratio(norms[k],disp_norm),
                state_sha256=state_sha(comp[k]))
    return out


class ReferenceAtH:
    """Single-thickness native natural-A metric, on exactly the solver's rows."""
    def __init__(self,m,rule):
        ref=native_hessian_many(m,[np.zeros(m.n)],order=4,n_angle=256,quadrature_config=rule)[0]
        self.sha=sparse_sha(ref)
        rows,_=_rows(m.constraints,m.n)
        self.Q=linalg.orth(rows.T)
        self.K=_border(ref,rows)
        k,self.d=_equilibrate(self.K)
        self.factor=splu(k,permc_spec="MMD_AT_PLUS_A")
        self.count=len(rows)
    def dual(self,g):
        r=g-self.Q@(self.Q.T@g)
        rhs=np.r_[r,np.zeros(self.count)]
        z=self.d*self.factor.solve(self.d*rhs)
        error=float(np.linalg.norm(self.K@z-rhs)/max(1e-30,np.linalg.norm(rhs)))
        value=float(rhs@z)
        if not np.isfinite([error,value]).all() or error>5e-5 or value<0:
            raise ArithmeticError("single-thickness natural-reference solve unresolved")
        return dict(dual=float(np.sqrt(value)),KKT_relative_residual=error,natural_Hessian_sha256=self.sha)


def observed_changes(a,b,keys):
    return {k:dict(coarse=a[k],fine=b[k],absolute=float(abs(a[k]-b[k])),
                   relative=float(abs(a[k]-b[k])/abs(b[k])) if abs(b[k])>1e-12 else None) for k in keys}


def run(a):
    start=time.monotonic()
    p=json.loads(a.parameters.read_text())
    d,src,x=source(a,p)
    for folder in (a.states,a.out,a.work):
        folder.mkdir(parents=True,exist_ok=True)
    rule=p["quadrature"];mesh=p["destination"];tol=p["tolerance"]
    prov=provenance(a.parameters,a.cache)
    for name in (Path(__file__).name,"resume_amplitude_native_c813950b.py","amplitude_native_reference_c813950b.py"):
        prov["script_sha256"]["scripts/"+name]=digest(Path(__file__).with_name(name))
    out=dict(source=p["source"],provenance=prov,source_state=src["state"],source_mesh=d["mesh"],mesh=mesh,
             scope="single conditioned zero-harmonic field, continued from the archived from-A shape",
             domain_note="positive cap radius starts at 1e-9 model units; no exact azimuth symmetry imposed")
    def stage(label,**values):
        out.update(stage=label,elapsed_s=time.monotonic()-start,peak_RSS_bytes=rss(),**values)
        write(a.out/"pilot.json",out)
        print(json.dumps(dict(stage=label,elapsed_s=out["elapsed_s"],peak_RSS_bytes=rss())),flush=True)
    stage("verified_source")
    m=FreeShell(a.cache,p["size"],p["h_mm"],mesh["n_meridian"],mesh["n_angular"],quad=mesh["quad"],
                source_stride=mesh["source_stride"],frame=mesh["frame"],family_order=mesh["family_order"],
                control_n_angle=mesh["control_n_angle"],gauge_n_angle=mesh["gauge_n_angle"])
    if m.n!=mesh["coefficients"] or m.control_signature!=src["control_signature"]:
        raise ValueError("destination dimension or polar observation mismatch")
    del m.position_basis
    disk=offload_compact(m,a.work)
    stage("constructed_destination",offload=disk)
    old=source_view(m,d["mesh"],len(x))
    raw=m.transfer(old,x)
    initial=raw+m._orth_correct@(m.target(p["alpha_deg"],0.)-m.constraints@raw)
    if np.max(np.abs(m.constraints@initial-m.target(p["alpha_deg"],0.)))>1e-8:
        raise ValueError("destination gauges or physical harmonic target unresolved")
    tr=transfer_audit(m,old,x,raw,initial,rule)
    check={k:abs(tr["source_energy_J"][k]-src["native_readback"][k]) for k in ENERGY}
    if tr["native_quadrature_identity"]!=p["source"]["integration_sha256"] or any(
            check[k]>max(1e-10,1e-7*abs(src["native_readback"][k])) for k in ENERGY):
        write(a.out/"transfer_failed.json",dict(audit=tr,source_replay_absolute_error_J=check))
        raise ArithmeticError("archived source energy does not replay on the positive nodes")
    obs=tr["source_controls"]
    if max(abs(v) for v in obs["rigid_gauge_mm"]+obs["q_xy_mm"])>1e-8:
        raise ValueError("source light view does not reproduce the archived zero controls")
    tr["source_replay_absolute_error_J"]=check
    tr["initial_state"]=save(a.states,"destination_transfer_projected",initial)
    write(a.out/"transfer.json",tr)
    stage("six_jet_transfer_audited",transfer_receipt_sha256=digest(a.out/"transfer.json"))
    del old,raw,x
    trim()
    shape=m.record(initial,p["alpha_deg"],0.)
    if shape["min_area_ratio"]<=0 or not shape["frame_proper"]:
        raise ValueError("transferred field has invalid area or body frame")
    ctrl=dict(kind="fixed",alpha_deg=p["alpha_deg"],fraction=0.)
    ref=None;g4=None;hs=None;H=None
    compact_tol=tol
    last=initial
    checkpoints=[]
    for j in range(p["max_chunks"]):
        states,records,audits,Hs=polish_many(m,[last],[ctrl],cache=a.cache,order=4,n_angle=256,
            tolerance=compact_tol,max_steps=p["steps_per_chunk"],checkpoint=a.out/"correction.json",stability=True,
            return_tangents=True,quadrature_config=rule,final_peak_search=False,native_newton_after=2)
        new=states[0];r=records[0];audit=audits[0];H=Hs[0]
        item=dict(index=j,state=save(a.states,"destination_native_%02d"%j,new),U_J=r["U_J"],compact_tolerance=compact_tol,
                  compact_reference_dual=r["projected_gradient_dual_norm"],history=audit["history"],
                  native_stationarity_pass=audit["native_stationarity_pass"],inertia=audit.get("critical_tangent_inertia"))
        checkpoints.append(item)
        if audit["native_stationarity_pass"]:
            inertia=audit.get("critical_tangent_inertia",{})
            if H is None or not inertia.get("full_inertia_checked") or inertia.get("negative")!=0 or inertia.get("near_zero")!=0:
                stage("native_positive_full_tangent_unresolved",checkpoints=checkpoints)
                return False
            rr,gg=readback_many(m,[new],a.cache,order=4,n_angle=256,controls=[ctrl],tolerance=tol,
                     return_gradients=True,quadrature_config=rule,peak_search=True)
            g4=rr[0]
            if ref is None:
                ref=ReferenceAtH(m,rule)
            true=ref.dual(gg[0]);item["native_reference"]=true
            if (true["dual"]<=tol and g4["projected_gradient_dual_norm"]<=tol
                    and g4["native_quadrature_identity"]==tr["native_quadrature_identity"] and g4["native_peak_search_performed"]):
                last=new;hs=item["state"]["sha256"]
                break
            if true["dual"]>tol:
                compact_tol=min(compact_tol*.5,.75*g4["projected_gradient_dual_norm"]*tol/true["dual"])
        immobile=np.array_equal(last,new) and not audit["native_stationarity_pass"]
        last=new
        stage("native_correction_chunk",checkpoints=checkpoints)
        if immobile or time.monotonic()-start>p["primary_soft_minutes"]*60:
            stage("native_correction_checkpoint_only",checkpoints=checkpoints)
            return False
    if hs is None or state_sha(last)!=hs or H is None:
        stage("native_dual_or_tangent_unresolved",checkpoints=checkpoints)
        return False
    proper=m.polar_frame_record(last)
    if not proper["frame_proper"] or np.max(abs(m.constraints@last-m.target(p["alpha_deg"],0.)))>1e-8:
        raise ValueError("final body frame or fixed controls changed")
    diag=section_diagnostics(H,m.G,m.A,p["alpha_deg"],m.reference_hessian,spectrum=False)
    k=np.asarray(diag["d2U_dq2_N_per_mm"])
    grad=np.array([g4["dU_dqx_N"],g4["dU_dqy_N"]])
    rays=[]
    for angle in (0.,30.,45.,60.,90.):
        v=np.array([np.cos(np.deg2rad(2*angle)),np.sin(np.deg2rad(2*angle))])
        rays.append(dict(alpha_deg=angle,force_N=float(v@grad),curvature_N_per_mm=float(v@k@v)))
    keys=ENERGY+("dU_dqx_N","mid_peak_pct","inner_peak_pct","outer_peak_pct","face_peak_pct")
    final=dict(state=checkpoints[-1]["state"],positive_grid=g4,original_hessian_sha256=sparse_sha(H),
               inertia=diag["section_inertia"],native_dual=checkpoints[-1]["native_reference"],
               controls=controls(m,last),frame=proper,rays=rays,q_hessian_N_per_mm=k.tolist(),
               change_from_archived_L24=observed_changes(src["native_readback"],g4,keys),
               initial_to_stationary_delta_U_J=g4["U_J"]-tr["constraint_corrected"]["energy_J"]["U_J"])
    final["total_energy_change_within_1pct"]=final["change_from_archived_L24"]["U_J"]["relative"]<=.01
    if not final["inertia"].get("full_inertia_checked") or final["inertia"]["negative"] or final["inertia"]["near_zero"]:
        raise ArithmeticError("final same-state original tangent is not fully certified")
    stage("L48_single_point_original_span_stationary",G4=final,checkpoints=checkpoints,
          spatial_scope="physical observations at one zero-amplitude field; polar trial spaces not exactly nested")
    q=p["optional_check"]
    remaining=p["primary_soft_minutes"]*60-(time.monotonic()-start)
    if not q["enabled"] or remaining<60*q["minimum_remaining_minutes"]:
        stage("completed_G4_optional_rule_pending",optional_quadrature_status="not evaluated within single-job allocation")
        return True
    rule6=dict(rule,angular_order=6)
    g6rows,g6grads=readback_many(m,[last],a.cache,order=6,n_angle=384,controls=[ctrl],tolerance=tol,
                     quadrature_config=rule6,peak_search=False,return_gradients=True)
    g6=g6rows[0]
    energy_fields=ENERGY+("dU_dqx_N",)
    changes=observed_changes(g4,g6,energy_fields)
    g6metric=ref.dual(g6grads[0])
    final6=dict(raw=g6,state_sha256=hs,changes=changes,total_energy_change_within_1pct=changes["U_J"]["relative"]<=.01,
                native_G4_reference_on_G6_gradient=g6metric,native_G4_reference_dual_pass=g6metric["dual"]<=tol,
                observations_within_2pct=all(v["relative"] is not None and v["relative"]<=.02 for v in changes.values()),
                transverse_force_absolute_change_N=abs(g6["dU_dqy_N"]-g4["dU_dqy_N"]),
                compact_reference_dual_pass=bool(g6["projected_gradient_dual_norm"]<=tol),
                scope="positive G6 on unchanged G4 coefficients, measured in existing reference metrics; independent G6 Hessian and G6 equilibrium not computed")
    stage("completed_G4_and_same_state_G6",G6=final6)
    remaining=p["primary_soft_minutes"]*60-(time.monotonic()-start)
    if remaining<60*q["minimum_peak_remaining_minutes"]:
        stage("completed_G6_optional_angular_peak_pending")
        return True
    # At fixed G4 positive nodes and a fixed G4 radial peak grid, the new
    # 1024-angle uniform search adds only the odd indices to the old 512.
    peak_rule=dict(rule,peak_n_angle=1024)
    peak_plan=NativeQuadrature(m.geometry,4,256,peak_rule)
    peak_keys=("mid_peak_pct","inner_peak_pct","outer_peak_pct")
    fine={k:g4[k] for k in peak_keys}
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qs,ang=peak_plan.peak_search(chart,side);u=ang[1::2]
            for i in range(0,len(qs),4):
                natural,current=m.evaluate_grid(last,chart,side,qs[i:i+4],u)
                val,_=_metrics(natural.reshape(-1,6,3),current.reshape(-1,6,3),None,m.h_mm)
                for k in peak_keys:
                    fine[k]=max(fine[k],val[k])
    fine["face_peak_pct"]=max(fine["inner_peak_pct"],fine["outer_peak_pct"])
    changes=observed_changes(g4,fine,peak_keys+("face_peak_pct",))
    extra=dict(state_sha256=hs,native_quadrature_identity=peak_plan.metadata()["integration_sha256"],
               native_peak_grid_identity=peak_plan.metadata()["peak_rule_sha256"],changes=changes,
               observations_within_2pct=all(v["relative"] is not None and v["relative"]<=.02 for v in changes.values()),
               scope="same positive G4 integration and radial peak nodes; union of the original 512 and additional odd azimuths")
    stage("completed_G4_G6_and_angular_peak_check",angular_peak_check=extra)
    return True


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("artifact","cache","out","states","work"):
        ap.add_argument("--"+name,required=True,type=Path)
    ap.add_argument("--parameters",type=Path,default=ROOT/"parameters"/"amplitude_l48_zero_pilot_c813950b.json")
    opts=ap.parse_args()
    raise SystemExit(0 if run(opts) else 2)
