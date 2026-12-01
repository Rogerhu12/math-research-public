#!/usr/bin/env python3
"""Independent administrative reading of three complete original Run160 unit2 reports.

No scientific module is imported or run. No mathematical value is recomputed.
The complete original-preserving wrapper archive is checked by its actual run,
artifact, size and digest; each exact-path original is emitted byte for byte in this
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
P=json.loads((HERE/"run160-original-unit2-reports-reader.json").read_text())
if P.get("status")!="ACTIVE_ACTUAL_ORIGINAL_ARTIFACT":
    print(json.dumps({"status":"INACTIVE_PREPARED_READER","science_executed":False}),flush=True)
    raise SystemExit(0)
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
WORK=Path(tempfile.mkdtemp(prefix="visible-larger-run160-unit2-original-reports-"))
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

READ_EVENTS=[]
TREE_CACHE={}
GET_DELAYS=(1,2,4,8,16,30,60)

def safe_message(error):
    message=str(error)
    for token in (TOKEN,API_TOKEN):
        if token:
            message=message.replace(token,"***")
    # Redirect URLs can carry a storage signature. They are never logged.
    return re.sub(r"https://[^\s]+","[HTTPS URL omitted]",message)

def read_get(operation,label):
    """Bounded retries of one read-only GET operation; never dispatch or POST."""
    for attempt in range(len(GET_DELAYS)+1):
        try:
            return operation()
        except (urllib.error.HTTPError,urllib.error.URLError,TimeoutError,
                ConnectionError,OSError) as error:
            status=getattr(error,"code",None)
            transient=(status in (403,404,408,429,500,502,503,504)
                       or status is None)
            event={"utc":now(),"operation":label,"method":"GET",
                   "attempt":attempt+1,"http_status":status,
                   "error_type":type(error).__name__}
            READ_EVENTS.append(event)
            if not transient or attempt==len(GET_DELAYS):
                print(json.dumps({"actual_read_failure":event}),flush=True)
                raise RuntimeError("Read-only GET failed after bounded retries: "+
                                   label+"; "+safe_message(error)) from error
            delay=GET_DELAYS[attempt]
            if isinstance(error,urllib.error.HTTPError):
                retry_after=error.headers.get("Retry-After","")
                if retry_after.isdecimal():
                    delay=min(60,max(delay,int(retry_after)))
            event["backoff_seconds"]=delay
            print(json.dumps({"actual_read_retry":event}),flush=True)
            time.sleep(delay)

def api(path):
    def once():
        request=urllib.request.Request(API+path,method="GET",headers={
            "Authorization":"Bearer "+API_TOKEN,
            "Accept":"application/vnd.github+json",
            "X-GitHub-Api-Version":"2022-11-28"})
        with urllib.request.urlopen(request,timeout=90) as response:
            return json.load(response)
    return read_get(once,"repository API "+path)

def git_tree(sha,recursive=False):
    key=(sha,recursive)
    if key not in TREE_CACHE:
        suffix="?recursive=1" if recursive else ""
        tree=api("/git/trees/"+sha+suffix)
        # An incomplete recursive response contributes zero bytes to the census.
        if not tree.get("truncated"):
            TREE_CACHE[key]=tree
        return tree
    return TREE_CACHE[key]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,request,fp,code,msg,headers,newurl):
        return None

def canonical_digest(value):
    value=str(value).removeprefix("sha256:")
    if not re.fullmatch(r"[0-9a-fA-F]{64}",value):
        raise RuntimeError("Actual archive digest is not a full SHA-256")
    return value.lower()

def observed_run(document):
    return {key:document.get(key) for key in (
        "id","run_attempt","head_sha","head_branch","event","path",
        "status","conclusion","html_url","created_at","updated_at")}

def original_archive():
    original=api("/actions/runs/"+str(P["original_run"]))
    if (original["id"]!=P["original_run"] or
        original["run_attempt"]!=P["original_attempt"] or
        original["head_sha"]!=P["original_admin_source"] or
        original["status"]!="completed" or
        original["conclusion"]!=P["original_run_conclusion"]):
        raise RuntimeError("Original unit2 completed run identity differs")
    custodian=api("/actions/runs/"+str(P["custodian_run"]))
    if (custodian["id"]!=P["custodian_run"] or
        custodian["run_attempt"]!=P["custodian_attempt"] or
        custodian["head_sha"]!=P["custodian_head_sha"] or
        custodian["status"]!="completed" or
        custodian["conclusion"]!=P["custodian_run_conclusion"]):
        raise RuntimeError("Actual original-preserving wrapper identity differs")
    meta=api("/actions/artifacts/"+str(P["artifact_id"]))
    if (meta["id"]!=P["artifact_id"] or meta["expired"] or
        meta["name"]!=P["artifact_name"] or
        meta["size_in_bytes"]!=P["archive_bytes"] or
        canonical_digest(meta["digest"])!=P["archive_sha256"] or
        meta["workflow_run"]["id"]!=P["custodian_run"] or
        meta["workflow_run"]["head_sha"]!=P["custodian_head_sha"]):
        raise RuntimeError("Whole custodial artifact identity differs")

    def download_once():
        request=urllib.request.Request(
            API+"/actions/artifacts/"+str(P["artifact_id"])+"/zip",
            method="GET",headers={
                "Authorization":"Bearer "+API_TOKEN,
                "Accept":"application/vnd.github+json",
                "X-GitHub-Api-Version":"2022-11-28"})
        try:
            response=urllib.request.build_opener(NoRedirect()).open(
                request,timeout=90)
        except urllib.error.HTTPError as error:
            if error.code not in (301,302,303,307,308):
                raise
            location=error.headers["Location"]
            if not location.startswith("https://"):
                raise RuntimeError("Artifact redirect is not HTTPS")
            # A fresh signed URL is requested on each retry. No repository
            # credential or authorization header is sent to the storage host.
            response=urllib.request.urlopen(
                urllib.request.Request(location,method="GET"),timeout=180)
        with response:
            return response.read()

    raw=read_get(download_once,"whole fixed custodial archive download")
    if len(raw)!=P["archive_bytes"] or digest(raw)!=P["archive_sha256"]:
        raise RuntimeError("Whole actual archive bytes or SHA-256 differ")
    evidence={
        "original_unit2_run":observed_run(original),
        "original_preserving_wrapper_run":observed_run(custodian),
        "actual_artifact_metadata":meta,
        "whole_archive_bytes_verified":len(raw),
        "whole_archive_sha256_verified":digest(raw),
        "wrapper_is_original_science_producer":False}
    return raw,evidence

def read_original_small_reports(raw):
    selected={}
    records=[]
    declared=P["original_members"]
    declared_paths=[row["path"] for row in declared]
    if len(declared_paths)!=3 or len(set(declared_paths))!=3:
        raise RuntimeError("The input must declare exactly three distinct original paths")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        members=archive.infolist()
        names=[item.filename for item in members]
        if len(names)!=len(set(names)):
            raise RuntimeError("Duplicate complete archive member names")
        by_name={item.filename:item for item in members}
        for expected in declared:
            path=expected["path"]
            member=PurePosixPath(path)
            if (member.is_absolute() or ".." in member.parts or
                str(member)!=path or not path.endswith(".json")):
                raise RuntimeError("Unsafe declared original member path")
            item=by_name.get(path)
            if item is None or item.is_dir():
                raise RuntimeError("The exact complete original member is absent: "+path)
            # Metadata is checked before opening this complete member.
            if item.file_size>=100000:
                raise RuntimeError("Whole original member is not below 100000 bytes; "+
                                   "it was not opened, sliced or encoded: "+path)
            if expected["bytes"] is not None and item.file_size!=expected["bytes"]:
                raise RuntimeError("Declared original member byte size differs: "+path)
            content=archive.read(item)
            if len(content)!=item.file_size:
                raise RuntimeError("Original member byte size changed: "+path)
            whole=identity(content)
            if (expected["sha256"] is not None and
                whole["sha256"]!=expected["sha256"]):
                raise RuntimeError("Declared complete original SHA-256 differs: "+path)
            text=content.decode("utf-8")
            if "\0" in text:
                raise RuntimeError("Selected complete original is not UTF-8 plain text")
            selected[path]=content
            records.append({
                "original_member":path,"original_bytes":item.file_size,
                "whole_text_read":True,**whole,
                "expected_bytes":expected["bytes"],
                "expected_sha256":expected["sha256"],
                "whole_archive_identity_verified":True,
                "delivery":"Every unchanged original byte emitted in this actual public job log; no original report bytes committed."})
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
    result,checked=pull("initial unit2 original-report publication pull")
    require(result,"Initial actual pull")
    return checked

def current_topic_size():
    # Git tree metadata only: do not hydrate all scientific blobs merely to
    # obtain sizes in the partial clone.
    base=require(git("rev-parse","origin/main"),"Current upstream metadata base")
    tree_sha=api("/git/commits/"+base)["tree"]["sha"]
    for component in ("topics","visible-flex-larger-amplitude"):
        tree=git_tree(tree_sha)
        if tree.get("truncated"):
            raise RuntimeError("Direct Git metadata tree was truncated")
        entry=next((row for row in tree["tree"] if row["path"]==component),None)
        if entry is None or entry["type"]!="tree":
            raise RuntimeError("Actual topic metadata path is absent")
        tree_sha=entry["sha"]
    full=git_tree(tree_sha,recursive=True)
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
        tree=git_tree(sha)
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

def make_files(originals,records,count,archive_evidence,pull_record):
    total,sizes=current_topic_size()
    marker="<!--run160-unit2-original-report-read-->"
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
    row=marker+" Run160 unit2原run "+str(P["original_run"])+\
        "的异常/ledger身份/worker状态三原小件已从真实恢复wrapper "+\
        str(P["custodian_run"])+"的全核ZIP逐字送公开job log；["+\
        "实际读取receipt]("+P["destination_directory"]+\
        "/original-retrieval-receipt.json)仅存身份，未重跑科学/派发。"
    found=[line for line in handoff.splitlines() if line.startswith(marker)]
    if len(found)>1:
        raise RuntimeError("Duplicate independent unit2 reading marker")
    if found:
        handoff=handoff.replace(found[0],row)
    else:
        handoff=handoff.rstrip()+"\n\n"+row+"\n"
    log_marker="<!--run160-unit2-original-reports-"+str(P["original_run"])+"-->"
    if log_marker not in log:
        log=log.rstrip()+"\n\n## Run160 unit2 三份完整原件读取 — Astra-larger-e4e2a2bf-20261126\n\n"+\
            log_marker+"\n\n"+\
            "原science为 "+str(P["original_run"])+"/"+str(P["original_attempt"])+\
            "，全raw "+str(P["original_raw_artifact"]["artifact_id"])+\
            "；本次只从保留原件的恢复wrapper "+str(P["custodian_run"])+"/"+\
            str(P["custodian_attempt"])+"、artifact "+str(P["artifact_id"])+\
            " 读取预声明的三个精确路径，各原件均先核metadata小于100000B再整件读。"+\
            "先核原run、wrapper及完整ZIP大小/SHA，已知两小原件另核完整SHA；全部原文逐字送本次公共job log。"+\
            "原科学S/A1、O、真实ledger及所有原父保持；wrapper不冒原science producer，无POST/dispatch/科学执行。"+\
            "独立读取器只把实际身份与读取receipt普通CLI推入本题，未把科学数据复制进Git或Release。"+\
            "每次真实pull立即核双README，NFF立即rebase循环；原unit1 reader不变，研究标准未称满足。\n"
    execution_sources=[]
    for path in (Path(__file__),HERE/"run160-original-unit2-reports-reader.json"):
        content=path.read_bytes()
        execution_sources.append({"name":path.name,**identity(content)})
    receipts={
        "schema":"run160-unit2-three-complete-original-report-retrieval-v1",
        "scope":"Read exactly three complete original reports into the actual public job log; git contains only this administrative identity receipt and navigation.",
        "observed_utc":now(),"executing_control_commit":os.environ.get("GITHUB_SHA"),
        "executing_workflow_commit":os.environ.get("GITHUB_WORKFLOW_SHA"),
        "administrative_run":os.environ.get("GITHUB_RUN_ID"),
        "administrative_attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
        "reader_and_request_whole_identities":execution_sources,
        "original_scientific_source":P["original_scientific_source"],
        "original_admin_source":P["original_admin_source"],
        "underlying_original_run158_source":P["underlying_original_run158_source"],
        "original_run":P["original_run"],
        "original_attempt":P["original_attempt"],
        "original_raw_parent_binding_not_downloaded_by_this_reader":P["original_raw_artifact"],
        "custodian_run":P["custodian_run"],
        "custodian_attempt":P["custodian_attempt"],
        "custodian_head_sha":P["custodian_head_sha"],
        "custodian_is_original_science_producer":False,
        "artifact_id":P["artifact_id"],"artifact_name":P["artifact_name"],
        "archive_bytes":P["archive_bytes"],"archive_sha256":P["archive_sha256"],
        "actual_archive_and_run_evidence":archive_evidence,
        "complete_archive_member_count":count,"selected_originals":records,
        "actual_read_only_GET_retry_events":READ_EVENTS,
        "all_actual_rule_pulls":PULLS,
        "true_parent_artifacts_preserved":True,
        "original_scientific_budget_reexecuted":False,
        "dispatch_or_POST_performed":False,
        "scientific_numeric_outcome_claimed":False,"topic_complete":False}
    receipt=(json.dumps(receipts,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()
    files={receipt_path:receipt,handoff_path:handoff.encode(),log_path:log.encode()}
    for path,content in files.items():
        cap=10000 if path==handoff_path else 100000
        if len(content)>=cap:
            raise RuntimeError("Whole file exceeds its original reading/navigation limit: "+path)
        total+=len(content)-sizes.get(path,0)
    if total>200000000:
        raise RuntimeError("Whole topic would exceed 200000000 bytes; all originals remain intact")
    for path,content in files.items():
        dest=CLONE/path
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(content)
    return files,total,receipt_path

def main():
    if os.environ.get("GITHUB_REPOSITORY")!=REPO:
        raise RuntimeError("This reader requires its declared public repository")
    if os.environ.get("GITHUB_REF")!="refs/heads/"+P["independent_branch"]:
        raise RuntimeError("This reader requires its independent activated branch")
    checked=clone_main()
    raw,archive_evidence=original_archive()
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
        files,total,receipt_path=make_files(originals,records,count,archive_evidence,checked)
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
        attempted_commit=require(git("rev-parse","HEAD"),"Own pending administrative commit")
        pushed=git("push","origin","HEAD:main")
        if pushed.returncode==0:
            print(json.dumps({"actual_published_commit":require(git("rev-parse","HEAD"),"Published HEAD"),
                "whole_topic_bytes":total,"whole_files":len(originals),
                "receipt_path":receipt_path,"scientific_execution":False,
                "topic_complete":False}),flush=True)
            return
        # Every rejected push is followed immediately by the user's true pull --rebase.
        rebased,checked=pull("immediate pull --rebase after rejected original-report push")
        if not rebased.returncode and git("merge-base","--is-ancestor",attempted_commit,"origin/main").returncode==0:
            print(json.dumps({"actual_published_commit":attempted_commit,
                "publication_confirmed_after_push_transport_failure":True,
                "receipt_path":receipt_path,"scientific_execution":False}),flush=True)
            return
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
