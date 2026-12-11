"""Restore exact Python source literals from a recorded native C++ workflow."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--repository",type=Path,default=Path("."))
    a=p.parse_args()
    s=json.loads(a.manifest.read_text())["source"]
    def git(*args):
        return subprocess.run(["git","-C",str(a.repository),*args],check=True,
                              stdout=subprocess.PIPE).stdout
    rev=s["revision"]+":"+s["workflow"]
    if git("rev-parse",rev).decode().strip()!=s["workflow_blob"]:
        raise ValueError("workflow identity")
    raw=git("show",rev)
    indent=b"          "
    data=b"".join(x[len(indent):] if x.startswith(indent) else x
                  for x in raw.splitlines(keepends=True))
    a.output.mkdir(parents=True,exist_ok=True)
    for f in s["files"]:
        name=f["name"];tag=f["terminator"]
        if Path(name).name!=name:raise ValueError("source name")
        start=('std::ofstream("'+name+'") << R"'+tag+'(').encode()
        stop=(')'+tag+'";').encode()
        if data.count(start)!=1:raise ValueError("source marker "+name)
        i=data.index(start)+len(start);j=data.index(stop,i);b=data[i:j]
        sha=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
        if len(b)!=f["bytes"] or sha!=f["git_sha"]:
            raise ValueError("source identity "+name)
        dst=a.output/name
        if dst.exists():
            if dst.read_bytes()!=b:raise ValueError("different output "+str(dst))
        else:
            with dst.open("xb") as out:out.write(b)
        print(name,len(b),sha,hashlib.sha256(b).hexdigest())
if __name__=="__main__":main()
