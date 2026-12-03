#!/usr/bin/env python3
"""Read-only Actions census. Saves no binary artifacts; never cancels a job.

Online: Q151_GH_TOKEN=... python workflow_census_4f20805d.py --out census.json
Offline replay: python workflow_census_4f20805d.py --offline snapshot.json --out census.json
Keep the token in the command environment, never in a file or log.
"""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.parse
import urllib.request

REPOSITORY = "Rogerhu12/math-research-public"
WORKFLOW = ".github/workflows/mechanics-q151-extension-4f20805d.yml"
SINCE = "2026-12-02T15:50:00Z"


def get(path: str):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "q151-read-only-census"}
    token = os.environ.get("Q151_GH_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    url = "https://api.github.com/repos/" + REPOSITORY + "/" + path
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=45) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code not in (403, 429, 500, 502, 503, 504) or attempt == 5:
                raise RuntimeError(f"GitHub GET {path}: HTTP {exc.code}") from None
        except (urllib.error.URLError, TimeoutError):
            if attempt == 5:
                raise RuntimeError(f"GitHub GET {path}: transport failed after retries") from None
        time.sleep(min(3 * 2 ** attempt, 45))
    raise AssertionError("unreachable")


def paged(path: str, member: str):
    out = []
    for page in range(1, 101):
        sep = "&" if "?" in path else "?"
        data = get(f"{path}{sep}per_page=100&page={page}")
        part = data[member]
        out.extend(part)
        if len(out) >= data.get("total_count", len(out)) or len(part) < 100:
            return out
    raise RuntimeError("pagination limit exceeded; result would be incomplete")


def fetch_snapshot(since: str):
    selected = []
    # Repository run pagination is supported even if a connector rejects the
    # workflow-specific runs URL. Stop before the engineering session began.
    for page in range(1, 101):
        data = get(f"actions/runs?per_page=100&page={page}")
        part = data["workflow_runs"]
        selected.extend(r for r in part if r.get("path", "").split("@")[0] == WORKFLOW and r["created_at"] >= since)
        if not part or part[-1]["created_at"] < since or len(part) < 100:
            break
    else:
        raise RuntimeError("run pagination limit exceeded; result would be incomplete")
    rows = []
    for run in sorted(selected, key=lambda r: r["run_number"]):
        rid = run["id"]
        rows.append({"run": run,
                     "jobs": paged(f"actions/runs/{rid}/jobs", "jobs"),
                     "artifacts": paged(f"actions/runs/{rid}/artifacts", "artifacts")})
    return {"schema": "q151-census-api-snapshot-v1", "observed_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "since": since, "records": rows}


def summarize(snapshot):
    records = snapshot["records"]
    numbers = [r["run"]["run_number"] for r in records]
    if numbers != sorted(set(numbers)):
        raise ValueError("run numbers must be unique and ordered")
    result = {"schema": "q151-read-only-workflow-census-v2", "repository": REPOSITORY,
              "workflow": WORKFLOW, "observed_utc": snapshot["observed_utc"],
              "since": snapshot.get("since", SINCE),
              "reader_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "counts": {"runs": len(records), "jobs": sum(len(r["jobs"]) for r in records)},
              "run_numbers_contiguous": not numbers or numbers == list(range(numbers[0], numbers[-1] + 1)),
              "runs": [], "cancellations_performed": [],
              "scope": "Read-only scheduling evidence. A solver step marked success is not a numerical convergence certificate. Artifact listing does not verify artifact contents. Run status may lag job status."}
    for record in records:
        r = record["run"]
        item = {"number": r["run_number"], "id": r["id"], "source_sha": r["head_sha"], "branch": r["head_branch"],
                "api_status": r["status"], "api_conclusion": r.get("conclusion"), "jobs": []}
        for j in record["jobs"]:
            steps = j.get("steps", [])
            solver = next((s for s in steps if s["name"] == "Run the requested shell calculation"), None)
            publish = next((s for s in steps if s["name"] == "Commit the small numerical receipts"), None)
            publication_only_failure = j.get("conclusion") == "failure" and solver is not None and solver.get("conclusion") == "success" and publish is not None and publish.get("conclusion") == "failure"
            item["jobs"].append({"id": j["id"], "name": j["name"], "status": j["status"], "conclusion": j.get("conclusion"),
                                  "started_at": j.get("started_at"), "solver_step": solver.get("conclusion") if solver else None,
                                  "publication_only_failure": publication_only_failure,
                                  "active_steps": [s["name"] for s in steps if s["status"] == "in_progress"]})
        if "artifacts" in record:
            item["artifacts"] = [{"id": a["id"], "name": a["name"], "bytes": a["size_in_bytes"], "expired": a["expired"], "api_digest": a.get("digest")} for a in record["artifacts"]]
        else:
            item["artifacts"] = None
            item["artifact_read_status"] = "not included in this offline snapshot"
        result["runs"].append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--offline", type=Path)
    parser.add_argument("--save-snapshot", type=Path)
    parser.add_argument("--since", default=SINCE)
    args = parser.parse_args()
    snapshot = json.loads(args.offline.read_text()) if args.offline else fetch_snapshot(args.since)
    if args.save_snapshot:
        args.save_snapshot.parent.mkdir(parents=True, exist_ok=True)
        args.save_snapshot.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
    result = summarize(snapshot)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"output": str(args.out), "sha256": hashlib.sha256(args.out.read_bytes()).hexdigest(), "counts": result["counts"]}))


if __name__ == "__main__":
    main()
