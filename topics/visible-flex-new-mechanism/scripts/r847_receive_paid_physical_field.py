"""Transport two actual R836 predecessor material tables and their exact signed cap operands."""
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


def main():
    import io
    import numpy as np
    def token(*values):
        h=hashlib.sha256()
        for v in values:
            arr=np.ascontiguousarray(v,dtype='<f8')
            h.update(repr(arr.shape).encode());h.update(arr.tobytes())
        return h.hexdigest()
    p=argparse.ArgumentParser()
    p.add_argument("--request",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    ensure(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY","").lower()=="rogerhu12/math-research-public","public Actions required")
    start=time.monotonic();req=json.loads(a.request.read_bytes());a.out.mkdir(parents=True,exist_ok=False)
    for k,v in req["source_sha256"].items():ensure(sha(Path(k).read_bytes())==v,"source binding changed: "+k)
    meta=json.loads(Path(req["completed_provider"]).read_bytes())
    # Use the original provider document once more, as an independently bound member of the complete receipt.
    mpin=req["metadata"];doc=req["native_provider"];verified_metadata(mpin)
    with RangedArchive(mpin,authenticated=True) as ar:
        with zipfile.ZipFile(ar) as z:raw=member(z,doc["member"],doc,1<<20)
        metaio=dict(ranges=ar.ranges,bytes=ar.bytes_received)
    provider=json.loads(raw)
    loc=meta["metadata_source"]
    ensure(provider==meta["original"] and loc["complete_zip_and_all_original_members_verified"] and
           (doc["member"],doc["bytes"],doc["sha256"])==(loc["native_provider_member"],
           loc["native_provider_bytes"],loc["native_provider_sha256"]),"changed public complete provider")
    (a.out/"source-provider.json").write_bytes(raw)
    spec=dict(provider["source"],strong_etag=provider["strong_etag"])
    ensure(spec["artifact_id"]==15296448044 and spec["artifact_sha256"]=="d835afa66c108cf383f922a53f9bc896848487fe3376c234dcc941a3971e6ac1"
           and spec["strong_etag"]==req["strong_etag"] and provider["new_units"]==14309 and
           provider["next"] is None and provider["accepted"]==0,"different R836 experiment")
    verified_metadata(spec);chosen={};sources={}
    with RangedArchive(spec,authenticated=True) as ar:
        with zipfile.ZipFile(ar) as z:
            names=z.namelist();ensure(len(names)==len(set(names))==16489,"source member inventory count")
            docs=provider["documents"]
            for n in ("final.json","units.jsonl","original-r825/units.jsonl","original-r825/final.json"):
                b=member(z,n,docs[n],128<<20);out=a.out/n;out.parent.mkdir(exist_ok=True);out.write_bytes(b)
            final=json.loads((a.out/"final.json").read_bytes());ensure(final["fingerprint"]==provider["identity"] and
                final["last_accepted"] is None and final["kind"]=="terminal" and final["accepted"]==0,"wrong terminal")
            led={}
            for j,n in enumerate(("units.jsonl","original-r825/units.jsonl")):
                q={}
                for line in (a.out/n).read_bytes().splitlines():
                    it=json.loads(line);k=it["key"];ensure(k not in q,"duplicate native key")
                    if j==0:ensure(it["fingerprint"]==final["fingerprint"],"different recovered science identity")
                    q[k]=it["data"]
                ensure(len(q)==(14309,7996)[j],"different native units");led[n]=q
            rows=led["units.jsonl"]
            def take(key,label):
                rec=rows[key];name=rec["name"];ensure(rec["kind"]=="npz" and name=="a_"+sha(key.encode())+".npz","invalid source key")
                buf=member(z,name,rec,510<<20);(a.out/(label+".npz")).write_bytes(buf)
                chosen[label]=dict(original_key=key,**rec)
                return buf
            base="r836_s1_d5_l0_0x1.0000000000000p+0_same_material_transfer_"
            pair_r=[]
            for label in ("work","independent"):
                buf=take(base+label,"transfer-"+label)
                with np.load(io.BytesIO(buf),allow_pickle=False) as n:
                    r,phi=n["r"],n["phi"];digest=token(r,phi)
                    ensure(n["old"].shape==(6,len(r),len(phi),3),"expected all six original material rows")
                    pair_r.append(r[[0,-1]].tolist())
                hits=[k for k in rows if k.startswith("r836_one_original_field_and_true_increment_5_") and k.endswith("_"+digest)]
                ensure(len(hits)==1,"not a unique original material carrier")
                take(hits[0],"material-"+label)
            ensure(pair_r[0]==pair_r[1],"different physical boundaries")
            from fractions import Fraction
            merged={**led["original-r825/units.jsonl"],**rows}
            for i,side in enumerate((-1,1)):
                prefix=f"r825_signed_native_s{side}_r"
                radius=(Fraction(15,44) if side==-1 else Fraction(1))*(Fraction(11,50)-side*Fraction(1,512*32))
                ensure(float(radius)==pair_r[0][i],"wrong physical R836 stage-1 cut")
                hits=[prefix+str(radius)];record=merged[hits[0]]
                ensure(set(record["modes"])=={"2","3"},"missing actual cap strain wave")
                sources[str(side)]=dict(key=hits[0],data=record)
        sciio=dict(ranges=ar.ranges,bytes=ar.bytes_received,etag=ar.etag)
    # Fetch the one authenticated historical master directly from the original R792 ZIP.
    # The official archive digest, strong ETag, literal ZIP member bytes and native receipt
    # are independently bound. This selective read does not claim a fresh whole-ZIP hash.
    master=req["master"];ms=req["master_provider"];verified_metadata(ms)
    with RangedArchive(ms,authenticated=True) as ar:
        with zipfile.ZipFile(ar) as z:
            b=member(z,master["member"],master,2<<20)
        masterio=dict(ranges=ar.ranges,bytes=ar.bytes_received,etag=ar.etag)
    (a.out/"original-r792-master.npz").write_bytes(b)
    write(a.out/"native-rims.json",sources)
    elapsed=time.monotonic()-start
    write(a.out/"receipt.json",dict(original=spec,source_io=sciio,metadata=mpin,metadata_io=metaio,
          source_files=chosen,source_cost_documents=provider["documents"],source_stage_initials=provider["source_stage_initials"],
          donor_height_state="R836 stage0 lambda1 initial (zero acceptances), stored stage1 old geometric traces",
          inherited_836_unit_count=14309,inherited_825_unit_count=7996,former962_included_in_7996=True,
          old_log_reads=0,new_science=0,master=master,master_provider=ms,master_io=masterio,fresh_complete_archive_hash=False,seconds=elapsed))
    print("R847_ORIGINALS",json.dumps(dict(chosen=chosen,metadata_io=metaio,source_io=sciio,seconds=elapsed)))


if __name__=="__main__":main()
