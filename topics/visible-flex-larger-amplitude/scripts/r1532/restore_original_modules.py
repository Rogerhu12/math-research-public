#!/usr/bin/env python3
"""Copy the original exact core-tube certificate and all literal proof dependencies; no science."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent;out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a"),
(here.parent/"r1530"/"uniform-pair-original.json",10373,"35b3e6b0eb2179dbd70712f803e9826c23b82553"),
(here/"core-tube-original.json",9476,"43a0970549b0121570b7f1d2c20ed0463c971374"),
(here/"thin-persistence-original.json",4189,"89e8a551b2e609be1ef4ee92030a72a78f14df41")]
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
    print("R1532_LITERAL",name,len(data),hashlib.sha256(data).hexdigest())
print("R1532_CERTIFICATE_ASSEMBLY",len(packages),len(files),"scientific_executions",0)
