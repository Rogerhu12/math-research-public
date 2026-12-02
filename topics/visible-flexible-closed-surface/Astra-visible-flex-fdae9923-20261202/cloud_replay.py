"""Rebuild the published fixed-R9009 physical lineage, then continue it.

Only source, parameters and scalar receipts are durable. Regenerable arrays and
logs remain in RUNNER_TEMP and are neither committed nor uploaded as artifacts.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

SOURCE_COMMIT = "4ceb0a5d2070bc7b3352780d797f506f4acaae02"
TOPIC = "topics/visible-flexible-closed-surface"
SOURCE = TOPIC + "/Astra-visible-flex-fdae9923-20261202/resonant-torus"
RULES = {"README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
         TOPIC + "/README.md": "0fcd0958b4c11d310601a8add083087d6c038b90"}

def git(repo, *args):
    last = None
    for attempt in range(6):
        last = subprocess.run(["git", "-C", str(repo), *args],
                              text=True, capture_output=True)
        if not last.returncode:
            return last.stdout.strip()
        if attempt < 5:
            time.sleep(min(30, 2**attempt))
    raise RuntimeError("Public git operation failed: " + last.stderr[-2000:])

def main(args):
    repo = args.checkout.resolve()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    last_pull = [0.]
    def sync_rules():
        previous = git(repo, "rev-parse", "HEAD")
        git(repo, "pull", "--rebase", "origin", "main")
        current = git(repo, "rev-parse", "HEAD")
        values = {p: git(repo, "rev-parse", "HEAD:" + p) for p in RULES}
        print(json.dumps(dict(actual_public_pull=current, previous=previous,
              utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
              rule_blobs=values, rules_unchanged=(values == RULES))), flush=True)
        if values != RULES:
            print(git(repo, "diff", SOURCE_COMMIT, current, "--", *RULES), flush=True)
            raise RuntimeError("Actual README change requires review before further calculation")
        last_pull[0] = time.monotonic()
    sync_rules()
    # Sparse checkout does not alter the immutable scientific source selection.
    git(repo, "fetch", "--filter=blob:none", "--depth=1", "origin", SOURCE_COMMIT)
    names = git(repo, "ls-tree", "--name-only", SOURCE_COMMIT + ":" + SOURCE).splitlines()
    src = work / "exact-geometry-work"
    opt = work / "resonant-nonlinear-work"
    src.mkdir(exist_ok=True)
    opt.mkdir(exist_ok=True)
    source_hashes = {}
    for name in names:
        if not name.endswith(".py"):
            continue
        data = subprocess.check_output(["git", "-C", str(repo), "show",
                                        SOURCE_COMMIT + ":" + SOURCE + "/" + name])
        for folder in (src, opt):
            (folder / name).write_bytes(data)
        source_hashes[name] = hashlib.sha256(data).hexdigest()
    env = os.environ.copy()
    env.update(PYTHONPATH=str(src) + os.pathsep + str(opt),
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", MALLOC_ARENA_MAX="2")
    env.pop("VF_PRIVATE_TOKEN", None)
    import numpy as np
    import scipy
    import mpmath
    print(json.dumps(dict(source_commit=SOURCE_COMMIT,
          source_hashes=source_hashes, python=sys.version,
          numpy=np.__version__, scipy=scipy.__version__, mpmath=mpmath.__version__)), flush=True)
    def run(label, arguments, cwd=opt):
        log = work / (label + ".log")
        print(json.dumps(dict(start=label, command=list(map(str, arguments)))), flush=True)
        with log.open("w") as handle:
            child = subprocess.Popen([sys.executable, "-u", *map(str, arguments)],
                                     cwd=cwd, env=env, stdout=handle, stderr=subprocess.STDOUT)
            while child.poll() is None:
                if time.monotonic() - last_pull[0] >= 2400:
                    sync_rules()
                time.sleep(2)
        for line in log.read_text().splitlines():
            if line.startswith("{") or "digest" in line:
                try:
                    item = json.loads(line)
                except ValueError:
                    print(line, flush=True)
                    continue
                if "grids" in item:
                    item["peaks"] = {key: max(q[key] for q in item["grids"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if item["grids"] and all(key in q for q in item["grids"])}
                    del item["grids"]
                if "initial" in item and isinstance(item["initial"], list) and all(isinstance(q, dict) for q in item["initial"]):
                    item["initial_peaks"] = {key: max(q[key] for q in item["initial"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if all(key in q for q in item["initial"])}
                    del item["initial"]
                if "final" in item and isinstance(item["final"], list) and all(isinstance(q, dict) for q in item["final"]):
                    item["final_peaks"] = {key: max(q[key] for q in item["final"])
                         for key in ("gram", "gauss", "curvature", "branch")
                         if all(key in q for q in item["final"])}
                    del item["final"]
                print(json.dumps(dict(item, stage=label)), flush=True)
        print(json.dumps(dict(finished=label, returncode=child.returncode,
              log_sha256=hashlib.sha256(log.read_bytes()).hexdigest())), flush=True)
        if child.returncode:
            print("\n".join(log.read_text().splitlines()[-30:]), flush=True)
            raise RuntimeError("Scientific subprocess failed: " + label)
    def check(path, expected):
        with np.load(path) as table:
            actual = hashlib.sha256(table["coeff"].astype("<f8").tobytes()).hexdigest()
        print(json.dumps(dict(physical_archive=str(path.name), coefficient_sha=actual,
              expected=expected, archive_sha=hashlib.sha256(path.read_bytes()).hexdigest())), flush=True)
        if actual != expected:
            raise RuntimeError("Replay identity mismatch; do not inherit the old certificate")
    parent = opt / "window-fixed01-4.npz"
    run("four_original", [opt/"window_fixed_fit.py", "--source", src,
         "--output", "window-fixed01.npz", "--spans", 24, "--modes", 5,
         "--steps", 4, "--iterations", 160, "--small"])
    check(parent, "253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630")
    bands = src/"parabolic-ring-fields-01.json"
    run("five_bands", [src/"replay_five_parabolic_fields.py", bands], src)
    if hashlib.sha256(bands.read_bytes()).hexdigest() != "faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f":
        raise RuntimeError("Five-band identity mismatch")
    common = ["--source", src, "--parent", parent, "--parabolic", bands,
              "--minimal-contact", "--curvature", 7.75]
    run("eight_original", [opt/"window_released_contact_v2.py", *common,
         "--output", "window-parabolic01.npz", "--spans", 48, "--modes", 8,
         "--steps", 8, "--contacts", 48, "--active", 600, "--trust", .00001])
    ea = opt/"window-parabolic01-8.npz"
    check(ea, "ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762")
    fine = [opt/"window_released_refine_v3.py", *common, "--spans", 96,
            "--modes", 12, "--contacts", 45, "--active", 800]
    run("seven_original", [*fine, "--resume", ea, "--output", "window-parabolic02.npz",
         "--steps", 7, "--trust", .00001])
    seventh = opt/"window-parabolic02-7.npz"
    check(seventh, "135919d16ece8479aca73e1217789dfc9abacbdcea7263de1a0ff6916c8e451c")
    run("one_joint_continuation", [*fine, "--resume", seventh,
         "--output", "window-parabolic03b.npz", "--steps", 1, "--trust", .000004])
    next_position = opt/"window-parabolic03b-1.npz"
    check(next_position, "9e57cd1c670af4f7228de0c7c688f9f91e9993a4f15977fd4b12a9e16bc64047")
    # Same g, physical state, all eight complete observation rules and branch/focal
    # constraints. Gaussian-curvature mismatch is still reported but no longer a
    # second descent objective. This is explicitly a new optimization objective.
    run("fixed_metric_continuation", [opt/"window_released_refine_v3.py", *common,
         "--spans", 96, "--modes", 12, "--contacts", 64, "--active", 1000,
         "--resume", next_position, "--output", "window-gram04.npz", "--steps", 12,
         "--trust", .000004, "--gram-only"])
    sync_rules()
    print(json.dumps(dict(completed_planned_computation=True,
          topic_complete=False, retained_arrays="runner temporary files only")), flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkout", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    main(parser.parse_args())
