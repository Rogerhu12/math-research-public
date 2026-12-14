"""Public identities, original process outcomes and selected finite R810 measurements."""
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
    os.environ["R810_RULES_COMMIT"]=checked
    return checked


@lru_cache(maxsize=4)
def config_at(sha,relative):
    return json.loads(runner.blob_at(sha,relative))


def extract(root,path):
    return identities.shared_extract(math, root, path)


def nonspace(chars):
    return next(ch for ch in chars if not ch.isspace())


def json_value(first,chars,keep):
    return identities.shared_json_value(itertools, json, first, chars, keep)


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
                    (spec["reduce"]=="max" and val>rec["value"])):
                rec.update(value=val,phase=phase)
    return extrema,meshes


def documents(value,note):
    return identities.shared_documents(Path, config_at, identities, json, measured_file, value, note)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--request",type=Path,required=True)
    p.add_argument("--setup-conclusion",required=True)
    args=p.parse_args()
    os.environ["R810_SOURCE_COMMIT"]=os.environ["GITHUB_SHA"]
    runner.checked_pull=remember_pull
    runner.scientific_documents=documents
    runner.publish=identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
