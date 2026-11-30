"""Restore the actual terminal 7446 position from its own accepted controls, with no repeated exchange LP."""
import argparse
import gc
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np


HERE=Path(__file__).resolve().parent
SOURCES={
 "3f95_strong_99958_d1_controls":"fd507910ec0bd9f360a04804e04073772547ca07c8333a8fa9aab18bf98d922e",
 "3f95_strong_shortened_continuation":"a5df3a48c95115336abff3e671872957573ee33f63cdb853f42e77a7de202345",
 "3f95_strong_99958_sobolev_continuation":"c0a95ad6ea047c631994ae3978a13f0068307e3fd3646a0976e43f5ba5474cfc",
 "3f95_strong_original_collar_receipt":"eba5dad143e8001383c80f9bd25e1556eca1d1a3142c7d9e70eab6a7fc20307e",
 "3f95_strong_actual_short_arm_model":"13ad08d7026a734c846d7fa6261bb1a3d6c75288ad6f5ab205b70c0c1dadf192",
 "3f95_strong_99958_outer_position":"036872aee0f71736fb31b30c85757114b48c62a38dd3e04675101566937cb000",
 "3f95_strong_terminal_horizontal_positions":"4253fda39f878a5bfdd9f9496568f49961676e9209943e6688660e030bf6addf",
 "3f95_strong_99958_reference_transplant":"b6f4cc95315efe083c29f0875aa80d838a4f7f6787da10d732512a3d97d923f1",
 "3f95_strong_99958_marked_coupled_strain":"5ac5db467015d45d7265f7bf76b26b383528d72e698bb8636170e5f6d455a0b6",
 "3f95_strong_actual_full_cartesian_metric":"ffa20423ab2c0d7450336371e7eae746b02741bfaa5424d9ef8f7968f33fd95b",
 "3f95_short_toroidal_full_metric_lsmr":"704ada15d37ded895fe24e8cafd20be644b7a1ffbd954fb1ab2f7cf6dbb660a5",
}


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def load(stem):
    path=HERE/(stem+".py")
    if stem in SOURCES and digest(path)!=SOURCES[stem]:
        raise ValueError(("The frozen 7446 source differs",stem))
    spec=importlib.util.spec_from_file_location(stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def only(rows,stage):
    hits=[r for r in rows if r.get("stage")==stage]
    if len(hits)!=1:
        raise ValueError(("Expected exactly one completed actual stage",stage,len(hits)))
    return hits[0]


def trace(path):
    # Input is the authenticated original Actions job stdout, obtained via actions:read.
    rows=[]
    with Path(path).open() as f:
        for line in f:
            j=line.find("{")
            if j<0:continue
            try:r=json.loads(line[j:])
            except json.JSONDecodeError:continue
            if isinstance(r,dict) and "stage" in r:rows.append(r)
    mounted=only(rows,"actual-short-arm-complete-material-input")
    outer=only(rows,"actual-outer-position-result")
    coupled=only(rows,"actual-marked-coupled-position-result")
    result=only(rows,"new-complete-short-arms-actual-search-result")
    final=only(rows,"selected-for-current-whole-Gram")
    certificates={r["nonarm_field"]:r for r in rows if r["stage"]=="complete-short-arms-shape-certificate" and r["remaining"]==0}
    selected=[r for r in rows if r["stage"]=="actual-outer-position-with-own-whole-geometry"]
    first=selected[0]["previous"] if selected else outer["field"]
    field=first
    if first not in certificates or len(selected)!=outer["accepted"]:raise ValueError("Incomplete original outer lineage")
    for i,r in enumerate(selected):
        if (r["previous"]!=field or r["level"]!=i+1 or r["position"] not in certificates or
            certificates[r["position"]]["receipt"]!=r["whole_geometry"] or r["chart"]!=outer["chart"] or r["frozen"]!=outer["frozen"]):
            raise ValueError("Broken original outer position, metric, marking or proof")
        field=r["position"]
    if (field!=outer["field"] or coupled["parent"]!=field or coupled["frozen"]!=outer["frozen"] or
        coupled["material_chart"]!=outer["chart"]):
        raise ValueError("Coupled solver did not start at the recorded outer field")
    accept=coupled["accepted"]
    if accept:
        field=accept["physical"]
        if field not in certificates or certificates[field]["receipt"]!=accept["whole_geometry"]:
            raise ValueError("The accepted coupled shape has no matching original closed proof")
    cert=certificates[field]
    if (field!=result["field"] or field!=final["field"] or result["chart"]!=outer["chart"] or final["chart"]!=outer["chart"] or
        result["canonical_nonarm_reference"]!=outer["frozen"] or final["fixed_annulus"]!=outer["frozen"] or
        len({final["complete_metric"],result["frozen_complete_metric"],mounted["complete_metric"],cert["complete_metric"]})!=1 or
        result["proof"]!=cert["receipt"] or result["selected_complete_family"]!=cert["complete_family"]):
        raise ValueError("The original selected short-arm position, metric or geometry receipt is incomplete")
    return NS(first=first,mount=mounted,outer=selected,coupled=accept,result=result,certs=certificates)


class BackendDifference(Exception):
    """A different literal mathematical archive or its exact direction was observed."""


def grid_check(seen,original):
    if len(seen)!=len(original) or max(abs(float(a)-float(b)) for a,b in zip(seen,original,strict=True))>4e-12:
        raise BackendDifference(("Independent marked norm grids differ",seen,original))


def outer_position(S,inp,T,record_output):
    outer=load("3f95_strong_99958_outer_position")
    load("3f95_strong_terminal_horizontal_positions").install(outer)
    F=S.actual_field(inp);D=S.prod.independent_observer(F)
    D.transplant=load("3f95_strong_99958_reference_transplant")
    if any(r["controls"].get("kind")=="reference-transplant" for r in T.outer):D.transplant.prepare(S,D)
    W=F.W.copy();current=inp.physical
    for i,r in enumerate(T.outer):
        q=S.legacy.components(D.V,D.U)
        grid_check(D.scores(q)[0],r["all_before"])
        if r["frozen_spatial_group"]!=digest(inp.background):raise ValueError("Original exterior controls have a different background")
        if r["controls"].get("kind")=="actual-EF-horizontal" and r["controls"].get("source")!=SOURCES["3f95_strong_terminal_horizontal_positions"]:
            raise ValueError("Different original exterior E/F constructor")
        D.outer_current_coefficients=W
        try:P=outer.projection(S,D,q,r["controls"])
        except ArithmeticError as exc:
            if str(exc) not in ("The true reference-transfer direction changed","The actual horizontal direction changed"):raise
            raise BackendDifference(str(exc)) from exc
        if S.green.array_sha(P)!=r["controls"]["direction"]:
            raise BackendDifference(("Actual outer accepted direction changed",i+1,S.green.array_sha(P)))
        C=W+float.fromhex(r["alpha"])*P
        p=inp.work/f"outer-selected-{i+1}.npz"
        S.full.save_child(F,p,C,digest(current),digest(outer.__file__),inp.nest_parent,S.nest)
        if digest(p)!=r["position"]:raise BackendDifference(("Restored outer position differs",i+1,digest(p),r["position"]))
        dv,du=D.delta(C-F.W)
        D.V,D.U=D.V0+dv,D.U0+du
        peaks,_=D.scores(S.legacy.components(D.V,D.U))
        grid_check(peaks,r["all_after"])
        S.emit("exact-original-7446-outer-position-without-exchange",level=i+1,field=digest(p),previous=digest(current),
               controls_source=r["controls"].get("kind","exterior-Green"),all_peaks=peaks,original_geometry=r["whole_geometry"])
        record_output.append((p,current,peaks));current=p;W=C


def coupled_position(S,inp,r,record_output):
    c=load("3f95_strong_99958_marked_coupled_strain")
    lhs=inspect.getsource(c.solutions)
    key="    dirs=np.stack(masks(co))"
    if lhs.count(key)!=1:raise ValueError("Expected the original physical direction construction")
    oracle=c.Physical(S,S.actual_field(inp));F=oracle.F
    D=S.prod.independent_observer(F)
    controls=r["source"];full=controls.get("full_coupled") is True
    if full:
        if controls!={"exchange":0,"full_coupled":True}:raise ValueError("Unknown original pure coupled record")
        end="    return co\n";env=dict(c.__dict__)
    else:
        if set(controls)!={"controls","exchange"} or not 1<=controls["exchange"]<=4:raise ValueError("Malformed original joint exchange")
        weights=np.array([float.fromhex(x) for x in controls["controls"]])
        if not len(weights) or not np.isfinite(weights).all() or abs(weights).max()>1.700000001:
            raise ValueError("Missing original low-dimensional mixture")
        direct=load("3f95_strong_actual_full_cartesian_metric").install(S,c)
        env=dict(c.__dict__,weights=weights,physical_directions=direct)
        end=("    directions=np.stack([*masks(co),*physical_directions(S,D,oracle)])\n"
             "    if len(directions)!=len(weights):raise ValueError('Different complete direction basis')\n"
             "    return np.tensordot(weights,directions,axes=1)\n")
    exec(compile(lhs.split(key)[0]+end,c.__file__,"exec"),env)
    opt=NS(radial=44,modes=27,samples=147,angles=105,power=2.,ridge=.004,iterations=420)
    P=env["solutions"](S,D,oracle,opt)
    C=F.W+float.fromhex(r["alpha"])*P
    p=inp.work/"coupled-selected.npz"
    S.full.save_child(F,p,C,digest(inp.physical),digest(c.__file__),inp.nest_parent,S.nest)
    if digest(p)!=r["physical"]:raise BackendDifference(("Reconstructed coupled position differs",digest(p),r["physical"]))
    dv,du=D.delta(C-F.W)
    peaks,_=D.scores(S.legacy.components(D.V0+dv,D.U0+du))
    grid_check(peaks,r["peaks"])
    S.emit("exact-original-7446-coupled-position-without-exchange",field=digest(p),previous=digest(inp.physical),
           all_peaks=peaks,original_geometry=r["whole_geometry"])
    record_output.append((p,inp.physical,peaks))


def main(o):
    for stem in SOURCES:
        if digest(HERE/(stem+".py"))!=SOURCES[stem]:raise ValueError(("A frozen source changed",stem))
    T=trace(o.original_job)
    short=load("3f95_strong_shortened_continuation");S=load("3f95_strong_99958_sobolev_continuation")
    load("3f95_strong_original_collar_receipt").install(S,o.log)
    # This authenticated job includes the earlier 641-dimensional d1 response.
    # Its full controls stay in the temporary Actions log.  The adapter checks
    # the six regenerated source files, direction tensor and both final SHAs.
    decisions=load("3f95_strong_99958_d1_controls")
    d1=decisions.get_record(o.original_job)
    if (d1["adapter"]!=digest(decisions.__file__) or d1["mode"] not in ("record","replay") or
        d1["basis"]["total"]!=641 or d1["control"]["count"]!=d1["basis"]["total"]):
        raise ValueError("Unexpected historic d1 recorded solver or decision space")
    decisions.decode(d1["control"],d1["basis"]["total"])
    old=short.module
    def replay_ancestor(name):
        if name=="3f95_strong_99958_sobolev_continuation":return S
        if name=="3f95_strong_99958_d1_controls":
            def response(solver,current):
                if current is not None:raise ValueError("Conflicting original ancestor records")
                return decisions.attach(solver,d1)
            return NS(attach=response)
        return old(name)
    short.module=replay_ancestor
    o.work.mkdir(parents=True,exist_ok=False)
    first=o.work/"regenerated-base.json"
    short.restore(NS(log=o.log,receipt=o.receipt,frame_source=o.frame_source,legacy_source=o.legacy_source,
                     work=o.work/"base",manifest=first))
    short.marked_guards(S);S.full.install_quadrature(S.prod.step)
    oldmeta=json.loads(first.read_text())
    entry=S.module("3f95_strong_99958_whole_manifest")
    files={k:Path(p) for k,p in entry.checked(oldmeta).items()}
    folder=o.work/"terminal";folder.mkdir()
    inp=NS(**files,work=folder,nest_parent=Path(oldmeta["exact_nest_parent"]) if oldmeta["exact_nest_parent"] else None)
    inp.rational_bounds=S.nest.validate(inp.physical,inp.nest_parent,1.23)
    mount=load("3f95_strong_actual_short_arm_model")
    R=mount.module("3f95_strong_reduced_arm_geometry",mount.BASE)
    collar_receipt=inp.collar.parent/"original-c70-cert"/"whole-collar-summary.json"
    if digest(inp.collar)==load("3f95_strong_original_collar_receipt").COLLAR and not collar_receipt.is_file():
        load("3f95_strong_original_collar_receipt").restore(o.log,inp.collar,collar_receipt)
    spec,checks,_,_=mount.physical_binding(R,S,oldmeta,files,folder,collar_receipt if collar_receipt.is_file() else None)
    # The archived 7446 emitted its verified inputs using the previous byte
    # version of this consumer.  The sole source change applies the already
    # specified replacement when compiling the proof function.  Authenticate
    # that exact one-line delta before comparing any historical inputs.
    inserted="    body=body.replace(old,new)\n"
    actual_body=Path(mount.__file__).read_text()
    original_consumer="98e1920796f0079042f417c6a247f74e5be13f1e96b1db389ffdb5b892b91501"
    if (actual_body.count(inserted)!=1 or
        hashlib.sha256(actual_body.replace(inserted,"").encode()).hexdigest()!=original_consumer or
        checks["source"]!=SOURCES["3f95_strong_actual_short_arm_model"]):
        raise ValueError("The historical mounting verifier differs beyond the one receipt composition repair")
    historical_checks=dict(checks,source=original_consumer)
    mount.mount(R,spec,checks)
    first_family=R.family_id(S,inp,inp.physical)
    match=(T.first==digest(inp.physical) and T.certs[T.first]["complete_family"]==first_family and
           T.mount==json.loads(json.dumps(dict(stage="actual-short-arm-complete-material-input",**historical_checks),allow_nan=False)))
    out=[];reason=None
    if match:
        try:
            if T.outer:outer_position(S,inp,T,out)
            gc.collect()
            if T.coupled:
                chosen=out[-1][0] if out else inp.physical
                coupled_position(S,NS(**dict(vars(inp),physical=chosen)),T.coupled,out)
        except BackendDifference as exc:
            reason=str(exc)
    else:reason="Different actual starting position, complete metric, geometry source or marking"
    if out:
        p,reference,peaks=out[-1]
    else:
        p=inp.physical;reference=inp.physical
        F=S.actual_field(inp);D=S.prod.independent_observer(F)
        peaks,_=D.scores(S.legacy.components(D.V,D.U));del D,F
    exact=match and reason is None and digest(p)==T.result["field"]
    if exact and abs(peaks[0]-T.result["common_peak"])>4e-12:raise ArithmeticError("Terminal canonical observer differs")
    if match and reason is None and not exact:raise ValueError("No chain to the original selected terminal field")
    gp=folder/"selected-new-whole-proof.json"
    # Fallback may already have paid the identical short-arm certificate in this run.
    # The historical long-arm certificate cannot satisfy these identity checks.
    prev_proof=Path(oldmeta["terminal_geometry_path"])
    prev_report=json.loads(prev_proof.read_text())
    exact_checks=json.loads(json.dumps(checks,allow_nan=False))
    reusable=(p==inp.physical and prev_report.get("actual_mounted_input")==exact_checks
              and prev_report.get("complete_fixed_metric")==spec["complete_metric_SHA256"]
              and prev_report.get("complete_family")==R.family_id(S,inp,p)
              and prev_report.get("short_arm_exact_gates")==R.GATES
              and prev_report.get("reduced_arm_proof_source")==digest(R.__file__)
              and prev_report.get("reduced_arm_model")==R.ARM and prev_report.get("registered_chart")==digest(inp.chart)
              and prev_report.get("localSHA")==digest(inp.core) and prev_report.get("remaining")==0
              and prev_report.get("actual_inputs",[])[:3]==[digest(k) for k in (inp.collar,inp.port,inp.seed)])
    if reusable:
        gp=prev_proof
    elif not R.certify(S,inp,p,gp):
        raise ArithmeticError("Unresolved geometry on this actual full shortened position")
    nextmeta=dict(oldmeta,parent=digest(reference),terminal_common_grid_peak=peaks[0],
                  terminal_accepted_count=0,accepted_total=0,
                  restored_7446_steps=len(out),exact_7446_terminal=bool(exact),
                  original_7446_field=T.result["field"],original_7446_log_sha256=digest(o.original_job))
    prev=dict(physical=reference,chart=inp.chart,background=inp.background,nest_parent=inp.nest_parent)
    nextmeta.update(comparison_parent={k:str(v.resolve()) if v else None for k,v in prev.items()},
                    comparison_parent_sha256={k:digest(v) if v else None for k,v in prev.items()})
    R.selected(S,nextmeta,inp,p,gp,o.output)
    S.emit("7446-original-terminal-or-independently-certified-current-start",matched_base=match,original_terminal=exact,
           original_field=T.result["field"],recovered_steps=len(out),reason=reason,field=digest(p),all_peaks=peaks,
           frozen=digest(inp.frozen),chart=digest(inp.chart),complete_metric=spec["complete_metric_SHA256"],
           complete_family=R.family_id(S,inp,p),whole_geometry=digest(gp),manifest=digest(o.output))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--inspect-original",type=Path,help="Strictly authenticate just the prior scientific log before regeneration")
    for name in ("original-job","log","receipt","frame-source","legacy-source","work","output"):
        ap.add_argument("--"+name,type=Path)
    o=ap.parse_args()
    if o.inspect_original:
        T=trace(o.inspect_original)
        print(json.dumps(dict(stage="verified-original-7446-control-history",base=T.first,
                              exterior=len(T.outer),coupled=T.coupled is not None,terminal=T.result,certificates=len(T.certs))),flush=True)
    else:
        if any(v is None for k,v in vars(o).items() if k!="inspect_original"):ap.error("All seven production paths are required")
        main(o)
