import concurrent.futures
import gzip
import hashlib
import json
import os
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
high = here.parent / "2026-12-06-e68bc6c3-matching-high-strip"
face, segment = map(int, sys.argv[1:3])
side = -1 if segment < 8 else 1
full = here.parent / "2026-12-06-e68bc6c3-matching-full-sides"
halves = list(map(int, sys.argv[3].split(",")))
if face not in (0, 1) or not 0 <= segment < 16 or not halves or any(i not in (0, 1) for i in halves):
    raise ValueError("material side, frequency segment, requested halves")
work = pathlib.Path(os.environ["RUNNER_TEMP"]) / f"horizontal-{face}-{segment}"
rows = work / "rows"
rows.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, R422_FREQUENCY=str(face))
tags = ("m", "zero", "p")
knots = [-1 + (2 * segment + i) / 16 for i in range(3)]


def tidy(s):
    lines = [a for a in s.splitlines() if a and not a.startswith("data:") and len(a) < 1300]
    return "\n".join(lines[-5:])


def node(script, *args, dest=None, extra=None):
    cmd = ["node", str(script)] + list(map(str, args))
    with (open(dest, "w") if dest else open(os.devnull, "w")) as fp:
        r = subprocess.run(cmd, cwd=here, env=env | (extra or {}), stdout=fp if dest else subprocess.PIPE,
                           stderr=subprocess.PIPE, text=True, check=False)
    if r.returncode:
        raise RuntimeError(f"{script.name} ({r.returncode}): {tidy(r.stderr)} {tidy(r.stdout or '')}")
    return r.stdout or ""


def readjson(p):
    return json.loads(p.read_text())


def dump(p, data):
    p.write_text(json.dumps(data, separators=(",", ":")))


def parallel(fun, args, workers=2):
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(fun, args))


def last_obj(out):
    return json.loads(out.strip().splitlines()[-1])


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


selection = []
for material, tag in zip(knots, tags):
    folder = work / ("surface-" + tag)
    inner = node(here / "ann-anchor.mjs", material, face, folder).strip().splitlines()[-1]
    root = node(here / "root-anchor.mjs", material, face, folder).strip().splitlines()[-1]
    selection.append([material, inner, root])
print("SELECTED", json.dumps(selection), flush=True)
rim = last_obj(node(here / "prices.mjs", work, side))
for tag in ("zero", "m", "p"):
    node(high / "side-root-resample.mjs", work, rows, tag)
trial = work / "trial.gz"
node(here / "ann-trial.mjs", work, trial)
with gzip.open(trial) as stream:
    blob = stream.read()
    trial_sha = hashlib.sha256(blob).hexdigest()
    shape = json.loads(blob)
    W = shape["W"]
    del shape, blob
baseline = last_obj(node(high / "baseline-weight.mjs", trial, trial_sha))
Y = readjson(rows / "material-y.json")
end = len(Y) - 1
if not (.08 < Y[-1] < .083 and W[0] < Y[-1] < W[-1]):
    raise ValueError("missing common physical root overlap")


def one_half(half):
    center = -1 + (4 * segment + 2 * half + 1) / 32
    endpoints = [center - 1 / 32, center, center + 1 / 32]
    tmp = work / f"half-{half}"
    tmp.mkdir(exist_ok=True)
    result = {"face": face, "senseSide": side, "segment": segment, "half": half, "geometryKnots": endpoints,
              "trialKnots": knots, "selection": selection, "trial": trial_sha, "rim": rim,
              "baseline": baseline, "sigma": [".000575", ".00165"]}
    try:
        rg, ag = tmp / "root-geo.json", tmp / "ann-geo.json"
        node(here / "geometry.mjs", center, ".03125", rg, extra={"R422_GEOMETRY": "root"})
        node(here / "geometry.mjs", center, ".03125", ag, extra={"R422_GEOMETRY": "annulus"})
        result["rootGeometry"] = digest(rg)
        result["annularGeometry"] = digest(ag)
        failures = []
        for radius in ("1.31", "1.29", "1.33", "1.27"):
            try:
                result["polar"] = last_obj(node(here / "polar.mjs", trial, ag, extra={"R422_POLAR_RADIUS": radius}))
                break
            except RuntimeError as ex:
                failures.append(str(ex))
        if "polar" not in result:
            raise ValueError("polar circles: " + " | ".join(failures))

        def root(sg):
            out = node(here / "root-check.mjs", rows, rg, sg, end, 4096, 40, 32)
            last = [json.loads(l[4:]) for l in out.splitlines() if l.startswith("row ")][-1]
            if last[0] != end or last[1] != Y[-1] or last[2]["F"] <= 0:
                raise ValueError("incomplete root collar")
            return last

        result["rootEnds"] = parallel(root, (-1, 1))
        cf = tmp / "circles.json"
        result["overlap"] = last_obj(node(here / "overlap.mjs", trial, rows, ag))
        dump(cf, result["overlap"])

        def scalar(sg):
            name = tmp / f"scalar-{sg}.json"
            node(here / "scalar.mjs", rows, rg, sg, end, 4096, 40, 32, dest=name)
            total = last_obj(node(full / "scalar-sum.mjs", name, sg, cf))
            name.unlink()
            return total

        result["scalar"] = parallel(scalar, (-1, 1))
        before_annulus = [int(a["scalarGainLower"]) - int(b) for a, b in zip(result["scalar"], result["overlap"]["required"])]
        result["preliminaryAreaPrices"] = list(map(str, before_annulus))
        print("ROOT_AND_POLAR", json.dumps({"side": side, "segment": segment, "half": half, "preliminaryAreaPrices": result["preliminaryAreaPrices"]}), flush=True)
        if min(before_annulus) <= 0:
            raise ValueError("root crossing unavailable before annular addition")
        parts_dir = tmp / "parts"
        parts_dir.mkdir(exist_ok=True)
        total = len(W) - 1
        count = 4

        def part(j):
            first, stop = total * j // count, total * (j + 1) // count
            ids = ",".join(map(str, range(first, stop)))
            leaves = tmp / f"leaves-{j}"
            node(here / "ann-check.mjs", trial, ag, ids, dest=leaves)
            p = last_obj(node(full / "transfer.mjs", leaves, first, stop, cf))
            p.update(trial=trial_sha, geometry=result["annularGeometry"], total=total,
                     leftBoundary=W[0], rightBoundary=W[-1], knots=endpoints)
            dump(parts_dir / f"part-{j}.json", p)
            leaves.unlink()
            return j

        parallel(part, range(count))
        ann = last_obj(node(full / "join.mjs", parts_dir))
        if ann["trial"] != trial_sha or ann["geometry"] != result["annularGeometry"]:
            raise ValueError("annular signature")
        result["annular"] = ann
        area = (6 * int(ann["overlapIntegralRhoP"]) + 4) // 5
        result["physicalArea"] = str(area)
        net = [q - area for q in before_annulus]
        result["net"] = list(map(str, net))
        if min(net) <= 0 or int(rim["signedRimPrice"]) <= 0:
            raise ValueError("insufficient physical crossing or moment margin")
        result["trueSignedFirstLower"] = rim["signedRimPrice"]
    except Exception as exc:
        result["unpaid"] = str(exc)
    print("FINAL_HORIZONTALCELL " + json.dumps(result, separators=(",", ":")), flush=True)
    return "unpaid" not in result


states = [one_half(h) for h in halves]
if not all(states):
    sys.exit(1)
