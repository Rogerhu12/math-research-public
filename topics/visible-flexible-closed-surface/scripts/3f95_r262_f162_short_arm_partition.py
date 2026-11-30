#!/usr/bin/env python3
"""Recheck all radial leaves of a directed f162 shortened-arm position, including inherited geometry."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace


SHA = {
    "original_partition": "688082d413f44e27d3ce49914a4fd1e35390a96695ae147286947ae4ce68d1af",
    "wrapper": "352c46ce5e4139f08d5c434dec630b0c191dc4d0f7081723b6435e3c144ebacb",
    "modified_arch": "23fa83ad1ea31eafe723428755c1b193bd11004b6f86e533a20b7138bd859577",
    "modified_residual": "e556bf06e3c334975f36ffc502ba6acf0dc8c8321ebb1d0a7ed6978610400dcf",
    "modified_main": "b95ccf4cc97e7436ddd4fe1596a3dc678e8f3cd61555231927e0fe5549fe3587",
}
METRIC = "5725e8540481828f1d02a133f7005b02986370bf6e5ea36a0b7b02b9f2e3b418"
R372 = "62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5"
FITTED = "c180c003f043eb3539ab78d845521fefb3998dcf1ee59dc4092e13f37125fe1d"
F162 = "f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352"


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def kernel(path):
    if sha(path) != SHA["original_partition"]:
        raise ValueError("Changed underlying integer leaf partition")
    s = path.read_text()
    pairs = [
        ("b[1] > .115", "b[1] > .1062"),
        ("b[3] > .115", "b[3] > .1062"),
        ("b[4] < 1.879", "b[4] < 1.707571"),
        ("b[5] < 3.759", "b[5] < 3.634859"),
    ]
    for a, b in pairs:
        if s.count(a) != 1:
            raise ValueError(("Changed eight-gate row", a))
        s = s.replace(a, b)
    d = {"__name__":"short_arm_complete_partition", "__file__":str(path)}
    exec(compile(s, str(path), "exec"), d)
    return SimpleNamespace(cover=d["cover"])


def identities(work, packet, selection):
    seen = set()
    proof_key = None
    while True:
        work = work.resolve()
        if work in seen:
            raise ValueError("Cyclic geometry coverage")
        seen.add(work)
        end = read(work/"final.json")
        ident = read(work/"identity.json")
        m = ident.get("short_arm_certificate", {})
        if (ident != end["identity"] or ident["mode"] not in ("both","geometry") or
            m.get("metric") != METRIC or m["family"] != selection["complete_family"] or
            any(m.get(k) != SHA[k] for k in ("wrapper","modified_main","modified_arch","modified_residual")) or
            ident["modules"][0] != SHA["modified_arch"] or ident["modules"][4] != SHA["modified_residual"] or
            ident["target"] != R372 or ident["base"] != FITTED or ident["packet"] != packet or
            (ident["field"],ident["coefficient"]) != (selection["field"],selection["coefficient"])):
            raise ValueError("A paid partition has a different geometry evaluator, arm budget or physical position")
        b = m["budget"]
        if (b["absolute_reach"], b["curvature"], b["support"], b["min_height"],
            b["max_nonarm_norm"], b["max_mixed_at_2_194"]) != (.1062, 9.41, .1062, .348, 1.707571, 3.634859):
            raise ValueError("The held-arm and normal-segment budget changed")
        k = [m,ident["modules"][:7],ident["field"],ident["coefficient"],ident["donor"],ident["charts"]]
        if proof_key is None:
            proof_key = k
        elif k != proof_key:
            raise ValueError("Mixed forest on the purported same physical surface")
        if not ident.get("prior_geometry_sha256"):
            if ident["mode"] != "both":
                raise ValueError("The root cover has no whole metric enclosure")
            return
        if ident["mode"] != "geometry":
            raise ValueError("Only geometry refinements inherit rows")
        work = work/end["prior_geometry_work"]


def verify(o):
    selected, position = read(o.selection), read(o.position)
    if (selected["complete_metric"] != METRIC or selected["nonarm"] != R372 or selected["parent"] != F162 or
        (selected["field"],selected["coefficient"]) != (position["actual"],position["final_coefficient"]) or
        position["target"] != R372 or position["base_packet"] != FITTED):
        raise ValueError("The full archived position differs from the shortened-arm search result")
    identities(o.work, sha(o.position), selected)
    result = kernel(o.scripts/"3f95_short_toroidal_stage_outputs.py").cover(o.work)
    if result["full_gram_upper"] is None:
        raise ValueError("The whole radial partition has no Gram bound")
    result.update(complete_metric=METRIC, complete_family=selected["complete_family"],
                  geometry_reach=.1062, principal_curvature=9.41,
                  observer_selection=sha(o.selection), position_packet=sha(o.position))
    if o.out:
        o.out.write_text(json.dumps(result, separators=(",",":"), allow_nan=False)+"\n")
    print(json.dumps(dict(stage="actual_short_arm_authenticated_leaf_partition", **result),
                     separators=(",",":"), allow_nan=False), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("scripts","selection","position","work"):
        parser.add_argument("--"+key, type=Path, required=True)
    parser.add_argument("--out", type=Path)
    verify(parser.parse_args())
