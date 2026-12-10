"""Read the actual accepted/failed extended-integral artifacts, without repeating science."""
import hashlib,io,json,os,subprocess,sys,time,urllib.request,zipfile
from pathlib import Path
import numpy as np

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    url="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(cfg["artifact_id"])+"/zip"
    for attempt in range(5):
        try:
            req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"actual-extended-history"})
            req.add_unredirected_header("Authorization","Bearer "+os.environ["GH_TOKEN"])
            with urllib.request.urlopen(req,timeout=120) as response:data=response.read()
            break
        except Exception:
            if attempt==4:raise
            time.sleep(3**attempt)
    assert hashlib.sha256(data).hexdigest()==cfg["artifact_zip_sha256"]
    report={"run":os.environ["GITHUB_RUN_ID"],"trigger":os.environ["GITHUB_SHA"],"parent_artifact":cfg["artifact_id"],"states":[],"histories":[]}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        def member(name):
            names=[n for n in archive.namelist() if Path(n).name==name];assert len(names)==1
            return archive.read(names[0])
        for name,expected in cfg["states"].items():
            raw=member(name);assert hashlib.sha256(raw).hexdigest()==expected
            a=np.load(io.BytesIO(raw),allow_pickle=False)
            z=a["state_decimal"].astype(np.longdouble);K,N=int(a["K"]),int(a["N"])
            row={"member":name,"sha256":expected,"K":K,"N":N,"amplitude":str(a["amplitude"]),"beta":str(z[-1]),
                 "maximum_integral_coefficient_by_mode":[str(x) for x in abs(z[:-1].reshape(K+1,N)).max(axis=1)]}
            report["states"].append(row);print("ACTUAL_EXTENDED_STATE",json.dumps(row),flush=True)
        for name in cfg["histories"]:
            raw=member(name);record=json.loads(raw);history=record["history"]
            row={"member":name,"sha256":hashlib.sha256(raw).hexdigest(),"target":record["target"],"accepted":record["accepted"],"history":history}
            report["histories"].append(row)
            for item in history:
                short={k:v for k,v in item.items() if k!="actual_state"}
                short["target"]=record["target"]
                print("ACTUAL_EXTENDED_LINEAR_HISTORY",json.dumps(short),flush=True)
    (out/"actual-readback.json").write_text(json.dumps(report,indent=2)+"\n")
    print("ACTUAL_EXTENDED_READBACK_COMPLETE",json.dumps({"run":report["run"],"trigger":report["trigger"],"parent_artifact":report["parent_artifact"],"science_repeated":False}),flush=True)

if __name__=="__main__":main()
