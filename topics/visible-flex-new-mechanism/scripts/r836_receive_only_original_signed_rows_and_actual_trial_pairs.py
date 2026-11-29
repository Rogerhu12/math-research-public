"""Transport the authenticated bytes needed to explain both original R836 signed checks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import time
import zipfile

from completed_artifact_prefetch_20261128 import verified_metadata
from r754_ranged_zip import RangedArchive


def ensure(ok,text):
    if not ok:raise ValueError(text)


def sha(raw):return hashlib.sha256(raw).hexdigest()


def write(path,record):
    path.write_text(json.dumps(record,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n")


def member(z,name,spec,maximum):
    info=z.getinfo(name)
    ensure((info.file_size,info.is_dir())==(spec["bytes"],False) and spec["bytes"]<=maximum,
           "different native file length "+name)
    with z.open(info) as stream:
        chunks=[]
        while data:=stream.read(1<<20):chunks.append(data)
    raw=b"".join(chunks)
    ensure(sha(raw)==spec["sha256"],"different source bytes "+name)
    return raw


def select_arrays(rows):
    want={}
    for key,v in rows.items():
        if not isinstance(v,dict) or v.get("kind")!="npz":continue
        low=(key.startswith("r836_s0_") and "_l0_" not in key and key.endswith("_whole_physical_pair"))
        upper=(key.startswith(("r836_s1_d5_l0_","r836_s2_d6_l0_")) and
               (key.endswith(("_same_material_transfer_work","_complete_check_prediction_0","_complete_check_prediction_1",
                              "_horizontal_position_and_raw_flux")) or
                re.search(r"_full_horizontal_response_\d+$|_check_[01]_\d+_side_-?1$",key)))
        if low and "_state_"+sha(bytes(44*8))+"_whole_physical_pair" in key:continue
        if not (low or upper):continue
        native="a_"+sha(key.encode())+".npz"
        ensure(v["name"]==native and native not in want,"invalid or ambiguous native key")
        want[native]=dict(key=key,bytes=v["bytes"],sha256=v["sha256"])
    return want


def main():
    p=argparse.ArgumentParser();p.add_argument("--request",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True);args=p.parse_args()
    ensure(os.environ.get("GITHUB_ACTIONS")=="true" and
           os.environ.get("GITHUB_REPOSITORY","").lower()=="rogerhu12/math-research-public","public Actions required")
    start=time.monotonic();args.out.mkdir(parents=True,exist_ok=False)
    req=json.loads(args.request.read_bytes())
    for path,h in req["source_sha256"].items():
        ensure(sha(Path(path).read_bytes())==h,"different source "+path)
    m=req["metadata"]
    mdoc=req["native_provider"]
    verified_metadata(m)
    with RangedArchive(m,authenticated=True) as ma:
        with zipfile.ZipFile(ma) as mz:
            raw=member(mz,mdoc["member"],mdoc,1<<24)
        metadata_io=dict(ranges=ma.ranges,bytes=ma.bytes_received,strong_etag=ma.etag)
    provider=json.loads(raw)
    (args.out/"complete-r836-paid-native-provider.json").write_bytes(raw)
    orig=provider["source"]
    ensure(orig==req["science_original"] and orig["artifact_id"]==15296448044 and
           orig["artifact_sha256"]=="d835afa66c108cf383f922a53f9bc896848487fe3376c234dcc941a3971e6ac1" and
           provider["strong_etag"]==req["original_strong_etag"] and provider["new_units"]==14309
           and provider["accepted"]==0 and provider["next"] is None,"different completed physical experiment")
    verified_metadata(orig)
    orig=dict(orig,strong_etag=provider["strong_etag"])
    target=args.out/"selected-native-arrays.zip"
    with RangedArchive(orig,authenticated=True) as arch:
        with zipfile.ZipFile(arch) as z,zipfile.ZipFile(target,"x",compression=zipfile.ZIP_STORED) as out:
            all_names=z.namelist()
            ensure(len(all_names)==len(set(all_names))==provider["member_count"],"original central directory differs")
            docs={}
            for name in ("final.json","units.jsonl"):
                raw=member(z,name,provider["documents"][name],256*2**20);out.writestr(name,raw);docs[name]=raw
            final=json.loads(docs["final.json"]);rows={}
            for line in docs["units.jsonl"].splitlines():
                o=json.loads(line);k=o["key"]
                ensure(o["fingerprint"]==final["fingerprint"] and k not in rows,"different source journal unit")
                rows[k]=o["data"]
            ensure(len(rows)==14309 and final["accepted"]==0 and final["next"] is None,"wrong journal or final")
            selected=select_arrays(rows)
            ensure(selected,"no original rows selected")
            for name in sorted(selected,key=lambda k:z.getinfo(k).header_offset):
                data=member(z,name,selected[name],160*2**20)
                out.writestr(name,data)
        transfer=dict(range_requests=arch.ranges,range_bytes=arch.bytes_received,original_etag=arch.etag)
    receipt=dict(**transfer,metadata=metadata_io,metadata_artifact=m["artifact_id"],
                 verified_complete_original_provider_sha256=mdoc["sha256"],
                 original_archive_sha256=orig["artifact_sha256"],original_array_members=selected,
                 original_units=14309,old_log_reads=0,new_scientific_evaluations=0,
                 local_file_is_selected_archive=True,administrative_seconds=time.monotonic()-start)
    write(args.out/"selected-original-arrays-receipt.json",receipt)
    print("R836_SIGNED_NATIVE_SELECTION",len(selected),transfer,metadata_io,receipt["administrative_seconds"])


if __name__=="__main__":main()
