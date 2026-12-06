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
side, segment = map(int, sys.argv[1:3])
halves = list(map(int, sys.argv[3].split(",")))
if side not in (-1, 1) or not 0 <= segment < 32 or not halves or any(i not in (0, 1) for i in halves):
    raise ValueError("material side, frequency segment, requested halves")
work = pathlib.Path(os.environ["RUNNER_TEMP"]) / f"side-{side}-{segment}"
rows = work / "rows"
rows.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, R422_MATERIAL=str(side), R422_EIGHTH=str(segment // 4))
tags = ("m", "zero", "p")
knots = [(2 * segment + i) / 64 for i in range(3)]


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
for t, tag in zip(knots, tags):
    folder = work / ("surface-" + tag)
    inner = node(high / "side-ann-anchor.mjs", side, t, folder).strip().splitlines()[-1]
    root = node(high / "side-wide-anchor.mjs", side, t, folder).strip().splitlines()[-1]
    selection.append([t, inner, root])
print("SELECTED", json.dumps(selection), flush=True)
rim = last_obj(node(high / "side-wide-prices.mjs", work, side))
for tag in ("zero", "m", "p"):
    node(high / "side-root-resample.mjs", work, rows, tag)
trial = work / "trial.gz"
node(high / "side-ann-trial.mjs", work, trial)
with gzip.open(trial) as stream:
    blob = stream.read()
    trial_sha = hashlib.sha256(blob).hexdigest()
    shape = json.loads(blob)
    W = shape["W"]
    del shape, blob
baseline = last_obj(node(high / "baseline-weight.mjs", trial, trial_sha))
Y = readjson(rows / "material-y.json")
max_end = len(Y) - 1
prior = readjson(here / "first-failed-collars.json")
if not (.08 < Y[-1] < .083 and W[0] < Y[-1] < W[-1]):
    raise ValueError("missing common physical root overlap")


def one_half(half):
    center = (4 * segment + 2 * half + 1) / 128
    endpoints = [center - 1 / 128, center, center + 1 / 128]
    old = next((r for r in prior if (r["side"],r["segment"],r["half"]) == (side,segment,half)), None)
    end = old["newLastRootRow"] if old else max_end
    if not (0 < end <= max_end and .06 < Y[end] < .083):
        raise ValueError("second physical root ring")
    tmp = work / f"half-{half}"
    tmp.mkdir(exist_ok=True)
    result = {"side": side, "segment": segment, "half": half, "geometryKnots": endpoints,
              "trialKnots": knots, "selection": selection, "trial": trial_sha, "rim": rim,
              "baseline": baseline, "sigma": [".000575", ".00165"]}
    try:
        rg, ag = tmp / "root-geo.json", tmp / "ann-geo.json"
        node(high / "side-root-geometry.mjs", center, ".0078125", rg)
        node(high / "side-ann-geometry.mjs", center, ".0078125", ag)
        result["rootGeometry"] = digest(rg)
        result["annularGeometry"] = digest(ag)
        failures = []
        radii = ("1.31", "1.29", "1.33", "1.27")
        if old:
            for key in ("geometryKnots","selection","trial","rootGeometry","annularGeometry","baseline","rim"):
                if result[key] != old[key]:
                    raise ValueError("archived polar input changed: "+key)
            if int(old["polar"]["upperGap"]) <= 0 or int(old["polar"]["lowerGap"]) >= 0:
                raise ValueError("archived polar signs")
            result["polar"] = old["polar"]
            result["polarSourceJob"] = old["job"]
            radii = ()
        for radius in radii:
            try:
                result["polar"] = last_obj(node(here / "polar.mjs", trial, ag, extra={"R422_POLAR_RADIUS": radius}))
                break
            except RuntimeError as ex:
                failures.append(str(ex))
        if "polar" not in result:
            raise ValueError("polar circles: " + " | ".join(failures))

        def root(sg):
            out = node(high / "side-wide-check.mjs", rows, rg, sg, end, 4096, 40, 32)
            last = [json.loads(l[4:]) for l in out.splitlines() if l.startswith("row ")][-1]
            if last[0] != end or last[1] != Y[end] or last[2]["F"] <= 0:
                raise ValueError("incomplete root collar")
            return last

        result["rootEnds"] = parallel(root, (-1, 1))
        cf = tmp / "circles.json"
        result["overlap"] = last_obj(node(here / "overlap.mjs", trial, rows, ag, extra={"R422_LAST_ROOT_ROW": str(end)}))
        dump(cf, result["overlap"])

        def scalar(sg):
            name = tmp / f"scalar-{sg}.json"
            node(high / "side-wide-scalar.mjs", rows, rg, sg, end, 4096, 40, 32, dest=name)
            total = last_obj(node(here / "scalar-sum.mjs", name, sg, cf))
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
            node(high / "side-ann-check.mjs", trial, ag, ids, dest=leaves)
            p = last_obj(node(here / "transfer.mjs", leaves, first, stop, cf))
            p.update(trial=trial_sha, geometry=result["annularGeometry"], total=total,
                     leftBoundary=W[0], rightBoundary=W[-1], knots=endpoints)
            dump(parts_dir / f"part-{j}.json", p)
            leaves.unlink()
            return j

        parallel(part, range(count))
        ann = last_obj(node(here / "join.mjs", parts_dir))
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
    print("FINAL_SIDECELL " + json.dumps(result, separators=(",", ":")), flush=True)
    return "unpaid" not in result


states = [one_half(h) for h in halves]
if not all(states):
    sys.exit(1)
