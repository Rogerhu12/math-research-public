import hashlib
import gzip
import json
import os
import pathlib
import subprocess
import sys

here=pathlib.Path(__file__).resolve().parent
full=here.parent/"2026-12-06-e68bc6c3-matching-full-sides"
high=here.parent/"2026-12-06-e68bc6c3-matching-high-strip"
face,encoded=map(int,sys.argv[1:3])
segment=encoded-300
prior=json.loads((here/f"boost-{face}-{segment}.json").read_text())
if [p["half"] for p in prior]!=[0,1] or sys.argv[3]!="0,1":
    raise ValueError("both archived halves required")
env=dict(os.environ,R422_FREQUENCY=str(face),R422_MOMENT="2")
work=pathlib.Path(env["RUNNER_TEMP"])/f"boost-{face}-{segment}"
rows=work/"rows"
rows.mkdir(parents=True,exist_ok=True)
def run(path,*args):
    return subprocess.check_output(["node",str(path),*map(str,args)],cwd=here,env=env,text=True)
def write(path,obj):
    path.write_text(json.dumps(obj,separators=(",",":")))
first=prior[0]
for p in prior:
    if p["face"]!=face or p["segment"]!=segment or p["sigma"]!=[".0000746",".00070"] or p["knots"]!=first["knots"] or p["selection"]!=first["selection"] or p["rim"]!=first["rim"]: raise ValueError("old common pressure")
    if not int(p["polar"]["upperGap"])>0>int(p["polar"]["lowerGap"]) or int(p["annular"]["minAdmissible"])<=0: raise ValueError("old annular or polar signs")
    c=p["firstPair"]; a=int(c["physicalArea"])
    if c["target"]!=".040" or not p["annular"]["from"]<=c["y1"]<c["y2"]<=p["annular"]["to"] or not all(int(x)-a==int(y) for x,y in zip(c["preliminary"],c["net"])): raise ValueError("physical overlap areas")
    if p["rootEnds"][0][1]!=c["y2"] or p["rootEnds"][1][1]!=c["y2"] or c["y1"]!=first["firstPair"]["y1"] or c["y2"]!=first["firstPair"]["y2"] or int(p["rim"]["signedRimPrice"])<=0: raise ValueError("unbound root rows or rim price")
for i,(tag,s) in enumerate(zip(("m","zero","p"),first["knots"])):
    folder=work/("surface-"+tag)
    select=run(here/"root-anchor.mjs",s,face,folder).strip().splitlines()[-1]
    if select!=first["selection"][i][2]: raise ValueError("changed root anchor")
    raw=gzip.decompress((folder/"root.json.gz").read_bytes())
    if hashlib.sha256(raw).hexdigest()!=first["rim"]["sha"][i]: raise ValueError("root anchor digest")
for tag in ("zero","m","p"):run(high/"side-root-resample.mjs",work,rows,tag)
Y=json.loads((rows/"material-y.json").read_text());outer=first["firstPair"]
end=Y.index(outer["y2"]);lo=Y.index(outer["y1"])
states=[st for p in prior for st in p["rootEnds"]]
if any(st[0]!=end or st[2]["e0"]>=.00001 or st[2]["e1"]>=.0006 or st[2]["F"]<=.00021 for st in states): raise ValueError("cumulative true angular derivative or signed residual guard")
mu=".00042" if min(st[2]["F"] for st in states)>.00042 else ".00021"
cfg={"mu":mu,"e0":".00001","e1":".0006","width":".00007460000001","slope":".00070","face":face,"knots":first["knots"],"first":lo,"end":end}
config=work/"config.json";write(config,cfg);fields=work/"fields.json"
run(here/"boost-fields.mjs",rows,fields,config)
correction=json.loads(run(here/"boost-prices.mjs",fields,config))
if correction["end"]!=Y[end] or int(correction["minimumNormalizedResidual"])<=0 or int(correction["minA"])<=0:raise ValueError("incomplete radial correction")
gain=int(correction["gainLower"])
rimfile=work/"rim.json";write(rimfile,first["rim"])
spectra=json.loads(run(full/"joined-moments.mjs",work,first["sigma"][0],rimfile))
for p in prior:
    net=[int(x)+gain for x in p["firstPair"]["net"]]
    row={"face":face,"segment":segment,"half":p["half"],"geometryKnots":p["geometryKnots"],"trial":p["trial"],"rootGeometry":p["rootGeometry"],"annularGeometry":p["annularGeometry"],"sourceJob":p["job"],"sources":first["rim"]["sha"],"guards":cfg,"radial":correction,"net":list(map(str,net))}
    if min(net)>0:
        row["trueSignedFourthLower"]=first["rim"]["signedRimPrice"]
        row["trueMomentIntervals"]=[[z["frequency"],*z["conditional"]] for z in spectra["rows"]]
    print("FINAL_BOOST "+json.dumps(row,separators=(",",":")),flush=True)
    if min(net)<=0:sys.exit(1)
