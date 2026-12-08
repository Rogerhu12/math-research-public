"""Integrate moving-root inverse-square-root weights against the certified R607 Gauss tape."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

TAPE_SHA = "2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a"
SOUTH = 4.671418214845624
NORTH = 6.230920331077979
SHIFT = 2.2e-11
UP = 1.00000000002
REFERENCE = (1.885001e-9, 2.023817e-9, 2.545088e-9)


def root_cell_mass(left, right, root_low, root_high):
    """Maximize the left-end singular primitive over the full root interval."""
    root = min(max(left, root_low), root_high)
    if right <= root:
        return 0.0
    start = max(left, root)
    return 2 * (right - start) / (math.sqrt(right - root) + math.sqrt(start - root)) * UP


def measure(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != TAPE_SHA:
        raise ValueError("wrong negative-Gauss input")
    with np.load(path) as data:
        left, right, delta = data["left"], data["right"], data["upper"].copy()
        terms = data["terms"]
        # In the previous tape the first two multipliers were continued
        # with degrees 98 and 96 in the balanced variable. The independent
        # R595 whole-annulus analytic C_b and X_b bounds already fit the
        # real caps 7.61 and 8.154, throughout these three physical strips.
        for i, width in enumerate((0., .0027, .0054)):
            c_ratio = math.exp(-294 * width) * UP
            x_ratio = math.exp(-288 * width) * UP
            tighter = (c_ratio*terms[i,:,0] + x_ratio*terms[i,:,1]
                       + terms[i,:,2:].sum(axis=1)) * 1.000002
            delta[i] = np.minimum(delta[i], tighter)
        if not np.array_equal(data["width_X"], [0.0, .0027, .0054]):
            raise ValueError("unexpected angular widths")
    if delta.shape != (3, 12877) or not np.array_equal(left[1:], right[:-1]):
        raise ValueError("incomplete physical time grid")
    # The actual root movement is below 2.1 * 8.449e-13, leaving
    # more than a factor ten inside these printed decimal end windows.
    south = (SOUTH - SHIFT, SOUTH + SHIFT)
    north = (NORTH - SHIFT, NORTH + SHIFT)
    if not (left[0] <= south[0] and right[-1] >= north[1]):
        raise ValueError("root windows not covered")
    domains = [("whole", south[0], north[1])]
    for width in (.00015, .0008, .006, .0625):
        domains.append((f"south-{width}", south[0], south[1] + width + 1e-14))
        domains.append((f"north-{width}", north[0] - width - 1e-14, north[1]))
    for name, a, b in domains:
        weights = []
        for lo, hi in zip(left, right):
            l, r = max(a, lo), min(b, hi)
            if r <= l:
                weights.append((0., 0., 0.))
                continue
            weights.append(((r-l)*UP, root_cell_mass(l, r, *south),
                            root_cell_mass(-r, -l, -north[1], -north[0])))
        w = np.array(weights)
        for row, width in enumerate((0., .0027, .0054)):
            parts = [math.fsum(w[:,i] * delta[row]) * UP for i in range(3)]
            base = [math.fsum(w[:,i]) * REFERENCE[row] * UP for i in range(3)]
            full = [(u+v)*UP for u,v in zip(parts,base)]
            print("R607_SINGULAR", name, width, json.dumps(dict(delta=parts, total=full,
                  weightedDelta=math.fsum(parts)*UP, weighted=math.fsum(full)*UP)))
if __name__ == "__main__":
    measure(Path(sys.argv[1]))
