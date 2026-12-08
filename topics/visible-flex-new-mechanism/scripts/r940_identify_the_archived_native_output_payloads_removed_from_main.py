"""Reproduce the 2026-12-08 archived-output selection from Git tree metadata.
This writes no scientific data. It does not repeat any computation.
Run against the retained pre-cleanup commit to identify the exact old payloads.
Receipts, source bindings, every source/configuration and proof remain in main.
"""
import json,re,subprocess
from pathlib import PurePosixPath
TOPIC="topics/visible-flex-new-mechanism"
SNAPSHOT="730605d575dfcd7b1438da7d1052919ff36dfbae"
EXTRA={
"r836-actual139-complete-original-differential-and-trials-20261129.json",
"new-original-endpoint-metadata-and-costs-20261129.json",
"20261208-true-hard-offset-first-path-zero-steps-and-all-original-gates.json"}
def chosen(path):
    p=PurePosixPath(path)
    if path.startswith(TOPIC+"/notes/actions-") and p.suffix in (".json",".gz"):
        return not (p.name in ("receipt.json","artifact-recovery-receipt.json") or p.name.endswith("source-binding.json"))
    if str(p.parent)==TOPIC+"/computations":
        return p.name in EXTRA or bool(re.search(r"202611(?:28|29)\.json(?:\.gz)?$",p.name) and re.match(r"r\d+-",p.name) and re.search(
            r"return|stdout|full-cost|all-original-fees|metadata-receipt|native-terminal|natural-full-terminal|natural-terminal-all|complete-terminal-field-and-all-paid-units",p.name))
    return False
def main():
    # No -l: this lists metadata without fetching all promisor blobs.
    out=subprocess.check_output(["git","ls-tree","-r","-z",SNAPSHOT,"--",TOPIC])
    result=[]
    for line in out.split(bytes([0])):
        if not line: continue
        meta,rawpath=line.split(bytes([9]),1)
        mode,kind,sha=meta.decode().split()
        path=rawpath.decode()
        if kind=="blob" and chosen(path):result.append(dict(path=path,git_blob=sha))
    assert len(result)==594,len(result)
    print(json.dumps(dict(snapshot_commit=SNAPSHOT,output_payload_count=len(result),
        historical_payloads=result),indent=2))
if __name__=="__main__":main()
