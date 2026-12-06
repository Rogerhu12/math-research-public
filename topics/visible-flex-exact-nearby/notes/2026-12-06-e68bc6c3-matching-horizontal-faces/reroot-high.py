"""Change only the signed root pressures on a failed fourth-row overlap."""
import concurrent.futures
import gzip
import hashlib
import json
import os
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
full = here.parent / "2026-12-06-e68bc6c3-matching-full-sides"
high = here.parent / "2026-12-06-e68bc6c3-matching-high-strip"
sys.path.insert(0, str(full))
from payment import signed_root_states

face, encoded = map(int, sys.argv[1:3])
tight_low = 1100 <= encoded < 1132
wide_high = 1200 <= encoded < 1232
low_wide = tight_low or 900 <= encoded < 932
segment = encoded - (1100 if tight_low else 1200 if wide_high else 900 if low_wide else 700)
if face != (0 if low_wide else 1) or not 0 <= segment < 32 or sys.argv[3] != "0,1":
    raise ValueError("archived high fourth-row macro required")
prior = json.loads((here / f"reroot-{face}-{segment}.json").read_text())
if [(q["face"],q["segment"],q["half"]) for q in prior] != [(face,segment,0),(face,segment,1)]:
    raise ValueError("both previously checked halves required")
width,slope = (".0000825",".00043") if low_wide else (".0000855",".00042")
if tight_low:
    width,slope = (".0000815",".000335")
if wide_high:
    width,slope = (".0000897",".00033")
env = dict(os.environ,R422_TIGHT_LOW="1" if tight_low else "0",R422_WIDE_HIGH="1" if wide_high else "0",R422_FREQUENCY=str(face),R422_MOMENT="2",R422_HIGH_CLEARANCE="0" if low_wide else "1",R422_LOW_WIDE_CLEARANCE="1" if low_wide else "0")
work = pathlib.Path(env["RUNNER_TEMP"]) / f"revised-fourth-{face}-{segment}"
rows = work / "rows"
rows.mkdir(parents=True,exist_ok=True)

def run(script,*args,envextra=None,dest=None):
    cmd=["node",str(script),*map(str,args)]
    if dest:
        with open(dest,"w") as f:
            subprocess.run(cmd,env=env|(envextra or {}),cwd=here,stdout=f,check=True)
        return ""
    return subprocess.check_output(cmd,env=env|(envextra or {}),cwd=here,text=True)
def last(out):
    return json.loads(out.strip().splitlines()[-1])
def put(path,value):
    path.write_text(json.dumps(value,separators=(",",":")))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def parallel(f,args):
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        return list(pool.map(f,args))

knots=prior[0]["trialKnots"]
selected=[]
for tag,material in zip(("m","zero","p"),knots):
    folder=work/("surface-"+tag)
    inner=run(here/"ann-anchor.mjs",material,face,folder).strip().splitlines()[-1]
    root=run(here/"root-anchor.mjs",material,face,folder).strip().splitlines()[-1]
    selected.append([material,inner,root])
rim=last(run(here/"prices.mjs",work,2*face-1))
if rim["knots"]!=knots or int(rim["signedRimPrice"])<=0:
    raise ValueError("unpaid changed high rim")
rf=work/"rim.json";put(rf,rim)
spectrum=last(run(full/"joined-moments.mjs",work,width,rf))
for tag in ("zero","m","p"):
    run(high/"side-root-resample.mjs",work,rows,tag)
Y=json.loads((rows/"material-y.json").read_text())
trial=work/"trial.gz"
run(here/"ann-trial.mjs",work,trial)
with gzip.open(trial) as f:
    trial_hash=hashlib.sha256(f.read()).hexdigest()
baseline=last(run(high/"baseline-weight.mjs",trial,trial_hash))

def one(p):
    half=p["half"];g=p["geometryKnots"];c=g[1];h=(g[2]-g[0])/2
    tmp=work/str(half);tmp.mkdir(exist_ok=True)
    res=dict(face=face,segment=segment,half=half,geometryKnots=g,trialKnots=knots,selection=selected,trial=trial_hash,
             baseline=baseline,rim=rim,sigma=[width,slope],annularSource=p["job"])
    try:
        if not (g[0]==c-h and g[2]==c+h and p["trial"]==trial_hash and p["baseline"]==baseline and
                p["inner"]==[x[1] for x in selected] and p["rimControls"]==rim["controls"]):
            raise ValueError("old annular trial or unshifted root pressure differs")
        ag,rg=tmp/"ag.json",tmp/"rg.json"
        run(here/"geometry.mjs",c,h,ag,envextra={"R422_GEOMETRY":"annulus"})
        run(here/"geometry.mjs",c,h,rg,envextra={"R422_GEOMETRY":"root"})
        if (digest(ag),digest(rg))!=(p["annularGeometry"],p["rootGeometry"]):
            raise ValueError("archived true geometry differs")
        res.update(annularGeometry=digest(ag),rootGeometry=digest(rg))
        ann,polar=p["annular"],p["polar"]
        if not (ann["trial"]==trial_hash and ann["geometry"]==digest(ag) and int(ann["minAdmissible"])>0 and
                int(polar["upperGap"])>0>int(polar["lowerGap"]) and ann["to"]>=polar["rings"][-1]):
            raise ValueError("unpaid old annulus or regular pole")
        end=p["rootEnds"][0][0]
        if p["rootEnds"][1][0]!=end or any(st[1]!=Y[end] for st in p["rootEnds"]):
            raise ValueError("old second ring unavailable")
        def characteristic(sg):
            states,failed=signed_root_states(here/"root-check.mjs",tmp,env,rows,rg,sg,end,Y)
            if end not in states or failed:
                raise ValueError("new root stops at "+str(max(states,default=-1))+" "+str(failed))
            return states[end]
        res["rootEnds"]=parallel(characteristic,(-1,1))
        def scalar(sg):
            dest=tmp/f"scalar-{sg}.json"
            run(here/"scalar.mjs",rows,rg,sg,end,4096,40,32,dest=dest)
            return dest
        sf=parallel(scalar,(-1,1))
        correction_fields=None
        observer=[z[2] for z in res["rootEnds"]]
        mu=int(min(x["F"] for x in observer)*1000000)-1
        can_correct=mu>10 and max(x["e0"] for x in observer)<.0001 and max(x["e1"] for x in observer)<.003
        res["attempts"]=[]
        for old in p["pairs"]:
            area=int(old["physicalArea"])
            if not (ann["from"]<=old["y1"]<old["y2"]==Y[end] and
                    all(int(z)-area==int(x) for z,x in zip(old["preliminary"],old["net"]))):
                raise ValueError("old area on different physical rings")
            corners=last(run(here/"overlap.mjs",trial,rows,ag,envextra={"R422_LAST_ROOT_ROW":str(end),"R422_FIRST_ROOT_RADIUS":old["target"]}))
            if (corners["y1"],corners["y2"])!=(old["y1"],old["y2"]):
                raise ValueError("new overlap rings differ")
            cf=tmp/"circles.json";put(cf,corners)
            sums=[last(run(full/"scalar-sum.mjs",path,sg,cf)) for path,sg in zip(sf,(-1,1))]
            after=[int(z["scalarGainLower"])-int(c)-area for z,c in zip(sums,corners["required"])]
            a=dict(rings=[old["y1"],old["y2"]],physicalArea=str(area),rawNet=list(map(str,after)))
            if min(after)<=0 and can_correct:
                config={"mu":f"{mu/1000000:.6f}","e0":".0001","e1":".003","width":width+"000001",
                        "slope":slope,"face":face,"knots":knots,"first":corners["k1"],"end":end}
                cfg=tmp/"radial-config.json";put(cfg,config)
                if correction_fields is None:
                    correction_fields=tmp/"radial-fields.json"
                    run(here/"boost-fields.mjs",rows,correction_fields,cfg)
                extra=last(run(here/"boost-prices.mjs",correction_fields,cfg))
                if not (int(extra["minimumNormalizedResidual"])>0 and int(extra["minA"])>0 and extra["end"]==Y[end]):
                    raise ValueError("unpaid new radial addition")
                after=[value+int(extra["gainLower"]) for value in after]
                a.update(radial=extra,radialParameters=config)
            a["net"]=list(map(str,after));res["attempts"].append(a)
            if min(after)>0:
                res.update(overlap=corners,scalar=sums,polar=polar,annular=ann,net=a["net"],trueSignedFourthLower=rim["signedRimPrice"],
                           trueMomentIntervals=[[row["frequency"],*row["conditional"]] for row in spectrum["rows"]])
                break
        if "trueSignedFourthLower" not in res:
            raise ValueError("new pressure has insufficient paid crossing")
    except Exception as err:
        res["unpaid"]=str(err)
    print("FINAL_REROOT "+json.dumps(res,separators=(",",":")),flush=True)
    return "unpaid" not in res

if not all([one(p) for p in prior]):
    sys.exit(1)
