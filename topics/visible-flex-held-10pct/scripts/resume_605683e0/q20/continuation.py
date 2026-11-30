"""Adaptive full-height continuation using the original persistent physical tail worker."""
import json
import gzip
import time
from collections import deque
from pathlib import Path



def advance(tail, full_height, milestones, summary, save_summary):
    # This anchor is the original complete accepted response retained in the archive.
    last = 0.003
    targets = deque(milestones)
    failures = summary.setdefault("rejected_warmups", [])
    while targets:
        scale = targets.popleft()
        target = full_height * scale
        start = time.monotonic()
        try:
            response = tail.solve(target, jacobian=False, audit=False)
        except FloatingPointError:
            # The original client has already preserved the entire attempted state.
            path = tail.record_prefix.with_name(f"{tail.record_prefix.name}_{tail.calls:04d}.json.gz")
            with gzip.open(path, "rt") as stream:
                rejected = json.load(stream)["response"]
            if tail.calls == 1 and not Path(summary["literal_gate_file"]).is_file():
                raise
            midpoint = (last + scale) / 2
            failures.append(dict(scale=scale, anchor=last, midpoint=midpoint, tail_call=tail.calls,
                                 failed=rejected.get("failed"), residual=rejected.get("residual")))
            save_summary()
            print(json.dumps(dict(event="rejected_warmup", **failures[-1])), flush=True)
            if midpoint in (last, scale):
                raise
            targets.extendleft([scale, midpoint])
            continue
        if not response["converged"] or not response["residual"] < 1e-9:
            raise ValueError("Native response did not satisfy the original complete-residual test")
        row = response["history"][-1]
        last = scale
        observed = dict(scale=scale, kind="full-vector", residual=response["residual"], tail_call=tail.calls,
                        seconds=time.monotonic()-start, minA=row["minA"], minD=row["minD"], height=target.tolist())
        summary["warmups"].append(observed)
        save_summary()
        print(json.dumps(dict(event="warmup", **observed)), flush=True)
