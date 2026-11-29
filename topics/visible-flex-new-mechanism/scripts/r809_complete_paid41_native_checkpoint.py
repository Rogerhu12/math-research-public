"""Read the complete 41-accept R809 endpoint and restore its exact next unit. Byte transport only."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import time
import zipfile

from completed_artifact_prefetch_20261128 import plain, receive, require, space, verified_metadata
from r760_completed_paid23_prefetch import CheckpointBytes, checked_member

SOURCE = dict(run_id=46228480234, job_id=141238736686, head_sha="ea98affb995076a31f1e6483dc80ad4aa650337e",
              naturally_completed_at="2026-11-29T06:33:18Z", expected_conclusion="success",
              artifact_id=15299375787, artifact_bytes=17154968128,
              artifact_sha256="5ff68ebd7a3dd6733cc0a456331655f8cfd0bc832fc0769a9fb8929beb9e83c7")
FP = "5df20d3e9c026b993bbda46eb43fcaecbd6b1a3da72f4c9a3881ac7dfaed3fe5"
NEXT = "r809_changed_inner_world_cap_9c0d6bbad5268f2ed532e30e18ba1f5fe091fe8dfcc5460ed4e1f390e0739f20"
OLD = "previous-natural/46220858390/"
FIRST = "previous-natural/46215449350/"
LAST_REQUEST = "topics/visible-flex-new-mechanism/computations/request-r809-paid34-full-material-resumption-20261129.json"
SCIENCE = "topics/visible-flex-new-mechanism/computations/request-r809-complete-spatial-material-frame-20261129.json"
PREVIOUS = "topics/visible-flex-new-mechanism/computations/request-r809-resume-paid27-original-full-operator-20261129.json"
FA = "ae6774f64fe67ac706250cac037a9235a977a97b5281f46edeb5a7a6e9e08809"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pack(obj):
    return json.dumps(obj, ensure_ascii=True, allow_nan=False, separators=(",", ":")).encode()


def source_identity():
    original = Path(SCIENCE).read_bytes()
    resumed = Path(PREVIOUS).read_bytes()
    require(digest(original)=="e1d81295dd7d8bc6d2e916fee517df5af8039e832f73402c6c04f31e2cac8190"
            and digest(resumed)=="e16751d2b9baab3d3416c76e142d80dfd85817b62ca7d5ed44be34613c798a2e",
            "different original or first continuation request")
    raw, ext = json.loads(original), json.loads(resumed)
    cfg = json.loads(Path(raw["common_parameters"]["configuration"]).read_bytes())
    require(len(raw["source_sha256"])==90 and len(ext["source_sha256"])==97 and
            all(ext["source_sha256"].get(k)==v for k,v in raw["source_sha256"].items()) and
            digest(pack(dict(sources=raw["source_sha256"], originals=raw["completed_sources"], cfg=cfg)))==FP,
            "different scientific source closure or original scientific encoding")
    last = Path(LAST_REQUEST).read_bytes()
    require(digest(last)=="367e1f18d2bc0625468ae281fecf11bd1262ac01a90099da7ae8c6c965a29a98",
            "different original paid34 continuation request")
    current = json.loads(last)
    require(len(current["source_sha256"])==103 and
            all(current["source_sha256"].get(k)==v for k,v in ext["source_sha256"].items()),
            "the paid34 continuation did not preserve all original sources")
    name = current["original_allocation_checkpoint"]
    old = Path(name).read_bytes()
    require(digest(old)==current["source_sha256"][name], "different paid41 provider")
    return json.loads(old)["original"]


def file_record(path):
    raw=path.read_bytes()
    return raw, dict(bytes=len(raw),sha256=digest(raw))


def inventory(z,out,mode,reader=None):
    entries=z.infolist();names=[e.filename for e in entries]
    require(len(names)==len(set(names)),"duplicate native archive member")
    for ent in entries: checked_member(ent)
    records={}
    for ent in sorted(entries,key=lambda e:e.header_offset):
        if reader is not None:reader.hash_until(ent.header_offset)
        n=ent.filename;path=out/n
        if ent.is_dir():
            records[n]=dict(bytes=0,crc32=ent.CRC,directory=True)
            if mode=="restore":path.mkdir(parents=True,exist_ok=True)
            continue
        write=(mode=="restore" or not n.endswith(".npz"))
        stream=None
        if write:
            path.parent.mkdir(parents=True,exist_ok=True)
            stream=path.open("xb")
        size=0;sha=hashlib.sha256()
        try:
            with z.open(ent) as f:
                for block in iter(lambda:f.read(2**20),b""):
                    size+=len(block);sha.update(block)
                    if stream is not None:stream.write(block)
        finally:
            if stream is not None:stream.close()
        require(size==ent.file_size,"wrong decompressed length")
        records[n]=dict(bytes=size,crc32=ent.CRC,sha256=sha.hexdigest())
    return records,names


def account(out,records,names,old):
    allraw,ur=file_record(out/"units.jsonl");finalraw,fr=file_record(out/"final.json")
    require(fr==dict(bytes=103896,sha256=FA),"native result differs from the original complete stdout payload")
    # The previous restore moved copies of the four mutable root documents into
    # OLD. Already nested paid27 members and all science arrays kept their paths.
    mutable = {"final.json","units.jsonl","r799-original-final.json","transport.json"}
    manifest_bytes=(out/OLD/"native-member-inventory.json").read_bytes()
    old_inventory=json.loads(manifest_bytes)
    require(digest(plain(old_inventory).encode())==old["members_sha256"] and
            len(old_inventory)==old["member_count"], "different complete paid34 inventory")
    for name,expected in old_inventory.items():
        where=OLD+name if name in mutable else name
        require(records.get(where)==expected,"missing old R809 native member "+where)
    original_summary=json.loads((out/OLD/"original-native-summary.json").read_bytes())
    require(original_summary==old,"different original paid34 endpoint summary")
    previous=(out/OLD/"units.jsonl").read_bytes()
    first=(out/FIRST/"units.jsonl").read_bytes()
    require(len(previous.splitlines())==43910 and len(first.splitlines())==27361 and
            previous.startswith(first) and allraw.startswith(previous),
            "lost literal 27361 or 43910 unit journal prefix")
    state=json.loads(finalraw);units={};typed={};accept=[];all_secs=[];groups={};costs={}
    lines=allraw.splitlines();original_seconds=[];increment_seconds=[]
    for number,line in enumerate(lines):
        row=json.loads(line);k=row["key"];v=row["data"];sec=row["seconds"]
        require(k not in units and row["fingerprint"]==FP and sec>=0,"duplicate unit or changed identity")
        units[k]=v;all_secs.append(sec)
        (original_seconds if number<43910 else increment_seconds).append(sec)
        g=k.split("_",2);group="_".join(g[:2]);groups[group]=groups.get(group,0)+1;costs[group]=costs.get(group,0.)+sec
        if k.endswith("_accepted"):accept.append(k)
        if isinstance(v,dict) and v.get("kind")=="npz":
            n="a_"+digest(k.encode())+".npz";r=records.get(n)
            require(n==v["name"] and n not in typed and r and
                    (r["sha256"],r["bytes"])==(v["sha256"],v["bytes"]),"different paid typed native object")
            typed[n]=k
    require({n for n in names if n.startswith("a_") and n.endswith(".npz")}==set(typed),
            "native array is missing a corresponding paid receipt")
    counts=(len(units),len(accept),sum("_complete_column_" in k for k in units),
            sum(k.endswith("_all_singular_directions") for k in units),sum(k.endswith("_pair") for k in units))
    require(counts==(59511,41,17785,43,395) and state["new_units"]==15601 and
            counts==tuple(state[k] for k in ("retained_units","accepted","complete_columns","complete_svd","all_trial_pairs"))
            and state["kind"]=="paid_partial" and state["fingerprint"]==FP and state["error"] is None and state["actual"] is None
            and state["next"]==NEXT and NEXT not in units and state["last_accepted"]==units[accept[-1]]
            and abs(sum(all_secs)-state["exclusive_science_seconds"])<1.e-7
            and state["exclusive_science_seconds"]==7126.734130149007 and
            abs(sum(original_seconds)-old["exclusive_science_seconds"])<1.e-7,"different native paid endpoint")
    v=state["last_accepted"];x=v["x"];require(len(x)==667 and v["brief"]["iteration"]==18,"different accepted material dimension")
    xb=struct.pack("<667d",*x);xsha=digest(xb);qprefix=accept[-1].rsplit("_i",1)[0]
    require(xsha=="09912c112906db7d7f4a7a2e48fc72b19f3a94ee79bf95ed0f23a53e2a25b960", "different last accepted 667-vector")
    prefix=qprefix+"_i"+str(v["brief"]["iteration"]+1)+"_"+xsha[:16]+"_"
    current=[k for k in units if k.startswith(prefix)];stageparts={}
    for k in current:
        if "_complete_column_" in k:
            name,ind=k.rsplit("_complete_column_",1)
            stageparts.setdefault(name,[]).append(int(ind))
    working={}
    for name,index_set in stageparts.items():
        spans=[]
        for idx in sorted(index_set):
            if spans and idx==spans[-1][1]:spans[-1][1]+=1
            else:spans.append([idx,idx+1])
        working[name]=dict(count=len(index_set),half_open_column_intervals=spans)
    doc={n:records[n] for n in names if not n.endswith(".npz") and not records[n].get("directory")}
    return dict(source=SOURCE,identity=FP,member_count=len(names),uncompressed_bytes=sum(r["bytes"] for r in records.values()),
                members_sha256=digest(plain(records).encode()),ordered_names_sha256=digest(plain(names).encode()),
                journal_key_set_sha256=digest(plain(sorted(units)).encode()),documents=doc,typed_arrays=len(typed),
                retained_units=counts[0],accepted=counts[1],complete_columns=counts[2],complete_svd=counts[3],
                trial_pairs=counts[4],last_accepted_key=accept[-1],last_accepted_dimension=667,last_accepted_x_sha256=xsha,
                accepted_iteration=v["brief"]["iteration"],trust=v["trust"],next=NEXT,active_model_receipts=len(current),active_model_keys_sha256=digest(plain(current).encode()),
                active_model_paid_columns=working,original_units=43910,new_units=15601,seconds_per_group=costs,unit_groups=groups,
                original_seconds=sum(original_seconds),new_seconds=sum(increment_seconds),
                exclusive_science_seconds=state["exclusive_science_seconds"],allocation_wall=state["allocation_wall"],
                native_journal=ur,native_final=fr,archived_old_journal=old["documents"]["units.jsonl"],
                new_science=0,old_log_reads=0)


def main():
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY","").lower()
            =="rogerhu12/math-research-public","only the public allocation is authorized")
    ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=["metadata","restore"],required=True)
    ap.add_argument("--out",type=Path,required=True);ap.add_argument("--provider",type=Path)
    a=ap.parse_args();prior=source_identity();start=time.monotonic()
    if a.mode=="metadata":
        require(not a.out.exists(),"would replace a completed metadata reception")
        a.out.mkdir(parents=True);d=a.out/"original-documents";d.mkdir()
        zip_path=a.out/"r809-complete-paid41-original.zip"
        receipt=receive(SOURCE,zip_path)
        with zipfile.ZipFile(zip_path) as z:records,names=inventory(z,d,a.mode)
        record=account(d,records,names,prior)
        record["strong_etag"]=receipt["strong_etag"];base=a.out
    else:
        require(a.provider and a.out.is_dir() and {p.name for p in a.out.iterdir()}=={"transport.json"} and
                json.loads((a.out/"transport.json").read_bytes())["completed"],"missing newly received original R799/R792 parents")
        pinned=json.loads(a.provider.read_bytes())["original"]
        require(pinned["source"]==SOURCE and pinned["identity"]==FP and pinned["next"]==NEXT,"different paid34 provider")
        temp=a.out.parent/"r809-current-source-transport.json";require(not temp.exists(),"ambiguous transport snapshot")
        (a.out/"transport.json").rename(temp)
        spec=dict(SOURCE,strong_etag=pinned["strong_etag"]);meta=verified_metadata(spec)
        with CheckpointBytes(spec) as rdr,zipfile.ZipFile(rdr) as z:
            capacity=space(a.out,sum(ent.file_size for ent in z.infolist())+6*2**30)
            records,names=inventory(z,a.out,a.mode,rdr)
            rdr.hash_until(rdr.length)
            require(rdr.ordered.hexdigest()==SOURCE["artifact_sha256"] and rdr.hashed==rdr.length
                    and rdr.etag==pinned["strong_etag"],"changed complete natural original ZIP")
            receipt=dict(source=meta,strong_etag=rdr.etag,zip_sha256=rdr.ordered.hexdigest(),original_bytes=rdr.hashed,
                         received_bytes=rdr.bytes_received,ranges=rdr.ranges,free_space=capacity)
        record=account(a.out,records,names,prior);record["strong_etag"]=pinned["strong_etag"]
        require(record==pinned,"paid41 source inventory, scientific costs or pending state changed")
        base=a.out/"previous-natural"/str(SOURCE["run_id"]);base.mkdir(parents=True,exist_ok=False)
        for name in ("units.jsonl","final.json","r799-original-final.json","transport.json"):
            shutil.copyfile(a.out/name,base/name)
        temp.rename(base/"new-ancestor-transport.json")
    (base/"native-member-inventory.json").write_text(plain(records)+"\n")
    (base/"original-native-summary.json").write_text(plain(record)+"\n")
    (base/"administrative-reception.json").write_text(plain(dict(transport=receipt,elapsed=time.monotonic()-start,
                                                            new_science=0,old_log_reads=0))+"\n")
    # Full raw original and complete signed records are in the artifact. Log only a compact navigation record.
    print("R809_PAID41_ORIGINAL",plain(record),flush=True)


if __name__=="__main__":main()
