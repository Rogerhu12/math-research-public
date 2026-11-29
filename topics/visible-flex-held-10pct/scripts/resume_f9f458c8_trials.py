#!/usr/bin/env python3
"""Resume the original line search using a saved full direction and physical model."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "2"

import numpy as np
import resume_f9f458c8_newton as newton

def save_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    temporary.replace(path)


def resumable_rhs(model, t, y, p, directory, label):
    identity = newton.fingerprint(t, y, p)
    path = directory / (label + ".npz")
    if path.exists():
        with np.load(path) as record:
            if record["identity"].item() != identity:
                raise ValueError("Whole RHS archive has different inputs")
            return record["rhs"]
    chunks = directory / (label + "-chunks")
    chunks.mkdir(exist_ok=True)
    result = np.empty_like(y)
    for first in range(0, len(t), 64):
        last = min(first + 64, len(t))
        chunk = chunks / f"{first:05d}.npz"
        if chunk.exists():
            with np.load(chunk) as record:
                if record["identity"].item() != identity:
                    raise ValueError("Partial RHS archive has different inputs")
                result[:, first:last] = record["rhs"]
            continue
        for i in range(first, last, 8):
            block = slice(i, min(i + 8, last))
            result[:, block] = model.fun(t[block], y[:, block], p)
        newton.save_record(chunk, rhs=result[:, first:last], identity=identity)
    newton.save_record(path, rhs=result, identity=identity)
    return result


def one_trial(candidate, qr, output, index):
    base = json.loads((output / "base" / "direction.json").read_text())
    base_direction, base_residual = base["direction_sha256"], base["residual_sha256"]
    directory = output / f"trial-{index:02d}"
    directory.mkdir(exist_ok=True)
    verdict = directory / "decision.json"
    if verdict.exists():
        decision = json.loads(verdict.read_text())
        if decision["direction_sha256"] != base_direction:
            raise ValueError("Existing trial uses a different direction")
        return decision
    c = json.loads(candidate.read_text())
    if "pre_jacobian_sha256" in base and (base["pre_jacobian_sha256"] != c["actual_pre_J_checkpoint"]["sha256"] or base["matrix_hashes"] != c["actual_manifest"]["statistics"]["post_original_zero_compaction_CSR_hashes"]):
        raise ValueError("Direction receipt belongs to another Jacobian or state")
    source = base.get("current_iterate", c["actual_pre_J_checkpoint"])
    raw = Path(source["path"])
    if newton.sha(raw) != source["sha256"]:
        raise ValueError("Current full Newton iterate changed")
    with np.load(raw) as z:
        x, y, p, scale = (z[k] for k in ("x", "y", "p", "pscale"))
    with np.load(output / "base" / "step.npz") as z:
        if z["rhs_sha256"].item() != base_residual:
            raise ValueError("Saved residual changed")
        step = z["step"]
    if newton.fingerprint(step) != base_direction:
        raise ValueError("Saved direction changed")
    n, m = y.shape
    alpha = 2. ** -index
    ty = y - alpha * step[:n*m].reshape((n, m), order="F")
    tp = p - alpha * step[n*m:]
    decision = dict(backtrack=index, alpha=alpha, direction_sha256=base_direction, accepted=False)
    cmd = c["actual_command"]
    model = newton.make_model(cmd[cmd.index("--") + 1:])
    if not np.array_equal(model.pscale, scale):
        raise ValueError("The physical scales changed")
    newton.whole_rhs = resumable_rhs
    try:
        value = newton.residual(model, x, ty, tp, directory)
        factor = newton.DiskQR(newton.PagedCSR(c), qr)
        next_step = factor.solve(value)
        cost = float(next_step @ next_step)
        alpha_bound = (1. - .4 * alpha) * float(step @ step)
        decision.update(cost=cost, residual_inf=float(np.max(abs(value))), strict_upper_cost=alpha_bound,
                        accepted=bool(np.isfinite(cost) and cost < alpha_bound), linear_solve=factor.stats)
        if decision["accepted"]:
            newton.save_record(directory / "iterate.npz", x=x, y=ty, p=tp, pscale=scale)
            newton.save_record(directory / "next-step.npz", step=next_step,
                               rhs_sha256=newton.fingerprint(value))
    except FloatingPointError as exc:
        decision["domain_error"] = str(exc)
    save_json(verdict, decision)
    return decision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("candidate", "qr", "outdir"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--index", type=int, choices=range(21))
    args = parser.parse_args()
    if args.index is not None:
        decision = one_trial(args.candidate, args.qr, args.outdir, args.index)
        print(json.dumps(decision), flush=True)
        return
    for index in range(21):
        command = [sys.executable, "-u", __file__, str(args.candidate), str(args.qr),
                   str(args.outdir), "--index", str(index)]
        result = subprocess.run(command)
        if result.returncode:
            save_json(args.outdir / "trial-worker-exit.json", dict(index=index, returncode=result.returncode))
            raise SystemExit(128 - result.returncode if result.returncode < 0 else result.returncode)
        record = json.loads((args.outdir / f"trial-{index:02d}" / "decision.json").read_text())
        if record["accepted"]:
            return
    print("All original 21 trials returned without an accepted step", flush=True)


if __name__ == "__main__":
    main()
