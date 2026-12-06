"""Certify one smaller hard disk, actual support balls and reflected-floor order.

Shares only the pinned true Enneper/lid kernel with the earlier q=.8662
window. No older field or partition is evaluated.
"""
import argparse
import hashlib
import importlib.util
import json
import time
from fractions import Fraction
from pathlib import Path

BASE = "r940_certify_a_thinner_eccentric_lid_with_a_wider_actual_core_and_keep_the_original_motion_witnesses.py"


def load_base(sha):
    path = Path(__file__).with_name(BASE)
    data = path.read_bytes()
    assert hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == sha
    spec = importlib.util.spec_from_file_location("smaller_rim_hard_geometry", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(c):
    start = time.monotonic()
    m = load_base(c["root_source_board"])
    m.ctx.prec = c["precision"]
    cover = m.Cover(c)
    p = cover.p
    # Price the actual larger R-balls directly, also enforcing all six hard
    # orders with this larger radius. Smaller required balls are nested.
    p["r"] = p["R"]
    todo = [(i, 3, j, 4) for i in range(8) for j in range(16)]
    passed = []
    unresolved = []
    count = 0
    while todo:
        desc = todo.pop()
        count += 1
        ip, dp, iv, dv = desc
        radius = p["q"]*m.box(ip, dp)
        v = 2*m.box(iv, dv) - 1
        hard, diameter, clearance = cover.intervals(radius, v, str(desc))
        rr = radius*radius
        x, A = radius-radius*rr/3, radius+radius*rr/3
        h = 2*p["R"]*radius/(1+rr)
        rho = m.root((h+x*v)**2 + A*A*m.pp(1-v*v))
        z = p["H"] + rr*v - p["R"]*(1-rr)/(1+rr)
        floor = p["roll"]+2*p["ramp"]+m.root(
            (p["roll"]+p["R"])**2-m.pp(p["hole"]-rho-p["ramp"])**2)
        gap = z-floor
        assert m.finite(gap)
        if hard and gap > p["core_gap_floor"]:
            passed.append([*desc,diameter,clearance,m.lower(gap)])
        elif max(dp, dv) >= c["maximum_depth"] or count >= c["maximum_evaluations"]:
            unresolved.append(desc)
        elif dp <= dv:
            todo.extend([(2*ip, dp+1, iv, dv), (2*ip+1, dp+1, iv, dv)])
        else:
            todo.extend([(ip, dp, 2*iv, dv+1), (ip, dp, 2*iv+1, dv+1)])
    area = sum(Fraction(1, 1 << (d[1]+d[3])) for d in passed)
    unarea = sum(Fraction(1, 1 << (d[1]+d[3])) for d in unresolved)
    assert area+unarea == 1
    out = Path("positive-smaller-rim-hard-certificate")
    out.mkdir(exist_ok=True)
    (out/"complete-partition.json").write_text(json.dumps(
        {"leaves": passed, "unresolved": unresolved}, separators=(",",":"))+"\n")
    summary = dict(evaluated=count, passed=len(passed), unresolved=len(unresolved),
                   area=str(area), diameter_upper=max(x[4] for x in passed),
                   six_hard_ball_gap=min(x[5] for x in passed),
                   entire_cap_above_floor=min(x[6] for x in passed),
                   seconds=time.monotonic()-start)
    (out/"result.json").write_text(json.dumps(summary,indent=2)+"\n")
    (out/"parameters.json").write_text(json.dumps(c,indent=2)+"\n")
    print("SMALLER_RIM_POSITIVE_HARD_WINDOW",json.dumps(summary,allow_nan=False),flush=True)
    assert area == 1 and not unresolved


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("config", type=Path)
    run(json.loads(parser.parse_args().config.read_text()))
