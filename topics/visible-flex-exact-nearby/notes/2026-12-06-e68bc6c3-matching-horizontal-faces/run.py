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
face, case = map(int, sys.argv[1:3])
if 700 <= case < 732 or 900 <= case < 932 or 1100 <= case < 1132 or 1200 <= case < 1232:
    os.execv(sys.executable,[sys.executable,str(here/"reroot-high.py"),*sys.argv[1:]])
if 300 <= case < 332:
    os.execv(sys.executable,[sys.executable,str(here/"root-boost.py"),*sys.argv[1:]])
wing = case in (800,801)
wide = 500 <= case < 531
fourth = wide or 100 <= case < 132
segment = case - 800 if wing else case - 500 if wide else case - 100 if fourth else case
medium = not fourth and segment in (2,13)
width = 3/8 if wing else 1/16 if fourth and not wide else 1/8
pieces = 6 if wing else 2
left = (-5/8 if segment == 0 else 1/4) if wing else -1 + segment * (1/16 if fourth else 1/8)
side = (-1 if segment == 0 else 1) if wing else (2*face - 1) if fourth else (-1 if segment < 8 else 1)
full = here.parent / "2026-12-06-e68bc6c3-matching-full-sides"
sys.path.insert(0,str(full))
from payment import pay
halves = list(map(int, sys.argv[3].split(",")))
if face not in (0, 1) or not 0 <= segment < (32 if fourth else 16) or not halves or any(not 0 <= i < pieces for i in halves):
    raise ValueError("material side, frequency segment, requested halves")
work = pathlib.Path(os.environ["RUNNER_TEMP"]) / f"horizontal-{face}-{case}"
rows = work / "rows"
rows.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, R422_FREQUENCY=str(face), R422_MOMENT="2" if fourth else "1", R422_MEDIUM="1" if medium else "0", R422_WING="1" if wing else "0")
tags = ("m", "zero", "p")
knots = [left + i * width/2 for i in range(3)]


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
rim_file = work / "rim-budget.json"
dump(rim_file,rim)
sigmas = [".00015",".00095"] if wing else [".0000746",".00070"] if fourth else [".00045",".0014"] if medium else [".000575",".00165"]
joined_rows = last_obj(node(full/"joined-moments.mjs",work,sigmas[0],rim_file))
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
max_end = len(Y) - 1
prior = readjson(here / "early-polar-receipt.json")
if not (.08 < Y[-1] < .083 and W[0] < Y[-1] < W[-1]):
    raise ValueError("missing common physical root overlap")


def one_half(half):
    center = left + width*(2*half+1)/(2*pieces)
    radius = width/(2*pieces)
    endpoints = [center-radius,center,center+radius]
    old = None if fourth or wing else next((r for r in prior if (r["face"],r["segment"],r["half"]) == (face,segment,half)),None)
    end = old["newLastRootRow"] if old else max_end
    if not (0 < end <= max_end and .06 < Y[end] < .083):
        raise ValueError("second physical root ring")
    tmp = work / f"half-{half}"
    tmp.mkdir(exist_ok=True)
    result = {"face": face, "case":case, "moment": 2 if fourth else 1, "senseSide": side, "segment": segment, "half": half, "geometryKnots": endpoints,
              "trialKnots": knots, "selection": selection, "trial": trial_sha, "rim": rim,
              "baseline": baseline, "sigma": sigmas}
    try:
        rg, ag = tmp / "root-geo.json", tmp / "ann-geo.json"
        node(here / "geometry.mjs", center, str(radius), rg, extra={"R422_GEOMETRY": "root"})
        node(here / "geometry.mjs", center, str(radius), ag, extra={"R422_GEOMETRY": "annulus"})
        result["rootGeometry"] = digest(rg)
        result["annularGeometry"] = digest(ag)
        failures = []
        radii = ("1.31", "1.29", "1.33", "1.27")
        if old:
            for key in ("geometryKnots","selection","trial","rootGeometry","annularGeometry","baseline"):
                if result[key] != old[key]:
                    raise ValueError("archived polar input changed: "+key)
            if any(old["rim"][k] != result["rim"][k] for k in ("s","knots","sha","controls","scale")):
                raise ValueError("archived polar pressure inputs changed")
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

        try:
            pay(result, node=node, parallel=parallel, last_obj=last_obj, dump=dump, working=tmp,
                shared=full, environment=env, trial=trial, ann_geo=ag, root_geo=rg, rows=rows,
                radii=Y, weights=W, requested_end=end, root_script=here / "root-check.mjs",
                scalar_script=here / "scalar.mjs", overlap_script=here / "overlap.mjs",
                annular_script=here / "ann-check.mjs")
        except ValueError as failure:
            if not (fourth or wing) or str(failure)!="no strictly paid pair of inner overlap crossings":
                raise
            attempt=next((c for c in result.get("circleAttempts",[]) if "net" in c),None)
            if not attempt:
                raise
            ce=result["rootEnds"]
            end_row=ce[0][0]
            if ce[1][0]!=end_row or any(z[1]!=attempt["y2"] for z in ce):
                raise ValueError("mismatched corrected end rings")
            mu_units=int(min(z[2]["F"] for z in ce)*1000000)-1
            if mu_units<=10 or max(z[2]["e0"] for z in ce)>=.0001 or max(z[2]["e1"] for z in ce)>=.003:
                raise ValueError("insufficient cumulative characteristic data")
            yr=Y.index(attempt["y1"])
            config={"mu":f"{mu_units/1000000:.6f}","e0":".0001","e1":".003","width":".00015000000001" if wing else ".00007460000001","slope":sigmas[1],
                    "face":face,"knots":knots,"first":yr,"end":end_row}
            cf=tmp/"radial-config.json"; ff=tmp/"radial-fields.json"
            dump(cf,config)
            node(here/"boost-fields.mjs",rows,ff,cf)
            added=last_obj(node(here/"boost-prices.mjs",ff,cf))
            if added["end"]!=Y[end_row] or int(added["minimumNormalizedResidual"])<=0 or int(added["minA"])<=0:
                raise ValueError("incomplete new radial addition")
            net=[int(q)+int(added["gainLower"]) for q in attempt["net"]]
            result.update(correctionParameters=config,radial=added,correctedPair=attempt,correctedNet=list(map(str,net)))
            if min(net)<=0:
                raise ValueError("insufficient radial addition on this material half")
            result["trueSignedFirstLower"]=rim["signedRimPrice"]
        result["trueMomentIntervals"] = [[row["frequency"],*row["conditional"]] for row in joined_rows["rows"]]
        if fourth:
            result["trueSignedFourthLower"] = result.pop("trueSignedFirstLower")
    except Exception as exc:
        result["unpaid"] = str(exc)
    print("FINAL_HORIZONTALCELL " + json.dumps(result, separators=(",", ":")), flush=True)
    return "unpaid" not in result


states = [one_half(h) for h in halves]
if not all(states):
    sys.exit(1)
