#!/usr/bin/env python3
"""Dispatch an exact scientific checkpoint over stdin or by its existing Actions artifact ID."""
import argparse
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

WORKFLOW="held10-605683e0-q20-spatial.yml"
API="https://api.github.com/repos/Rogerhu12/math-research-public/actions/workflows/"+WORKFLOW+"/dispatches"


def local_checkpoint(returns, depth):
    rows=[json.loads(line) for line in returns.read_text().splitlines()]
    rows=[r for r in rows if r["event"]=="accepted_truncated_full_H" and (depth is None or r["depth"]==depth)]
    for r in sorted(rows,key=lambda x:x["depth"],reverse=True):
        f=returns.parent/r["file"]
        if f.name != f"accepted-depth-{r['depth']:04d}.json.gz" or f.parent!=returns.parent:
            raise ValueError("Invalid accepted field name")
        blob=f.read_bytes()
        digest=hashlib.sha256(blob).hexdigest()
        if digest!=r["sha256"]:raise ValueError("Different actual field")
        field=json.loads(gzip.decompress(blob))
        if (len(field["H"])!=24 or field["depth"]!=r["depth"] or field["source_height_scale"]!=1
                or field["normalizedResidual"]!=r["normalizedResidual"] or not field["normalizedResidual"]<1e-9
                or len(field["states"])!=r["depth"]+1 or not all(len(v)==48 for v in field["states"])):
            raise ValueError("Incomplete or unaccepted input field")
        inputs=dict(seed_sha256=digest,seed_b64=base64.b64encode(blob).decode("ascii"))
        if len(json.dumps(inputs,separators=(",",":")))<=65000:
            return inputs,dict(depth=r["depth"],residual=r["normalizedResidual"],bytes=len(blob),sha256=digest)
    raise ValueError("No requested complete accepted local field fits the dispatch input")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--returns",type=Path,help="Accepted run returns.jsonl next to the complete local checkpoints")
    ap.add_argument("--depth",type=int,help="One exact accepted depth; otherwise choose the deepest that fits")
    ap.add_argument("--source-run")
    ap.add_argument("--source-artifact")
    ap.add_argument("--sha256",help="For an already uploaded seed.json.gz")
    ap.add_argument("--dry-run",action="store_true")
    args=ap.parse_args()
    if args.returns and not any([args.source_run,args.source_artifact,args.sha256]):
        inputs,meta=local_checkpoint(args.returns.resolve(),args.depth)
    elif (not args.returns and args.depth is None and args.source_run and args.source_run.isdecimal()
          and args.source_artifact and args.source_artifact.isdecimal() and args.sha256 and re.fullmatch("[0-9a-f]{64}",args.sha256)):
        inputs=dict(source_run=args.source_run,source_artifact=args.source_artifact,seed_sha256=args.sha256)
        meta=inputs.copy()
    else:
        ap.error("Choose one local accepted event log or one run/artifact/SHA triple")
    print(json.dumps(dict(workflow=WORKFLOW,ref="main",verified_seed=meta,dry_run=args.dry_run)),flush=True)
    if args.dry_run:return
    token=os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token and not sys.stdin.isatty():token=sys.stdin.readline().strip()
    if not token:ap.error("Supply GH_TOKEN, GITHUB_TOKEN or one token line on stdin")
    body=json.dumps(dict(ref="main",inputs=inputs),separators=(",",":")).encode()
    request=urllib.request.Request(API,data=body,method="POST",headers={"Authorization":"Bearer "+token,
           "Accept":"application/vnd.github+json","Content-Type":"application/json","User-Agent":"held10-spatial-dispatch"})
    try:
        with urllib.request.urlopen(request,timeout=30) as response:
            print(json.dumps(dict(status=response.status,request_id=response.headers.get("x-github-request-id"))))
    except urllib.error.HTTPError as error:
        print(json.dumps(dict(status=error.code,request_id=error.headers.get("x-github-request-id"),
                              rate_reset=error.headers.get("x-ratelimit-reset"))),file=sys.stderr)
        raise SystemExit(1)


if __name__=="__main__":
    main()
