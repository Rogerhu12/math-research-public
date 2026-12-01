#!/usr/bin/env python3
"""Administrative topic-byte counting from complete immutable Git tree metadata.
No scientific blob is opened. Partial recursive tables are never counted.
"""
import datetime, hashlib, json, os, subprocess, sys, urllib.error, urllib.request
from pathlib import Path

_API_VERSION = "2026-03-10"
_TREE_CACHE = {}
_EXECUTION_CACHE = None
def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(raw, path=None):
    value = {"bytes":len(raw), "sha256":hashlib.sha256(raw).hexdigest(),
             "git_blob_sha":hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()}
    if path is not None:
        value["path"] = str(path)
    return value
def file_identity(path):
    path = Path(path)
    if not path.is_file():
        return {"path":str(path), "missing":True}
    size = path.stat().st_size
    if size >= 100000:
        return {"path":str(path), "bytes":size, "not_read":"administrative source is not small text"}
    raw = path.read_bytes()
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        return {"path":str(path), "bytes":size, "not_identified_as_text":True}
    return identity(raw, path)
def local_head(path):
    result = subprocess.run(["git","-C",str(path),"rev-parse","HEAD"],
                            stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
    value = result.stdout.decode("ascii","replace").strip()
    return value if result.returncode == 0 and len(value) == 40 else None
def execution_identity():
    global _EXECUTION_CACHE
    if _EXECUTION_CACHE is not None:
        return _EXECUTION_CACHE
    admin = Path(__file__).resolve().parent
    entry = Path(sys.argv[0]).resolve()
    files = [admin/"run162_topic_metadata_census.py",
             admin/"run162_admin.py",admin/"run162_executor.py",admin/"run162_after_upload.py",admin/"run162_artifacts.py",
             admin/"run162-original-audit-administration.md"]
    configuration = os.environ.get("RUN162_ADMIN_CONFIG_FILE")
    if configuration:
        files.append(Path(configuration).resolve())
    workflow = os.environ.get("RUN162_ADMIN_WORKFLOW_FILE")
    if workflow:
        files.append(Path(workflow).resolve())
    admin_commit = local_head(admin)
    _EXECUTION_CACHE = {
        "schema":"run162-executed-administrative-runtime-identity-v1",
        "observed_utc":utc(), "pid":os.getpid(),
        "workflow_run":os.environ.get("GITHUB_RUN_ID"),
        "workflow_attempt":os.environ.get("GITHUB_RUN_ATTEMPT","1"),
        "scientific_original_source_commit_declared":os.environ.get("RUN162_SOURCE_COMMIT"),
        "actual_scientific_checkout_commit":local_head(Path.cwd()),
        "administrative_checkout_commit":admin_commit,
        "administrative_source_commit_declared":os.environ.get("RUN162_ADMIN_SOURCE_COMMIT"),
        "actual_workflow_event_head":os.environ.get("GITHUB_SHA"),
        "actual_workflow_ref":os.environ.get("GITHUB_WORKFLOW_REF"),
        "actual_workflow_source_sha":os.environ.get("GITHUB_WORKFLOW_SHA"),
        "executed_entrypoint":file_identity(entry),
        "complete_administrative_source_files":[file_identity(path) for path in files],
        "administrative_workflow_file_matches_event_head":
            bool(workflow and admin_commit and admin_commit == os.environ.get("GITHUB_SHA")),
        "actual_original_Run158_checkout_commit":local_head(Path(os.environ["RUN162_ORIGINAL_CHECKOUT"])) if os.environ.get("RUN162_ORIGINAL_CHECKOUT") else None,
        "scope":"Run162 continues the complete original Run158 audit through the separately identified negative-stride layout adapter. Original numerical O, explicit adapter S and administration A have three actual checked source HEADs; the runtime repair is never hidden."
    }
    return _EXECUTION_CACHE

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,request,fp,code,message,headers,newurl):
        return None
_OPENER = urllib.request.build_opener(NoRedirect())
def tree_metadata(repository, token, sha, recursive, receipts):
    key = (repository,sha,recursive)
    if key in _TREE_CACHE:
        doc, original_receipt = _TREE_CACHE[key]
        receipts.append({**original_receipt,"reused_complete_HTTP_response":True})
        return doc
    url = "https://api.github.com/repos/"+repository+"/git/trees/"+sha+("?recursive=1" if recursive else "")
    request = urllib.request.Request(url,method="GET",headers={
        "Authorization":"Bearer "+token,"Accept":"application/vnd.github+json",
        "Accept-Encoding":"identity","X-GitHub-Api-Version":_API_VERSION,
        "User-Agent":"Astra-larger-Run162-administrative-tree-metadata"})
    started = utc()
    try:
        with _OPENER.open(request,timeout=30) as response:
            if response.status != 200:
                raise RuntimeError("Git tree metadata returned HTTP "+str(response.status))
            raw = response.read()
            http_status = response.status
    except urllib.error.HTTPError as error:
        raise RuntimeError("Git tree metadata HTTP "+str(error.code)+" at immutable tree "+sha) from None
    doc = json.loads(raw)
    if doc.get("sha") != sha or not isinstance(doc.get("tree"),list) or type(doc.get("truncated")) is not bool:
        raise RuntimeError("Incomplete or differently identified Git tree metadata")
    receipt = {"url":url,"request_utc":started,"returned_utc":utc(),
               "http_status":http_status,"requested_tree_sha":sha,"recursive":recursive,
               "response_whole_identity":identity(raw),"entries":len(doc["tree"]),
               "truncated":doc["truncated"],"reused_complete_HTTP_response":False}
    receipts.append(receipt)
    _TREE_CACHE[key] = (doc,receipt)
    return doc

def count_topic_bytes(checkout,topic,out,git,repository,token):
    head = git(checkout,["rev-parse","HEAD"]).stdout.strip()
    tree = git(checkout,["rev-parse","HEAD:"+topic.rstrip("/")]).stdout.strip()
    if len(head) != 40 or len(tree) != 40:
        raise RuntimeError("Missing exact current HEAD or topic tree identity")
    requests, rows, paths = [], [], set()
    total, blobs, directories, submodules = 0, 0, 0, 0
    recursive = tree_metadata(repository,token,tree,True,requests)
    def add_blob(path,entry):
        nonlocal total, blobs, submodules
        if path in paths:
            raise RuntimeError("Duplicate path in complete Git tree metadata")
        paths.add(path)
        if entry.get("type") == "blob":
            size = entry.get("size")
            if type(size) is not int or size < 0:
                raise RuntimeError("Blob metadata lacks an exact nonnegative whole size")
            total += size
            blobs += 1
        elif entry.get("type") == "commit":
            submodules += 1
        else:
            raise RuntimeError("Unexpected non-tree Git metadata type")
    if recursive["truncated"] is False:
        method = "one_complete_recursive_topic_tree"
        seen_all = set()
        for entry in recursive["tree"]:
            path = entry["path"]
            if path in seen_all:
                raise RuntimeError("Duplicate recursive Git tree path")
            seen_all.add(path)
            if entry.get("type") == "tree":
                directories += 1
            else:
                add_blob(path,entry)
        rows.append({"path":"","tree_sha":tree,"complete_recursive":True,
                     "blobs":blobs,"bytes":total,"subdirectories":directories})
    else:
        # None of the incomplete recursive entries contributes to total or membership.
        method = "complete_nonrecursive_directory_walk_after_truncated_recursive_response"
        stack = [("",tree)]
        seen_directories = set()
        while stack:
            prefix, sha = stack.pop()
            if prefix in seen_directories:
                raise RuntimeError("Duplicate directory path in Git metadata walk")
            seen_directories.add(prefix)
            doc = tree_metadata(repository,token,sha,False,requests)
            if doc["truncated"]:
                raise RuntimeError("Even the original nonrecursive directory metadata is truncated")
            before, count_before = total, blobs
            immediate = set()
            for entry in doc["tree"]:
                name = entry["path"]
                if not name or "/" in name or name in immediate:
                    raise RuntimeError("Invalid complete nonrecursive entry path")
                immediate.add(name)
                full = prefix+"/"+name if prefix else name
                if entry.get("type") == "tree":
                    directories += 1
                    stack.append((full,entry["sha"]))
                else:
                    add_blob(full,entry)
            rows.append({"path":prefix,"tree_sha":sha,"complete_nonrecursive":True,
                         "direct_blobs":blobs-count_before,"direct_blob_bytes":total-before})
    after = git(checkout,["rev-parse","HEAD"]).stdout.strip()
    after_tree = git(checkout,["rev-parse","HEAD:"+topic.rstrip("/")]).stdout.strip()
    if after != head or after_tree != tree:
        raise RuntimeError("Owned publication checkout changed during immutable metadata count")
    receipt = {"schema":"run162-complete-original-topic-tree-metadata-census-v1",
               "observed_utc":utc(),"repository":repository,"actual_checkout_HEAD":head,
               "topic":topic,"topic_tree_sha":tree,"method":method,
               "complete":True,"whole_topic_blob_bytes":total,"blob_path_count":blobs,
               "subdirectory_path_count":directories,"excluded_gitlink_path_count":submodules,
               "duplicate_blob_SHAs_at_different_paths_are_counted_separately":True,
               "incomplete_recursive_response_used_for_count":False,
               "complete_directory_accounting":rows,"original_HTTP_metadata_receipts":requests,
               "scientific_blob_bodies_read":False}
    directory = Path(out)/"administrative-topic-censuses"
    directory.mkdir(parents=True,exist_ok=True)
    index = 0
    while (directory/(str(index)+"-"+head+".json")).exists():
        index += 1
    path = directory/(str(index)+"-"+head+".json")
    raw = (json.dumps(receipt,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    path.write_bytes(raw)
    return total, {"actual_checkout_HEAD":head,"topic_tree_sha":tree,"complete":True,
                   "method":method,"whole_topic_blob_bytes":total,"blob_path_count":blobs,
                   "whole_original_census":identity(raw,path),"scientific_blob_bodies_read":False}
