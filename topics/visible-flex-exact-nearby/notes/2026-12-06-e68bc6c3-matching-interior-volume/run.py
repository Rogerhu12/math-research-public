"""Run a fresh one-metric R431 comparison at the fixed interior R422 point."""
import concurrent.futures
import gzip
import hashlib
import json
import os
import pathlib
import subprocess
import tempfile

here = pathlib.Path(__file__).resolve().parent
notes = here.parent
model = notes / "2026-12-06-e68bc6c3-matching-pulse-center"
source = pathlib.Path(tempfile.mkdtemp(prefix="interior-checked-", dir=notes))
work = pathlib.Path(os.environ["RUNNER_TEMP"]) / "interior-volume"
work.mkdir(parents=True, exist_ok=True)
t, s = ".4375", ".25"
epsilon, slope = ".00013", ".00067"
bound_names = {"common.mjs":"9a447c73e59ff0568904c913c59d594ce744089a","inner-check.mjs":"3136643a60978c4120dc1f3149ea52bdf0e7e627","join.mjs":"a5bb130bc1f18ee84ea9adfd30d6a6e7bb7ff986","metric-table.mjs":"f41ec60e46dcacdb383f02df196488d92e9cc2ac","root-check.mjs":"0084accf42d97090933558ec90aa08eaa8e5e426","select.mjs":"3288bee64ebc4de8ec5af5893d4bffcb55b35557"}
code = {}
for name, expected in bound_names.items():
    raw = (model / name).read_bytes()
    if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != expected:
        raise ValueError("upstream comparison changed: " + name)
    code[name] = raw.decode()


def patch(name, old, new):
    if code[name].count(old) != 1:
        raise ValueError(f"ambiguous source substitution {name}: {old}")
    code[name] = code[name].replace(old, new)


def run(name, *args):
    result = subprocess.run(["node", str(source / name), *map(str,args)], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(name + " " + result.stdout[-2300:] + " " + result.stderr[-1500:])
    return result.stdout.strip()


def jobs(commands):
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        pending = {pool.submit(run, name, *args): name for name,args in commands}
        errors = []
        for future in concurrent.futures.as_completed(pending):
            try:
                result = future.result()
                print("CHECK", pending[future], result[-1200:], flush=True)
            except Exception as err:
                errors.append(str(err))
        if errors:
            raise RuntimeError("\n".join(errors))


patch("common.mjs", "const width = .000066", "const width = "+epsilon)
patch("common.mjs", "const slope = .0006", "const slope = "+slope)
patch("common.mjs", 'interval("2.9944369909")[0],interval("2.9944369913")[1]', 'interval("3.2235272012")[0],interval("3.2235272034")[1]')
patch("common.mjs", "profileFour(y,interval(0),interval(0))", 'profileFour(y,interval(".4375"),interval(".25"))')
patch("select.mjs", "return d<.022?12:d<.032?4:1;", "return y<.09&&kind==='root'?12:d<.022?12:d<.032?4:1;".replace("kind==='root'", "par.rootMesh"))
patch("select.mjs", "par.om=5.3+.8*t;", "par.rootMesh=stage==='root';par.om=5.3+.8*t;")
patch("select.mjs", "(.000066-.0006*geom.y)", "("+epsilon+"-"+slope+"*geom.y)")
patch("select.mjs", "q.y>=.607&&q.y<=.628", "Math.abs(q.y-Math.PI/par.om)<.020||Math.abs(q.y-par.c-Math.PI/par.om)<.020")
patch("select.mjs", "floor:1.3e-6", "floor:1.85e-6")
patch("inner-check.mjs","if(nn.length!==579||weights.length!==2891)", "if(nn.length<400||weights.length!==5*(nn.length-1)+1||weights.some((v,i)=>i&&v[0]<=weights[i-1][0]))")
for name in ("common.mjs","select.mjs","metric-table.mjs"):
    (source / name).write_text(code[name])
print("METRIC", json.loads((here / "amplitude.json").read_text()), flush=True)
jobs([("select.mjs",(stage,work,t,s)) for stage in ("root","inner")]+[("metric-table.mjs",(work,))])
table_sha = hashlib.sha256((work/"metric-table.json").read_bytes()).hexdigest()
print("TABLE_SHA",table_sha,flush=True)
patch("inner-check.mjs","0b489507323542ab467aa410d7376563e2edd8c4f31297a02d5df1fb7d5241eb",table_sha)
with gzip.open(work/"root.json.gz") as f:
    selected = json.load(f)
with gzip.open(work/"inner.json.gz") as f:
    inner = json.load(f)
Y = [v["y"] for v in selected["means"]]
k1,k2 = [next(i for i,y in enumerate(Y) if y>=target) for target in (.04,.08)]
if not (.04 <= Y[k1] <= .041 and .08 <= Y[k2] <= .0815 and inner["nodes"][0]["y"] < Y[k1] < Y[k2] < inner["nodes"][-1]["y"]):
    raise ValueError("missing root/annulus overlap")
patch("common.mjs","const crossings = [396, 436]",f"const crossings = [{k1}, {k2}]")
patch("root-check.mjs","root.length<437","root.length<=crossings[1]")
for old,new in (("[396,436]",f"[{k1},{k2}]"),("root[396].y",f"root[{k1}].y"),("root[436].y",f"root[{k2}].y")):
    patch("join.mjs",old,new)
code["join.mjs"]=code["join.mjs"].replace("[436]",f"[{k2}]").replace("[396]",f"[{k1}]")
cut=code["join.mjs"].index("if(!margin.every")
code["join.mjs"]=code["join.mjs"][:cut]+'''if(!margin.every(v=>Number.isFinite(v)&&v>0))throw Error("unpaid genuine crossing "+margin);
console.log("JOINED "+JSON.stringify({first,last,knots:knots.length,net:margin}));
'''
for name in ("common.mjs","inner-check.mjs","root-check.mjs","join.mjs"):
    (source/name).write_text(code[name])
segments=len(inner["weights"])-1
print("SHAPE",json.dumps({"crossings":[k1,k2],"radii":[Y[k1],Y[k2]],"annular":segments,"press":selected["root"][0]["P"]}),flush=True)
prior_path = here / "prior.json"
if not prior_path.exists():
    jobs([("inner-check.mjs",(work,"polar"))]+[("root-check.mjs",(work,sg)) for sg in (-1,1)]
         +[("inner-check.mjs",(work,"annulus",r,4,0,segments)) for r in range(4)])
    print(run("join.mjs",work),flush=True)
else:
    # The original four exhaustive annular scans ended with the complete
    # failure lists. Only a changed left weight needs a new sign comparison.
    prior = json.loads(prior_path.read_text())
    for phase in ("root","inner"):
        with gzip.open(work / (phase+".json.gz")) as handle:
            if hashlib.sha256(handle.read()).hexdigest() != prior[phase]:
                raise ValueError("prior trial identity mismatch for " + phase)
    if (table_sha != prior["metric"] or segments != prior["originalWeightCells"]
            or selected["root"][0]["P"] != prior["press"] or [k1,k2] != [396,596]):
        raise ValueError("prior metric or physical rim mismatch")
    for sg,receipt in prior["rootEnds"].items():
        (work / ("hj-"+sg+".json")).write_text(json.dumps(receipt))
    cut_leaf = 190
    if max(prior["annularLastFailure"].values()) >= cut_leaf:
        raise ValueError("old failure on unchanged side")
    cutoff = inner["weights"][cut_leaf][0]
    for knot in inner["weights"][:cut_leaf]:
        knot[1] += .000020 * (cutoff-knot[0])
    with gzip.open(work / "inner.json.gz","wt",compresslevel=2) as handle:
        json.dump(inner,handle,separators=(",",":"),allow_nan=False)
    print("REPAIRED_WEIGHT",cut_leaf,cutoff,flush=True)
    print(run("join.mjs",work),flush=True)
    jobs([("inner-check.mjs",(work,"annulus",r,4,0,cut_leaf)) for r in range(4)])
