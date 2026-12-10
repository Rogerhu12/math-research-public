#!/usr/bin/env python3
"""Restore the literal all-pair certificate and its already registered root source; no science."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent;out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a"),
(here/"uniform-pair-original.json",10373,"35b3e6b0eb2179dbd70712f803e9826c23b82553")]
files={}
for path,size,sha in packages:
    raw=path.read_bytes()
    assert len(raw)==size and hashlib.sha1(b"blob "+str(size).encode()+b"\0"+raw).hexdigest()==sha
    for name,body in json.loads(raw)["files"].items():
        rel=pathlib.PurePosixPath(name);assert not rel.is_absolute() and ".." not in rel.parts
        data=body.encode();assert name not in files or files[name]==data
        files[name]=data
for name,data in files.items():
    p=out/name;assert not p.exists() or p.read_bytes()==data
for name,data in files.items():
    p=out/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    print("R1530_LITERAL",name,len(data),hashlib.sha256(data).hexdigest())
print("R1530_CERTIFICATE_ASSEMBLY",len(packages),len(files),"scientific_executions",0)
