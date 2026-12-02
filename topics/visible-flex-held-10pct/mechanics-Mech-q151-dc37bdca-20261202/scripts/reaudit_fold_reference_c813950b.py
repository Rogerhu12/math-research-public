"""Apply the original-A native dual metric to saved, fully native fold states.

This reads a completed event and its numerical .npy artifact. Every native
conditional Hessian is matched to its coefficient identity from sections.json.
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
from amplitude_native_reference_c813950b import NativeFixedMetric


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
    metric=NativeFixedMetric(model0,4,256,RULE)
    for h,group in sorted(by_h.items()):
        m=copy.copy(model0);s=h/h0
        m.h_mm=h;m.cm=model0.cm*s;m.cb=model0.cb*s**3
        m.__dict__.pop("reference_hessian",None);m.__dict__.pop("_reference_solve",None)
        m._last_hessian=None;m._fixed_minimum=None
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
                for (hs,item),x,real,g in zip(rowset,states,records,grads):
                    ref=metric.audit(m,x,g,real)
                    if (ref["state_sha256"]!=hs or real["projected_gradient_dual_norm"]>config["stationarity_tolerance"]
                            or ref["dual"]>config["stationarity_tolerance"]):
                        raise ValueError("stored state fails a current reference-dual stationarity gate")
                    if with_peaks:
                        row,name=final[hs]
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
                        if (abs(real["U_J"]-r["U_J"])>max(1e-10,1e-7*abs(r["U_J"]))
                                or abs(real["radial_force_N"]-r["force_N"])>max(1e-6,1e-7*abs(r["force_N"]))):
                            raise ValueError("re-evaluated original-span energy or reaction differs")
                        r.update(native_reference_audit=ref,native_tangent_state_sha256=hs,
                                 original_compact_reference_dual=r["projected_residual"],
                                 projected_residual=real["projected_gradient_dual_norm"],
                                 native_quadrature_identity=real["native_quadrature_identity"])
    p["native_fixed_reference"]=metric.receipt
    event["archived_reference_reaudit"]=dict(original_event_sha256=digest(a.event),sections_sha256=digest(a.sections),
                   script_sha256=digest(Path(__file__)),distinct_physical_fields=sum(len(g) for g in by_h.values()),
                   evidence="original state hashes and native Hessian source receipts; both duals using a fresh original-span gradient")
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
