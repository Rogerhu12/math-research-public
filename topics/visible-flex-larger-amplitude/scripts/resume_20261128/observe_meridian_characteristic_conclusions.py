"""Publish true R811 characteristic extrema, stage failures and original terminal mesh identities."""
import argparse
from functools import lru_cache
import itertools
import json
import math
from pathlib import Path

import observe_science_output_identities as identities

runner=identities.runner
KEEP={"stage","level","family","design","status","score","error","extrema","closed_point_sha256"}


def nonspace(chars):
    return next(c for c in chars if not c.isspace())


def key_word(first,chars):
    if first!='"':
        raise ValueError("expected a stage object key")
    raw=[first]
    escaped=False
    for c in chars:
        raw.append(c)
        if not escaped and c=='"':
            return json.loads("".join(raw))
        escaped=not escaped and c=="\\"
    raise ValueError("incomplete stage key")


def value_word(first,chars,keep,count_rows):
    depth=0
    string=False
    escaped=False
    parts=[]
    count=0
    for c in itertools.chain((first,),chars):
        if not string and depth==0 and c in ",}":
            return (json.loads("".join(parts)) if keep else None),count,c
        if keep:
            parts.append(c)
        if string:
            if not escaped and c=='"':
                string=False
            escaped=not escaped and c=="\\"
        elif c=='"':
            string=True
        elif c in "[{":
            # R811 phase_rows is an outer array of actual numeric row arrays.
            if count_rows and depth==1 and c=="[":
                count+=1
            depth+=1
        elif c in "]}":
            depth-=1
    raise ValueError("incomplete scientific stage value")


def selected_fields(path,keep=KEEP):
    # Stream across even a very large optimization history. Only the named
    # small scalar fields and extremum records are accumulated in memory.
    with path.open() as fp:
        chars=itertools.chain.from_iterable(iter(lambda:fp.read(8192),""))
        if nonspace(chars)!="{":
            raise ValueError("expected an original stage object")
        data={}
        while True:
            first=nonspace(chars)
            if first=="}":
                break
            key=key_word(first,chars)
            if nonspace(chars)!=":":
                raise ValueError("expected a stage key separator")
            val,count,stop=value_word(nonspace(chars),chars,key in keep,key=="phase_rows")
            if key in keep:
                data[key]=val
            if key=="phase_rows":
                data["actual_returned_validation_phases"]=count
            if stop=="}":
                break
    return data


@lru_cache(maxsize=64)
def finite_record(name,whole_sha256):
    data=selected_fields(Path(name))
    rec={k:data[k] for k in ("stage","level","family","design","status","score",
         "closed_point_sha256","actual_returned_validation_phases") if k in data}
    rec["original_report_sha256"]=whole_sha256
    error=data.get("error")
    if isinstance(error,dict):
        rec["failure"]={k:error[k] for k in ("type","last_started_knot","returned_knots",
                        "returned_verify_phases") if k in error}
        message=error.get("message")
        if isinstance(message,str) and message.strip():
            rec["failure"]["first_line"]=message.strip().splitlines()[0][:240]
    extrema=data.get("extrema",{})
    for k in ("gram","ss","sv","vv","scalar","area","curvature","normal_ball","flow","J","radical",
              "p_compat","raw_witness","shoot","radius","ode_position_disagreement"):
        row=extrema.get(k)
        if isinstance(row,list) and len(row)>=2 and all(
               isinstance(a,(int,float)) and math.isfinite(a) for a in row[:2]):
            rec[k]={"value":row[0],"phase":row[1]}
    return rec


def documents(value,note):
    records,docs=identities.documents(value,note)
    root=Path(value["command"][-1])
    stages={}
    for path in sorted(root.glob("stage-*-return.json")):
        sha=identities.identity(path,root)["sha256"]
        stages[path.name]=finite_record(str(path),sha)
    if stages:
        records["finite_stage_conclusions"]=stages
    meshes={}
    for path in sorted(root.rglob("closed-geometry-index.json")):
        index=identities.identity(path,root)
        data=selected_fields(path,{"meshes","point_sha256","complete_requested_meshes"})
        rows=[{k:item[k] for k in ("phase","path","bytes","sha256","ply_bytes","ply_sha256")}
              for item in data["meshes"]]
        meshes[index["path"]]=dict(original_index=index,point=data["point_sha256"],
                       all_requested_meshes=data["complete_requested_meshes"],files=rows)
    if meshes:
        records["returned_mesh_identities"]=meshes
    return records,docs


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    runner.scientific_documents=documents
    runner.publish=identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
