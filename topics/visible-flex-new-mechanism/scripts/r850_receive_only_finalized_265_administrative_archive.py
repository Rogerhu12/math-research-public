"""Report what the one finalized R850/265 artifact contains, without running the solver."""
from collections import Counter
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile

from completed_artifact_prefetch_20261128 import receive, require
from r754_ranged_zip import api

SPEC = dict(run_id=46305917399, job_id=141481088994,
            head_sha="75c2c8fe97b8189d68c082e8d85237e861505011",
            naturally_completed_at="2026-11-29T22:08:44Z", expected_conclusion="failure",
            artifact_id=15332171508, artifact_bytes=4012009,
            artifact_sha256="487de3e6ca3aba85307a8e9143683db3deac8b596e52ed125468ecea75812d07")
RUN = str(SPEC["run_id"])
WF = Path(".github/workflows/visible-r850-complete-251-source-and-unpaid-material-transaction-20261129.yml")
REQ = Path("topics/visible-flex-new-mechanism/computations/request-r850-complete-251-source-and-unpaid-material-transaction-20261129.json")
NATIVE = {"input-identity.json","continuation.json","terminal.json","current.json","current-q.json",
          "cost.jsonl","costs.jsonl","partial-readout.json","final.json"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inspect(archive, roots, prefix="", inherited_root=None):
    rows = []
    for info in archive.infolist():
        if info.is_dir():
            continue
        name = PurePosixPath(info.filename)
        origin = next((p for p in name.parts if p in roots), inherited_root)
        require(origin is not None,"unmapped upload source "+str(name))
        data = archive.read(info)  # full CRC and length
        row = dict(path=prefix+str(name), source=origin, bytes=len(data), sha256=sha(data),
                   crc32=f"{info.CRC:08x}", native_filename=name.name in NATIVE,
                   array=name.suffix in (".npz",".npy"), current_ledger_rows=0)
        if name.suffix == ".jsonl":
            counts = Counter()
            for line in data.splitlines():
                if line.strip():
                    try:
                        event = json.loads(line)
                    except (UnicodeError,ValueError):
                        counts["unparsed"] += 1
                        continue
                    if isinstance(event,dict):
                        counts[str(event.get("run",event.get("run_id","unattributed")))] += 1
            row["ledger_rows_by_declared_run"] = dict(counts)
            row["current_ledger_rows"] = counts[RUN]+counts[RUN+"-1"]
        rows.append(row)
        if zipfile.is_zipfile(io.BytesIO(data)):
            with zipfile.ZipFile(io.BytesIO(data)) as child:
                rows.extend(inspect(child,roots,row["path"]+"!/",origin))
    return rows


def main():
    wf, req = WF.read_bytes(), REQ.read_bytes()
    require(sha(wf)=="304fc8b4bdb703910f7cd8b2d2a4bd2259450ad7b54a44ad12f36fdafcf36bf2" and
            sha(req)=="4bb62c6fce922b24c4a1189a3445de722f4e16a8f171436e75151570ec331528","actual source and request")
    declaration=wf.decode().split("name: Retain original administrative receipts after any result",1)[1]
    paths=declaration.split("path: |",1)[1].split("include-hidden-files:",1)[0].splitlines()
    roots={s.strip().rstrip("/").split("/")[-1]:s.strip() for s in paths if s.strip()}
    with api("/actions/runs/"+RUN+"/artifacts?per_page=100") as response:
        listing=json.load(response)
    require(listing["total_count"]==1 and listing["artifacts"][0]["id"]==SPEC["artifact_id"],"finalized artifact count")
    archive = Path("r850-265-administration.zip")
    receive(SPEC,archive)
    with zipfile.ZipFile(archive) as z:
        rows=inspect(z,roots)
    direct=[r for r in rows if "!/" not in r["path"]]
    require(len(direct)==35 and len({r["path"] for r in direct})==35,"unexpected administrative file count")
    require(any(r["source"]=="r850-latest-complete-metadata-preflight" and r["sha256"]==sha(req) for r in direct),
            "actual request absent from preflight")
    for row in rows:
        print("R850_MEMBER "+json.dumps(row,sort_keys=True),flush=True)
    result=dict(run_id=SPEC["run_id"],artifact_id=SPEC["artifact_id"],full_sha256=SPEC["artifact_sha256"],
                finalized_files=len(direct),source_paths=roots,files_by_source=dict(Counter(r["source"] for r in direct)),
                native_filename_candidates=[r["path"] for r in rows if r["native_filename"]],
                physical_arrays=[r["path"] for r in rows if r["array"]],
                current_run_ledger_rows=sum(r["current_ledger_rows"] for r in rows),
                current_native_archive_finalized=False,current_q_and_frontier_recovered=False,
                new_original_paid_total=None,science_replayed=0,log_requests=0)
    print("R850_265_AVAILABLE "+json.dumps(result,sort_keys=True),flush=True)
    archive.unlink()


if __name__=="__main__":
    main()
