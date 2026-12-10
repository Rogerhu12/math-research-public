#!/usr/bin/env python3
"""Restore original all-pair and corrected endpoint audit sources; copy only, no science."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent;out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a"),
(here/"uniform-pair-original.json",10373,"35b3e6b0eb2179dbd70712f803e9826c23b82553"),
(here.parent/"r1534"/"radial-completion-original.json",9990,"2f5a872c79a954910140f8e2569702f8cdb1cdab"),
(here.parent/"r1537"/"three-sixteenths-axis-original.json",2191,"af3f326d6befd4ebd37d76f18aa1e0cb93a16992"),
(here/"interval-audit-original.json",11244,"9ca9ebac20795fd63ee0f042a8f5b3589b5b5283")]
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
