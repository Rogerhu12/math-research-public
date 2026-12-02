"""Run the original 977-point macro/trace continuation with exact quadratic line data.

All model, input-binding, row-tolerance and accepted-field checks are inherited
from affine_macro_solve. Only the Newton line search changes. Each accepted line
is replayed through the original assemble function, not through its prediction.
The extra --quartic-log option preserves every nonlinear correction receipt.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

import numpy as np

GEOMETRY = Path(__file__).resolve().parents[1] / "resume_a1252693" / "geometry"
sys.path.insert(0, str(GEOMETRY))
import affine_macro_solve as original
from annulus_lobatto import assemble
from annulus_quartic_step import quartic_step


def main():
    extra = argparse.ArgumentParser(add_help=False)
    extra.add_argument("--quartic-log", type=Path, required=True)
    own, remaining = extra.parse_known_args()
    own.quartic_log.parent.mkdir(parents=True, exist_ok=True)
    if own.quartic_log.exists():
        raise FileExistsError("Use a new line-search receipt, preserving previous attempts")
    invocation = 0

    def receipt(value):
        with own.quartic_log.open("a") as handle:
            handle.write(json.dumps(value, allow_nan=False, separators=(",", ":")) + "\n")

    def solve(model, t, guess, tolerance, iterations, stepper=original.correction):
        nonlocal invocation
        invocation += 1
        state = guess.copy()
        norms = []
        for iteration in range(iterations + 1):
            residual, domain = assemble(model, t, state, 1.0)
            error = float(np.max(np.abs(residual)))
            if not np.isfinite(error) or not np.isfinite(domain):
                raise FloatingPointError("Nonfinite original field")
            norms.append(error)
            print("ORIGINAL_QUARTIC_ITERATE", invocation, iteration, error, domain, flush=True)
            if error < tolerance and domain > 0:
                receipt(dict(invocation=invocation, iteration=iteration, accepted_original=True,
                             original_norm=error, domain=domain, tolerance=tolerance))
                return state, norms
            if iteration == iterations:
                receipt(dict(invocation=invocation, iteration=iteration, accepted_original=False,
                             original_norm=error, reason="Original correction iteration budget"))
                break
            started = time.monotonic()
            direction = stepper(model, t, state, 1.0)
            candidate, audit = quartic_step(model, t, state, direction, 1.0)
            audit.update(invocation=invocation, iteration=iteration,
                         old_original_norm=error, elapsed_seconds=time.monotonic() - started,
                         accepted_line=candidate is not None)
            receipt(audit)
            if candidate is None:
                break
            state = candidate
        return None, norms

    original.solve = solve
    sys.argv = [str(Path(original.__file__).resolve()), *remaining]
    original.main()


if __name__ == "__main__":
    main()
