"""Independently audit the fourteen source files in the first complete native job log."""
from __future__ import annotations
import base64, hashlib, json, os, subprocess, time, urllib.request
from pathlib import Path

REPO="Rogerhu12/math-research-public"
RUN=46278486505
JOB=141395070092
EVENT="9e94070dc83fdc3e94a653f9d4baf918637a13a7"
OLD="35c012f749d84448a64ddfa8ac15a34e3fa7cd20"
TOP="topics/visible-flex-exact-nearby"
MAN=TOP+"/notes/2026-11-28-true-root-trial-complete2677-inputs.json"
MANSHA="6b82d09170ed4ec780eccd0910cb69df98615390ef2f73237ed324d1e3f2c692"
RELAY=TOP+"/scripts/fourfold_codazzi_finite_original_native_input_exchange.py"
BASE=TOP+"/scripts/fourfold_codazzi_finite_negative_root_five_columns.py"
BASESHA="bd7caf54ae1b6ed219fa5e6dba6b5629005ae64ece1e3e4ca7b39e0394819e8a"
OWN=TOP+"/scripts/fourfold_codazzi_finite_native_log_identity.py"
WF=".github/workflows/visible-exact-r150-finite-native-log-identity.yml"
def require(ok,message):
    if not ok:raise ValueError(message)
def bytes_at(ref,name):return subprocess.check_output(["git","show",ref+":"+name])
def sha(v):return hashlib.sha256(v).hexdigest()
def canon(v):return (json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def api(path):
    class Redirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            res=super().redirect_request(req,fp,code,msg,headers,newurl)
            if res is not None:res.remove_header("Authorization")
            return res
    headers={"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"User-Agent":"native-whole-source-audit","X-GitHub-Api-Version":"2022-11-28"}
    return urllib.request.build_opener(Redirect).open(urllib.request.Request("https://api.github.com/repos/"+REPO+"/actions/"+path,headers=headers),timeout=180)
def main():
    require(os.environ["GITHUB_REPOSITORY"]==REPO and os.environ["GITHUB_RUN_ATTEMPT"]=="1","first public read-only observer")
    event=os.environ["GITHUB_SHA"]
    checks={"README.md":"99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",TOP+"/README.md":"7e2b93d66ee7dc61b0962cd6f2545dceb01daf12"}
    for n in (OWN,WF):
        checks[n]=subprocess.check_output(["git","rev-parse",event+":"+n],text=True).strip()
    def check_rules():
        subprocess.run(["git","pull","--rebase","origin","main"],check=True)
        for n,v in checks.items():
            require(subprocess.check_output(["git","rev-parse","HEAD:"+n],text=True).strip()==v,"governing file "+n)
    check_rules()
    src=bytes_at(EVENT,RELAY);require(sha(bytes_at(EVENT,BASE))==BASESHA,"original base")
    require(subprocess.check_output(["git","rev-parse",EVENT+":"+RELAY],text=True).strip()=="8738fb0d92a3c97f46b88d4afae585f9e06a3825","fixed genuine donor source")
    manifest=bytes_at(OLD,MAN);require(sha(manifest)==MANSHA,"whole old source specification")
    restoration=json.loads(manifest)["input_restoration"];entries=restoration["generated_direction_inputs"]
    require(restoration["expected_direction_shards"]==len(entries)==14 and all(e["role"]=="direction_part%03d"%i and
        e["reconstruct_only"] and not e["restore_only"] and e["encoding"]=="gzip-npz" for i,e in enumerate(entries)),"original ordered descriptors")
    with api("runs/%d/attempts/1"%RUN) as fs:r=json.load(fs)
    with api("jobs/%d"%JOB) as fs:j=json.load(fs)
    require(r["id"]==j["run_id"]==RUN and j["id"]==JOB and r["run_attempt"]==j["run_attempt"]==1 and
        r["head_sha"]==j["head_sha"]==EVENT and r["status"]==j["status"]=="completed" and r["conclusion"]==j["conclusion"]=="success","exact original completed donor")
    log=hashlib.sha256();ordered=hashlib.sha256();concat=hashlib.sha256();logbytes=count=total=0
    fh=None;index=chunk=parts=filesize=0;doc=None;checked=time.monotonic()
    def seal():
        nonlocal count,total,fh
        if fh is None:return
        e=entries[count]
        require(chunk==parts and filesize==e["bytes"] and fh.hexdigest()==e["sha256"],"original whole compressed file %d"%count)
        ordered.update(canon({k:e[k] for k in ("role","path","bytes","sha256")}));total+=filesize;count+=1;fh=None
    with api("jobs/%d/logs"%JOB) as fs:
        for raw in fs:
            log.update(raw);logbytes+=len(raw)
            if time.monotonic()-checked>=1800:check_rules();checked=time.monotonic()
            line=raw.decode("utf-8-sig").rstrip("\r\n")
            if " R150_NATIVE_INPUT_HEADER " in line:
                seal();p=json.loads(line.split(" R150_NATIVE_INPUT_HEADER ",1)[1])
                require(doc is None and count<14 and p["index"]==count and all(p[k]==entries[count][k] for k in ("role","path","bytes","sha256")),"header ordering and identity")
                index=count;parts=p["chunks"];chunk=filesize=0;fh=hashlib.sha256()
                require(parts==(p["bytes"]+17999)//18000,"original chunk count")
            elif " R150_NATIVE_INPUT_CHUNK " in line:
                i,k,n,data=line.split(" R150_NATIVE_INPUT_CHUNK ",1)[1].split()
                require(fh is not None and (int(i),int(k),int(n))==(index,chunk,parts),"ordered chunk")
                b=base64.b64decode(data,validate=True);require(len(b)==min(18000,entries[index]["bytes"]-filesize),"full original chunk size")
                fh.update(b);concat.update(b);filesize+=len(b);chunk+=1
            elif " R150_NATIVE_INPUT_TERMINAL " in line:
                seal();require(doc is None and count==14,"unique complete terminal");doc=json.loads(line.split(" R150_NATIVE_INPUT_TERMINAL ",1)[1])
    seal()
    expected={"event":EVENT,"run":str(RUN),"attempt":1,"complete":True,"parts":14,"total_bytes":total,"ordered_source_sha256":ordered.hexdigest(),
        "concatenated_parts_sha256":concat.hexdigest(),"original_source_sha256":BASESHA,"original_historical_checkout":OLD,"original_manifest_sha256":MANSHA,
        "relay_source_sha256":sha(src),"original_scientific_targets_called":0,"new_scientific_targets_called":0}
    require(count==14 and doc=={"actual":expected,"actual_sha256":sha(canon(expected))},"exact original terminal, all original bytes, source and actual hash")
    check_rules()
    params={"run":RUN,"job":JOB,"event":EVENT,"log_bytes":logbytes,"log_sha256":log.hexdigest(),"actual_sha256":doc["actual_sha256"],"source_sha256":sha(src)}
    print("R150_NATIVE_FULL_IDENTITY",canon({"params":params,"actual":expected,"audit_source_sha256":sha(Path(__file__).read_bytes())}).decode().strip(),flush=True)
if __name__=="__main__":main()
