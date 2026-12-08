#!/usr/bin/env python3
"""Reconstruct the exact 25-source common-metric job in a private directory."""
import argparse
import base64
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import urllib.request

def validate(data, identity, size):
    oid = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    if oid != identity or len(data) != size:
        raise ValueError(f"source mismatch {identity}: {oid}, {len(data)} bytes")
    return data

def github(url, token=False):
    head = {"User-Agent": "weak-latitude-cold", "Accept": "application/vnd.github+json"}
    value = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and value:
        head["Authorization"] = "Bearer " + value
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=90) as response:
        return response.read()

def object_bytes(source, oid, size, path=None):
    if path is not None:
        key = source["commit"] + ":" + path
    else:
        key = oid
    p = subprocess.run(["git","cat-file","blob",key], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if p.returncode == 0:
        return validate(p.stdout,oid,size)
    repo = source["repository"]
    if path is not None:
        data = github(f"https://raw.githubusercontent.com/{repo}/{source['commit']}/{path}")
    else:
        reply = json.loads(github(f"https://api.github.com/repos/{repo}/git/blobs/{oid}", token=True))
        if reply["sha"] != oid or reply["encoding"] != "base64":
            raise ValueError("bad source object metadata")
        data = base64.b64decode(reply["content"])
    return validate(data,oid,size)

def prepare(source, root):
    import posixpath
    selected = {name:(oid,n) for name,oid,n in source["files"]}
    if len(selected)!=25:
        raise ValueError("incorrect dependency count")
    text = {}
    for oid, size, names in source["bundles"]:
        bundle = json.loads(object_bytes(source,oid,size))["files"]
        for name in names:
            if name not in selected:
                raise ValueError("unexpected packaged name")
            text[name]=bundle[name].encode("utf-8")
    for name,oid,size in source["overrides"]:
        text[name]=object_bytes(source,oid,size)
    work = root/"reverse_6b811939"/"circle_front"
    work.mkdir(parents=True)
    for name,(oid,size) in selected.items():
        if name!="../r389_receiver_core.js" and PurePosixPath(name).name!=name:
            raise ValueError("unexpected dependency path")
        if name not in text:
            path=posixpath.normpath(source["prefix"]+"/"+name)
            text[name]=object_bytes(source,oid,size,path)
        (work/name).write_bytes(validate(text[name],oid,size))
    print("verified all 25 physical model sources",file=sys.stderr,flush=True)
    return work

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare-only",action="store_true")
    parser.add_argument("--inputs",type=Path,default=Path(__file__).with_name("weak_latitude_inputs.json"))
    args=parser.parse_args()
    data=json.loads(args.inputs.read_bytes())
    with tempfile.TemporaryDirectory(prefix="weak-latitude-") as tmp:
        work=prepare(data,Path(tmp))
        if args.prepare_only:
            return
        # Heap capacity affects memory management only; the JS entry and all budgets are unchanged.
        env=os.environ.copy()
        env.setdefault("NODE_OPTIONS","--max-old-space-size=4608")
        p=subprocess.run(["node",*data["entry"]],cwd=work,env=env,stdout=subprocess.PIPE,check=True)
        rows=json.loads(p.stdout)
        if not isinstance(rows,list) or len(rows)!=2:
            raise ValueError("missing original stage")
        for row,expected in zip(rows,(14,12)):
            if row["attempts"]!=expected or not 0<=row["accepted"]<=expected:
                raise ValueError("incomplete iteration budget")
            if {"first","last","fine","accepted","attempts"}!=set(row):
                raise ValueError("unexpected receipt fields")
            if not all(math.isfinite(row["fine"][k]) for k in ("G","C","Dbar","CD","maxE","maxF")):
                raise ValueError("non-finite whole-world return")
        print("original stdout bytes=%d sha256=%s"%(len(p.stdout),hashlib.sha256(p.stdout).hexdigest()),file=sys.stderr)
        sys.stdout.buffer.write(p.stdout)

if __name__=="__main__":
    main()
