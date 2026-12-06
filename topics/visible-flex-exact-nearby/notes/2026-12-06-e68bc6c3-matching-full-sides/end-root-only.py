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
from payment import signed_root_states

side, segment = map(int, sys.argv[1:3])
early = (side,segment) == (-1,0)
if not early and (side,segment) != (1,31):
    raise ValueError("higher-pressure proof requires an archived two-ring end cell")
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
    root = node(here / "end-anchor.mjs", side, t, folder).strip().splitlines()[-1]
    selection.append([t, inner, root])
print("SELECTED", json.dumps(selection), flush=True)
rim = last_obj(node(here / "end-prices.mjs", work, side))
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
end = len(Y) - 1
if not (.08 < Y[-1] < .083 and W[0] < Y[-1] < W[-1]):
    raise ValueError("missing common physical root overlap")


def one_half(half):
    previous = readjson(here / ("early-end-annuli.json" if early else "late-end-annuli.json"))[half]
    end = previous["lastRow"] if early else len(Y)-1
    if not 0 < end < len(Y) or Y[end] != previous["areaRings"][1]:
        raise ValueError("archived second physical radius")
    center = (4 * segment + 2 * half + 1)/128
    endpoints = [center-1/128,center,center+1/128]
    tmp = work / f"half-{half}"
    tmp.mkdir(exist_ok=True)
    result = {"side":side,"segment":segment,"half":half,"geometryKnots":endpoints,
              "trialKnots":knots,"selection":selection,"trial":trial_sha,"rim":rim,
              "baseline":baseline,"sigma":[".000835" if early else ".00073",".0034" if early else ".0020"]}
    try:
        rg,ag = tmp/"root-geo.json",tmp/"ann-geo.json"
        node(high/"side-root-geometry.mjs",center,".0078125",rg)
        node(high/"side-ann-geometry.mjs",center,".0078125",ag)
        result["rootGeometry"],result["annularGeometry"] = digest(rg),digest(ag)
        for key in ("geometryKnots","trial","rootGeometry","annularGeometry","baseline"):
            if result[key] != previous[key]:
                raise ValueError("archived annulus input mismatch: "+key)
        if [z[1] for z in selection]!=previous["inner"] or rim["controls"]!=previous["rimControls"]:
            raise ValueError("changed annular selection or unshifted pressure")
        ann,polar = previous["annular"],previous["polar"]
        if early:
            attempt=previous["attempt"]
            if [attempt["y1"],attempt["y2"]] != previous["areaRings"] or attempt["target"]!=".040" or not (ann["from"]<=attempt["y1"]<attempt["y2"]<=ann["to"]):
                raise ValueError("previous physical first-pair coverage")
            area=int(attempt["physicalArea"])
            if not all(int(price)-area==int(net) for price,net in zip(attempt["preliminary"],attempt["net"])):
                raise ValueError("previous exact first-pair area")
        else:
            area=(6*int(ann["overlapIntegralRhoP"])+4)//5
        if str(area)!=previous["physicalArea"] or int(ann["minAdmissible"])<=0 or not (
                int(polar["upperGap"])>0 and int(polar["lowerGap"])<0):
            raise ValueError("archived annulus positivity, area or sphere signs")
        result.update(annular=ann,polar=polar,physicalArea=str(area),annularSourceJob=previous["job"])
        if early:
            result["annularAreaSource"]=previous["attempt"]
        def root(sg):
            states,failed=signed_root_states(here/"end-root.mjs",tmp,env,rows,rg,sg,end,Y)
            if failed is not None or end not in states:
                raise ValueError("new pressure does not reach the archived second circle; last verified "+str(max(states,default=-1))+"; "+str(failed))
            return states[end]
        result["rootEnds"]=parallel(root,(-1,1))
        cf=tmp/"circles.json"
        corners=last_obj(node(here/"overlap.mjs",trial,rows,ag,
                              extra={"R422_LAST_ROOT_ROW":str(end),"R422_FIRST_ROOT_RADIUS":".04"}))
        if [corners["y1"],corners["y2"]]!=previous["areaRings"]:
            raise ValueError("charged overlap changed")
        dump(cf,corners)
        def scalar(sg):
            path=tmp/f"end-scalar-{sg}.json"
            node(here/"end-scalar.mjs",rows,rg,sg,end,4096,40,32,dest=path)
            out=last_obj(node(here/"scalar-sum.mjs",path,sg,cf))
            path.unlink()
            return out
        summed=parallel(scalar,(-1,1))
        net=[int(z["scalarGainLower"])-int(c)-area for z,c in zip(summed,corners["required"])]
        result.update(overlap=corners,scalar=summed,net=list(map(str,net)))
        if early and min(net)<=0:
            observed=[z[2] for z in result["rootEnds"]]
            mu_units=int(min(z["F"] for z in observed)*1000000)-1
            if mu_units>10 and max(z["e0"] for z in observed)<.0001 and max(z["e1"] for z in observed)<.003:
                mu_text=f"{mu_units/1000000:.6f}"
                config={"mu":mu_text,"e0":".0001","e1":".003","width":".00083500000001","slope":".0034","axis":"frequency","material":side,"knots":knots,"first":corners["k1"],"end":end}
                config_file,field_file=tmp/"boost-parameters.json",tmp/"boost-field.json"
                dump(config_file,config)
                housing=here.parent/"2026-12-06-e68bc6c3-matching-horizontal-faces"
                node(housing/"boost-fields.mjs",rows,field_file,config_file)
                bonus=last_obj(node(housing/"boost-prices.mjs",field_file,config_file))
                if int(bonus["minimumNormalizedResidual"])<=0 or int(bonus["minA"])<=0 or bonus["end"]!=Y[end]:raise ValueError("unpaid end radial correction")
                net=[value+int(bonus["gainLower"]) for value in net]
                result.update(radial=bonus,net=list(map(str,net)))
        if min(net)<=0 or int(rim["signedRimPrice"])<=0:
            raise ValueError("higher-pressure root margin or true-input sign")
        result["trueSignedFirstLower"]=rim["signedRimPrice"]
    except Exception as ex:
        result["unpaid"]=str(ex)
    print("FINAL_SIDECELL "+json.dumps(result,separators=(",",":")),flush=True)
    return "unpaid" not in result

states=[one_half(h) for h in halves]
if not all(states):
    sys.exit(1)
