#!/usr/bin/env python3
"""Evaluate the unchanged SciPy adaptive-mesh rule on complete saved RHS fields."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import _bvp


def digest(*values):
    hasher = hashlib.sha256()
    for value in values:
        hasher.update(np.ascontiguousarray(value).view(np.uint8))
    return hasher.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("candidate", "line_search", "outdir"):
        parser.add_argument(name, type=Path)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--advance-after-no-step", action="store_true")
    choice.add_argument("--accepted-trial", type=int, choices=range(21))
    args = parser.parse_args()
    c = json.loads(args.candidate.read_text())
    state = Path(c["actual_pre_J_checkpoint"]["path"])
    source = args.line_search / "base"
    if args.accepted_trial is not None:
        source = args.line_search / f"trial-{args.accepted_trial:02d}"
        decision = json.loads((source / "decision.json").read_text())
        if not decision["accepted"] or decision["backtrack"] != args.accepted_trial:
            raise ValueError("The chosen trial was not accepted")
        state = source / "iterate.npz"
    with state.open("rb") as stream:
        state_sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
    if args.accepted_trial is None and state_sha256 != c["actual_pre_J_checkpoint"]["sha256"]:
        raise ValueError("The full base state changed")
    with np.load(state) as z:
        x,y,p,scales=(z[k] for k in ("x","y","p","pscale"))
    sequence = iter(("node", "mid", "plus", "minus"))
    def fun(t, Y, P):
        with np.load(source / (next(sequence) + ".npz")) as z:
            if z["identity"].item() != digest(t, Y, P):
                raise ValueError("Original SciPy quadrature inputs differ from saved data")
            return z["rhs"]
    h = np.diff(x)
    coll, ym, f, fm = _bvp.collocation_fun(fun, y, p, x, h)
    sol = _bvp.create_spline(y, f, x, h)
    rms = _bvp.estimate_rms_residuals(fun, sol, x, h, p, 1.5*coll/h, fm)
    cmd = c["actual_command"]
    tol = float(cmd[cmd.index("--tol")+1])
    ceiling = int(cmd[cmd.index("--max-nodes")+1])
    insert_one, = np.nonzero((rms>tol) & (rms<100*tol))
    insert_two, = np.nonzero(rms>=100*tol)
    count = len(x) + len(insert_one) + 2*len(insert_two)
    worst = int(np.argmax(rms))
    report = dict(base_state=state_sha256, accepted_trial=args.accepted_trial, tolerance=tol, mesh_ceiling=ceiling,
                  node_count=len(x), max_rms=float(rms[worst]), interval_of_worst=worst,
                  worst_interval=x[worst:worst+2].tolist(), rms_sha256=digest(rms),
                  insert_one=len(insert_one), insert_two=len(insert_two), resulting_node_count=count,
                  mesh_can_fit=bool(count<=ceiling), applied_after_no_acceptable_step=False)
    args.outdir.mkdir(exist_ok=True)
    if args.advance_after_no_step:
        history = [json.loads((args.line_search/f"trial-{i:02d}"/"decision.json").read_text())
                   for i in range(21)]
        if not all(t["backtrack"]==i and t["alpha"]==2.**-i and not t["accepted"]
                   and t["direction_sha256"]==history[0]["direction_sha256"] for i,t in enumerate(history)):
            raise ValueError("The complete original line search did not return no step")
        if count>len(x) and count<=ceiling:
            next_x = _bvp.modify_mesh(x, insert_one, insert_two)
            with (args.outdir/"iterate.npz").open("xb") as out:
                np.savez(out,x=next_x,y=np.ascontiguousarray(sol(next_x)),p=p,pscale=scales)
            report["applied_after_no_acceptable_step"] = True
    (args.outdir/"mesh.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__ == "__main__":
    main()
