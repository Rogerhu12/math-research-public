"""Apply the original-A native dual metric to saved, fully native fold states.

This reads a completed event and its numerical .npy artifact. Every native
conditional Hessian and harmonic Schur curvature are recomputed on the same
archived positive axes as the gradient and matched to sections.json.
It does not solve the equilibria again or overwrite the original event.
"""
import argparse
import copy
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

from amplitude_critical_c813950b import DEFAULT,digest,dump,mesh_key
from amplitude_free_spline import FreeShell
from amplitude_readback import readback_many
from amplitude_fold_level_gate_c813950b import RULE,check_event
from amplitude_native_reference_c813950b import NativeFixedMetric, sparse_sha
from amplitude_native_quadrature import NativeQuadrature as TangentQuadrature
from amplitude_native_tangent import native_hessian_many
from amplitude_stability import section_diagnostics


G4_SHA256 = "f9cf5654020990b729baa993b4361cb30f8b3f51582411dee990b38a00db0477"
PEAK_SHA256 = "87a973e48ea1490a5039b97941ad57996c7284f13710b257a0ee7b7a5df685d3"


def record_key(r):
    return tuple(r[k] for k in ("C_mm","h_mm","force_N","U_J","k_N_per_mm","projected_residual"))


def run(a):
    config=json.loads(a.parameters.read_text())
    event=json.loads(a.event.read_text());bundle=json.loads(a.sections.read_text())
    p=event["provenance"];mesh=bundle["mesh"]
    if (event.get("status")!="mesh_local_radial_fold" or bundle["size"]!=event["size"]
        or bundle["alpha_deg"]!=event["alpha_deg"] or bundle["source"]!=p["source_commit"]
        or str(bundle["run"])!=str(p["run_id"]) or bundle["seed_sha256"]!=p["seed_receipt_sha256"]
        or bundle["native_quadrature"]!=event["native_quadrature"] or bundle["native_quadrature"]!=RULE
        or list(mesh_key(mesh))!=event["mesh"] or bundle["control_signature"]!=p["control_signature"]):
        raise ValueError("event, physical source bundle, observation or quadrature mismatch")
    if a.out.resolve()==a.event.resolve():
        raise ValueError("the re-audited event must use a new file")
    for name,expected in p["input_sha256"].items():
        entry=Path(name)
        if entry.is_absolute() or ".." in entry.parts or digest(a.cache/entry)!=expected:
            raise ValueError("natural geometry input checksum differs")
    index=defaultdict(dict)
    for r in bundle["sections"]:
        index[record_key(r)][r["state"]["sha256"]]=r
    by_h=defaultdict(dict)
    for r in event["conditioned_evaluations"]:
        found=index.get(record_key(r),{})
        if len(found)!=1:
            raise ValueError("no unique archived native field for conditional event record")
        hs,src=next(iter(found.items()));info=src["state"]
        inertia=r["section_inertia"]
        if (not r["native_stationarity_pass"] or r["energy_and_tangent"]!="original_span"
                or not inertia.get("full_inertia_checked") or inertia["negative"] or inertia["near_zero"]
                or src["section_inertia"]!=inertia):
            raise ValueError("source native tangency or same-state inertia evidence is insufficient")
        name=info["file"]
        if Path(name).name!=name or not name.endswith(".npy"):
            raise ValueError("invalid state basename")
        by_h[r["h_mm"]].setdefault(hs,dict(info=info,rows=[]))["rows"].append(r)
    # Old frozen events contain the three archived coefficients but retain
    # peak-grid and split-energy readback only in newer versions. Recompute
    # those three readbacks on their exact section_* copies, which are also
    # available in a checksum-verified interrupted-run backup.
    final={}
    pair=event.get("verified_pair",[])
    if (len(pair)!=2 or not event.get("large_lobe_connection",{}).get("passed")
            or not event.get("larger_C_root_is_minimum") or not event.get("pair_disappears_as_h_increases")):
        raise ValueError("source event has no connected large-lobe loss and opposite-stability pair")
    roots=[(event,event["h_mm"],"fold_final_readback")]
    roots.extend((row,event["double_root_side_probe_h_mm"],"final_readback") for row in pair)
    for row,h,name in roots:
        hs=row["state"]["sha256"]
        if hs in final or hs not in by_h[h] or not all(t["C_mm"]==row["C_mm"] for t in by_h[h][hs]["rows"]):
            raise ValueError("fold and pair must match three distinct archived fields at their exact controls")
        final[hs]=(row,name)
    h0=event["h_mm"]
    model0=FreeShell(a.cache,event["size"],h0,mesh["n_meridian"],mesh["n_angular"],quad=mesh["quad"],
              source_stride=mesh["source_stride"],radial_refine=mesh.get("radial_refine",1),family_order=mesh["family_order"],
              frame=mesh["frame"],gauge_n_angle=mesh["gauge_n_angle"],control_n_angle=mesh["control_n_angle"])
    if model0.control_signature!=p["control_signature"]:
        raise ValueError("the reconstructed physical sensor and frame differ")
    # The archived a563 sections lack per-state tangent-grid identities. A rule
    # name alone cannot distinguish the two actual cap grids seen across hosts.
    tangent_grid=TangentQuadrature(model0.geometry,4,256,RULE).metadata()
    if (tangent_grid["integration_sha256"]!=G4_SHA256 or tangent_grid["peak_rule_sha256"]!=PEAK_SHA256):
        raise ValueError("replay requires the original G4 and peak axes; invoke the verified exact-axis bridge")
    metric=NativeFixedMetric(model0,4,256,RULE)
    if metric.identity!=G4_SHA256:
        raise ValueError("natural-reference metric uses a different positive grid")
    sign_probes={}
    for hkey,fkey in (("double_root_side_probe_h_mm","pair_side_forces_N"),
                      ("opposite_probe_h_mm","opposite_side_forces_N")):
        for c,f in zip(event["probe_C_mm"],event[fkey],strict=True):
            sign_probes[(float(c),float(event[hkey]))]=np.sign(f)
    observed_sign_probes=set()
    largest=dict(force_N=0.,curvature_N_per_mm=0.)
    verified_count=0
    href=event.get("positive_scale_h_mm")
    if href is not None and (not np.isfinite(href) or href<=0
            or event.get("recovery_window",{}).get("parent",{}).get("h_mm")!=href):
        raise ValueError("the positive normalization must identify the archived parent thickness")
    for h,group in sorted(by_h.items()):
        tol=config["stationarity_tolerance"]*(min(1.,(h/href)**1.5) if href else 1.)
        m=copy.copy(model0);s=h/h0
        m.h_mm=h;m.cm=model0.cm*s;m.cb=model0.cb*s**3
        m.__dict__.pop("reference_hessian",None);m.__dict__.pop("_reference_solve",None)
        m._last_hessian=None;m._fixed_minimum=None
        h_reference=s*metric.parts[0]+s**3*metric.parts[1]
        for with_peaks in (False,True):
            items=[(hs,item) for hs,item in group.items() if (hs in final)==with_peaks]
            for start in range(0,len(items),a.batch):
                rowset=items[start:start+a.batch]
                states=[];controls=[]
                for hs,item in rowset:
                    path=a.states/item["info"]["file"]
                    if digest(path)!=hs:
                        raise ValueError("physical coefficient checksum failed")
                    x=np.load(path,allow_pickle=False)
                    if x.dtype.kind!="f" or x.dtype.itemsize!=8 or x.shape!=(m.n,) or not np.isfinite(x).all():
                        raise ValueError("invalid native coefficients")
                    frac=item["rows"][0]["C_mm"]/m.C0
                    if np.max(np.abs(m.constraints@x-m.target(event["alpha_deg"],frac)))>1e-8:
                        raise ValueError("a stored field has different gauge or equatorial components")
                    states.append(x);controls.append(dict(kind="fixed",alpha_deg=event["alpha_deg"],fraction=frac))
                records,grads=readback_many(m,states,cache=a.cache,order=4,n_angle=256,quadrature_config=RULE,
                          controls=controls,return_gradients=True,peak_search=with_peaks)
                tangents=native_hessian_many(m,states,cache=a.cache,order=4,n_angle=256,quadrature_config=RULE)
                for (hs,item),x,real,g,H in zip(rowset,states,records,grads,tangents,strict=True):
                    if (real["native_quadrature_identity"]!=G4_SHA256 or
                            (with_peaks and real["native_peak_grid_identity"]!=PEAK_SHA256)):
                        raise ValueError("gradient or peak replay uses different physical axes")
                    diag=section_diagnostics(H,m.G,m.A,event["alpha_deg"],h_reference,spectrum=False)
                    inertia=diag["section_inertia"]
                    if (not inertia.get("full_inertia_checked") or inertia.get("positive")!=m.n-8 or
                            inertia["negative"] or inertia["near_zero"]):
                        raise ValueError("original-grid conditional tangent is unresolved or unstable")
                    curvature=diag["d2U_dC2_N_per_mm"]
                    hsha=sparse_sha(H)
                    verified_count+=1
                    ref=metric.audit(m,x,g,real)
                    if (ref["state_sha256"]!=hs or real["projected_gradient_dual_norm"]>tol or ref["dual"]>tol):
                        raise ValueError("stored state fails a current reference-dual stationarity gate")
                    if with_peaks:
                        row,name=final[hs]
                        if row is not event and np.sign(curvature)!=np.sign(row["k_N_per_mm"]):
                            raise ValueError("opposite-stability root changed radial stability on the canonical grid")
                        if (not real.get("native_peak_search_performed") or real["min_area_ratio"]<=0
                                or abs(real["radial_force_N"])>config["force_tolerance_N"]):
                            raise ValueError("fold or opposite-stability root failed final native peak/force checks")
                        keys=("U_J","Um_J","Ub_J","min_area_ratio","mid_peak_pct","face_peak_pct",
                              "native_quadrature_identity","native_peak_grid_identity","native_peak_search_performed",
                              "projected_gradient_dual_norm","dU_dqx_N","dU_dqy_N")
                        fresh={k:real[k] for k in keys}
                        if name in row:
                            old=row[name]
                            if (old.get("native_peak_grid_identity")!=fresh["native_peak_grid_identity"]
                                    or old.get("native_quadrature_identity")!=fresh["native_quadrature_identity"]
                                    or any(not np.isclose(old[k],fresh[k],rtol=1e-6,atol=1e-9)
                                           for k in ("U_J","Um_J","Ub_J","mid_peak_pct","face_peak_pct"))):
                                raise ValueError("previous final energy, peak sensor or strain disagrees with same-field readback")
                        row[name]=fresh
                    for r in item["rows"]:
                        probe=(float(r["C_mm"]),float(r["h_mm"]))
                        if probe in sign_probes:
                            if np.sign(real["radial_force_N"])!=sign_probes[probe]:
                                raise ValueError("a thickness-side force changed sign on the canonical original grid")
                            observed_sign_probes.add(probe)
                        dF=abs(real["radial_force_N"]-r["force_N"])
                        dK=abs(curvature-r["k_N_per_mm"])
                        largest["force_N"]=max(largest["force_N"],dF)
                        largest["curvature_N_per_mm"]=max(largest["curvature_N_per_mm"],dK)
                        if dK>max(1e-8,1e-7*abs(curvature)):
                            raise ValueError("original-grid Schur curvature disagrees with the archived section")
                        if (abs(real["U_J"]-r["U_J"])>max(1e-10,1e-7*abs(r["U_J"]))
                                or dF>max(1e-8,1e-7*abs(r["force_N"]))):
                            raise ValueError("re-evaluated original-span energy or reaction differs")
                        r.update(native_reference_audit=ref,native_tolerance=tol,native_tangent_state_sha256=hs,
                                 native_tangent_quadrature_identity=G4_SHA256,native_tangent_sha256=hsha,
                                 original_grid_recomputed_force_N=real["radial_force_N"],
                                 original_grid_recomputed_k_N_per_mm=curvature,
                                 original_grid_bordered_residual=diag["bordered_residual_rel"],section_inertia=inertia,
                                 original_compact_reference_dual=r["projected_residual"],
                                 projected_residual=real["projected_gradient_dual_norm"],
                                 native_quadrature_identity=real["native_quadrature_identity"])
    if observed_sign_probes!=set(sign_probes):
        raise ValueError("some two-sided fold probes lack canonical-grid readback")
    p["native_fixed_reference"]=metric.receipt
    event["archived_reference_reaudit"]=dict(original_event_sha256=digest(a.event),sections_sha256=digest(a.sections),
                   script_sha256=digest(Path(__file__)),distinct_physical_fields=sum(len(g) for g in by_h.values()),
                   tangents_recomputed=verified_count,maximum_replay_differences=largest,
                   target_integration_sha256=G4_SHA256,target_peak_sha256=PEAK_SHA256,
                   evidence="same archived coefficients with original-grid gradient, both duals, fresh Hessian inertia and Schur curvature")
    passed,reason=check_event(event,config)
    if not passed:
        raise ValueError(reason)
    return event


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("event","sections","states","cache","out"):
        ap.add_argument("--"+name,type=Path,required=True)
    ap.add_argument("--parameters",type=Path,default=DEFAULT)
    ap.add_argument("--batch",type=int,default=4)
    opts=ap.parse_args()
    if opts.batch<1:
        ap.error("positive batch size required")
    dump(opts.out,run(opts))
