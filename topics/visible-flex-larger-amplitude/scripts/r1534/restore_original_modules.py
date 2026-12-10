#!/usr/bin/env python3
"""Restore literal closed-geometry sources; no scientific execution."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent;out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a"),
(here.parent/"r1530"/"uniform-pair-original.json",10373,"35b3e6b0eb2179dbd70712f803e9826c23b82553"),
(here/"radial-completion-original.json",9990,"2f5a872c79a954910140f8e2569702f8cdb1cdab"),
(here.parent/"r1537"/"three-sixteenths-axis-original.json",2191,"af3f326d6befd4ebd37d76f18aa1e0cb93a16992"),
(here.parent/"r1530"/"interval-audit-original.json",11244,"9ca9ebac20795fd63ee0f042a8f5b3589b5b5283"),
(here/"explicit-caps-original.json",3974,"7b9aedda2b0f6e686ca4a07e7ffaf250cde4b18b")]
files={}
def check(raw,size,sha):
    assert len(raw)==size and hashlib.sha1(b"blob "+str(size).encode()+b"\0"+raw).hexdigest()==sha
for path,size,sha in packages:
    raw=path.read_bytes();check(raw,size,sha)
    for name,body in json.loads(raw)["files"].items():
        rel=pathlib.PurePosixPath(name);assert not rel.is_absolute() and ".." not in rel.parts
        data=body.encode();assert name not in files or files[name]==data
        files[name]=data
for name,size,sha in [
("quarter_screw_c_wall.js",3605,"c99e6b48ce18984021224de174c8e557d81aab1f"),
("topology-compression-original.md",9601,"5657c44dbab6bf7910c97fd4b0bd5491eb90a52a")]:
    raw=(here/name).read_bytes();check(raw,size,sha);files[name]=raw
for name,data in files.items():
    p=out/name;assert not p.exists() or p.read_bytes()==data
for name,data in files.items():
    p=out/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    print("R1534_LITERAL",name,len(data),hashlib.sha256(data).hexdigest())
print("R1534_SOURCE_CLOSURE",len(files),"scientific_executions",0)
