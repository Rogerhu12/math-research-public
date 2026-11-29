"""Public identities, original process outcomes and selected finite R815 measurements."""
import argparse
from functools import lru_cache
import itertools
import json
import math
import os
from pathlib import Path

import observe_science_output_identities as identities

runner=identities.runner
checked_pull=runner.checked_pull


def remember_pull(*args,**kwargs):
    checked=checked_pull(*args,**kwargs)
    os.environ["R815_RULES_COMMIT"]=checked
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


def nonspace(chars):
    return next(ch for ch in chars if not ch.isspace())


def json_value(first,chars,keep):
    depth=0
    string=False
    escaped=False
    chunks=[]
    for ch in itertools.chain((first,),chars):
        if not string and depth==0 and ch in ",]}:":
            return (json.loads("".join(chunks)) if keep else None),ch
        if keep:
            chunks.append(ch)
        if string:
            if not escaped and ch=='"':
                string=False
            escaped=not escaped and ch=="\\"
        elif ch=='"':
            string=True
        elif ch in "[{":
            depth+=1
        elif ch in "]}":
            depth-=1
    raise ValueError("incomplete scientific JSON value")


def phase_rows(path):
    # The original logical file can include very large diagnostic fields. Read
    # through other top-level fields and retain just one actual phase at a time.
    with path.open() as stream:
        chars=itertools.chain.from_iterable(iter(lambda:stream.read(16384),""))
        if nonspace(chars)!="{":
            raise ValueError("expected scientific report object")
        while True:
            first=nonspace(chars)
            if first=="}":
                return
            key,colon=json_value(first,chars,True)
            if colon!=":":
                raise ValueError("missing report key separator")
            first=nonspace(chars)
            if key=="rows":
                if first!="[":
                    raise ValueError("expected phase row array")
                first=nonspace(chars)
                if first=="]":
                    return
                while True:
                    row,delimiter=json_value(first,chars,True)
                    if isinstance(row,dict):
                        yield row
                    if delimiter=="]":
                        return
                    if delimiter!=",":
                        raise ValueError("invalid phase row delimiter")
                    first=nonspace(chars)
            _,stop=json_value(first,chars,False)
            if stop=="}":
                return
            if stop!=",":
                raise ValueError("invalid report delimiter")


@lru_cache(maxsize=128)
def measured_file(path,whole_sha,kind,selected_json):
    selects=json.loads(selected_json)
    extrema={}
    meshes=[]
    for row in phase_rows(Path(path)):
        phase=extract(row,["phase"])
        if phase is None:
            continue
        if kind=="meshes":
            meshes.append([phase,row["bytes"],row["sha256"]])
        for name,spec in selects.items():
            val=extract(row,spec["value"])
            if val is None:
                continue
            rec=extrema.get(name)
            if rec is None:
                extrema[name]=dict(value=val,phase=phase,finite_phase_count=1)
                continue
            rec["finite_phase_count"]+=1
            if ((spec["reduce"]=="min" and val<rec["value"]) or
                    (spec["reduce"]=="max" and val>rec["value"]) or
                    (spec["reduce"]=="max_abs" and abs(val)>abs(rec["value"]))):
                rec.update(value=val,phase=phase)
    return extrema,meshes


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
                         "start_failure","returned_exception_type","reports_returned","expected_reports") if k in raw}
        for level in config["levels"]:
            for kind in config["logical_reports"]:
                path=root/mode/(kind+"-"+str(level)+".json")
                if not path.is_file():
                    continue
                row=identities.identity(path,root)
                report_ids[row["path"]]=[row["bytes"],row["sha256"]]
                selects=config["finite_conclusion_paths"].get(kind,{})
                if not selects and kind!="meshes":
                    continue
                try:
                    numeric,meshes=measured_file(str(path),row["sha256"],kind,
                                         json.dumps(selects,sort_keys=True))
                except (ValueError,KeyError,RuntimeError,OSError):
                    continue
                if kind=="meshes":
                    mesh_ids[row["path"]]=meshes
                if numeric:
                    metrics[row["path"]]=numeric
    records["original_processes"]=status
    records["original_report_whole_identities"]=report_ids
    if mesh_ids:
        records["actual_mesh_phase_bytes_sha256"]=mesh_ids
    if metrics:
        records["actual_level_scientific_conclusions"]=metrics
    return records,docs


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    os.environ["R815_SOURCE_COMMIT"]=os.environ["GITHUB_SHA"]
    runner.checked_pull=remember_pull
    runner.scientific_documents=documents
    runner.publish=identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
