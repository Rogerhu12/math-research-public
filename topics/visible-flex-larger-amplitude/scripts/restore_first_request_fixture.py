"""Restore the completed 2026-11-12 first-request fixture without a scientific run."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import zlib

TOPIC = "topics/visible-flex-larger-amplitude/"
PACKET = "notes/2026-11-12-strong-actual-q105-sameH-tail-audit-exactraw-r1-response_0001.json.gz"
CONFIG = "notes/2026-11-12-strong-actual-q105-freeq4-m24-tol7-disk-r2-config.json"
WRITER = "computations/strong_actual_recorded_tail_port.py"
CHECK = "computations/strong_physical_merit_first_request_check.py"
TARGET = "notes/2026-11-12-strong-physical-merit-first-request-r1-tail-fixture_0001.json.gz"
PACKET_SHA = "92989c9bbeb8514c4dd3e395a6b0527c850028727d8f9e9d17090914f2b6a186"
CONFIG_SHA = "b91d89d6197f8c7fb586738db272f2395186be52829a121b6f2d4c0aab4ecc03"
WRITER_SHA = "7fc687bd4608f5656140dc19abebccfb66074684c46651513efe68818ec311f0"
CHECK_SHA = "1edd731cfb9aec8a9320bb3eabe81d9c66c416f598cdaf4dab9ea2fd9daf5147"
TARGET_SHA = "ac10e7b56340d2e918721a8590851b0a97c3bca597e57d21bb5aedbc71397c0d"

def identity(raw):
    return dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),
        blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest())

def restore(repo, ref):
    inputs={}
    def source(name, sha):
        literal=subprocess.check_output(["git","-C",str(repo),"show",ref+":"+TOPIC+name])
        info=identity(literal)
        if info["sha256"]!=sha:raise ValueError("Historical input differs: "+name)
        inputs[name]=info
        return literal
    prim=json.loads(gzip.decompress(source(PACKET,PACKET_SHA)))
    config=json.loads(source(CONFIG,CONFIG_SHA))
    source(WRITER,WRITER_SHA)
    source(CHECK,CHECK_SHA)
    assert prim["request"]["audit"] and prim["request"]["jacobian"]
    assert prim["response"]["converged"] and prim["response"]["audit"] is not None
    height=list(map(float,prim["request"]["height"]))
    record=dict(request=dict(height=height,jacobian=True,audit=False),
        response=prim["response"],config=config,source_sha256=prim["source_sha256"],
        exact_audited_tail_io_adapter=dict(kind="saved-exact-audited-H",
            origin=dict(packet=PACKET,sha256=PACKET_SHA),wrapper_sha256=WRITER_SHA,
            new_Node_request=False,live_request_increment=0,reused_already_audited_packet=True,
            source_packet_sha=PACKET_SHA,audit_recomputed_in_this_request=False))
    plain=(json.dumps(record,separators=(",",":"))+"\n").encode()
    compressor=zlib.compressobj(9,zlib.DEFLATED,-15)
    body=compressor.compress(plain)+compressor.flush()
    trailer=struct.pack("<II",zlib.crc32(plain),len(plain)&0xffffffff)
    for os_code in (3,255):
        result=bytes.fromhex("1f8b08000000000002")+bytes([os_code])+body+trailer
        report=identity(result)
        if report["bytes"]==302113 and report["sha256"]==TARGET_SHA:
            return result,dict(ref=ref,inputs=inputs,raw_json_sha256=hashlib.sha256(plain).hexdigest(),
                historical_gzip_os_code=os_code,generated=report)
    raise ValueError("Historical gzip bytes differ; exact recovery not established")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=Path("."))
    parser.add_argument("--ref",required=True)
    parser.add_argument("--dest",type=Path)
    opts=parser.parse_args()
    raw,report=restore(opts.repo,opts.ref)
    if opts.dest is not None:
        output=opts.dest/TOPIC/TARGET
        output.parent.mkdir(parents=True,exist_ok=True)
        try:
            with output.open("xb") as f:f.write(raw)
        except FileExistsError:
            if output.read_bytes()!=raw:raise ValueError("Existing destination differs")
    print("EXACT_RECOVERY",json.dumps(report,sort_keys=True))
