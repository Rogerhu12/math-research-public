"""Public identities, original process outcomes and selected finite R808 measurements."""
import argparse
from functools import lru_cache
import json
import math
import os
from pathlib import Path

import observe_science_output_identities as identities

runner=identities.runner
checked_pull=runner.checked_pull


def remember_pull(*args,**kwargs):
    checked=checked_pull(*args,**kwargs)
    os.environ["R808_RULES_COMMIT"]=checked
    return checked


@lru_cache(maxsize=4)
def config_at(sha,relative):
    return json.loads(runner.blob_at(sha,relative))


def extract(root,path):
    value=root
    try:
        for key in path:
            value=value[key]
    except (KeyError,IndexError,TypeError):
        return None
    if isinstance(value,(bool,int,float)) and math.isfinite(value):
        return value
    return None


def finite_measurement(body,spec):
    if isinstance(spec,list):
        return extract(body,spec)
    rows=body.get(spec["rows"])
    if not isinstance(rows,list):
        return None
    values=[]
    for item in rows:
        val=extract(item,spec["value"])
        phase=extract(item,["phase"])
        if val is not None and phase is not None:
            values.append((val,phase))
    if not values:
        return None
    pick=min if spec["reduce"]=="min" else max
    value,phase=pick(values,key=lambda entry:entry[0])
    return dict(value=value,phase=phase,finite_phase_count=len(values))


def documents(value,note):
    records,docs=identities.documents(value,note)
    root=Path(value["command"][-1])
    summary=root/"summary.json"
    if not summary.is_file():
        return records,docs
    config=config_at(value["source_commit"],value["scientific_inputs"]["parameters"]["path"])
    with summary.open() as handle:
        phase=json.load(handle)
    status={}
    report_ids={}
    metrics={}
    mesh_ids={}
    for mode,raw in phase.get("branches",{}).items():
        status[mode]={k:raw[k] for k in ("pid","started_utc","finished_utc","returncode",
                         "start_failure","reports_returned","expected_reports") if k in raw}
        for level in config["levels"]:
            for kind in config["logical_reports"]:
                path=root/mode/(kind+"-"+str(level)+".json")
                if not path.is_file():
                    continue
                row=identities.identity(path,root)
                report_ids[row["path"]]=[row["bytes"],row["sha256"]]
                selects=config["finite_conclusion_paths"].get(kind,{})
                finest=level==config["levels"][-1] and bool(selects)
                if row["bytes"]>=100000 or (not finest and kind!="meshes"):
                    continue
                try:
                    with path.open() as fin:
                        body=json.load(fin)
                except (ValueError,OSError):
                    continue
                if kind=="meshes":
                    mesh_ids[row["path"]]=[[m["phase"],m["bytes"],m["sha256"]] for m in body["rows"]]
                if not finest:
                    continue
                numeric={k:n for k,where in selects.items() if (n:=finite_measurement(body,where)) is not None}
                if numeric:
                    metrics[row["path"]]=numeric
    records["original_processes"]=status
    records["original_report_whole_identities"]=report_ids
    if mesh_ids:
        records["actual_mesh_phase_bytes_sha256"]=mesh_ids
    if metrics:
        records["finest_returned_scientific_conclusions"]=metrics
    return records,docs


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    os.environ["R808_SOURCE_COMMIT"]=os.environ["GITHUB_SHA"]
    runner.checked_pull=remember_pull
    runner.scientific_documents=documents
    runner.publish=identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
