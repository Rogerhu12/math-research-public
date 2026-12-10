"""Verify exact legacy source aliases or export all original regular source files.
This administrative reader performs no mathematical calculation.
"""
import argparse,hashlib,json,pathlib
p=argparse.ArgumentParser()
p.add_argument("--topic",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1])
p.add_argument("--materialize",type=pathlib.Path)
args=p.parse_args()
topic=args.topic.resolve()
manifest=json.loads((topic/"notes/2026-12-10-exact-source-aliases.json").read_text())
assert manifest["format"]=="larger-exact-source-aliases-v1"
total=0
for group in manifest["groups"]:
    source=(topic/group["canonical"])
    assert source.is_file() and not source.is_symlink()
    data=source.read_bytes()
    assert len(data)==group["bytes"]<100000
    assert hashlib.sha256(data).hexdigest()==group["sha256"]
    assert hashlib.sha1(("blob "+str(len(data))+"\0").encode()+data).hexdigest()==group["git_blob_sha"]
    for name in [group["canonical"]]+group["aliases"]:
        path=topic/name
        assert path.resolve().is_relative_to(topic)
        assert path.read_bytes()==data
        if args.materialize:
            out=args.materialize/name
            out.parent.mkdir(parents=True,exist_ok=True)
            assert not out.is_symlink()
            out.write_bytes(data)
        total+=1
print("EXACT_SOURCE_PATHS_VERIFIED",total)
