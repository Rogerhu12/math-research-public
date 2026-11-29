"""R836 administrative restore of the naturally completed R825 source. No model import."""
import argparse,hashlib,json,os,shutil,stat,time,zipfile
from pathlib import Path,PurePosixPath

from completed_artifact_prefetch_20261128 import require,receive,plain


def digest(x):return hashlib.sha256(x).hexdigest()


def stream_entry(z,entry,out):
    target=out/entry.filename
    if entry.is_dir():
        target.mkdir(parents=True,exist_ok=True)
        return dict(bytes=0,crc32=entry.CRC,directory=True)
    target.parent.mkdir(parents=True,exist_ok=True)
    h=hashlib.sha256();n=0
    with z.open(entry) as source,target.open("xb") as f:
        while True:
            block=source.read(1024*1024)
            if not block:break
            n+=len(block);h.update(block);f.write(block)
    require(n==entry.file_size,"different expanded native size")
    return dict(bytes=n,crc32=entry.CRC,sha256=h.hexdigest())


def main():
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY","").lower()=="rogerhu12/math-research-public",
            "only the public destination is authorized")
    p=argparse.ArgumentParser();p.add_argument("--request",type=Path,required=True)
    args=p.parse_args();rq=json.loads(args.request.read_bytes())
    pin=json.loads(Path(rq["completed_parent_provider"]).read_bytes())["original"]
    selected=rq["selected_parent"]
    spec=dict(pin["source"],strong_etag=pin["strong_etag"])
    start=time.monotonic()
    out=Path(rq["common_parameters"]["source_dir"])/"r825"
    require(not out.exists(),"a prior native receiver destination exists")
    out.mkdir(parents=True)
    tmp=Path(os.environ["RUNNER_TEMP"])/"r836-parent.zip"
    rec=receive(spec,tmp);inventory={}
    with zipfile.ZipFile(tmp) as z:
        for entry in z.infolist():
            n=entry.filename;parts=PurePosixPath(n)
            require(n not in inventory and not parts.is_absolute() and ".." not in parts.parts and "\\" not in n
                    and "\x00" not in n and stat.S_IFMT(entry.external_attr>>16) in (0,stat.S_IFREG,stat.S_IFDIR),
                    "unexpected source ZIP path")
            inventory[n]=stream_entry(z,entry,out)
    archive_bytes=tmp.stat().st_size;tmp.unlink()
    require(rec["strong_etag"]==pin["strong_etag"] and digest(plain(inventory).encode())==pin["inventory_sha256"],
            "different complete marked R825 archive inventory or strong ETag")
    prior=(out/"first-failed-962"/"units.jsonl").read_bytes()
    require(len(prior)==pin["original_962_literal_bytes"] and digest(prior)==pin["original_962_literal_sha256"]
            and len(prior.splitlines())==962,"wrong first natural failure")
    with (out/"units.jsonl").open("rb") as full:
        require(full.read(len(prior))==prior,"first 962 paid literal rows did not survive")
    require(selected==pin["selected_parent"],"the requested parent differs from the authenticated fixed-target initial selection")
    require(len(inventory)==pin["member_count"] and sum(z["bytes"] for z in inventory.values())==pin["uncompressed_bytes"],
            "different full native parent archive")
    for name in ("final.json","units.jsonl"):
        spec=pin["documents"][name];a=inventory[name]
        require((a["bytes"],a["sha256"])==(spec["bytes"],spec["sha256"]),"different native parent "+name)
    require((out/"final.json").read_bytes()==Path(rq["registered_native_final"]).read_bytes(),
            "completed native endpoint differs from published exact original bytes")
    final=json.loads((out/"final.json").read_bytes());seen={};npy=set();fees=[]
    with (out/"units.jsonl").open("rb") as f:
        for raw in f:
            o=json.loads(raw);k=o["key"];d=o["data"];v=o["seconds"]
            require(o["fingerprint"]==pin["identity"] and k not in seen and v>=0,"different or duplicated source unit")
            seen[k]=d;fees.append(v)
            if isinstance(d,dict) and d.get("kind")=="npz":
                n="a_"+digest(k.encode())+".npz"
                require(d["name"]==n and n not in npy and (inventory[n]["bytes"],inventory[n]["sha256"])==(d["bytes"],d["sha256"]),
                        "different physical original array")
                npy.add(n)
    fee=sum(fees)
    require(len(seen)==final["retained_units"] and final["identity"]==pin["identity"] and
            abs(fee-final["exclusive_science_seconds"])<1e-9,"different original scientific ledger")
    require(all(k in seen for k in (selected["position"],selected["pair"])),"missing selected parent")
    for k in (selected["position"],selected["pair"]):
        require(seen[k]["kind"]=="npz" and seen[k]==selected["position_member" if k==selected["position"] else "pair_member"],
                "selected real physical object differs from its original receipt")
    acc=selected["accepted_key"]
    if acc is not None:
        import struct
        require(acc in seen and digest(b"".join(struct.pack("<d",v) for v in seen[acc]["x"]))==selected["x_f64le"],
                "different actually accepted parameters")
    # The full historical parent source and all fees remain available in the new artifact;
    # only the small administrative metadata are copied. Native files are hard-linked below.
    checkpoint=Path(os.environ["RUNNER_TEMP"])/"r836-paid";checkpoint.mkdir(exist_ok=True)
    evidence=checkpoint/"original-r825";evidence.mkdir(exist_ok=False)
    for n,v in inventory.items():
        if v.get("directory") or n in npy:continue
        dest=evidence/n;dest.parent.mkdir(parents=True,exist_ok=True);os.link(out/n,dest)
    for n in npy:os.link(out/n,checkpoint/n)
    stamp=dict(source=rec,selected=selected,units=len(seen),unique_native_arrays=len(npy),
               all_native_files=len(inventory),source_archive_bytes=archive_bytes,source_scientific_seconds=fee,
               old_log_reads=0,new_scientific_evaluations=0,administrative_seconds=time.monotonic()-start)
    (evidence/"all-source-member-identities.json").write_text(plain(inventory)+"\n")
    (evidence/"source-transport.json").write_text(plain(stamp)+"\n")
    print("R836_R825_TRANSFER",plain(stamp),flush=True)


if __name__=="__main__":main()
