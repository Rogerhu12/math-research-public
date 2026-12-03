"""Recover the recorded bf82 shoulder chain from a paid original artifact.

Every reconstructed field is compared with its own historical SHA. If bitwise
recovery fails, the actual new field receives its own identity and all of its
Cartesian and signed quantities are measured independently. No old endpoint
value is attached to a different field.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


HISTORY={
    "988d32":"e02abe4a684df494aa673b29003483b8753c460b3848a53f0deaf22f32376d90",
    "0d32":"d496d715c2e3259de5fad6612daa01d2f9cb2da41cce8752c2e5f439405e36f3",
    "5d32":"f398a6ebc1d61ac6719c6e02db528405eb05c92af014b023dc297828d1425ddd",
    "bf32":"10a4c307d98193a696196ac58d541f07ae6964e64e26deddf79fb3f145094e0f",
    "bf48":"2db4044bf3adf377c165927c6de4465e62cd8089b0df93fc5f9ca22e5d651d7a",
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ["scripts","paid","out"]:p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--heap",type=int,default=2048)
    a=p.parse_args();s=a.scripts.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    base=s/"parameters";model=base/"common-full-space-r256"
    joint=model/"keep-shared-shoulder/joint-full72-axis-return.json"
    fixed_inputs={"support":base/"keep-shared-shoulder/equator-support.json",
                  "raw":base/"keep-shared-cap/raw-100.json",
                  "fixed":base/"keep-shoulder/fixed-target.json",
                  "physical":base/"keep-shoulder/physical.json"}
    ledger={"kind":"artifact recovery and new original high-layer response",
            "raw":"bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e",
            "historical_fields":HISTORY,"restored":{},
            "source":sha(Path(__file__)),"runtime":subprocess.check_output(["node","--version"],text=True).strip()}
    def save():
        temp=out/"recovery-ledger.partial.json";temp.write_text(json.dumps(ledger,indent=2)+"\n");temp.replace(out/"recovery-ledger.json")
    def command(name,args):
        print(json.dumps({"stage":name,"state":"start"}),flush=True)
        log_path=out/(name+".log")
        with log_path.open("a") as log:
            result=subprocess.run([str(x) for x in args],cwd=s,stdout=log,stderr=subprocess.STDOUT)
        if result.returncode:
            print(log_path.read_text(errors="replace")[-16000:],flush=True)
            raise subprocess.CalledProcessError(result.returncode,[str(x) for x in args])
        print(json.dumps({"stage":name,"state":"complete"}),flush=True)
    def record(name,path):
        actual=sha(path)
        ledger["restored"][name]={"file":str(path.relative_to(out)) if path.is_relative_to(out) else str(path),
                                 "sha256":actual,"historical_sha256":HISTORY.get(name),
                                 "historical_words_equal":actual==HISTORY.get(name)}
        save()
    def original(name,control,order,radial,source,seed=False,lobatto=False):
        folder=out/name;folder.mkdir(exist_ok=True)
        if not (folder/"field.json").exists() and (folder/"checkpoint.json").exists():
            source=folder/"checkpoint.json";seed=True
        args=["node","--max-old-space-size="+str(a.heap),s/"shared_raw_shoulder.cjs"]
        for key,value in fixed_inputs.items():args+=["--"+key,value]
        args+=["--joint",control,"--order",str(order),"--radial",str(radial),
               "--equator","free","--linear-solver","structured","--rays","1024","--sub","6",
               "--seed" if seed else "--warm-field",source,
               "--field",folder/"field.json","--checkpoint",folder/"checkpoint.json","--out",folder/"readback.json"]
        if lobatto:args+=["--radial-rule","lobatto6"]
        if not (folder/"field.json").exists():command(name,args)
        return folder
    candidates=list(a.paid.rglob("*.json"))
    ledger["paid_json_files"]=[{"file":str(q.relative_to(a.paid)),"sha256":sha(q),"bytes":q.stat().st_size} for q in candidates]
    save()
    print(json.dumps({"paid_inventory":ledger["paid_json_files"]}),flush=True)
    exact_high=next((q for q in candidates if sha(q)==HISTORY["bf48"]),None)
    if exact_high:
        field=out/"paid-bf82-field.json"
        if exact_high.resolve()!=field.resolve():shutil.copy2(exact_high,field)
        ledger["path"]="reuse exact paid bf82 field; no nonlinear recovery";record("bf48",field)
    else:
        old=next((q for q in candidates if sha(q)==HISTORY["0d32"]),None)
        if old is None:
            warm=next((q for q in candidates if sha(q)==HISTORY["988d32"]),None)
            if warm is None:raise RuntimeError("Paid artifact contains neither the exact recorded 0d32 field nor its exact paid 988d32 warm field")
            record("988d32",warm)
            old=original("0d32",base/"keep-shared-shoulder/joint-988d-high-mode-guards.json",32,440,warm)/"field.json"
        record("0d32",old)
        d5=original("5d32",base/"common72-analytic-r256/keep-shared-shoulder/joint-full72-axis-return.json",32,440,old)
        record("5d32",d5/"field.json")
        db=original("bf32",joint,32,440,d5/"field.json");record("bf32",db/"field.json")
        first=original("bf48-first",joint,48,290,db/"field.json",lobatto=True)
        # The original successful local run resumed its iteration-2 checkpoint.
        # Re-read the completed checkpoint through the same original path; do
        # not edit history, nodes, dense coefficients, or metadata to fit a hash.
        complete=original("bf48-completed-checkpoint",joint,48,290,first/"checkpoint.json",seed=True,lobatto=True)
        field=complete/"checkpoint.json";record("bf48",field)
        ledger["path"]="exact paid 988d32 or 0d32 -> original 0d32 when needed -> original 5d32 -> original bf32 -> original bf48 -> original completed-checkpoint path"
    actual=ledger["restored"]["bf48"]["sha256"]
    ledger["status"]="historical bf82 field recovered bitwise" if actual==HISTORY["bf48"] else "distinct original bf82 finite field; all subsequent quantities independently measured"
    save()
    cart=out/"actual-cartesian";cart.mkdir(exist_ok=True)
    command("actual-cartesian",["node","--max-old-space-size="+str(a.heap),s/"read_paid_shoulder_cartesian.cjs",s,joint,field,"290","1024","6",cart])
    signed=["node","--max-old-space-size="+str(a.heap),s/"read_signed_shoulder_body.cjs"]
    for key,value in fixed_inputs.items():signed+=["--"+key,value]
    signed+=["--joint",joint,"--field",field,"--field-sha256",actual,"--rays","1024","--step",".0005","--sub","3","--out",out/"signed-readback.json","--terminal-state",out/"signed-terminal.json"]
    command("actual-signed-body",signed)
    response=out/"response";response.mkdir(exist_ok=True);matrices=out/"local-matrices";matrices.mkdir(exist_ok=True)
    if not (response/"state.json.gz").exists():
        command("original-global-and-stage-response",["node","--expose-gc","--max-old-space-size="+str(a.heap),s/"export_lobatto_shoulder_tangent.cjs",s,joint,field,cart/"edge.json",response,matrices])
    command("complete-cartesian-response",[sys.executable,"-u",s/"lobatto_full_shoulder_endpoint_tangent.py",response])
    command("local-original-stage-check",["node",s/"verify_lobatto_stage_direction.cjs",s,joint,out/"local-original-stage-check.json"])
    ledger["outputs"]={str(q.relative_to(out)):sha(q) for q in [field,cart/"edge.json",cart/"readback.json",out/"signed-readback.json",response/"response.json",response/"cartesian-response.json",response/"cartesian-response.npz",out/"local-original-stage-check.json"]}
    ledger["complete_original_response"]=True;save()
    print(json.dumps(ledger),flush=True)


if __name__=="__main__":main()
