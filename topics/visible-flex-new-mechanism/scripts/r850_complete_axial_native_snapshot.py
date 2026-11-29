"""Create or consume the complete naturally paid R850 byte snapshot for R850, R852 and R856."""
import argparse
from collections import Counter
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import struct
import time
import zipfile

import completed_artifact_prefetch_20261128 as transport
from r796_fast_verified_reusable_cartesian_archive import CHUNK, PART, OrderedOriginal, sha_file, write
from r760_completed_paid23_prefetch import checked_member

RUN = 46235523976
STAMP = (RUN, 141260572499, "e8ed0b05b6e499642face6c33d8ff060551740b6",
         15301825441, 11097747247, "a9bf3987e2ef713f240b4996ba79d386400feae65ef8510478959bf4b770e2f6")
ID = "ad4eec76e0ea0b275b75dfdc7f540e118720e56178e514326d9d472717710273"
QID = {"dtype":"<f8","sha256":"cc109f74a59a93bfa4540add68325c1b5ce26fe1c151e2535dfed7bcb7d1edd0","shape":[3851]}
NEXT = {"key":[1.0,5,1,2,{"dtype":"<f8","sha256":"63c506b89a4b74d225b51a7080ef420638a0a5e5ad52a4eceb9d709bfa225134","shape":[3536]},"0x1.70984e3ffef3ap-4",{"dtype":"<f8","sha256":"5754e4f61defcaf506b6fd8fa848848b0b5df136edbd771967e2857b5127a3f6","shape":[55]},[3404,3416],False],"kind":"r835_literal_displacement_with_true_old_and_new_material_columns","run":"46235523976-1"}
ROOTS = ("terminal.json","continuation.json","input-identity.json","cost.jsonl",
         "original-parent-costs-and-independent-frontiers.json")
SCHEMA = "R850-complete-original-payloads-v2"
METADATA = {"run_id":46240665372,"job_id":141276495463,"head_sha":"d9c279ee649ebc52336ef2963de05bcc0efaaca0",
            "naturally_completed_at":"2026-11-29T08:02:09Z","expected_conclusion":"success",
            "artifact_id":15301447764,"artifact_bytes":14698776,"artifact_sha256":"9e8dd12f7d174b3ea117165b3f8f63953df279b8f978ea7991a1b5140a617b4b"}
NATIVE_METADATA = ("r850-first-natural/metadata-receipt.json",156605,
                   "1662ed0948986867cfa94b25a50ced98bd6cfb8f15425c3a988137d5c99831c1")
require, plain, digest = transport.require, transport.plain, transport.digest


def source(path):
    parent = json.loads(path.read_bytes())
    spec=parent["original"]
    reconstruction=parent["reconstruction"]
    require(parent["metadata_source"]==METADATA and
            (reconstruction["expected_native_member"],reconstruction["expected_native_member_bytes"],
             reconstruction["expected_native_member_sha256"])==NATIVE_METADATA and
            reconstruction["source_bytes"]==156604 and reconstruction["source_sha256"]==
            "61023f3315bb0800e98fa66d6b51235d839af19bfe71bc4e40005887be6f68cc" and
            reconstruction["native_member_independently_received_at_publication"] is False,
            "Different original metadata publication or independently completed metadata provider.")
    fields = ("run_id","job_id","head_sha","artifact_id","artifact_bytes","artifact_sha256")
    require(tuple(spec["source"][f] for f in fields) == STAMP and
            spec["natural_job_completed_at"] == "2026-11-29T07:42:35Z" and
            spec["scientific_evaluations"] == spec["old_log_requests"] == 0,
            "Different completed R850 metadata source.")
    docs = spec["documents"]
    require(set(ROOTS) <= set(docs) and docs["terminal.json"]["bytes"] == 38730 and
            docs["terminal.json"]["sha256"] == "cfe1b75942ed899bbc09759778cbe05ba8df985cf8d99ac0ba9fad07b4873868",
            "Incomplete original R850 root metadata.")
    tag = spec["strong_etag"]
    require(isinstance(tag,str) and len(tag)>2 and tag[0]==tag[-1]=='"', "Missing strong ETag.")
    return dict(spec["source"], naturally_completed_at=spec["natural_job_completed_at"],
                strong_etag=tag, archive_members=spec["archive_members"],
                uncompressed_bytes=spec["uncompressed_bytes"], ordered_names_sha256=spec["complete_original_member_index_sha256"],
                full_member_index=spec["native_full_index_file"], native_documents=docs,
                native_member_sha256={k:docs[k]["sha256"] for k in ROOTS}, input_identity=ID,
                current_q=QID, actual_saved_next=NEXT, original_metadata_file_sha256=sha_file(path))


def check_native(read, files, spec):
    inp, st, end, parents = [json.loads(read(n)) for n in
        ("input-identity.json","continuation.json","terminal.json","original-parent-costs-and-independent-frontiers.json")]
    require(digest(plain(inp).encode()) == ID == end["input_identity"] == st["identity"] and
            end["run"] == NEXT["run"] and plain(end["next"]) == plain(NEXT) and end["error"] is None and
            end["reason"] == "exact_next_unpaid_at_clock" and end["accepted"] == st["accepted"] == 0 and
            st["index"] == end["phase_index"] == 0 and st["records"] == end["records"] == [] and
            st["current"] == end["current"] and st["current"]["q"] == QID and
            (st["degree"],st["iteration"],st["current"]["phase"]) == (5,0,1) and
            parents == end["parents"] and set(inp["settings"]["receipts"]) == {"meridian","cartesian","angular","speed"},
            "Different original R850 parents, field, allocation or unpaid frontier.")
    require(len(st["q"]) == 3851 and digest(struct.pack("<3851d",*st["q"])) == QID["sha256"],
            "Retained actual position controls differ.")
    events, starts, saves, names = Counter(), Counter(), Counter(), set()
    def named(kind,key):
        return kind+"-"+digest(plain([ID,kind,key]).encode())+".npz"
    for line in io.BytesIO(read("cost.jsonl")):
        row=json.loads(line); event=row["event"]; kind=row["kind"]; events[event]+=1
        if event=="start": starts[kind]+=1
        if event!="saved": continue
        name=named(kind,row["key"]); path="paid/"+name
        require(row["file"]==name and path not in names and path in files and files[path][0]==row["bytes"],
                "Missing, duplicated or falsely associated native paid unit.")
        names.add(path); saves[kind]+=1
    original=end["unit_counts"]
    expected=lambda prefix: Counter({k[len(prefix):]:v for k,v in original.items() if k.startswith(prefix)})
    require(starts==expected("started_") and saves==expected("finished_") and
            names=={n for n in files if n.startswith("paid/")} and
            "paid/"+named(end["next"]["kind"],end["next"]["key"]) not in names and
            sum(saves.values())==96283 and sum(starts.values())==96284 and
            saves["r850_true_all_column_Householder_leaf"]==203 and
            saves[NEXT["kind"]]==27201, "Different original paid columns, active assembly or leaf frontier.")
    return dict(events=dict(events),saved_by_kind=dict(saves),started_by_kind=dict(starts),
                current_q=QID,next=NEXT,leaves=203,accepted=0,
                parent_costs_sha256=files[ROOTS[-1]][1],original_cost_sha256=files["cost.jsonl"][1])


def index_rows(infos):
    return [dict(name=x.filename,bytes=x.file_size,compressed=x.compress_size,CRC32=x.CRC,
                 local_header=x.header_offset,method=x.compress_type) for x in infos]


def verify_index(raw,spec):
    pin=spec["full_member_index"]
    require(len(raw)==pin["bytes"] and digest(raw)==pin["sha256"], "Complete original member inventory differs.")
    index=json.loads(raw)
    names=[i["name"] for i in index]
    require(len(index)==len(set(names))==spec["archive_members"] and
            sum(i["bytes"] for i in index)==spec["uncompressed_bytes"] and
            digest(plain(names).encode())==spec["ordered_names_sha256"],"Different original member order or extent.")
    return index


def compare_official_receipt(raw, path):
    member,size,stamp=NATIVE_METADATA
    require(len(raw)==size and digest(raw)==stamp and raw.endswith(b"\n") and
            digest(raw[:-1])=="61023f3315bb0800e98fa66d6b51235d839af19bfe71bc4e40005887be6f68cc",
            "The original metadata member differs from the complete reconstructed receipt plus its newline.")
    actual=json.loads(raw)
    expected=json.loads(path.read_bytes())["original"]
    require(plain(actual)==plain(expected),"Different full original document, ledger, directory or provider fields.")
    return dict(member=member,bytes=size,sha256=stamp,all_original_fields_equal=True)


def receive_official_receipt(path, staging):
    archive=staging/"metadata-source.zip"
    summary=transport.receive(METADATA,archive)
    with zipfile.ZipFile(archive) as donor:
        matches=[v for v in donor.infolist() if v.filename.rsplit("/",1)[-1]=="metadata-receipt.json"]
        require(len(matches)==1 and matches[0].filename==NATIVE_METADATA[0] and
                matches[0].file_size==NATIVE_METADATA[1],"Missing or ambiguous original metadata receipt.")
        raw=donor.read(matches[0])
    result=compare_official_receipt(raw,path)
    (staging/"original-metadata-receipt.json").write_bytes(raw)
    write(staging/"metadata-zip-transport.json",summary)
    result["full_zip_sha256"]=summary["full_zip_sha256"]
    result["transport_receipt_sha256"]=sha_file(staging/"metadata-zip-transport.json")
    archive.unlink()
    return result


def prepare(spec, destination, publication):
    start=time.monotonic()
    official=transport.verified_metadata(spec)
    tmp=destination.with_name(destination.name+".receiving")
    require(not destination.exists() and not tmp.exists(),"Snapshot build path occupied.")
    tmp.mkdir(parents=True)
    metadata=receive_official_receipt(publication,tmp)
    capacity=transport.space(tmp,spec["uncompressed_bytes"]+128*2**20)
    parts=[];layout=[];locations={};writer=None;size=0;whole=None
    def finish():
        nonlocal writer
        if writer is not None:
            writer.close()
            parts.append([f"part-{len(parts):03}.bin",size,whole.hexdigest()])
            writer=None
    try:
        with OrderedOriginal(spec) as reader, zipfile.ZipFile(reader) as archive:
            infos=archive.infolist()
            for item in infos: checked_member(item)
            raw=plain(index_rows(infos)).encode()
            verify_index(raw,spec)
            (tmp/"original-member-inventory.json").write_bytes(raw)
            reader.ordered()
            for item in sorted(infos,key=lambda i:i.header_offset):
                if item.is_dir():
                    require(item.file_size==0,"Nonempty directory entry.")
                    continue
                if writer is None or (size and size+item.file_size>PART):
                    finish();size=0;whole=hashlib.sha256()
                    writer=(tmp/f"part-{len(parts):03}.bin").open("xb")
                offset=size;h=hashlib.sha256()
                with archive.open(item) as src:
                    for block in iter(lambda:src.read(CHUNK),b""):
                        h.update(block);whole.update(block);writer.write(block);size+=len(block)
                count=size-offset;stamp=h.hexdigest();relative=item.filename
                require(count==item.file_size and (relative not in spec["native_documents"] or
                        (count,stamp)==(spec["native_documents"][relative]["bytes"],spec["native_documents"][relative]["sha256"])),
                        "Original member extent, CRC or document SHA differs.")
                row=[relative,count,stamp,len(parts),offset]
                layout.append(row);locations[relative]=row
            transfer=reader.verify()
        finish()
    finally:
        if writer is not None:writer.close()
    def native(name):
        _,count,_,part,offset=locations[name]
        require(count<=512*2**20,"Unexpected metadata extent.")
        with (tmp/parts[part][0]).open("rb") as src:
            src.seek(offset);return src.read(count)
    audit=check_native(native,{k:v[1:3] for k,v in locations.items()},spec)
    write(tmp/"complete-original-layout.json",layout)
    result=dict(schema=SCHEMA,original=spec,official_original=official,official_metadata=metadata,
                source_zip=transfer,archive_members=spec["archive_members"],files=len(layout),
                bytes=sum(row[1] for row in layout),parts=parts,layout_sha256=sha_file(tmp/"complete-original-layout.json"),
                full_index_sha256=sha_file(tmp/"original-member-inventory.json"),native=audit,
                build_run=os.environ["GITHUB_RUN_ID"],build_head=os.environ["GITHUB_SHA"],
                capacity=capacity,administrative_seconds=time.monotonic()-start,science=0,old_log_reads=0)
    write(tmp/"receipt.json",result);tmp.rename(destination)
    transport.emit(dict(complete=True,receipt_sha256=sha_file(destination/"receipt.json"),source_zip=transfer,
                        layout_sha256=result["layout_sha256"],original_metadata=metadata,parts=len(parts),files=result["files"],bytes=result["bytes"],
                        native=audit,science=0,old_log_reads=0))

def restore(spec, pin_file, cache, target, mode, staged, publication):
    start=time.monotonic()
    pin=json.loads(pin_file.read_bytes())
    official=transport.verified_metadata(spec)
    builder=transport.verified_metadata(pin["snapshot_provider"])
    stamp=pin["snapshot_receipt_sha256"]
    require(sha_file(cache/"receipt.json")==stamp,"Different verified cache receipt.")
    report=json.loads((cache/"receipt.json").read_bytes())
    require(report["schema"]==SCHEMA and report["original"]==spec and
            report["build_run"]==str(pin["snapshot_provider"]["run_id"]) and
            report["build_head"]==pin["snapshot_provider"]["head_sha"] and report["science"]==0 and
            report["source_zip"]["bytes"]==STAMP[4] and report["source_zip"]["sha256"]==STAMP[5] and
            report["source_zip"]["strong_etag"]==spec["strong_etag"],"Different original or derived snapshot.")
    original_receipt=(cache/"original-metadata-receipt.json").read_bytes()
    checked=compare_official_receipt(original_receipt,publication)
    meta_transport=(cache/"metadata-zip-transport.json").read_bytes()
    paid_meta=json.loads(meta_transport)
    require(report["official_metadata"]==dict(checked,full_zip_sha256=METADATA["artifact_sha256"],
                transport_receipt_sha256=digest(meta_transport)) and
            paid_meta["full_zip_sha256"]==METADATA["artifact_sha256"] and
            paid_meta["bytes"]==METADATA["artifact_bytes"],
            "Different independently verified metadata archive or its transport receipt.")
    raw=(cache/"original-member-inventory.json").read_bytes()
    index=verify_index(raw,spec)
    require(sha_file(cache/"complete-original-layout.json")==report["layout_sha256"],"Different payload layout.")
    layout=json.loads((cache/"complete-original-layout.json").read_bytes())
    members={r["name"]:r for r in index}
    files={r["name"]:r["bytes"] for r in index if not r["name"].endswith("/")}
    require(set(files)=={r[0] for r in layout} and len(files)==len(layout)==report["files"] and
            sum(files.values())==report["bytes"]==spec["uncompressed_bytes"],"Incomplete snapshot coverage.")
    tmp=target.with_name(target.name+".receiving")
    require(not target.exists() and not tmp.exists(),"R850 snapshot destination already exists.")
    tmp.mkdir(parents=True)
    require(tmp.stat().st_dev==cache.stat().st_dev,"Stage the shared snapshot on the destination volume.")
    capacity=transport.space(tmp,max(x[1] for x in report["parts"])+128*2**20)
    hashes={}
    def dest(name):
        p=PurePosixPath(name)
        require(not p.is_absolute() and ".." not in p.parts and "\\" not in name and
                name.rstrip("/")==p.as_posix(), "Unsafe received native path.")
        return tmp.joinpath(*p.parts)
    for name in members:
        if name.endswith("/"):dest(name).mkdir(parents=True,exist_ok=True)
    j=0
    for k,(part,total,partsha) in enumerate(report["parts"]):
        require(part==f"part-{k:03}.bin","Different snapshot payload order.")
        source_part=cache/part;h=hashlib.sha256();size=0
        with source_part.open("rb") as src:
            while j<len(layout) and layout[j][3]==k:
                name,count,expected,_,offset=layout[j]
                require(j==0 or members[name]["local_header"]>members[layout[j-1][0]]["local_header"],
                        "Out-of-order original member.")
                require(files[name]==count and size==offset,"Missing or repeated native bytes.")
                output=dest(name);output.parent.mkdir(parents=True,exist_ok=True)
                remain=count;actual=hashlib.sha256()
                with output.open("xb") as fp:
                    while remain:
                        data=src.read(min(CHUNK,remain));require(bool(data),"Truncated native member.")
                        fp.write(data);actual.update(data);h.update(data);remain-=len(data)
                require(actual.hexdigest()==expected,"Different native member SHA.")
                if name in spec["native_documents"]:
                    d=spec["native_documents"][name]
                    require([count,expected]==[d["bytes"],d["sha256"]],"Different native or historical receipt.")
                hashes[name]=[count,expected];size+=count;j+=1
            require(not src.read(1) and h.hexdigest()==partsha and size==total,"Different complete payload.")
        source_part.unlink()
    require(j==len(layout),"Remaining original members are missing.")
    audit=check_native(lambda n:(tmp/n).read_bytes(),hashes,spec)
    require(audit==report["native"],"Different restored native state.")
    inp=json.loads((tmp/"input-identity.json").read_bytes())
    scripts=Path(__file__).resolve().parent
    require(all(Path(name).name==name and sha_file(scripts/name)==s for name,s in inp["sha256"].items()),
            "Different original R850 scientific source.")
    for label,folder in (("meridian","r827-original-r791"),("cartesian","r827-original-r796"),
                         ("angular","r827-original-r805"),("speed","r829-original-r827")):
        require(sha_file(Path(folder)/"completed-provider-receipt.json")==inp["settings"]["receipts"][label],
                "Different staged original ancestor "+label)
    require(staged.is_dir() and (staged/"administrative-input").is_dir(), "Missing current prior-donor transport receipt.")
    details=dict(original_provider=official,snapshot_provider=builder,original_source_zip_at_single_shared_build=STAMP[5],
                 original_archive_bytes=STAMP[4],actual_verified_files=len(hashes),verified_material_bytes=report["bytes"],
                 new_source_zip_passes=0,payloads_verified=len(report["parts"]),snapshot_receipt_sha256=stamp,
                 ordinary_cost=hashes["cost.jsonl"],official_metadata=report["official_metadata"],original_input=ID,original_q=QID,original_next=NEXT,
                 capacity=capacity,administrative_seconds=time.monotonic()-start,scientific_evaluations=0,old_log_reads=0)
    if mode=="resume":
        snapshot=tmp/"previous-natural"/str(RUN)
        snapshot.mkdir(parents=True,exist_ok=False)
        for n in ROOTS:shutil.copyfile(tmp/n,snapshot/n)
        shutil.copytree(staged,snapshot/"new-ancestor-administration")
        (snapshot/"full-original-inventory.json").write_bytes(raw)
        (snapshot/"original-metadata-receipt.json").write_bytes(original_receipt)
        (snapshot/"metadata-zip-transport.json").write_bytes(meta_transport)
        write(snapshot/"all-original-member-hashes.json",hashes)
        write(snapshot/"restored-checkpoint-receipt.json",details)
    else:
        for name in ("member-inventory.json","staged-member-sha256.json","completed-provider-receipt.json"):
            require(name not in members and not (tmp/name).exists(),"Reserved original donor interface occupied.")
        write(tmp/"member-inventory.json",[[r["name"],r["bytes"],r["compressed"],r["CRC32"]] for r in index])
        write(tmp/"staged-member-sha256.json",hashes)
        write(tmp/"completed-provider-receipt.json",spec)
        saved=staged/"administrative-input"/("r850-"+os.environ["GITHUB_RUN_ID"]+"-"+os.environ["GITHUB_RUN_ATTEMPT"]+".json")
        require(not saved.exists(),"Ambiguous new transport receipt.")
        write(saved,details)
        (saved.parent/("r850-metadata-"+str(METADATA["run_id"])+".json")).write_bytes(original_receipt)
        (saved.parent/("r850-metadata-"+str(METADATA["run_id"])+"-transport.json")).write_bytes(meta_transport)
    tmp.rename(target)
    transport.emit(details)


def main():
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY","").lower()==transport.REPO.lower(),
            "The native transport is executed on public Actions.")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("prepare","resume","donor"))
    p.add_argument("--original",required=True,type=Path)
    p.add_argument("--cache",required=True,type=Path)
    p.add_argument("--snapshot-pin",type=Path)
    p.add_argument("--target",type=Path)
    p.add_argument("--ancestor-state",type=Path)
    a=p.parse_args();spec=source(a.original)
    if a.mode=="prepare":
        prepare(spec,a.cache,a.original)
        return
    require(a.snapshot_pin and a.target and a.ancestor_state,"Original and derived sources must both be bound.")
    restore(spec,a.snapshot_pin,a.cache,a.target,a.mode,a.ancestor_state,a.original)


if __name__=="__main__":
    main()
