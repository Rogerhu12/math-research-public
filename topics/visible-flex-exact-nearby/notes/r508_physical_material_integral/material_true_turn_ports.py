"""Actual turning-circle loads on the 4119-cell material P6 mesh."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

NODE_SHA = "83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
ROOT_BLOB = "1b778da80d3646a1760d19a44fb8441da44198bb"
UNIT = 10**15


def ceil_scaled(x):
    return -(-x.numerator * UNIT // x.denominator)


def ceil_sqrt(x):
    assert x >= 0
    n = x.numerator * UNIT**2
    d = x.denominator
    k = math.isqrt(n // d)
    return k + (k*k*d != n)


def legendre(t):
    p = [F(1), t]
    for k in range(2, 7):
        p.append(((2*k-1)*t*p[-1] - (k-1)*p[-2])/k)
    return p


def row(nodes, root, radius):
    lo, hi = root[0] - radius, root[1] + radius
    c = (lo + hi) / 2
    j = int(np.searchsorted(nodes, float(c), side="right")) - 1
    a, b = map(lambda v: F.from_float(float(v)), nodes[j:j+2])
    if not a < lo <= hi < b:
        raise ValueError("turn interval crosses a mesh node")
    h = b-a
    u = (c-a)/h
    p = legendre(2*u-1)
    primitive = [(p[k+1]-p[k-1])/(2*(2*k+1)) for k in range(1, 6)]
    shapes = [1-u, u] + [2*v for v in primitive]
    uncertainty = (hi-lo)/2
    shape_intervals = []
    for k, shape in enumerate(shapes):
        shift = uncertainty*(1 if k < 2 else 2)/h
        shape_intervals.append([-ceil_scaled(shift-shape), ceil_scaled(shape+shift)])
    # Exact Dirichlet-kernel norm after removing derivative moments 0,...,5.
    squared = h*(u-u*u-sum((2*k+1)*v*v for k,v in enumerate(primitive,1)))
    return dict(cell=j, nodesHex=[float(a).hex(),float(b).hex()],
                rootRangeScaled=[-ceil_scaled(-lo),ceil_scaled(hi)],
                shapeRangeScaled=shape_intervals,
                bubbleTraceUpperScaled=ceil_sqrt(squared)+ceil_sqrt(uncertainty))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("npz", type=Path)
    parser.add_argument("root_receipt", type=Path)
    args = parser.parse_args()
    with np.load(args.npz, allow_pickle=False) as data:
        nodes = data["nodes"]
    if nodes.shape != (4120,) or nodes.dtype != np.dtype("<f8") or not np.all(np.diff(nodes)>0):
        raise ValueError("unexpected meridian mesh")
    buf = io.BytesIO()
    np.save(buf,nodes,allow_pickle=False)
    if hashlib.sha256(buf.getvalue()).hexdigest() != NODE_SHA:
        raise ValueError("meridian mesh hash mismatch")
    blob = args.root_receipt.read_bytes()
    if hashlib.sha1(b"blob "+str(len(blob)).encode()+b"\0"+blob).hexdigest() != ROOT_BLOB:
        raise ValueError("metric receipt hash mismatch")
    roots = json.loads(blob)["rows"]
    ans = []
    for root, speed in zip(roots, [F(".338"),F("2.068")], strict=True):
        interval = [F(int(x),2**160) for x in root["q160"]["root"]]
        ans.append(row(nodes,interval,speed*F("2e-12")))
    print(json.dumps(dict(scale=UNIT,meshSHA256=NODE_SHA,rootBlob=ROOT_BLOB,rows=ans),
                     separators=(",",":")))


if __name__ == "__main__":
    main()
