"""Read the pinned archive once and run both independent non-physical continuation checks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from amplitude_cycle_parent_artifact_c813950b import download


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("project","frozen","parameters","work","out"):
        p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args();project=a.project.resolve()
    cfg=json.loads(a.parameters.read_bytes())
    req_path=project/cfg["request"]
    req=json.loads(req_path.read_bytes())
    if (digest(req_path)!=cfg["request_sha256"] or req["source_ref"]!=cfg["numerical_source"] or
        req["parent_artifact_id"]!=cfg["parent_artifact_id"] or req["parent_artifact_sha256"]!=cfg["parent_zip_sha256"] or
        str(req["resume_run_id"])!=str(cfg["parent_run_id"]) or cfg["reviewed_code"]!=os.environ["Q151_AUDIT_REF"]):
        raise ValueError("The reviewed input, requested numerical source or parent artifact does not match")
    a.work.mkdir(parents=True);a.out.mkdir(parents=True,exist_ok=True)
    archive=a.work/"original.zip";metadata=a.work/"metadata.json"
    metadata.write_text(json.dumps(download(req,os.environ["GITHUB_REPOSITORY"],os.environ["Q151_ARTIFACT_TOKEN"],archive))+"\n")
    tests=(("phase_parent","check_native_cycle_phase_handoff_c813950b.py"),
           ("execution_budget","check_native_cycle_budget_c813950b.py"))
    receipts={}
    for role,name in tests:
        script=project/"scripts"/name
        output=a.out/(role+".json")
        subprocess.run([sys.executable,str(script),"--project",str(project),"--frozen",str(a.frozen),
             "--parent-zip",str(archive),"--artifact-metadata",str(metadata),"--request",str(req_path),"--out",str(output)],check=True)
        if json.loads(output.read_bytes())["status"]!="passed":
            raise ValueError("Missing passing receipt for "+name)
        receipts[role]={"entrypoint_sha256":digest(script),"receipt_sha256":digest(output)}
    report=dict(status="passed",run_id=os.environ["GITHUB_RUN_ID"],workflow_commit=os.environ["GITHUB_SHA"],
                reviewed_code=cfg["reviewed_code"],numerical_source=cfg["numerical_source"],
                controller_sha256=digest(project/"scripts/amplitude_cycle_segment_c813950b.py"),
                request_sha256=digest(req_path),parent_run_id=req["resume_run_id"],parent_artifact_id=req["parent_artifact_id"],
                parent_zip_sha256=digest(archive),checks=receipts,physical_equilibria_computed=0)
    (a.out/"audit.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
