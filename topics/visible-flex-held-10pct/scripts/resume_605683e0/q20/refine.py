#!/usr/bin/env python3
"""Lift the .01 4x16 q20 field to a shorter shooting span, solve, then re-evaluate it on its old grid."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from resume import COUPLING, HERE, TERMINAL, WORKER_HASH, digest, matching_node_path, once, read, verified, write


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("repo","archive","work"):
        ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--native-root",type=Path)
    ap.add_argument("--pack-cache",action="store_true",help="Store the native geometry-cache binary64 entries compactly")
    ap.add_argument("--parts",type=int,choices=[8,16,32,64],default=16)
    ap.add_argument("--iterations",type=int,default=8)
    a=ap.parse_args()
    repo,archive,work=map(Path.resolve,(a.repo,a.archive,a.work))
    if work.is_relative_to(repo) or work.is_relative_to(archive) or a.iterations<1:
        ap.error("A separate scratch output and positive iteration budget are required")
    verified(archive)
    work.mkdir(parents=True,exist_ok=False)
    root=a.native_root.resolve() if a.native_root else work/"recovered"
    if not a.native_root:
        subprocess.run([sys.executable,COUPLING/"recover_sources.py","--repo",repo,"--output",root],check=True)
    source=root/"bundle/topics/visible-flexible-closed-surface"
    packet=read(archive/TERMINAL)
    cfg=dict(packet["config"])
    for key in ("traceFile","iterationCheckpointFile","trialDiagnosticFile","trialStatePrefix","initialCheckpoint"):
        cfg.pop(key,None)
    write(work/"native-coarse-config.json",cfg)
    write(work/"native-fine-config.json",{**cfg,"shootingParts":a.parts,"steps":64//a.parts,"maxIterations":a.iterations})
    scripts=source/"scripts"
    original=scripts/"78718-prefix-tail-tangent-fourier-worker.mjs"
    if digest(original)!=WORKER_HASH:
        raise ValueError("Different original worker")
    code=original.read_text()
    anchor="let last=null,call=0,"
    if code.count(anchor)!=1:
        raise ValueError("Changed native factory bootstrap")
    if a.pack_cache:
        # No native arithmetic is edited. Pack the ten cache outputs losslessly
        # to prevent millions of long-lived heap objects during far-graph assembly.
        original_base=scripts/"closing_recalibrated_tail.mjs"
        original_weighted=scripts/"closing_weighted_tail.mjs"
        manifest=read(COUPLING/"sources_manifest.json")["files"]
        pins={Path(e["target"]).name:e["sha256"] for e in manifest}
        for f in (original_base,original_weighted):
            if digest(f)!=pins[f.name]:
                raise ValueError("Different native geometry file "+f.name)
        base=once(original_base.read_text(),"const cache=new Map();entry.point=x=>",
                  "const cache=new PackedPointCache();entry.point=x=>")
        base="import {PackedPointCache} from "+json.dumps((HERE/"packed_cache.mjs").as_uri())+";\n"+base
        (scripts/"held10-packed-recalibrated.mjs").write_text(base)
        weighted=once(original_weighted.read_text(),"'./closing_recalibrated_tail.mjs';\nexport",
                      "'./held10-packed-recalibrated.mjs';\nexport")
        (scripts/"held10-packed-weighted.mjs").write_text(weighted)
        code=once(code,"from './closing_weighted_tail.mjs';","from './held10-packed-weighted.mjs';")
    worker=scripts/"held10-q20-finer-grid.mjs"
    worker.write_text(code[:code.index(anchor)]+"\nimport {run} from "+json.dumps((HERE/"finer.mjs").as_uri())+
                      ";\nrun(dn,zero,cfg,process.argv[3],process.argv[4],process.argv[5],Number(process.argv[6]));\n")
    src_root=source/"repro/source-root"
    env=dict(os.environ,PATH=matching_node_path(work,packet["response"]["checkpoint"]["parameters"]),
             VISIBLE_FLEX_SOURCE_ROOT=str(src_root),CLOSING_TAIL_CACHE=str(src_root/"topics/large-amplitude-twist-flex/scripts"),
             VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier",VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="linear")
    for config,mode,data in [("fine","lift",archive/TERMINAL),("coarse","contract",work/"fine-response.json.gz")]:
        subprocess.run(["node",worker,work/f"native-{config}-config.json",mode,data,work,str(a.iterations)],env=env,check=True)


if __name__=="__main__":
    main()
