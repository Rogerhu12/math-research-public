#!/usr/bin/env python3
"""Restore literal R1527 source and its retained R1524 dependency; execute no science."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a"),
(here/"original-local-gauss-charge.json",9928,"edd328c7c21bbb1f014b1e3ab964fbcc2ef2e532")]
seen={}
for path,size,sha in packages:
    raw=path.read_bytes()
    assert len(raw)==size
    assert hashlib.sha1(b"blob "+str(size).encode()+b"\0"+raw).hexdigest()==sha
    for name,text in json.loads(raw)["files"].items():
        rel=pathlib.PurePosixPath(name)
        assert not rel.is_absolute() and ".." not in rel.parts
        data=text.encode()
        assert name not in seen or seen[name]==data
        seen[name]=data
for name,data in seen.items():
    target=out/name
    assert not target.exists() or target.read_bytes()==data
for name,data in seen.items():
    target=out/name
    target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    print("R1527_LITERAL",name,len(data),hashlib.sha256(data).hexdigest())
print("R1527_SOURCE_ASSEMBLY",len(packages),len(seen),"scientific_executions",0)
