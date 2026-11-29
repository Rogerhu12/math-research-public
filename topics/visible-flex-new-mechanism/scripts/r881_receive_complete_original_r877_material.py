"""Restore the complete original R877 scientific state without evaluating its fields."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import zipfile
from completed_artifact_prefetch_20261128 import REPO,receive,require,space
from r858_receive_the_completed_Enneper_compact import safe


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def plain(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False)


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--request",type=Path,required=True)
    args=cli.parse_args()
    req=json.loads(args.request.read_bytes())
    pin=req["scope"]["parent"]
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ["GITHUB_REPOSITORY"].lower()==REPO.lower(),"public research runner required")
    out=Path("r881-paid-state")
    out.mkdir(exist_ok=True)
    source=out/"original-r877"
    require(not source.exists(),"ambiguous old-state location")
    source.mkdir()
    archive=source/"original.zip"
    transfer=receive(pin["archive"],archive)
    base=source/"state"
    base.mkdir()
    with zipfile.ZipFile(archive) as z:
        members=z.infolist()
        names=[safe(v) for v in members]
        require(len(names)==len(set(names)),"duplicate member")
        hits=[k for k in names if k=="scientific-identity.json" or k.endswith("/scientific-identity.json")]
        hits.sort(key=lambda k:(len(k.split("/")),k))
        require(hits and (len(hits)==1 or len(hits[0].split("/"))<len(hits[1].split("/"))),"ambiguous outermost original state layout")
        prefix=hits[0][:-len("scientific-identity.json")]
        space(base,sum(x.file_size for x in members))
        inventory={}
        for member,name in zip(members,names,strict=True):
            if member.is_dir():continue
            require(name.startswith(prefix),"unexpected nonstate member")
            relative=name[len(prefix):]
            dest=(base/relative).resolve()
            require(base.resolve() in dest.parents,"invalid member destination")
            dest.parent.mkdir(parents=True,exist_ok=True)
            blob=z.read(member)
            with dest.open("xb") as f:f.write(blob)
            inventory[relative]={"bytes":len(blob),"sha256":digest(blob)}
    final_bytes=(base/"final.json").read_bytes()
    require(final_bytes.endswith(b"\n") and digest(final_bytes[:-1])==pin["native_no_lf_sha256"] and
            len(final_bytes)==pin["native_no_lf_bytes"]+1,"original terminal literal differs")
    final=json.loads(final_bytes)
    require(final["identity"]==pin["identity"] and final["new_units"]==pin["new_units"] and
            final["new_exclusive_nanoseconds"]==pin["new_exclusive_nanoseconds"] and
            final["next_unstarted"] is None,"incomplete original run")
    require(json.loads((base/"scientific-identity.json").read_bytes())["identity"]==pin["identity"],"old scientific key mismatch")
    ledger=(base/"events.jsonl").read_bytes().splitlines()
    units={k[6:-5] for k in inventory if k.startswith("units/") and k.endswith(".json")}
    saved=set()
    total=0
    for line in ledger:
        event=json.loads(line)
        total+=event["exclusive_nanoseconds"]
        if event["status"]=="saved":
            require(event["unit"] not in saved,"duplicate paid unit")
            saved.add(event["unit"])
    require(saved==units and len(units)==pin["new_units"] and total==pin["new_exclusive_nanoseconds"],"old unit or complete expense mismatch")
    for unit in sorted(units):
        row=json.loads((base/"units"/(unit+".json")).read_bytes())
        require(row["identity"]==pin["identity"] and digest(plain([row["identity"],row["kind"],row["key"]]).encode("ascii"))==unit and
                digest(plain(row["value"]).encode("ascii"))==row["value_sha256"],"invalid original scientific operand")
    (source/"all-original-members.json").write_text(plain(inventory)+"\n")
    receipt={"transport":transfer,"old_log_requests":0,"old_scientific_evaluations":0,
             "all_units":len(units),"all_exclusive_nanoseconds":total,"members":len(inventory),
             "native_final":inventory["final.json"],"original_event_ledger":inventory["events.jsonl"]}
    (source/"complete-original-cost.json").write_text(plain(receipt)+"\n")
    print("R881_ORIGINAL "+plain(receipt),flush=True)


if __name__=="__main__":main()
