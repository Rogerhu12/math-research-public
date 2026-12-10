#!/usr/bin/env python3
"""Copy the two original R1529 directed certificates and their parent, without executing them."""
import hashlib,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent;out=pathlib.Path(sys.argv[1]).resolve()
packages=[
(here.parent/"r1524"/"root-and-marks-original.json",9551,"3cfc8486532e14e269a2ab4260d34d2a52c8ef6a",None),
(here/"eighth-start-original.json",7614,"5540163c4bd3af79d42ad8c06460b4aba4cce0c0",["quarter_screw_eighth_start.py"]),
(here/"focal-original.json",5078,"a62250c952ebc4316b803f7e66b2f28aa8dd2022",None)]
files={}
for path,size,sha,selected in packages:
    raw=path.read_bytes()
    assert len(raw)==size
    assert hashlib.sha1(b"blob "+str(size).encode()+b"\0"+raw).hexdigest()==sha
    obj=json.loads(raw)["files"]
    names=obj.keys() if selected is None else selected
    for name in names:
        rel=pathlib.PurePosixPath(name)
        assert not rel.is_absolute() and ".." not in rel.parts
        data=obj[name].encode()
        assert name not in files or files[name]==data
        files[name]=data
for name,data in files.items():
    p=out/name;assert not p.exists() or p.read_bytes()==data
for name,data in files.items():
    p=out/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    print("R1529_LITERAL",name,len(data),hashlib.sha256(data).hexdigest())
print("R1529_CERTIFICATE_ASSEMBLY",len(packages),len(files),"scientific_executions",0)
