"""Receive the four unstarted ASQ25 targets after one byte-carrier lifetime fix.

The old completed IR/AS/UACT targets remain disabled. The original permitted
IR trial chooser is retained before the grid-only helper disables its module
attribute. Every carrier retains its old complete byte count and SHA.
No output data, artifact or Release is written to the repository.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import selectors
import signal
import subprocess
import sys
import time
import traceback
from urllib.request import Request,urlopen

TOP="topics/visible-flex-exact-nearby"
SOURCE=TOP+"/scripts/fourfold_codazzi_r150_signed_physical_carrier_fix_worker.py"
PHYSICAL=TOP+"/scripts/fourfold_codazzi_r150_direct_signed_physical_columns.py"
BASE=TOP+"/notes/2026-11-28-three-direct-signed-physical-columns-inputs.json"
BASE_SHA="14b776d33235fdd27246c051909fc8ee9b3d426c2fd9e3909f7c3499d19df697"
DCP_SHA="d85c0d55f82e50d9f061756a4d132db6780992654f3c01fbf5ae9a03657c44df"
FAILED=TOP+"/notes/direct_signed_physical_ci/run-46152326101-1/"
OLD_ACTUAL=FAILED+"direct-signed-physical-columns.json"
OLD_EXEC=FAILED+"execution.json"
EVENT="d587c0c44d005e6c5296b3388335fcb3f14617e9"
WSS=TOP+"/scripts/fourfold_codazzi_whole_selected_signed_source_public_worker.py"
WSS_SHA="a7cefd09f678228db19141f111a0277484323677f27fd64f09e8a7e146caa767"

def require(v,msg):
    if not v:raise ValueError(msg)

def sha(b):return hashlib.sha256(b).hexdigest()

def encode(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)+"\n").encode()

def load(p,label):
    spec=importlib.util.spec_from_file_location(label,p)
    m=importlib.util.module_from_spec(spec);sys.modules[label]=m;spec.loader.exec_module(m)
    return m

def descriptor(root,role,path):
    b=(root/path).read_bytes()
    require(0<len(b)<100000,"whole small text: "+path)
    return dict(role=role,path=path,bytes=len(b),sha256=sha(b),encoding="utf-8",
                git_blob_sha=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

def prepare(root):
    raw=(root/BASE).read_bytes()
    require(sha(raw)==BASE_SHA,"whole original ASQ25 definition")
    m=json.loads(raw);old={x["role"]:x for x in m["files"]}
    original=(root/old["physical"]["path"]).read_text()
    require(sha(original.encode())==old["physical"]["sha256"],"unchanged original mathematical physical module")
    one='    original = data["DCP_parent"]["actual"]\n'
    extra=('    # Preserve the expressly permitted same-byte carrier before grid-only protection.\n'
           '    choose_ir_carrier = old["IR"]["owner"].choose_complete_dyadic_trial_bytes\n'
           '    require(choose_ir_carrier.__name__ == "choose_complete_dyadic_trial_bytes",\n'
           '            "the original byte-only chooser before the grid-only guard")\n')
    two='                old["IR"]["owner"].choose_complete_dyadic_trial_bytes,common["source_b"])'
    require(original.count(one)==original.count(two)==1,"exactly the one failed lookup")
    expected=original.replace(one,one+extra).replace(two,'                choose_ir_carrier,common["source_b"])')
    require((root/PHYSICAL).read_text()==expected,"only the permitted chooser reference lifetime changes")
    a,e=(json.loads((root/p).read_bytes()) for p in (OLD_ACTUAL,OLD_EXEC))
    require(a["identity"]["run_id"]=="46152326101" and a["identity"]["run_attempt"]=="1"
            and a["identity"]["workflow_event_commit"]==EVENT and not a["complete"]
            and not a["proved"] and a["saved_record_count"]==0 and a["completed_targets"]==[]
            and a["new_records"]=={} and a["actual_returncode"]!=0
            and a["failure"]["message"]=="a completed scientific target cannot run during carrier-only restoration"
            and "in restore_low_inverse" in a["failure"]["traceback"]
            and 'choose_ir(np,points)' in a["failure"]["traceback"]
            and e["run_id"]=="46152326101" and str(e["run_attempt"])=="1"
            and e["event_commit"]==EVENT and e["scientific_children"]==1 and not e["complete"],
            "the original terminal failure before any of the four scientific targets")
    spec=descriptor(root,"failed_zero_target_actual",OLD_ACTUAL)
    require(any(all(z[k]==spec[k] for k in ("path","bytes","sha256")) for z in e["scientific_files"]),
            "entire prior execution saved this exact zero-target actual")
    replacements={"worker":SOURCE,"generator":SOURCE,"physical":PHYSICAL}
    m["files"]=[descriptor(root,s["role"],replacements[s["role"]]) if s["role"] in replacements else s
                for s in m["files"]]
    m["files"] += [dict(old["physical"],role="original_physical"),
                  descriptor(root,"original_ASQ25_manifest",BASE),
                  spec,descriptor(root,"failed_zero_target_execution",OLD_EXEC)]
    m["problem_id"]="R150_ASQ25_same_targets_after_zero_target_carrier_lifetime_failure"
    m["operation"]=dict(m["operation"],consumed_marker=TOP+"/notes/r150-signed-physical-carrier-fix-consumed.json",
                        output_base=TOP+"/notes/r150_signed_physical_carrier_fix",
                        maximum_total_publication_bytes=0,reserve_bytes=0)
    m["carrier_fix_parent"]={"run_id":"46152326101","run_attempt":"1","event_commit":EVENT,
        "completed_targets":0,"actual_sha256":sha((root/OLD_ACTUAL).read_bytes()),
        "execution_sha256":sha((root/OLD_EXEC).read_bytes()),"original_manifest_sha256":BASE_SHA,
        "original_physical_sha256":old["physical"]["sha256"],
        "change":"retain original permitted chooser before restore_IR_grid_only disables its module attribute",
        "repository_output_publication":False}
    return encode(m)

def terminal():
    url="https://api.github.com/repos/Rogerhu12/math-research-public/actions/runs/46152326101/attempts/1"
    headers={"Accept":"application/vnd.github+json","User-Agent":"r150-zero-target-reception"}
    if os.getenv("GITHUB_TOKEN"):headers["Authorization"]="Bearer "+os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url,headers=headers),timeout=30) as f:r=json.load(f)
    require(r["id"]==46152326101 and r["run_attempt"]==1 and r["head_sha"]==EVENT
            and r["status"]=="completed" and r["conclusion"]=="failure","terminal original execution")
    return {k:r[k] for k in ("id","run_attempt","head_sha","status","conclusion")}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",type=Path,required=True)
    ap.add_argument("--prepare",type=Path)
    ap.add_argument("--manifest",type=Path)
    ap.add_argument("--manifest-sha")
    a=ap.parse_args();root=a.repo.resolve()
    expected=prepare(root)
    if a.prepare:
        a.prepare.parent.mkdir(parents=True,exist_ok=True);a.prepare.write_bytes(expected)
        print(json.dumps(dict(manifest_bytes=len(expected),manifest_sha256=sha(expected),old_scientific_targets=0)))
        return
    require(os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("GITHUB_REPOSITORY")=="Rogerhu12/math-research-public"
            and os.environ.get("GITHUB_RUN_ATTEMPT")=="1","one original first-attempt new operational entry")
    raw=(root/a.manifest).read_bytes() if not a.manifest.is_absolute() else a.manifest.read_bytes()
    require(raw==expected and sha(raw)==a.manifest_sha,"the entire exact new metadata and lifetime-only fix")
    m=json.loads(raw);files={s["role"]:s for s in m["files"]}
    require(sha((root/WSS).read_bytes())==WSS_SHA,"unchanged raw-only original transport")
    parent=terminal();wss=load(root/WSS,"_R150_original_readonly_input_prefix")
    before=sys.argv[:]
    try:
        sys.argv=[wss.PARENT_WORKER,"--repo",str(root),"--manifest",str(root/wss.PARENT_MANIFEST),
                  "--manifest-sha",wss.PARENT_MANIFEST_SHA]
        shared=wss.original_input_prefix(root,m["reviewed_rules"])()
    finally:sys.argv=before
    inputs,temp=shared["inputs"],shared["temporary"]
    def stage(head):
        require(sha(shared["git"]("show",head+":"+str(a.manifest),binary=True).stdout)==a.manifest_sha,
                "same complete operational entry after every pull")
        def put(s,revision,small=True):
            payload,blob=shared["checked_bytes"](s,revision,small)
            require(len(payload)==s["bytes"] and sha(payload)==s["sha256"] and blob==s["git_blob_sha"],
                    "whole exact current or heterogeneous historical input")
            p=inputs/s["path"]
            if p.exists():require(p.read_bytes()==payload,"same shared input identity")
            else:shared["atomic"](p,payload)
        for s in m["files"]:put(s,head)
        dm=inputs/files["DCP_manifest"]["path"];d=dm.read_bytes()
        require(sha(d)==DCP_SHA,"whole original DCP closure")
        dm=json.loads(d);require(len(dm["files"])==269 and len(dm["historical_inputs"])==53,"all322 DCP ancestors")
        for s in dm["files"]:put(s,head)
        for s in dm["historical_inputs"]:
            shared["fetch_commit"](s["commit"]);put(s,s["commit"],False)
    output=temp/"r150-asq25-carrier-fixed.json";child=None;owner=None
    operational={"kind":"R150_same_ASQ25_four_unstarted_targets_carrier_fix_v1",
                 "parent":parent,"manifest_sha256":a.manifest_sha,"worker_sha256":sha(Path(__file__).read_bytes()),
                 "complete":False,"failure":None,"scientific_children":0}
    try:
        head=shared["prepare_original"]();stage(head)
        owner=load(inputs/files["science"]["path"],"_R150_same_ASQ25_owner")
        admitted=owner.admit(inputs,raw,a.manifest_sha,shared["rows_index"])
        choose=admitted[2]["dcp"]["BFP_context"]["original_OT"]["IR"]["owner"].choose_complete_dyadic_trial_bytes
        require(choose.__name__=="choose_complete_dyadic_trial_bytes","original chooser live before any carrier-only helper")
        require(not any(k in sys.modules for k in ("numpy","flint","scipy")),"whole metadata before numerical import")
        operational["original_input_identity"]=admitted[-1][-1];del admitted
        private=temp/"r150-ASQ25-private";private.mkdir()
        manifest_path=temp/"r150-ASQ25-manifest.json";manifest_path.write_bytes(raw)
        command=[sys.executable,str(inputs/files["science"]["path"]),"--repo",str(inputs),"--manifest",str(manifest_path),
                 "--manifest-sha",a.manifest_sha,"--rows-index",str(shared["rows_index"]),"--out",str(output),
                 "--private",str(private),"--checkout",head]
        environment={k:v for k,v in os.environ.items() if k!="GITHUB_TOKEN" and not k.startswith("GIT_CONFIG_")}
        environment["PYTHONDONTWRITEBYTECODE"]="1"
        operational["scientific_children"]=1
        child=subprocess.Popen(command,cwd=temp,env=environment,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                               start_new_session=True)
        began=time.monotonic();next_pull=began+1800;last=-1
        sel=selectors.DefaultSelector();sel.register(child.stdout,selectors.EVENT_READ)
        while True:
            for key,_ in sel.select(timeout=5):
                chunk=os.read(key.fileobj.fileno(),65536)
                if chunk:sys.stdout.buffer.write(chunk);sys.stdout.flush()
                else:sel.unregister(key.fileobj)
            now=time.monotonic()
            if now>=next_pull:stage(shared["pull"]());next_pull=now+1800
            if output.exists():
                doc=json.loads(output.read_bytes());owner.validate(doc,m)
                require(doc["saved_record_count"]>=last,"retain the whole completed target prefix")
                last=doc["saved_record_count"]
            if now-began>m["operation"]["child_timeout_seconds"]:
                os.killpg(child.pid,signal.SIGTERM);raise TimeoutError("retain complete actual prefix at wall limit")
            if child.poll() is not None and not sel.get_map():break
        operational["actual_returncode"]=child.wait()
        doc=json.loads(output.read_bytes());owner.validate(doc,m)
        operational["complete"]=bool(child.returncode==0 and doc["complete"] and doc["proved"])
        require(operational["complete"],"same four unstarted targets retained their actual prefix")
    except Exception as e:
        operational["failure"]={"type":type(e).__name__,"message":str(e),"traceback":traceback.format_exc()}
    finally:
        if child is not None and child.poll() is None:
            os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=25)
            except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
        if output.exists():
            body=output.read_bytes();require(len(body)<100000,"complete bounded actual output")
            print("R150_ASQ25_FIXED_WHOLE",len(body),sha(body),body.decode().strip(),flush=True)
            operational["actual_bytes"]=len(body);operational["actual_sha256"]=sha(body)
        print("R150_ASQ25_FIXED_EXECUTION",encode(operational).decode().strip(),flush=True)
    require(operational["complete"],"actual result saved in the log; no automatic science replay")

if __name__=="__main__":main()

