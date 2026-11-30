"""Rebuild a recorded full-position strong child from its own compact controls and certify the selected image."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace as NS
import importlib.util
import os

for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
SOURCES={"3f95_strong_99958_sobolev_continuation.py":"c0a95ad6ea047c631994ae3978a13f0068307e3fd3646a0976e43f5ba5474cfc",
         "3f95_strong_99958_full_group.py":"9126b160b7447fd5faf2d3ef86f1daa8bcaf2c2dbbe2595c35aaec5a5930b9bb",
         "3f95_strong_99958_exact_nesting.py":"c35533aa8917ce24414d268525794907c5d6b7cfec2b4eecd132e3a5b50222c1",
         "3f95_strong_99958_green_controls.py":"574248dafbc9c8e6902f01e85b6715b9136b8aa72f2bdce1b04e5fa3006492af"}


def digest(p):
    with Path(p).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def trace(path,expect):
    keep={"exactly-same-parent-with-full-group","exact-W192-physical-convention","Sobolev-true-accepted-field",
          "Sobolev-real-entire-geometry","Sobolev-distinct-actual-family","selected-actual-Sobolev-geometry-proved-field",
          "Sobolev-actual-result","verified-historic-d1-joint-controls"}
    events={k:[] for k in keep}
    with path.open() as f:
        for line in f:
            i=line.find("{")
            if i<0:continue
            try:r=json.loads(line[i:])
            except json.JSONDecodeError:continue
            if r.get("stage") in keep:events[r["stage"]].append(r)
    def one(k,required=False):
        a=events[k]
        if len(a)>1 or (required and not a):raise ValueError(("Ambiguous or missing actual log record",k))
        return a[0] if a else None
    start=one("exactly-same-parent-with-full-group",True)
    fine=one("exact-W192-physical-convention")
    distinct=one("Sobolev-distinct-actual-family")
    d1=one("verified-historic-d1-joint-controls")
    terminal=one("selected-actual-Sobolev-geometry-proved-field")
    proofs={(r["field"],r["receipt"]) for r in events["Sobolev-real-entire-geometry"] if r["whole"]}
    sections=[dict(initial=start["active_zero"],ancestor=None,rows=[])]
    if fine:sections.append(dict(initial=fine["selected"],ancestor=fine["ancestor"],rows=[]))
    for node in events["Sobolev-true-accepted-field"]:
        section=sections[0] if node["exact_nest_parent"] is None else sections[-1]
        last=section["rows"];parent=last[-1]["position"] if last else section["initial"]
        if (node["previous"]!=parent or node["level"]!=len(last)+1 or node["frozen"]!=start["frozen"] or
            node["chart"]!=start["chart"] or node["frozen_spatial_group"]!=start["background"] or
            node["exact_nest_parent"]!=section["ancestor"] or not node.get("full_space_controls") or
            (node["position"],node["geometry"]) not in proofs):
            raise ValueError("A physical update is missing its original controls, predecessor or complete geometry")
        last.append({k:v for k,v in node.items() if k!="stage"})
    seen=[]
    for j,stage in enumerate(sections):
        if j and stage["ancestor"]!=seen[-1]:
            raise ValueError("The logged 192-span physical origin is not the actual 96-span winner")
        seen += [stage["initial"],*[v["position"] for v in stage["rows"]]]
    if len(set(seen))!=len(seen) or expect not in seen:
        raise ValueError("Requested physical SHA is absent or ambiguous")
    if terminal and (terminal["field"]!=seen[-1] or terminal["accepted"]!=sum(len(k["rows"]) for k in sections)):
        raise ValueError("Independent terminal manifest differs from the accepted control chain")
    for end in events["Sobolev-actual-result"]:
        match=[k for k in sections if k["initial"]==end["parent"]]
        if len(match)!=1 or match[0]["rows"]!=end["history"]:
            raise ValueError("Emitted stage summary differs from independent accepted control packets")
    if distinct is None and d1 is None:
        raise ValueError("The original d1 chart requires its actually recorded controls")
    return NS(start=start,fine=fine,distinct=distinct,d1=d1,terminal=terminal,sections=sections,seen=seen)


def load(stem):
    sp=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj);return obj


def produce(o):
    for name,sha in SOURCES.items():
        if digest(HERE/name)!=sha:raise ValueError(("The recorded physical construction changed",name))
    T=trace(o.log,o.expect_field)
    print(json.dumps(dict(stage="verified-full-position-control-lineage",background=T.start["background"],
                          chart=T.start["chart"],requested=o.expect_field,all_recorded_fields=T.seen,
                          accepted_per_stage=[len(i["rows"]) for i in T.sections],terminal_record=bool(T.terminal))),flush=True)
    if o.inspect:return
    S=load("3f95_strong_99958_sobolev_continuation")
    d1=load("3f95_strong_99958_d1_controls")
    if any(v is None for v in (o.receipt,o.work,o.frame_source,o.legacy_source,o.manifest)):
        raise ValueError("Physical replay needs the original predecessor log, both historical sources, work and manifest paths")
    o.work.mkdir(parents=True,exist_ok=True)
    def consume(args):
        roles=("collar","port","frozen","seed","core")
        ids=[digest(getattr(args,k)) for k in (*roles,"overlay")]
        phase=args.work/"compact-full-position-replay";phase.mkdir(parents=True,exist_ok=False)
        if T.distinct is not None:
            if ids!=T.distinct["identities"]:
                raise ValueError(("The current backend generated other physical sources",ids,T.distinct["identities"]))
            args.background=S.prod.nested(args.overlay,phase)
            args.chart=phase/"actual-identity-chart.npz"
            with args.chart.open("xb") as f:
                np.savez_compressed(f,C=np.zeros((11,13)),cap=.72,L=1.23,spans=12,modes=6,
                                    physicalSHA=digest(args.background),frozenSHA=ids[2],sourceSHA=digest(S.__file__))
        else:
            hist=NS(**vars(args));hist.work=phase/"signed-parent";hist.receipt=o.receipt
            hist.expect=T.start["background"];hist.live=None
            with d1.attach(S,T.d1):
                ref=S.read.restore(hist)
            args.background=Path(ref["files"]["physical"]);args.chart=Path(ref["files"]["chart"])
        if [digest(args.background),digest(args.chart),ids[2]]!=[T.start["background"],T.start["chart"],T.start["frozen"]]:
            raise ValueError("The real starting position, marking or global metric differs")
        args.work=phase;args.collar_proof=None
        S.prod.verify_disk(args.port);S.current_collar(args)
        current=phase/"exactly-zero-full-group.npz"
        S.full.create(args.background,args.chart,current)
        for idx,stage in enumerate(T.sections):
            if idx==0:ancestor=None
            else:
                if digest(current)!=stage["ancestor"]:
                    raise ArithmeticError("Reconstructed W96 does not give the recorded refinement ancestor")
                ancestor=current;current=phase/"same-position-exact-W192.npz"
                S.nest.create(ancestor,args.chart,1.23,current)
            if digest(current)!=stage["initial"]:raise ArithmeticError("The zero position or exact nesting differs")
            original=current;args.physical=current
            args.nest_parent=ancestor;args.rational_bounds=S.nest.validate(current,ancestor,1.23)
            F=S.actual_field(args);D=S.prod.independent_observer(F)
            records=stage["rows"] if o.expect_field!=stage["initial"] else []
            for i,r in enumerate(records):
                if r["position"]==o.expect_field:
                    records=records[:i+1];break
            selected=S.green.recover_chain(S,D,original,records,phase/f"W{F.nw}-controls",ancestor)
            current=selected;found=digest(current)==o.expect_field
            peaks,_=D.scores(S.legacy.components(D.V,D.U))
            if records and max(abs(np.array(peaks)-records[-1]["peaks"]))>4e-13:
                raise ArithmeticError("Stored physical position does not reproduce all original material grid observers")
            if found:
                if T.terminal and o.expect_field==T.terminal["field"] and abs(peaks[0]-T.terminal["peak"])>4e-13:
                    raise ArithmeticError("The restored whole common-grid peak differs from the original final step")
                comparison=ancestor if ancestor is not None else original
                report=phase/"selected-entire-geometry.json"
                del D,F
                if not S.certify(args,current,report):
                    raise ArithmeticError("The same input's fresh whole-domain geometry failed")
                files={k:str(getattr(args,k).resolve()) for k in roles}
                files.update(physical=str(current.resolve()),chart=str(args.chart.resolve()),background=str(args.background.resolve()))
                refs={"physical":comparison,"chart":args.chart,"background":args.background,"nest_parent":None}
                res=dict(parent=digest(original),position=str(current.resolve()),physical_sha=digest(current),frozen=ids[2],
                         chart_sha=digest(args.chart),chart=str(args.chart.resolve()),files=files,
                         sha256={k:digest(v) for k,v in files.items()},terminal_common_grid_peak=peaks[0],
                         terminal_accepted_count=len(records),accepted_total=sum(len(z["rows"]) for z in T.sections[:idx])+len(records),
                         exact_nest_parent=str(ancestor.resolve()) if ancestor else None,
                         exact_nest_parent_sha256=digest(ancestor) if ancestor else None,
                         comparison_parent={k:(str(v.resolve()) if v else None) for k,v in refs.items()},
                         comparison_parent_sha256={k:(digest(v) if v else None) for k,v in refs.items()},
                         terminal_geometry_path=str(report.resolve()),terminal_whole_geometry=digest(report),
                         original_logged_geometry=records[-1]["geometry"] if records else None,
                         rational_vs_nominal_jets=args.rational_bounds,original_control_log=digest(o.log))
                load("3f95_strong_99958_whole_manifest").checked(res)
                o.manifest.write_text(json.dumps(res,indent=2,allow_nan=False)+"\n")
                S.emit("recorded-physical-position-recovered-without-exchange",position=digest(current),
                       frozen=ids[2],chart=digest(args.chart),terminal_whole_geometry=digest(report),
                       original_logged_geometry=res["original_logged_geometry"],manifest=str(o.manifest),peaks=peaks)
                return res
            del D,F
        raise ArithmeticError("No original source and its complete positive-map position were recovered")
    prior=S.prod.canon.main
    S.prod.canon.main=consume
    o.continuation_steps=0
    try:S.prod.canon.production(o)
    finally:S.prod.canon.main=prior


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--log",type=Path,required=True);p.add_argument("--expect-field",required=True)
    p.add_argument("--inspect",action="store_true")
    for k in ("work","manifest","receipt","frame-source","legacy-source"):p.add_argument("--"+k,type=Path)
    produce(p.parse_args())
