"""Recover small, declared coefficient fields of the frozen historical fold run.

During those eight Actions jobs only, the recovery record goes to the executing
job's log. It never enters a numerical receipt, a local run, or a git commit.
"""
import argparse
import ast
import base64
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import struct
import sys
import zlib

RUN="46933018738"
SOURCE="a5632ad25713a7e468e27670ed8d2e791af59671"
REPOSITORY="Rogerhu12/math-research-public"
MARK="Q151_FOLD_STATE_V1 "
LIMIT=20000
LEVELS={"L12x16":(12,16,574),"L24x32":(24,32,2254)}
LABEL=re.compile(r"fold-H150-a(30|45|60|90)-P-F24-(L12x16|L24x32)")
HASH=re.compile(r"[0-9a-f]{64}")
NAME=re.compile(r"(?:seed_[012]|section_[0-9]{3,4})\.npy")
DTYPES={"<f8":"<d",">f8":">d"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def loads_file(path,limit=1000000):
    if path.is_symlink() or not path.is_file() or path.stat().st_size>limit:
        raise ValueError("invalid numerical receipt file")
    raw=path.read_bytes()
    if len(raw)>limit:
        raise ValueError("numerical receipt exceeds its bound")
    return json.loads(raw),sha(raw)


def declared(folder,label):
    """Use only the frozen job's own polar geometry and native or seed rows."""
    matched=LABEL.fullmatch(label)
    if not matched:
        raise ValueError("unknown historical fold job")
    a=int(matched.group(1))
    n,m,ncoef=LEVELS[matched.group(2)]
    seedfile=folder/"seed_from_A.json"
    if not seedfile.exists():
        return {}
    seed,seedhash=loads_file(seedfile)
    mesh=seed.get("mesh",{})
    if (str(seed.get("run_id"))!=RUN or seed.get("source_commit")!=SOURCE or
            seed.get("size")!="H150" or seed.get("branch")!="fixed" or
            seed.get("continuation_direction")!="from_A" or mesh.get("frame")!="polar_caps" or
            mesh.get("n_meridian")!=n or mesh.get("n_angular")!=m or mesh.get("family_order")!=24 or
            mesh.get("gauge_n_angle")!=1024 or mesh.get("control_n_angle")!=1024):
        raise ValueError("seed receipt differs from the frozen physical case")
    expected={}
    def walk(value,prefix):
        if isinstance(value,list):
            for child in value:
                walk(child,prefix)
        elif isinstance(value,dict):
            if {"file","sha256","coefficients"}<=value.keys():
                name=value["file"]
                if (not isinstance(name,str) or not NAME.fullmatch(name) or
                        not name.startswith(prefix) or not isinstance(value["sha256"],str)
                        or not HASH.fullmatch(value["sha256"]) or type(value["coefficients"]) is not int
                        or value["coefficients"]!=ncoef):
                    raise ValueError("invalid coefficient declaration in frozen receipt")
                pair=(value["sha256"],ncoef)
                if name in expected and expected[name]!=pair:
                    raise ValueError("conflicting numerical field declarations")
                expected[name]=pair
            else:
                for child in value.values():
                    walk(child,prefix)
    for row in seed.get("records",[]):
        if row.get("alpha_deg")!=a:
            raise ValueError("seed row azimuth mismatch")
        walk(row,"seed_")
    sectionfile=folder/"sections.json"
    if sectionfile.exists():
        d,_=loads_file(sectionfile)
        if (str(d.get("run"))!=RUN or d.get("source")!=SOURCE or d.get("size")!="H150"
                or d.get("alpha_deg")!=a or d.get("mesh")!=mesh or d.get("seed_sha256")!=seedhash):
            raise ValueError("native sections are not attached to this physical seed")
        for row in d.get("sections",[]):
            if not row.get("native_stationarity_pass") or row.get("energy_and_tangent")!="original_span":
                raise ValueError("unverified native coefficient declaration")
            walk(row,"section_")
    return expected


def validate_npy(raw,count):
    if count not in (574,2254) or not 0<len(raw)<=LIMIT or raw[:6]!=b"\x93NUMPY":
        raise ValueError("coefficient NPY magic, length or size mismatch")
    version=raw[6:8]
    if version==b"\x01\x00":
        at=10
    elif version in (b"\x02\x00",b"\x03\x00"):
        at=12
    else:
        raise ValueError("unsupported numeric NPY version")
    end=at+int.from_bytes(raw[8:at],"little")
    if end<=at or end-at>1024 or end+8*count!=len(raw) or raw[end-1:end]!=b"\n":
        raise ValueError("NPY header length and declared array disagree")
    header=ast.literal_eval(raw[at:end].decode("ascii"))
    if (not isinstance(header,dict) or set(header)!={"descr","fortran_order","shape"} or
            header["descr"] not in DTYPES or type(header["fortran_order"]) is not bool or
            header["shape"]!=(count,) or type(header["shape"][0]) is not int):
        raise ValueError("expected one-dimensional float64 coefficients")
    if not all(math.isfinite(x) for x, in struct.iter_unpack(DTYPES[header["descr"]],raw[end:])):
        raise ValueError("nonfinite coefficient")
    return raw


def read_state(fd,name,expected,count):
    if not NAME.fullmatch(name) or not HASH.fullmatch(expected):
        raise ValueError("invalid coefficient basename or checksum")
    handle=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
    with os.fdopen(handle,"rb") as f:
        info=os.fstat(f.fileno())
        if (not stat.S_ISREG(info.st_mode) or info.st_nlink!=1 or
                info.st_uid!=os.getuid() or not 0<info.st_size<=LIMIT):
            raise ValueError("coefficient is not an ordinary owned small file")
        raw=f.read(LIMIT+1)
    if sha(raw)!=expected:
        raise ValueError("coefficient checksum differs from the numerical receipt")
    return validate_npy(raw,count)


def encoded_line(label,raw,n):
    return MARK+json.dumps(dict(run=RUN,label=label,sha256=sha(raw),coefficients=n,
                     bytes=len(raw),encoding="zlib-base64",
                     data=base64.b64encode(zlib.compress(raw)).decode("ascii")),separators=(",",":"))


def recover_payload(record,expected):
    hs=record.get("sha256")
    if hs not in expected or record.get("encoding")!="zlib-base64":
        raise ValueError("log block is not declared by this case")
    data=record.get("data")
    if not isinstance(data,str) or len(data)>28000:
        raise ValueError("compressed NPY exceeds its bound")
    packed=base64.b64decode(data,validate=True)
    inflater=zlib.decompressobj()
    raw=inflater.decompress(packed,LIMIT+1)
    if (not inflater.eof or inflater.unused_data or inflater.unconsumed_tail or
            not 0<len(raw)<=LIMIT or len(raw)!=record.get("bytes") or sha(raw)!=hs):
        raise ValueError("incomplete coefficient bytes or digest mismatch")
    count=expected[hs]
    if type(record.get("coefficients")) is not int or record["coefficients"]!=count:
        raise ValueError("log and numerical receipt coefficient counts differ")
    return validate_npy(raw,count)


def publish(out,states,label):
    env=os.environ
    if not (env.get("GITHUB_ACTIONS")=="true" and env.get("GITHUB_REPOSITORY")==REPOSITORY
            and env.get("GITHUB_RUN_ID")==RUN and env.get("GITHUB_SHA")==SOURCE
            and env.get("GITHUB_JOB")=="fold" and LABEL.fullmatch(label)):
        return 0
    tmp=Path(env["RUNNER_TEMP"])
    if not tmp.is_absolute() or states!=tmp/"states" or out!=tmp/"output":
        raise ValueError("the frozen checkpoint roots do not match")
    expected=declared(out,label)
    if not expected:
        return 0
    # Query only capability presence; a shell step cannot acquire extra rights.
    native_environment=all(k in env for k in ("ACTIONS_RUNTIME_TOKEN","ACTIONS_RESULTS_URL"))
    fd=os.open(states,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    sent=tmp/("q151-state-backup-"+label+".json")
    recorded=set(json.loads(sent.read_text())) if sent.is_file() else set()
    emitted=0
    try:
        for name,(hs,n) in sorted(expected.items()):
            if hs in recorded:
                continue
            raw=read_state(fd,name,hs,n)
            print(encoded_line(label,raw,n),flush=True)
            recorded.add(hs)
            emitted+=1
        if emitted:
            temp=sent.with_suffix(".tmp")
            temp.write_text(json.dumps(sorted(recorded)))
            temp.replace(sent)
            print(json.dumps(dict(event="verified_fold_state_log_backup",count=emitted,
                      run=RUN,label=label,artifact_runtime_available=native_environment)),flush=True)
    finally:
        os.close(fd)
    return emitted


def decode(lines,receipts,out,label):
    refs=declared(receipts,label)
    if not refs:
        raise ValueError("no verified physical case receipt")
    counts={hs:n for hs,n in refs.values()}
    recovered={}
    for line in lines:
        before,marker,payload=line.partition(MARK)
        if not marker:
            continue
        if before.strip() and not re.fullmatch(r"\s*\d{4}-\d\d-\d\dT[\d:.]+Z\s*",before):
            continue
        if len(payload)>29000:
            raise ValueError("oversized checkpoint log line")
        record=json.loads(payload)
        if record.get("run")!=RUN or record.get("label")!=label:
            continue
        hs=record.get("sha256")
        recovered[hs]=recover_payload(record,counts)
    out.mkdir(parents=True,exist_ok=True)
    fd=os.open(out,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    written=[];missing=[]
    try:
        for name,(hs,n) in sorted(refs.items()):
            raw=recovered.get(hs)
            if raw is None:
                missing.append(name)
                continue
            try:
                handle=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
            except FileExistsError:
                read_state(fd,name,hs,n)
            else:
                with os.fdopen(handle,"wb") as f:
                    f.write(raw)
            written.append(name)
    finally:
        os.close(fd)
    return dict(restored=written,missing=missing,run=RUN,label=label)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--log",type=Path,help="single job text log; uses stdin when omitted")
    p.add_argument("--receipts",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--label",required=True)
    args=p.parse_args()
    if args.log:
        with args.log.open("rt",encoding="utf-8",errors="replace") as stream:
            result=decode(stream,args.receipts,args.out,args.label)
    else:
        result=decode(sys.stdin,args.receipts,args.out,args.label)
    print(json.dumps(result))
    raise SystemExit(2 if result["missing"] else 0)
