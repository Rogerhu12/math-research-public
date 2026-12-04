#!/usr/bin/env python3
"""Read-only sparse pulls during the local executor outage.

Credentials exist only in environment/process arguments, never repository files.
The public receipt contains Git object IDs and command status, no private content.
"""
import argparse
import base64
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

EXPECTED = {
    "math-research-public": "b9484a599d60e395cafa7258690df32bca330fc2",
    "math-research": "f91824ac60d4bc6180e9920d249caacfde83f714",
}

def refresh(name, work, token):
    result = {"repository": "Rogerhu12/" + name, "read_only": True,
              "expected_root_blob": EXPECTED[name], "attempts": []}
    if not token:
        result["status"] = "credential_unavailable"
        return result
    encoded = base64.b64encode(("x-access-token:" + token).encode()).decode()
    header = "http.https://github.com/.extraheader=AUTHORIZATION: basic " + encoded
    prefix = ["git", "-c", "credential.helper=", "-c", header]
    env = dict(os.environ)
    env.update(GIT_TERMINAL_PROMPT="0", GIT_TRACE="0", GIT_CURL_VERBOSE="0",
               GIT_TRACE_CURL="0")
    destination = work / name
    def run(args, cwd=None):
        proc = subprocess.run(prefix + args, cwd=cwd, env=env, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              timeout=180)
        if proc.returncode:
            # Do not stringify CalledProcessError, which would include argv.
            msg = proc.stderr.replace(token, "[credential]").replace(encoded, "[credential]")
            raise RuntimeError("git exit %d: %s" % (proc.returncode, msg[-1200:]))
        return proc.stdout.strip()
    for attempt in range(1, 5):
        try:
            if not (destination / ".git").exists():
                object_filter = "tree:0" if name == "math-research" else "blob:none"
                run(["clone", "--filter=" + object_filter, "--single-branch", "--sparse",
                     "--no-checkout", "--depth=1", "--branch=main",
                     "https://github.com/Rogerhu12/" + name + ".git", str(destination)])
            if name == "math-research":
                run(["sparse-checkout", "set", "--cone", "--sparse-index"], destination)
            else:
                run(["sparse-checkout", "set", "--no-cone", "/README.md",
                     "/topics/visible-flex-held-10pct/README.md"], destination)
            run(["checkout", "main"], destination)
            before = run(["rev-parse", "HEAD"], destination)
            # This is an actual pull; API content reads are logged separately.
            run(["pull", "--rebase", "--no-stat", "origin", "main"], destination)
            after = run(["rev-parse", "HEAD"], destination)
            root = run(["rev-parse", "HEAD:README.md"], destination)
            result.update(status="actual_pull_completed", before=before, after=after,
                          root_readme_blob=root, root_matches_last_read=(root == EXPECTED[name]),
                          completed_utc=datetime.now(timezone.utc).isoformat())
            if name == "math-research-public":
                result["topic_readme_blob"] = run(
                    ["rev-parse", "HEAD:topics/visible-flex-held-10pct/README.md"], destination)
                result["public_rule_diff_since_clone"] = run(
                    ["diff", before, after, "--", "README.md",
                     "topics/visible-flex-held-10pct/README.md"], destination)
            result["attempts"].append({"attempt": attempt, "status": "success"})
            return result
        except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
            message = str(exc) if isinstance(exc, RuntimeError) else type(exc).__name__
            result["attempts"].append({"attempt": attempt, "status": "failed", "error": message})
            if attempt < 4:
                time.sleep(min(2**attempt, 16))
    result["status"] = "pull_failed"
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--work", required=True, type=Path)
    a = p.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    rows = [
        refresh("math-research-public", a.work, os.environ.get("HELD10_GH_TOKEN", "")),
        refresh("math-research", a.work, os.environ.get("Q151_PRIVATE_RULES_TOKEN", "")),
    ]
    receipt = {"session": "Mech-q151-4f20805d-20261202",
               "source_sha": os.environ.get("GITHUB_SHA"),
               "scope": "Read-only sparse clones and real main pulls; no private file contents exported.",
               "repositories": rows,
               "all_pulls_completed": all(r["status"] == "actual_pull_completed" for r in rows)}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({r["repository"]: r["status"] for r in rows}))
    if not receipt["all_pulls_completed"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
