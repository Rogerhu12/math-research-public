"""Recover the two actual b02 ring steps without re-solving their LP and price their certified spacetime witnesses."""
import argparse
import importlib.util
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("marked_polar",HERE/"3f95_strong_marked_polar_positions.py")
polar=importlib.util.module_from_spec(spec);spec.loader.exec_module(polar)
R,S=polar.ring,polar.S
BASE="b02ccbaa1406977ae113346c0a226e5ff16d886ec9f94032d44182392866a0d4"
FINAL="c2189df230d20487ef093139a3cdc6211e6ff86615685f3a4a4d36a0ed7970c9"
G="1da58bd643e48cc9cff9f26532ee1bff41e2622f3bc613fb686a88e9bd1e56c9"
SUMMARY="4e08b01d3387b42f3b082049d2e8514a46fdab00f8c9acce31271d8d1189ed2a"


def read_trace(path):
    rows=[]
    for line in path.read_text().splitlines():
        at=line.find("{")
        if at<0:continue
        try:v=json.loads(line[at:])
        except ValueError:continue
        if isinstance(v,dict):rows.append(v)
    def only(stage):
        vv=[r for r in rows if r.get("stage")==stage]
        if len(vv)!=1:raise ValueError(("Expected one historical recorded stage",stage,len(vv)))
        return vv[0]
    initial=only("7446-original-terminal-or-independently-certified-current-start")
    final=only("selected-shortened-ring-position")
    gram=only("actual-correlated-chart-Gram-result")
    events=[v for v in rows if v.get("stage")=="new-complete-shortened-position-from-real-ring-controls"]
    geom={r["nonarm_field"]:r for r in rows if r.get("stage")=="complete-short-arms-shape-certificate"}
    if (initial["field"]!=BASE or initial["complete_metric"]!=G or final["physical"]!=FINAL or
        final["complete_metric"]!=G or len(events)!=2 or gram["receipt"]!=SUMMARY or
        gram["identities"][-1]!=FINAL or gram["remaining"]!=0 or not gram["whole_domain"]):
        raise ValueError("Different complete physical experiment or missing whole-domain Gram certificate")
    parent=BASE
    for r in events:
        gf=geom[r["position"]]
        if (r["previous"]!=parent or r["complete_fixed_metric"]!=G or r["chart"]!=initial["chart"]
            or gf["remaining"]!=0 or gf["complete_family"]!=r["complete_family"]
            or gf["receipt"]!=r["entire_geometry"] or gf["complete_metric"]!=G
            or len(r["all_after"])!=7 or r["regional_multipliers"]!=[float(1).hex()]*2):
            raise ValueError("Broken physical selection, curvature or endpoint chain")
        for ident,c in zip(("left","right"),r["controls"],strict=True):
            sizes={len(c[k]) for k in ("recipes","column_sha256","controls")}
            if sizes!={r["raw_counts"][ident]} or not np.isfinite([float.fromhex(a) for a in (c["controls"]+[c["alpha"]])]).all():
                raise ValueError("Missing recorded physical control or column SHA")
        parent=r["position"]
    if parent!=FINAL:raise ValueError("Different terminal field")
    return initial,events,gram


class DifferentNumerics(Exception):
    pass


def replay(o):
    original,events,gram=read_trace(o.original)
    meta=json.loads(o.manifest.read_text());R.entry.checked(meta)
    current=o.manifest
    o.work.mkdir(parents=True,exist_ok=False)
    if (meta["physical_sha"]!=BASE or meta["complete_fixed_metric"]!=G or
        meta["complete_family"]!=original["complete_family"] or meta["chart_sha"]!=original["chart"] or meta["frozen"]!=original["frozen"]):
        S.emit("two-ring-controls-require-different-actual-parent",field=meta["physical_sha"],complete_metric=meta["complete_fixed_metric"])
    else:
        R.augment_observer()
        orig=R.branches
        try:
            for step,row in enumerate(events,1):
                def recovered(D,q,raw,region,name,initial,exchanges):
                    c=row["controls"][0 if name=="left" else 1]
                    rec,cols=zip(*raw,strict=True)
                    if json.loads(json.dumps(rec))!=c["recipes"] or [S.green.array_sha(v) for v in cols]!=c["column_sha256"]:
                        raise DifferentNumerics("Regenerated real inner/outer physical columns differ from the recorded field")
                    weights=np.array([float.fromhex(v) for v in c["controls"]])
                    P=float.fromhex(c["alpha"])*R.weights_to_field(np.stack(cols),weights)
                    if S.green.array_sha(P)!=c["full_field_direction"]:
                        raise DifferentNumerics("Recovered physical column combination has different bytes")
                    return P,c
                R.branches=recovered
                try:
                    proposal,r=R.stage(current,o.work/f"replayed-{step}",0)
                except DifferentNumerics as ex:
                    S.emit("actual-ring-control-backend-difference",recovered=step-1,reason=str(ex))
                    break
                if r is None or any(r[k]!=row[k] for k in (
                    "position","previous","complete_fixed_metric","complete_family","chart","regional_multipliers","final_physical_direction")):
                    S.emit("actual-ring-control-backend-difference",recovered=step-1,reason="Physical child or family differs")
                    break
                if max(abs(a-b) for a,b in zip(r["all_after"],row["all_after"],strict=True))>3e-12:
                    raise ArithmeticError("Identical marked field fails an original observer")
                current=proposal
        finally:
            R.branches=orig
    final=json.loads(current.read_text());R.entry.checked(final)
    with o.output.open("x") as f:json.dump(final,f,indent=2,allow_nan=False);f.write("\n")
    S.emit("authenticated-ring-control-replay",parent=meta["physical_sha"],physical=final["physical_sha"],
           matched_terminal=final["physical_sha"]==FINAL,complete_metric=final["complete_fixed_metric"],
           family=final["complete_family"],own_geometry=final["terminal_whole_geometry"],common_peak=final["terminal_common_grid_peak"])


def continue_positions(o):
    initial,events,gram=read_trace(o.original)
    record=gram["all_common_metrics_marked_pair"]
    t0=float(Fraction(record["normalized_t"]))
    angles=(2*np.array([record["large_angle_index"],record["small_angle_index"]])+1)*np.pi/(6*record["half_sector_n"])
    old_t,old_ph=polar.T0,polar.PH
    old_polar_sites=polar.add_true_sites
    def add_sites():
        old_polar_sites()
        before=R.augment_observer
        def augment():
            before()
            actual=S.actual_field
            def build(args):
                F=actual(args);previous=F.grids
                def grids():
                    out=previous()
                    t,u=out[-1];pairs=[(old_t,float(v)) for v in old_ph]+[(t0,float(v)) for v in angles]+[tuple(p) for p in events[-1]["sites"]]
                    rr=[(a+da,b+db) for a,b in pairs for da in (0.,-.00015,.00015) for db in (0.,-.0007,.0007)]
                    dt,du=np.array(rr).T;out[-1]=(np.r_[t,dt],np.r_[u,du]);return out
                F.grids=grids;return F
            S.actual_field=build
        R.augment_observer=augment
    polar.add_true_sites=add_sites
    # Retain both members of the true c218 material pair as interpolation
    # constraints. Prior d1c8's two observations stay on the append-only guard.
    S.emit("physical-c218-Rayleigh-pair-used-for-new-position",normalized_t=t0,angles=angles.tolist(),
           actual_c218_receipt=gram["receipt"],old_canonical_peak=events[-1]["all_after"][0])
    polar.T0,polar.PH=t0,tuple(angles)
    polar.main(o)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("mode",choices=("inspect","replay","continue"))
    p.add_argument("--original",type=Path,required=True)
    for k in ("manifest","work","out","output","github-output"):p.add_argument("--"+k,type=Path)
    p.add_argument("--steps",type=int,default=3);p.add_argument("--exchanges",type=int,default=2)
    o=p.parse_args();o.fixture=False
    if o.mode=="inspect":
        origin,events,g=read_trace(o.original)
        S.emit("verified-two-true-physical-controls",parent=origin["field"],positions=[r["position"] for r in events],receipt=g["receipt"])
    elif o.mode=="replay":
        if not(o.manifest and o.work and o.output):p.error("Supply the source manifest, work and output")
        replay(o)
    else:
        if not(o.manifest and o.work and o.out):p.error("Supply the actual manifest, work and output")
        continue_positions(o)
