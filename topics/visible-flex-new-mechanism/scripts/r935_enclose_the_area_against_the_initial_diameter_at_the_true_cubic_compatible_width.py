"""Enclose the actual area of the exact cubic-compatible rotational middle across the entire known root box."""
import argparse
import json
import time
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path


def lower_square_root(v):
    scale = 1 << 96
    return Q(isqrt(v.numerator * scale**2 // v.denominator), scale)


def compare(cfg):
    xl, xr = map(Q, cfg["squared_width"])
    bl, br = map(Q, cfg["ground"])
    eta = Q(cfg["operator_tolerance"])
    if not (0 < bl <= br < Q(1,2) and 0 < xl <= xr and 0 <= eta < 1):
        raise ValueError("invalid root rectangle")
    cap = Q(107,75) * 100 * br / (xl * (1 - 2*br)**2)
    rows = []
    for n in cfg["cell_counts"]:
        if not isinstance(n,int) or n < 1:
            raise ValueError("invalid number of area cells")
        total = Q(0)
        for i in range(n):
            lo = Q(i,n)
            hi = Q(i+1,n)
            p = (1-hi**2) * (bl+(1-bl)*lo**2)
            left = 1-2*br-2*(1-br)*hi**2
            right = 1-2*bl-2*(1-bl)*lo**2
            dp = 2*lo*max(left,-right,Q(0))
            total += lower_square_root(xl*p+xl**2*dp**2/4)
        lower = 4*(1-eta)*total/n
        rows.append(dict(cells=n,area_lower_over_pi=str(lower),area_upper_over_pi=str(cap),
                         difference=str(lower-cap),strict_reversal=bool(lower>cap)))
        if lower > cap:
            break
    return dict(stages=rows,excludes_any_initial_image_for_this_exact_middle=rows[-1]["strict_reversal"])


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--config",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    cfg=json.loads(args.config.read_text())
    t=time.monotonic_ns()
    result=compare(cfg)
    result["exclusive_science_ns"]=time.monotonic_ns()-t
    result["inputs"]=cfg
    args.output.write_text(json.dumps(result,sort_keys=True,separators=(",",":"))+"\n")
    print("AREA_COMPARISON",json.dumps(result,sort_keys=True,separators=(",",":")),flush=True)
