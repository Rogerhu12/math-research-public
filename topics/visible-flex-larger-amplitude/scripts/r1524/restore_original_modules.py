#!/usr/bin/env python3
"""Restore the original literal scientific modules; never execute them."""
import hashlib,json,pathlib,sys,tempfile
here=pathlib.Path(__file__).resolve().parent
manifest=json.loads((here/"source-manifest.json").read_text())
target=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(tempfile.mkdtemp(prefix="larger-r1524-original-"))
target.mkdir(parents=True,exist_ok=True)
seen={}
for item in manifest["packages"]:
    raw=(here/item["file"]).read_bytes()
    # Git object header has a literal NUL, constructed independently of escaping.
    actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
    assert len(raw)==item["bytes"] and actual==item["blob"],item["file"]
    obj=json.loads(raw)
    for name,source in obj["files"].items():
        assert pathlib.PurePosixPath(name).name==name and name not in ("",".","..")
        data=source.encode("utf-8")
        if name in seen:
            assert seen[name]==data,("conflicting_original",name)
        else:
            seen[name]=data
            dest=target/name
            if dest.exists():
                assert dest.read_bytes()==data,("changed_destination",str(dest))
            else:
                dest.write_bytes(data)
records=[{"file":name,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()} for name,data in sorted(seen.items())]
(target/"restored-source-identities.json").write_text(json.dumps(records,indent=2)+"\n")
print("R1524_ORIGINAL_SOURCE_MODULES",len(records),"PACKAGES",len(manifest["packages"]),"SCIENTIFIC_EXECUTIONS",0)
