#!/usr/bin/env python3
"""Administrative reading of whole original Run160 plain-text reports only.

No scientific module is imported or run. No mathematical value is recomputed.
The original public Actions archive is checked by its actual run, artifact,
size and digest; each selected original file is emitted byte for byte in this
public job log. Only original identities and the actual reading receipt enter git.
"""
from __future__ import annotations
import base64
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile

HERE=Path(__file__).resolve().parent
P=json.loads((HERE/"run160-original-administration-reader.json").read_text())
if P.get("status")!="ACTIVE_ACTUAL_ORIGINAL_ARTIFACT":
    raise RuntimeError("Inactive prepared reader: a complete actual original artifact has not yet been bound")
TOPIC="topics/visible-flex-larger-amplitude/"
REPO="Rogerhu12/math-research-public"
API="https://api.github.com/repos/"+REPO
TOKEN=os.environ.get("ORIGINAL_REPORT_TOKEN","")
API_TOKEN=os.environ.get("ORIGINAL_REPORT_API_TOKEN",TOKEN)
if not TOKEN:
    raise RuntimeError("Original-report administrative token is absent")
ENV=dict(os.environ)
ENV.update({"GIT_TERMINAL_PROMPT":"0","GIT_CONFIG_COUNT":"1",
    "GIT_CONFIG_KEY_0":"http.https://github.com/.extraheader",
    "GIT_CONFIG_VALUE_0":"AUTHORIZATION: basic "+base64.b64encode(
        ("x-access-token:"+TOKEN).encode()).decode()})
PULLS=[]
WORK=Path(tempfile.mkdtemp(prefix="visible-larger-run160-original-reports-"))
CLONE=WORK/"main"

def now():
    return datetime.now(timezone.utc).isoformat()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def identity(data):
    return {"bytes":len(data),"sha256":digest(data),
            "git_blob_sha":hashlib.sha1(
                ("blob "+str(len(data))+"\0").encode()+data).hexdigest()}

def execute(args,cwd=None):
    return subprocess.run(args,cwd=cwd,env=ENV,text=True,
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE)

def git(*args):
    return execute(["git",*args],CLONE)

def require(result,label):
    if result.returncode:
        raise RuntimeError(label+": "+result.stderr)
    return result.stdout.strip()

def api(path):
    request=urllib.request.Request(API+path,headers={
        "Authorization":"Bearer "+API_TOKEN,
        "Accept":"application/vnd.github+json",
        "X-GitHub-Api-Version":"2022-11-28"})
    try:
        with urllib.request.urlopen(request,timeout=90) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raw=error.read()
        detail=raw.decode("utf-8") if len(raw)<100000 else "Whole HTTP error body exceeds the original text limit: "+str(len(raw))+" bytes"
        detail=detail.replace(TOKEN,"***").replace(API_TOKEN,"***")
        raise RuntimeError("Actual GitHub API HTTP "+str(error.code)+": "+detail) from error

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,request,fp,code,msg,headers,newurl):
        return None

def original_archive():
    run=api("/actions/runs/"+str(P["original_run"]))
    if (run["id"]!=P["original_run"] or run["run_attempt"]!=1 or
        run["head_sha"]!=P["original_admin_source"] or
        run["status"]!="completed" or run["conclusion"]!=P.get("original_run_conclusion","success")):
        raise RuntimeError("Original completed source-run identity differs")
    meta=api("/actions/artifacts/"+str(P["artifact_id"]))
    if (meta["id"]!=P["artifact_id"] or meta["expired"] or
        meta["name"]!=P["artifact_name"] or
        meta["size_in_bytes"]!=P["archive_bytes"] or
        meta["digest"].removeprefix("sha256:")!=P["archive_sha256"] or
        meta["workflow_run"]["id"]!=P["original_run"] or
        meta["workflow_run"]["head_sha"]!=P["original_admin_source"]):
        raise RuntimeError("Original artifact identity differs")
    req=urllib.request.Request(API+"/actions/artifacts/"+str(P["artifact_id"])+"/zip",
        headers={"Authorization":"Bearer "+API_TOKEN,
                 "Accept":"application/vnd.github+json"})
    try:
        response=urllib.request.build_opener(NoRedirect()).open(req,timeout=90)
    except urllib.error.HTTPError as error:
        if error.code not in (301,302,303,307,308):
            raise
        location=error.headers["Location"]
        if not location.startswith("https://"):
            raise RuntimeError("Artifact redirect is not HTTPS")
        # No repository credential is forwarded to the storage host.
        response=urllib.request.urlopen(location,timeout=180)
    with response:
        raw=response.read()
    if len(raw)!=P["archive_bytes"] or digest(raw)!=P["archive_sha256"]:
        raise RuntimeError("Whole actual archive bytes or digest differ")
    return raw,meta

def read_original_small_reports(raw):
    selected={}
    records=[]
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        members=archive.infolist()
        names=[item.filename for item in members]
        if len(names)!=len(set(names)):
            raise RuntimeError("Duplicate complete archive member names")
        for item in members:
            if item.is_dir():
                continue
            member=PurePosixPath(item.filename)
            if member.name not in P["original_report_basenames"]:
                continue
            if member.is_absolute() or ".." in member.parts or "." in member.parts:
                raise RuntimeError("Unsafe original member path")
            row={"original_member":item.filename,"original_bytes":item.file_size,
                 "whole_text_read":False}
            if item.file_size>=100000:
                row["reason"]="Whole original plain-text file is not below 100000 bytes; not opened, sliced, encoded or replaced by fields."
                records.append(row)
                continue
            content=archive.read(item)
            if len(content)!=item.file_size:
                raise RuntimeError("Original member length changed")
            text=content.decode("utf-8")
            if "\0" in text:
                raise RuntimeError("Selected original report is not plain text")
            if member.name=="frozen_metric.json" and (
                len(content)!=P["frozen_record_bytes"] or
                digest(content)!=P["frozen_record_sha256"]):
                raise RuntimeError("Actual original frozen record differs")
            selected[item.filename]=content
            row.update({"whole_text_read":True,
                "delivery":"Complete unchanged original text in this actual public job log; no report bytes committed",
                **identity(content)})
            records.append(row)
        for required in P["required_original_report_basenames"]:
            if not any(PurePosixPath(r["original_member"]).name==required
                       and r["whole_text_read"] for r in records):
                raise RuntimeError("A declared whole original report was not available: "+required)
    return selected,records,len(members)

def rule_check(pull_result,reason):
    record={"utc":now(),"reason":reason,"returncode":pull_result.returncode,
            "HEAD":require(git("rev-parse","HEAD"),"HEAD"),
            "origin_main":require(git("rev-parse","origin/main"),"origin/main"),
            "readmes":{}}
    changed=[]
    for path,expected in P["readme_git_blobs"].items():
        current=require(git("rev-parse","origin/main:"+path),"current README identity")
        checked=require(git("rev-parse","HEAD:"+path),"HEAD README identity")
        record["readmes"][path]={"expected":expected,"origin_main":current,
                                 "HEAD":checked,
                                 "unchanged":current==expected and checked==expected}
        if current!=expected or checked!=expected:
            changed.append((path,expected,current))
    PULLS.append(record)
    print(json.dumps({"actual_rule_pull":record}),flush=True)
    if changed:
        for path,old,new in changed:
            diff=git("diff",old,new)
            print(json.dumps({"changed_README":path,"actual_diff":diff.stdout,
                              "diff_returncode":diff.returncode}),flush=True)
        raise RuntimeError("Actual README changed; root must read the displayed actual difference and continue under it")
    return record

def pull(reason):
    result=git("pull","--rebase","origin","main")
    checked=rule_check(result,reason)
    return result,checked

def clone_main():
    result=execute(["git","clone","--filter=blob:none","--depth=16","--no-checkout",
                    "--single-branch","--branch","main",
                    "https://github.com/"+REPO+".git",str(CLONE)])
    require(result,"Partial clone")
    require(git("config","core.sparseCheckout","true"),"Sparse configuration")
    sparse=CLONE/".git/info/sparse-checkout"
    sparse.write_text("/README.md\n/"+TOPIC+"README.md\n/"+TOPIC+
                      "HANDOFF.md\n/"+TOPIC+"log.md\n")
    require(git("checkout","main"),"Sparse main checkout")
    require(git("config","user.name","Astra-larger-e4e2a2bf-20261126 (AI)"),"Author name")
    require(git("config","user.email","chatgpt@users.noreply.github.com"),"Author email")
    result,checked=pull("initial original-report publication pull")
    require(result,"Initial actual pull")
    return checked

def current_topic_size():
    # Git tree metadata only: do not hydrate all scientific blobs merely to
    # obtain sizes in the partial clone.
    base=require(git("rev-parse","origin/main"),"Current upstream metadata base")
    tree_sha=api("/git/commits/"+base)["tree"]["sha"]
    for component in ("topics","visible-flex-larger-amplitude"):
        tree=api("/git/trees/"+tree_sha)
        if tree.get("truncated"):
            raise RuntimeError("Direct Git metadata tree was truncated")
        entry=next((row for row in tree["tree"] if row["path"]==component),None)
        if entry is None or entry["type"]!="tree":
            raise RuntimeError("Actual topic metadata path is absent")
        tree_sha=entry["sha"]
    full=api("/git/trees/"+tree_sha+"?recursive=1")
    if not full.get("truncated"):
        sizes={TOPIC+row["path"]:row["size"] for row in full["tree"] if row["type"]=="blob"}
        if not all(isinstance(size,int) and size>=0 for size in sizes.values()):
            raise RuntimeError("Complete recursive topic metadata lacks byte sizes")
        return sum(sizes.values()),sizes
    total=0
    sizes={}
    pending=[(TOPIC,tree_sha)]
    while pending:
        prefix,sha=pending.pop()
        tree=api("/git/trees/"+sha)
        if tree.get("truncated"):
            raise RuntimeError("Direct Git metadata tree was truncated")
        for row in tree["tree"]:
            path=prefix+row["path"]
            if row["type"]=="tree":
                pending.append((path+"/",row["sha"]))
            elif row["type"]=="blob":
                size=row["size"]
                if not isinstance(size,int) or size<0:
                    raise RuntimeError("Original Git metadata lacks a complete byte size")
                sizes[path]=size
                total+=size
    return total,sizes

def make_files(originals,records,count,archive_meta,pull_record):
    total,sizes=current_topic_size()
    marker="<!--run160-original-report-read-->"
    handoff_path=TOPIC+"HANDOFF.md"
    log_path=TOPIC+"log.md"
    handoff=(CLONE/handoff_path).read_text()
    log=(CLONE/log_path).read_text()
    if len(handoff.encode())>=10000 or len(log.encode())>=100000:
        raise RuntimeError("Existing navigation requires root maintenance")
    ledger=P["root_pull_ledger_template"].replace(
        "{{ACTUAL_PULL_UTC}}",pull_record["utc"]).replace(
        "{{ACTUAL_PULL_HEAD}}",pull_record["origin_main"])
    if len(re.findall(r"^root于[^\r\n]*",handoff,re.M))!=1:
        raise RuntimeError("Actual root pull row is not unique")
    handoff=re.sub(r"^root于[^\r\n]*",lambda match:ledger,handoff,flags=re.M)
    receipt_path=TOPIC+P["destination_directory"]+"/original-retrieval-receipt.json"
    row=marker+" Run160实际原"+P["original_phase"]+" "+str(P["original_run"])+\
        "已在真实公共job log逐字读合格小原报告，身份见["+\
        "原件receipt]("+P["destination_directory"]+"/original-retrieval-receipt.json)；仅身份入git，未重算或凭job绿灯判达标。"
    found=[line for line in handoff.splitlines() if line.startswith(marker)]
    if len(found)>1:
        raise RuntimeError("Duplicate original-report navigation marker")
    if found:
        handoff=handoff.replace(found[0],row)
    else:
        handoff=handoff.rstrip()+"\n\n"+row+"\n"
    log_marker="<!--run160-whole-original-reports-"+str(P["original_run"])+"-->"
    if log_marker not in log:
        log=log.rstrip()+"\n\n## Run160 原完整报告取回 — Astra-larger-e4e2a2bf-20261126\n\n"+\
            log_marker+"\n\n"+\
            "从已结束原"+P["original_phase"]+" "+str(P["original_run"])+"/1 的完整artifact "+\
            str(P["artifact_id"])+" 逐字把预声明basename匹配且原件小于100000B的完整UTF-8文本送到本次实际公共job log。"+\
            "先核run/source/attempt及完整ZIP长度/SHA；大原件不打开、不切片、不选字段。"+\
            "全部科学源、参数、冻结g、全预算和原父件不变；原件仍受保护。"+\
            "实际CLI pull及双README身份、每份原完整路径/长度/SHA/Git身份见原件receipt。"+\
            "root15下仓库只记原件身份/实际读取receipt；原可重算数值报告不复制入git。科学质量由完整原文另行判断，全部标准未声称满足。\n"
    receipts={"schema":"run160-complete-original-small-report-retrieval-v1",
        "scope":"Administrative exact whole-file reading into the actual public job log, no scientific execution, field extraction, modified input or committed numerical report copy.",
        "observed_utc":now(),"executing_control_commit":os.environ.get("GITHUB_SHA"),
        "administrative_run":os.environ.get("GITHUB_RUN_ID"),
        "administrative_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
        "original_scientific_source":P["original_scientific_source"],
        "original_admin_source":P["original_admin_source"],
        "original_run":P["original_run"],"original_attempt":1,
        "artifact_id":P["artifact_id"],"artifact_name":P["artifact_name"],
        "archive_bytes":P["archive_bytes"],"archive_sha256":P["archive_sha256"],
        "actual_artifact_metadata":archive_meta,
        "complete_archive_member_count":count,"selected_originals":records,
        "all_actual_rule_pulls":PULLS,
        "true_parent_artifacts_preserved":True,
        "original_scientific_budget_reexecuted":False,
        "scientific_numeric_outcome_claimed":False,"topic_complete":False}
    receipt=(json.dumps(receipts,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
    files={receipt_path:receipt,handoff_path:handoff.encode(),log_path:log.encode()}
    for path,content in files.items():
        cap=10000 if path==handoff_path else 100000
        if len(content)>=cap:
            raise RuntimeError("Whole file exceeds its original reading/navigation limit: "+path)
        total+=len(content)-sizes.get(path,0)
    if total>200000000:
        raise RuntimeError("Whole topic would exceed 200000000 bytes; original reports remain intact in artifact")
    for path,content in files.items():
        dest=CLONE/path
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(content)
    return files,total,receipt_path

def main():
    checked=clone_main()
    raw,archive_meta=original_archive()
    originals,records,count=read_original_small_reports(raw)
    print(json.dumps({"original_member_count":count,
                      "selected_whole_file_metadata":records,
                      "scientific_execution":False}),flush=True)
    # Print every byte of each selected whole original; do not republish it in git.
    for member,content in sorted(originals.items()):
        sys.stdout.flush()
        sys.stdout.buffer.write(("\nBEGIN COMPLETE ORIGINAL "+member+"\n").encode("utf-8"))
        sys.stdout.buffer.write(content)
        sys.stdout.buffer.write(("\nEND COMPLETE ORIGINAL "+member+"\n").encode("utf-8"))
        sys.stdout.buffer.flush()
    pending=False
    while True:
        files,total,receipt_path=make_files(originals,records,count,archive_meta,checked)
        require(git("add","--sparse","--",*files.keys()),"Stage complete original reading identities and navigation")
        dirty=git("diff","--cached","--quiet")
        if dirty.returncode==0:
            print(json.dumps({"already_present":True,"receipt_path":receipt_path}),flush=True)
            return
        if dirty.returncode!=1:
            raise RuntimeError("Cannot inspect staged administrative publication")
        if pending:
            require(git("commit","--amend","--no-edit"),"Update actual receipt after rebase")
        else:
            require(git("commit","-m","Record exact whole original Run160 "+P["original_phase"]+" report reading"),"Commit whole original reading identities")
        pending=True
        pushed=git("push","origin","HEAD:main")
        if pushed.returncode==0:
            print(json.dumps({"actual_published_commit":require(git("rev-parse","HEAD"),"Published HEAD"),
                "whole_topic_bytes":total,"whole_files":len(originals),
                "receipt_path":receipt_path,"scientific_execution":False,
                "topic_complete":False}),flush=True)
            return
        # Every rejected push is followed immediately by the user's true pull --rebase.
        rebased,checked=pull("immediate pull --rebase after rejected original-report push")
        if rebased.returncode:
            # This isolated disposable checkout holds only this reader's own commit.
            # Rebuild its exact files over all current upstream data; never choose
            # an ours version of HANDOFF/log or discard an upstream runner marker.
            git("rebase","--abort")
            require(git("reset","--hard","origin/main"),"Restore the actual upstream base in own temporary clone")
            pending=False
            while True:
                rebased,checked=pull("fresh actual pull after preserving upstream and dropping only own pending commit")
                if not rebased.returncode:
                    break
                time.sleep(5)
        time.sleep(1)

if __name__=="__main__":
    main()
