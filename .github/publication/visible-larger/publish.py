"""Publish one root-prepared research batch with an ordinary partial-clone Git checkout."""
import base64
import collections
import datetime
import difflib
import hashlib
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

REPO = "Rogerhu12/math-research-public"
TOPIC = "topics/visible-flex-larger-amplitude/"
CONTROL = ".github/publication/visible-larger/"
HANDOFF = TOPIC + "HANDOFF.md"
RULES = {"README.md": "99c5ad8d06e939e6cfbbab1afdeffa5463f15f18",
         TOPIC + "README.md": "bff8aea253a9e6a7a4fac28d810ac454c5499fec"}
MAX_FILE = 100000
env = dict(os.environ)
api_token = env["ROOT_PUBLICATION_METADATA_TOKEN"]
token = env["ROOT_PUBLICATION_TOKEN"]
auth_kind = env["ROOT_PUBLICATION_AUTH_KIND"]
env.update(GIT_TERMINAL_PROMPT="0", GIT_CONFIG_COUNT="1",
           GIT_CONFIG_KEY_0="http.https://github.com/.extraheader",
           GIT_CONFIG_VALUE_0="Authorization: Basic " +
           base64.b64encode(("x-access-token:"+token).encode()).decode())
blob_cache = {}


def emit(event, **fields):
    print(json.dumps(dict(event=event, **fields), ensure_ascii=False), flush=True)


def timestamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def call(cwd, *args, safe=True, data=None):
    result = subprocess.run(["git", *args], cwd=cwd, env=env, input=data,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if safe and result.returncode:
        raise RuntimeError("git " + args[0] + ": " + result.stderr.decode(errors="replace")[-2200:])
    return result


def line(cwd, *args):
    return call(cwd, *args).stdout.decode().strip()


def api(endpoint, *, post=None):
    url = "https://api.github.com/repos/"+REPO+"/"+endpoint
    headers = {"Authorization":"Bearer "+api_token,"Accept":"application/vnd.github+json",
               "X-GitHub-Api-Version":"2022-11-28","User-Agent":"visible-research-publisher"}
    req = urllib.request.Request(url, headers=headers,
              data=None if post is None else json.dumps(post).encode())
    for retry in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                raw = response.read()
            break
        except urllib.error.HTTPError as exc:
            if exc.code not in (429,500,502,503,504) or retry==4:
                try:
                    message=json.loads(exc.read(3000)).get("message","")[:240]
                except (ValueError,AttributeError):
                    message=""
                raise RuntimeError("public metadata "+endpoint+" HTTP "+str(exc.code)+": "+message+
                                   " remaining="+str(exc.headers.get("X-RateLimit-Remaining"))) from None
        except (urllib.error.URLError,TimeoutError):
            if retry==4:
                raise
        time.sleep(min(20,2**retry))
    return json.loads(raw) if raw else None


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gitsha(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()


def identity(data, desc):
    if len(data)>MAX_FILE or len(data)!=desc["bytes"] or sha(data)!=desc["sha256"] or gitsha(data)!=desc["git_blob_sha"]:
        raise ValueError("whole-text identity mismatch at "+str(desc.get("path",desc.get("id"))))
    data.decode("utf8")
    return data


def source(desc):
    key=desc["git_blob_sha"]
    if not re.fullmatch("[0-9a-f]{40}",key) or not 0<=desc["bytes"]<=MAX_FILE:
        raise ValueError("invalid source identity")
    if "body" in desc:
        return identity(desc["body"].encode("utf8"),desc)
    prepared=Path(os.environ["GITHUB_WORKSPACE"])/CONTROL/"blobs"/key
    if prepared.is_file():
        if prepared.is_symlink():
            raise ValueError("control attachment is not an ordinary blob: "+key)
        return identity(prepared.read_bytes(),desc)
    if key not in blob_cache:
        obj=api("git/blobs/"+key)
        if obj["encoding"]!="base64" or obj["size"]!=desc["bytes"] or obj["sha"]!=key:
            raise ValueError("Git blob metadata disagrees for "+key)
        blob_cache[key]=base64.b64decode(obj["content"])
    return identity(blob_cache[key],desc)


def path_ok(name):
    if not isinstance(name,str) or not name or str(PurePosixPath(name))!=name or any(
            part.startswith(".git") for part in PurePosixPath(name).parts[1:]) or any(c in name for c in "\\*\n\r\0?[]") or ".." in PurePosixPath(name).parts:
        raise ValueError("invalid payload path "+repr(name))
    workflows=re.fullmatch(r"\.github/workflows/visible-larger-[a-z0-9-]+\.ya?ml",name)
    if not (name.startswith(TOPIC) or workflows) or name in RULES:
        raise ValueError("outside authorized publication scope: "+name)
    return name


def safe_destination(repo,name):
    path=repo/path_ok(name)
    if any(p.is_symlink() for p in [path,*path.parents] if p!=repo and repo in p.parents) or repo.resolve() not in path.resolve().parents:
        raise ValueError("unsafe worktree path: "+name)
    return path


def get_input(plan, root):
    items=[]
    for entry in plan["items"]:
        if "payload_path" in entry:
            name=entry["payload_path"]
            if not name.startswith(CONTROL) or ".." in PurePosixPath(name).parts:
                raise ValueError("invalid batch control path")
            raw=(root/name).read_bytes()
            items.append(json.loads(identity(raw,entry)))
        else:
            items.append(entry)
    return items


def file_at(repo, ref, name):
    raw=call(repo,"ls-tree","-z",ref,"--",name).stdout
    if not raw:
        return None
    mode,kind,obj=raw.partition(b"\t")[0].split()
    if kind!=b"blob" or mode not in (b"100644",b"100755"):
        raise ValueError("target is not an ordinary text file: "+name)
    return obj.decode()


def read_rules(repo, revision):
    rows={}
    changed=[]
    for name,expected in RULES.items():
        observed=file_at(repo,revision,name)
        rows[name]={"git":observed,"unchanged":observed==expected}
        if observed!=expected:
            changed.append((name,expected,observed))
    if not changed:
        return rows
    for name,expected,observed in changed:
        namepath=PurePosixPath(name)
        folder=str(namepath.parent)
        tree=line(repo,"rev-parse",revision+("^{tree}" if folder=="." else ":"+folder))
        metas=api("git/trees/"+tree)["tree"]
        size=next((x.get("size") for x in metas if x["path"]==namepath.name),None)
        event=dict(head=revision,pull_utc=timestamp(),path=name,original=expected,current=observed,current_bytes=size)
        if observed is not None and (size is None or size>=MAX_FILE):
            emit("readme_changed_size_or_type",**event)
            continue
        old=api("git/blobs/"+expected)
        before=base64.b64decode(old["content"])
        after=call(repo,"show",revision+":"+name).stdout if observed else b""
        if gitsha(before)!=expected or (observed and gitsha(after)!=observed):
            raise ValueError("inconsistent README blob identities")
        diff=list(difflib.unified_diff(before.decode().splitlines(keepends=True),
             after.decode().splitlines(keepends=True),fromfile=expected+"/"+name,
             tofile=revision+"/"+name))
        emit("readme_changed",diff=diff,**event)
    raise ValueError("changed README: read its actual difference before continuing")


def topic_bytes(repo, head):
    tree=line(repo,"rev-parse",head+":"+TOPIC.rstrip("/"))
    data=api("git/trees/"+tree+"?recursive=1")
    if data.get("truncated"):
        def count(sub):
            entries=api("git/trees/"+sub)["tree"]
            return sum(e["size"] if e["type"]=="blob" else count(e["sha"])
                       if e["type"]=="tree" else 0 for e in entries)
        return count(tree)
    return sum(e["size"] for e in data["tree"] if e["type"]=="blob")


def edit_text(text,e):
    op=e["op"]
    new=e.get("text","")
    if op=="append":
        return text if new in text else text+new
    if op=="replace":
        old=e["old"]
        if not old or text.count(old)!=1:
            raise ValueError("replace needs its unique upstream text")
        return text.replace(old,new,1)
    if op=="between":
        a,b=e["start"],e["end"]
        if not a or not b or text.count(a)!=1 or text.count(b)!=1:
            raise ValueError("middle needs two unique upstream anchors")
        i=text.index(a)+len(a)
        j=text.index(b)
        if j<i:
            raise ValueError("reversed middle anchors")
        return text[:i]+new+text[j:]
    if op=="root_pull_ledger":
        if "\n" in new or "\r" in new or not new.startswith("root于"):
            raise ValueError("root pull ledger must be one root于 line")
        pattern=re.compile(r"^root于[^\r\n]*",re.MULTILINE)
        if len(pattern.findall(text))!=1:
            raise ValueError("expected one upstream root于 line")
        return pattern.sub(lambda _:new,text,count=1)
    if op=="handoff_prefix":
        anchor=e.get("runner_header","## 各原runner真实规则读取与实际运行")
        if text.count(anchor)!=1:
            raise ValueError("runner header is not unique")
        return new+text[text.index(anchor):]
    if op=="remove_marker":
        marker=e["marker"]
        if not re.fullmatch(r"<!--[A-Za-z0-9_-]+-->",marker):
            raise ValueError("invalid runner marker")
        return "".join(x for x in text.splitlines(keepends=True) if not x.startswith(marker))
    raise ValueError("unrecognized text operation "+op)



def reject_json_constant(word):
    raise ValueError("non-JSON numerical constant: "+word)


def json_tokens_unchanged(raw):
    # Validate syntax without converting any decimal spelling to binary floating point.
    json.loads(raw.decode("utf8"),parse_int=lambda x:x,parse_float=lambda x:x,
               parse_constant=reject_json_constant)
    out=bytearray()
    quoted=False
    escaped=False
    for byte in raw:
        if quoted:
            out.append(byte)
            if escaped:
                escaped=False
            elif byte==92:
                escaped=True
            elif byte==34:
                quoted=False
        elif byte==34:
            quoted=True
            out.append(byte)
        elif byte not in (9,10,13,32):
            out.append(byte)
    if quoted or escaped:
        raise ValueError("unterminated JSON string")
    after=bytes(out)+b"\n"
    json.loads(after.decode("utf8"),parse_int=lambda x:x,parse_float=lambda x:x,
               parse_constant=reject_json_constant)
    return after


def prepare_formats(item):
    fmt=item.get("format_json")
    if fmt is None:
        return
    table=json.loads(source(fmt["input"]))
    columns=["repository_path","old_git_blob","old_sha256","old_bytes","new_bytes","terminal_evidence"]
    if table.get("schema")!="original-completed-report-whitespace-candidates-v1" or table.get("columns")!=columns:
        raise ValueError("unrecognized completed-record table")
    rows=table["rows"]
    seen=set()
    for row in rows:
        if not isinstance(row,list) or len(row)!=6:
            raise ValueError("malformed formatting identity row")
        name,oldgit,oldhash,oldbytes,newbytes,evidence=row
        path_ok(name)
        if not name.startswith(TOPIC+"notes/") or not name.endswith(".json") or name in seen:
            raise ValueError("formatting requires distinct existing note JSON paths")
        if re.search(r"(?:^|[/_-])(?:run(?:46|48|49)|r48)(?:[/_.-]|$)",name,re.I):
            raise ValueError("protected historical group is not eligible")
        if not re.fullmatch("[0-9a-f]{40}",oldgit) or not re.fullmatch("[0-9a-f]{64}",oldhash):
            raise ValueError("complete original identities required")
        if (type(oldbytes) is not int or not 0<oldbytes<5000000 or not evidence or
                (newbytes is not None and (type(newbytes) is not int or not 0<newbytes<oldbytes))):
            raise ValueError("explicit completed scope and a strict lossless saving required")
        seen.add(name)
    if not rows or len(rows)!=fmt["expected_count"]:
        raise ValueError("empty or changed formatting group")
    expected=fmt.get("expected_gross_bytes")
    if expected is not None and (any(row[4] is None for row in rows) or sum(row[3]-row[4] for row in rows)!=expected):
        raise ValueError("prepared formatting saving differs")
    receipt=path_ok(fmt["receipt_path"])
    if not receipt.startswith(TOPIC+"notes/") or not receipt.endswith(".json") or receipt in seen:
        raise ValueError("invalid separate formatting receipt")
    item["_format_rows"]=rows


def install_formats(repo,item,head,when):
    fmt=item.get("format_json")
    if fmt is None:
        return {},set()
    changes={}
    canonical=[]
    for name,oldgit,oldhash,oldbytes,newbytes,evidence in item["_format_rows"]:
        if file_at(repo,head,name)!=oldgit:
            raise ValueError("formatting original Git changed: "+name)
        raw=safe_destination(repo,name).read_bytes()
        if len(raw)!=oldbytes or sha(raw)!=oldhash or gitsha(raw)!=oldgit:
            raise ValueError("formatting original whole identity changed: "+name)
        after=json_tokens_unchanged(raw)
        if len(after)>=len(raw) or (newbytes is not None and len(after)!=newbytes):
            raise ValueError("formatting exact new byte count differs or no saving: "+name)
        if evidence.get("new_sha256") and sha(after)!=evidence["new_sha256"]:
            raise ValueError("prepared formatted whole SHA256 differs: "+name)
        changes[name]=after
        canonical.append([name,oldgit,oldhash,oldbytes,gitsha(after),sha(after),len(after)])
    canonical.sort(key=lambda row:row[0])
    packed="".join(json.dumps(row,ensure_ascii=False,separators=(",",":"))+"\n" for row in canonical).encode()
    receipt=fmt["receipt_path"]
    if "expected_receipt_sha" not in fmt or file_at(repo,head,receipt)!=fmt["expected_receipt_sha"]:
        raise ValueError("formatting receipt destination changed")
    desc=fmt["input"]
    audit=dict(fmt["audit"])
    if audit.get("verify_current_workflow_literal_triggers"):
        terms=sorted({term for row in canonical for term in
                      (row[0],row[0][len(TOPIC):],row[0].rsplit("/",1)[-1])})
        grep=call(repo,"grep","--name-only","--fixed-strings","-f","-",head,
                  "--",".github/workflows",data=("\n".join(terms)+"\n").encode(),safe=False)
        if grep.returncode not in (0,1):
            raise RuntimeError("complete workflow literal search failed")
        checked=[]
        for spec in grep.stdout.decode().splitlines():
            workflow=call(repo,"show",spec).stdout.decode()
            lines=workflow.splitlines()
            starts=[i for i,x in enumerate(lines)
                    if re.match(r"^(?:on|'on'|\"on\")\s*:",x)]
            if len(starts)!=1:
                raise ValueError("workflow trigger is not uniquely readable: "+spec)
            i=starts[0]
            j=i+1
            while j<len(lines) and (not lines[j].strip() or
                  lines[j][0].isspace() or lines[j].startswith("#")):
                j+=1
            block="\n".join(lines[i:j])
            if any(term in block for term in terms):
                raise ValueError("completed output is named in a workflow trigger: "+spec)
            checked.append([spec,gitsha(workflow.encode()),sha(block.encode())])
        audit["actual_workflow_literal_check"]={
            "tree":line(repo,"rev-parse",head+":.github/workflows"),
            "whole_workflow_files_with_literal_occurrences":len(checked),
            "trigger_matches":0,
            "checked_identity_rows_sha256":sha(json.dumps(checked,separators=(",",":")).encode()),
            "scope":"Actual git grep across the complete current workflow tree, then complete on blocks of every matching file; broad triggers are covered by the separately identified whole-tree audit."}
    audit.update(schema="original-json-token-preserving-formatting-v1",
        actual_pull_head=head,actual_pull_utc=when,count=len(canonical),
        original_bytes=sum(row[3] for row in canonical),
        new_bytes=sum(row[6] for row in canonical),
        gross_bytes_saved=sum(row[3]-row[6] for row in canonical),
        canonical_columns=["path","old_git","old_sha256","old_bytes","new_git","new_sha256","new_bytes"],
        canonical_rows_sha256=sha(packed),
        canonical_encoding="Sort full paths; UTF-8 compact JSON for each seven-column row and one LF after each row, including the last; no outer array.",
        first_path=canonical[0][0],last_path=canonical[-1][0],
        source_table={k:desc[k] for k in ("path","git_blob_sha","sha256","bytes")},
        reconstruction="The ordinary commit first adding this receipt and its first parent retain all original and formatted records at their same paths; compare changed pre-existing JSON notes to reconstruct every canonical row.")
    changes[receipt]=(json.dumps(audit,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    if len(changes[receipt])>=fmt["receipt_max_bytes"] or fmt["receipt_max_bytes"]>=MAX_FILE:
        raise ValueError("formatting compact receipt exceeds declared bound")
    emit("completed_json_tokens_preserved",count=len(canonical),
         gross_bytes_saved=audit["gross_bytes_saved"],canonical_rows_sha256=sha(packed))
    return changes,{row[0] for row in canonical}


def completed_publication_log(repo,item,head,when):
    spec=item.get("publication_job_log")
    if spec is None:
        return {}
    job=spec["job"]
    if type(job) is not int or job<=0:
        raise ValueError("invalid completed publication job")
    dest=path_ok(spec["path"])
    if not dest.startswith(TOPIC+"notes/") or not dest.endswith(".json") or file_at(repo,head,dest) is not None:
        raise ValueError("diagnostic destination already exists or is outside notes")
    record={"schema":"actual-completed-publication-job-diagnostic-v2",
        "requested_run":spec["run"],"requested_job":job,"log_retrieved":False,
        "actual_pull_head":head,"actual_pull_utc":when,
        "scope":"Administrative diagnosis only; no scientific computation."}
    step="read original job metadata"
    try:
        meta=api("actions/jobs/"+str(job))
        record["actual_job_metadata"]={k:meta.get(k) for k in
            ("id","run_id","status","conclusion","head_sha","started_at","completed_at")}
        if meta["run_id"]!=spec["run"] or meta["status"]!="completed":
            raise ValueError("completed publication job identity changed")
        step="read original completed job log"
        diagnostic_env=dict(os.environ,GH_TOKEN=api_token)
        result=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+REPO+"/actions/jobs/"+str(job)+"/logs"],
            env=diagnostic_env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if result.returncode:
            raise RuntimeError("completed job log retrieval failed: "+
                               result.stderr.decode(errors="replace")[-1200:])
        raw=result.stdout
        record.update(log_retrieved=True,whole_log_bytes=len(raw),whole_log_sha256=sha(raw),
            excerpt_kind="last 6000 decoded UTF-8 characters",
            actual_log_tail=raw.decode("utf8",errors="replace")[-6000:].replace(chr(27),"<ESC>"))
    except Exception as error:
        record["diagnostic_failure"]={"step":step,"type":type(error).__name__,"message":str(error)}
    data=(json.dumps(record,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    if len(data)>=20000:
        record["actual_log_tail"]=record.get("actual_log_tail","")[-1500:]
        record["excerpt_kind"]="last 1500 decoded UTF-8 characters"
        data=(json.dumps(record,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    if len(data)>=20000:
        raise ValueError("administrative diagnostic exceeds bounded report")
    return {dest:data}


# These are the only five historical navigation copies eligible for this read-only scan.
NAV_COPIES = (
    ("log-checkpoint-through-request109-2026-11-15.md",96186,"9c30732c8d7fa6e8017dad9a47b46a801f44fbcf","9e4fc62c508770b94d7ad4343b52df5616d57b70","log.md"),
    ("log-checkpoint-through-request151-target-2026-11-15.md",93093,"c365cc745f6101776d646553162f2da665503d13","04b5aa2abffdb8a5efac35f6b1d38d1e3f4dddab","log.md"),
    ("notes/2026-11-28-log-archive-through-ret71.md",95481,"16886cc06e2e1d60afcbd17eb5206a4325756d2b","fdbe7d39759eda842eb6b7f5ceebea234067a268","log.md"),
    ("results-index-before-request195.md",96703,"771eae35f3150a2e1792545fc60a170f1d91a15c","584e7d946fd9127038d803cdc325cd91d3e1856f","results.md"),
    ("results-index-through-actual120.md",97869,"af2018f8686fda33d088c581121be30172d984d8","63e5720e227dde734882563922afa70bdf277530","results.md"),
)
nav_scan_cache = {}


def nav_tree(repo,head):
    entries={}
    links=[]
    for record in call(repo,"ls-tree","-rz","--full-tree",head).stdout.split(b"\0"):
        if not record:
            continue
        header,raw_path=record.split(b"\t",1)
        mode,kind,oid=(field.decode("ascii") for field in header.split())
        path=os.fsdecode(raw_path)
        if kind=="commit" and mode=="160000":
            links.append([path,oid])
        elif kind=="blob" and mode in ("100644","100755","120000"):
            entries[path]=(mode,oid)
        else:
            raise ValueError("unexpected tracked object type in reference audit")
    return entries,links


def scan_nav_blob(stream,size,expected,words,pattern,retain,keep_digest=False):
    # Search *bytes*, including NUL-containing files. Positions are offsets in this
    # precise Git object. The delayed suffix retains matches spanning read blocks.
    gh=hashlib.sha1(("blob "+str(size)+"\0").encode("ascii"))
    sh=hashlib.sha256()
    tail=b""
    read=base=0
    line_no=1
    last_lf=-1
    hits=[]
    while True:
        chunk=stream.read(1<<20)
        read+=len(chunk)
        gh.update(chunk)
        sh.update(chunk)
        data=tail+chunk
        cut=max(0,len(data)-retain) if chunk else len(data)
        cursor=0
        search_at=0
        while search_at<cut:
            match=pattern.search(data,search_at)
            if match is None or match.start()>=cut:
                break
            pos=match.start()
            search_at=pos+1
            line_no+=data.count(b"\n",cursor,pos)
            lf=data.rfind(b"\n",cursor,pos)
            if lf>=0:
                last_lf=base+lf
            # Equal literals may name more than one representation. A shorter
            # literal may also start at the same byte as a longer literal.
            for idx,word in enumerate(words):
                if data.startswith(word,pos):
                    hits.append([idx,base+pos,line_no,base+pos-last_lf])
            cursor=pos
        line_no+=data.count(b"\n",cursor,cut)
        lf=data.rfind(b"\n",cursor,cut)
        if lf>=0:
            last_lf=base+lf
        base+=cut
        tail=data[cut:]
        if not chunk:
            break
    if read!=size or gh.hexdigest()!=expected:
        return None
    return (size,sh.hexdigest(),hits) if hits or keep_digest else (size,None,[])


def scan_nav_archive(repo,head,entries,words,pattern,retain):
    # A partial clone need not fetch the entire repository into the job's disk.
    # Use one snapshot stream, verify every accepted blob by its Git identity,
    # then get omitted or archive-transformed objects from the real Git tree.
    import io
    import tarfile
    n=0
    stream_env=dict(os.environ,GH_TOKEN=api_token)
    with tempfile.TemporaryFile() as errors:
        proc=subprocess.Popen(["gh","api","repos/"+REPO+"/tarball/"+head],
            cwd=repo,env=stream_env,stdout=subprocess.PIPE,stderr=errors)
        try:
            with proc.stdout, tarfile.open(fileobj=proc.stdout,mode="r|gz") as archive:
                for member in archive:
                    _,sep,path=member.name.partition("/")
                    entry=entries.get(path) if sep else None
                    if not entry or entry[1] in nav_scan_cache:
                        continue
                    mode,oid=entry
                    if member.issym() and mode=="120000":
                        raw=os.fsencode(member.linkname)
                        result=scan_nav_blob(io.BytesIO(raw),len(raw),oid,words,pattern,retain)
                    elif member.isfile() and mode!="120000":
                        with archive.extractfile(member) as inp:
                            result=scan_nav_blob(inp,member.size,oid,words,pattern,retain)
                    else:
                        continue
                    if result is not None:
                        nav_scan_cache[oid]=result
                        n+=1
            # tar end-of-archive can precede the final gzip trailer. Closing
            # the pipe there may give gh a benign broken pipe; verified objects
            # remain valid and any missing entries are read directly below.
        finally:
            if proc.poll() is None:
                proc.terminate()
            proc.wait()
    return n


def direct_nav_blob(repo,oid,words,pattern,retain,keep_digest=False):
    size=int(line(repo,"cat-file","-s",oid))
    proc=subprocess.Popen(["git","cat-file","blob",oid],cwd=repo,env=env,stdout=subprocess.PIPE)
    try:
        with proc.stdout:
            result=scan_nav_blob(proc.stdout,size,oid,words,pattern,retain,keep_digest=keep_digest)
        if proc.wait()!=0 or result is None:
            raise ValueError("Git blob read or integrity check failed: "+oid)
        return result
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()


def administrative_nav_audit(repo,item,head,when):
    config=item.get("administrative_nav_reference_audit")
    if config is None:
        return {}
    if set(config)!={"receipt_path"} or set(item)-{"id","message","administrative_nav_reference_audit"}:
        raise ValueError("the navigation reference audit is a standalone read-only item")
    dest=path_ok(config["receipt_path"])
    if (not dest.startswith(TOPIC+"notes/") or not dest.endswith(".json")
            or file_at(repo,head,dest) is not None):
        raise ValueError("audit requires a new separate topic note")
    entries,gitlinks=nav_tree(repo,head)
    hashes=[]
    words=[]
    aliases=[]
    for index,(relative,size,oid,prior,original) in enumerate(NAV_COPIES,1):
        full=TOPIC+relative
        if entries.get(full) not in (("100644",oid),("100755",oid)):
            raise ValueError("the administrative copy changed: "+full)
        if call(repo,"cat-file","-e",prior+"^{commit}",safe=False).returncode:
            call(repo,"fetch","--no-tags","--depth=1","--filter=blob:none","origin",prior)
        if file_at(repo,prior,TOPIC+original)!=oid:
            raise ValueError("the named historical original has a different Git identity")
        raw=call(repo,"cat-file","blob",oid).stdout
        if len(raw)!=size or gitsha(raw)!=oid:
            raise ValueError("navigation copy byte identity mismatch")
        digest=sha(raw)
        hashes.append([index,full,size,oid,digest,prior,TOPIC+original])
        variants=(("repository_path",full),("topic_relative",relative),
                  ("basename",PurePosixPath(relative).name),("git_blob",oid),("sha256",digest))
        for kind,value in variants:
            needle=value.encode("ascii")
            if needle not in words:
                words.append(needle)
                aliases.append([])
            aliases[words.index(needle)].append([index,kind])
    pattern=re.compile(b"|".join(re.escape(w) for w in words))
    retain=max(map(len,words))-1
    oids={oid for _,oid in entries.values()}
    missing=oids-nav_scan_cache.keys()
    if len(missing)>256:
        scan_nav_archive(repo,head,entries,words,pattern,retain)
    for oid in sorted(oids-nav_scan_cache.keys()):
        nav_scan_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    matched=[]
    total_hits=non_md=0
    for path,(mode,oid) in entries.items():
        size,digest,positions=nav_scan_cache[oid]
        if not positions:
            continue
        is_md=path.lower().endswith((".md",".markdown"))
        total_hits+=len(positions)
        non_md+=int(not is_md)
        matched.append([path,mode,oid,size,digest,is_md,positions])
    receipt={"scope":"Exact literal byte references in every blob of the named current tracked Git tree; regular files, executable files and symlink targets. LF counts lines. No decompression, dynamically assembled names, abbreviations or external consumers are inferred. A Git submodule, if present, is a gitlink rather than a file in this tree.",
        "head":head,"tree":line(repo,"rev-parse",head+"^{tree}"),"actual_pull_utc":when,
        "administrative_run":os.environ.get("GITHUB_RUN_ID"),"attempt":os.environ.get("GITHUB_RUN_ATTEMPT"),
        "candidate_columns":["candidate","path","bytes","git_blob","sha256","historical_commit","historical_path"],
        "candidates":hashes,"literal_aliases_by_zero_based_id":aliases,
        "all_tracked_blob_paths":len(entries),"unique_verified_blobs":len(oids),"gitlinks":gitlinks,
        "matched_file_count":len(matched),"non_markdown_matched_files":non_md,"literal_addresses":total_hits,
        "match_columns":["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        "address_columns":["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],
        "matched_files":matched,"complete":True}
    body=(json.dumps(receipt,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(body)>=30000:
        raise ValueError("complete navigation reference receipt exceeds 29999 bytes: "+str(len(body))+
                         " bytes, "+str(len(matched))+" files, "+str(total_hits)+" literal addresses")
    return {dest:body}



# An independent audit of four earlier log navigation copies. Their preserved
# archive bytes and primary log bytes differ by the stated navigation edits.
FOUR_LOG_SNAPSHOT = "2cd7f8395b3610cf1da28d433ff572b91e64ec09"
FOUR_LOG_SOURCES = [["log-archive-before-1930-2026-11-14.md",65137,"66aba2d1486dd193474e062aae05bb1c841c9981","1ab9a02c3a4035726c9dec4501936ff195d835f7d3eac6f62da38d903418f3f7","d843fb1dcc8cb4b80e54956d98f8076a9c1398c5",65136,"d72beb782b020670f0733248347527477ed4d10d","ffe4ab99d836882c240fb59b67c6c138cbd6c793c2ecbfad8cdfe7fb148489be"],["log-archive-before-request17-2026-11-14.md",67527,"2914d103ff055a7dc2422d8b7e182dcb3ec6a2e5","f20f70e69a7da7d033dab4ed0b98d16d78b2cc6119903927bfd7340a8dbcccb3","61aaa79cdeaa8345187bf3d0e960478fe3476f4f",67526,"a8efa2a73fdec1175b1ce6407a79939fe805a6b1","cd1513275613bccaa55686cf60fad6e03095ecb4a316272f8a9bdc1e49d8f0c4"],["log-checkpoint-before-R431.md",99074,"83a22ad53209cf2d7f284384b043c48cfce4070b","df1f8bc0577ea966049f027579e2a813d7fcebfcb9e2d8ac63416425d33e5896","e2da1847c9865f3309e2c56fe0ea3b41883b0d98",98941,"db0a477339be0b6be687216541f87f9c6afc7a51","3b75bf33fca3ed3cf3e81153685c1f3d7cc2c9e6acfa7282d37be0a5fc7e377d"],["log-through-R478-2026-11-16.md",92604,"4ced3974068226e6c64a7eec331b6b587a762363","9259027d3cb055650621031d0befd70bff261383fbdf6a8177cf4aedc6176c3f","717728428875340decc4a924bcedd3b939b22619",92312,"cd5161a968aa41faa0fdb53c9b60b1bcce7c5923","7af699ea6fc93d633b883c26b42560c348e03add52a8a2fb92c40fd8d3c469be"]]
FOUR_LOG_RECEIPT = TOPIC+"notes/2026-11-29-four-historical-log-navigation-current-reference-audit.json"
FOUR_HISTORY_RECEIPT = TOPIC+"notes/2026-11-29-five-navigation-copies-current-reference-audit.json"
FOUR_HISTORY_OID = "71f6b3962a3545189537edc6acd167f89567dc4f"
FOUR_HISTORY_SHA256 = "d658e1a4df2a86c241f93efb3939bef88b99ea087ec645cda87d7104dbea42dc"
four_log_caches = {}


def four_history_commit(repo,commit):
    if call(repo,"cat-file","-e",commit+"^{commit}",safe=False).returncode:
        call(repo,"fetch","--no-tags","--depth=1","--filter=blob:none","origin",commit)


def four_expected_copy(index,body):
    if index<2:
        return body+b"\n"
    lines=body.splitlines(keepends=True)
    prefix=b"https://github.com/Rogerhu12/math-research-public/blob/2e85e46cf5771a4764d1ac15a25da806e3e1f36d/topics/visible-flex-larger-amplitude/"
    if index==2:
        key=b"notes/2026-11-15-open-checkpoint-before-requests186-188.md"
        changes=((483,key,prefix+key),)
    else:
        changes=[]
        for line_number,stem in ((191,b"R457"),(196,b"R459")):
            key=b"notes/2026-11-16-handoff-checkpoint-before-"+stem+b".md"
            changes.append((line_number,key,"[原全文](".encode()+prefix+key+b")"))
    for line_number,key,replacement in changes:
        first=lines[line_number-1]
        if first.count(key)!=1:
            raise ValueError("fixed log navigation comparison lost its unique old target")
        lines[line_number-1]=first.replace(key,replacement,1)
    return b"".join(lines)


def audit_four_log_references(repo,item,head,when):
    global nav_scan_cache
    cfg=item.get("four_historical_log_reference_audit")
    if cfg is None:
        return {}
    if (set(item)!={"id","message","four_historical_log_reference_audit"}
        or cfg!={"receipt_path":FOUR_LOG_RECEIPT} or file_at(repo,head,FOUR_LOG_RECEIPT) is not None):
        raise ValueError("the four-log audit has one new administrative receipt and no other change")
    entries,gitlinks=nav_tree(repo,head)
    four_history_commit(repo,FOUR_LOG_SNAPSHOT)
    candidates=[];words=[];aliases=[]
    for i,row in enumerate(FOUR_LOG_SOURCES):
        name,size,oid,digest,commit,prior_size,prior_oid,prior_digest=row
        path=TOPIC+name
        if entries.get(path)!=("100644",oid) or file_at(repo,FOUR_LOG_SNAPSHOT,path)!=oid:
            raise ValueError("four-log archive changed: "+path)
        four_history_commit(repo,commit)
        if file_at(repo,commit,TOPIC+"log.md")!=prior_oid:
            raise ValueError("four-log primary identity changed: "+name)
        copy=call(repo,"cat-file","blob",oid).stdout
        prior=call(repo,"cat-file","blob",prior_oid).stdout
        if ((len(copy),gitsha(copy),sha(copy))!=(size,oid,digest) or
            (len(prior),gitsha(prior),sha(prior))!=(prior_size,prior_oid,prior_digest)
            or four_expected_copy(i,prior)!=copy):
            raise ValueError("archive is not the exact documented navigation edit of its original: "+name)
        candidates.append([i+1,path,size,oid,digest,FOUR_LOG_SNAPSHOT,commit,TOPIC+"log.md",
                           prior_size,prior_oid,prior_digest,("terminal LF","terminal LF","link line 483","links lines 191 and 196")[i]])
        for variant,val in (("repository_path",path),("topic_relative",name),("basename",name),
                            ("git_blob",oid),("sha256",digest)):
            word=val.encode("ascii")
            if word not in words:
                words.append(word);aliases.append([])
            aliases[words.index(word)].append([i+1,variant])
    if len(words)!=16:
        raise ValueError("unexpected four-log literal count")
    pattern=re.compile(b"|".join(re.escape(word) for word in words))
    retain=max(map(len,words))-1
    signature=sha(b"\0".join(words))
    cache=four_log_caches.setdefault(signature,{})
    ids={oid for _,oid in entries.values()}
    # Both full repository scans use the same verified archive reader. It is
    # synchronous. Restore the first-five namespace even if the read fails.
    if len(ids-cache.keys())>256:
        five_cache=nav_scan_cache
        try:
            nav_scan_cache=cache
            scan_nav_archive(repo,head,entries,words,pattern,retain)
        finally:
            nav_scan_cache=five_cache
    for oid in sorted(ids-cache.keys()):
        cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    rows=[];history_rows=[];other_non_md=[];n=0
    for path,(mode,oid) in entries.items():
        size,digest,hits=cache[oid]
        if not hits:
            continue
        is_md=path.lower().endswith((".md",".markdown"))
        historic=(path==FOUR_HISTORY_RECEIPT and oid==FOUR_HISTORY_OID and size==4809
            and digest==FOUR_HISTORY_SHA256 and [(t[0],t[1]) for t in hits]==[(8,2989),(9,3026),(10,3067),(11,3116)])
        row_index=len(rows)
        if historic:
            history_rows.append(row_index)
        elif not is_md:
            other_non_md.append(row_index)
        rows.append([path,mode,oid,size,digest,is_md,hits]);n+=len(hits)
    receipt=dict(schema="four-historical-log-current-tracked-literal-references-v1",
        head=head,tree=line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,
        administrative_run=os.environ.get("GITHUB_RUN_ID"),attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
        candidate_columns=["candidate","path","bytes","git_blob","sha256","immutable_archive_commit",
                           "primary_commit","primary_path","primary_bytes","primary_git_blob","primary_sha256","verified_difference"],
        candidates=candidates,literal_aliases_by_zero_based_id=aliases,
        ordered_literal_bytes_sha256=signature,hash_encoding="Literal ASCII bytes in declared order separated by a single NUL, no trailing NUL.",
        all_tracked_blob_paths=len(entries),unique_verified_blobs=len(ids),gitlinks=gitlinks,
        matched_file_count=len(rows),non_markdown_matched_files=len(history_rows)+len(other_non_md),
        known_historical_receipt_rows=history_rows,other_non_markdown_rows=other_non_md,
        historical_scope="The exact first-five 4809-byte receipt lists the R431 archive as a Markdown consumer at /matched_files/0. Its four literal offsets refer exclusively to that row identity. Any other non-Markdown matches, even under notes/, appear in other_non_markdown_rows.",
        literal_addresses=n,match_columns=["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        address_columns=["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],
        matched_files=rows,complete=True,
        scope="Read-only exact literal scan of the named tracked tree. File body bytes including symlink targets are examined once per distinct verified Git blob. No untracked, decompressed, externally constructed or abbreviated references are inferred. No archive replacement is authorized by this receipt.")
    body=(json.dumps(receipt,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(body)>=30000:
        raise ValueError("complete four-log reference receipt exceeds 29999 bytes: "+str((len(body),len(rows),n)))
    emit("four_historical_log_references",head=head,matched=len(rows),historical=len(history_rows),other_non_markdown=len(other_non_md))
    return {FOUR_LOG_RECEIPT:body}

NAV_RECEIPT = TOPIC+"notes/2026-11-29-five-navigation-copies-current-reference-audit.json"
NAV_RECEIPT_GIT = "71f6b3962a3545189537edc6acd167f89567dc4f"
nav_delta_cache = {}


def nav_replacement_delta(repo,item,head,when):
    cfg=item.get("guard_five_navigation_replacements")
    if cfg is None:
        return {},False
    names={TOPIC+row[0]:row[2] for row in NAV_COPIES}
    files=item.get("files",[])
    if (set(cfg)!={"receipt_path"} or set(item)-{"id","message","files","edits","guard_five_navigation_replacements"}
            or len(files)!=5 or {f["path"]:f.get("expected_sha") for f in files}!=names
            or any(not x["path"].endswith(".md") or x["path"] in names for x in item.get("edits",[]))):
        raise ValueError("delta guard is solely for the five exact historical-copy replacements")
    dest=path_ok(cfg["receipt_path"])
    if (not dest.startswith(TOPIC+"notes/") or not dest.endswith(".json")
            or file_at(repo,head,dest) is not None):
        raise ValueError("delta guard requires a new separate receipt")
    if file_at(repo,head,NAV_RECEIPT)!=NAV_RECEIPT_GIT:
        raise ValueError("fixed full-tree reference receipt has changed")
    before=call(repo,"cat-file","blob",NAV_RECEIPT_GIT).stdout
    identity(before,{"bytes":4809,"sha256":"d658e1a4df2a86c241f93efb3939bef88b99ea087ec645cda87d7104dbea42dc",
                     "git_blob_sha":NAV_RECEIPT_GIT,"path":NAV_RECEIPT})
    original=json.loads(before)
    base=original["head"]
    if not original["complete"] or original["non_markdown_matched_files"]!=0:
        raise ValueError("the fixed full-tree receipt did not certify the baseline")
    if call(repo,"cat-file","-e",base+"^{commit}",safe=False).returncode:
        call(repo,"fetch","--no-tags","--depth=1","--filter=blob:none","origin",base)
    if line(repo,"rev-parse",base+"^{tree}")!=original["tree"]:
        raise ValueError("original reference-audit tree mismatch")
    words=[]
    for aliases in original["literal_aliases_by_zero_based_id"]:
        idx,kind=aliases[0]
        _,full,_,oid,digest,_,_=original["candidates"][idx-1]
        value={"repository_path":full,"topic_relative":full[len(TOPIC):],
               "basename":PurePosixPath(full).name,"git_blob":oid,"sha256":digest}[kind]
        words.append(value.encode("ascii"))
    pattern=re.compile(b"|".join(re.escape(w) for w in words))
    retain=max(map(len,words))-1
    fields=call(repo,"diff-tree","-r","--raw","-z","--no-commit-id","--no-abbrev",
                "--no-renames",original["tree"],head+"^{tree}","--").stdout.split(b"\0")
    if fields[-1]!=b"" or len(fields)%2!=1:
        raise ValueError("unexpected raw changed-tree listing")
    rows=[]
    rejected=[]
    for header,path_bytes in zip(fields[:-1:2],fields[1::2]):
        old_mode,new_mode,old_oid,oid,status=header.decode("ascii").removeprefix(":").split()
        path=os.fsdecode(path_bytes)
        row=[path,status,old_oid,None if new_mode=="000000" else oid,new_mode,None,None,None,[]]
        if new_mode in ("100644","100755","120000"):
            if oid not in nav_delta_cache:
                nav_delta_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain,keep_digest=True)
            size,digest,hits=nav_delta_cache[oid]
            row[5:]=[size,digest,path.lower().endswith((".md",".markdown")),hits]
            if hits and not row[7] and (path,oid)!=(NAV_RECEIPT,NAV_RECEIPT_GIT):
                rejected.append(len(rows))
        elif new_mode not in ("000000","160000"):
            raise ValueError("unexpected changed tracked mode "+new_mode)
        rows.append(row)
    blocked=bool(rejected)
    receipt={"schema":"five-nav-identity-references-delta-v1","actual_pull_utc":when,"head":head,
        "tree":line(repo,"rev-parse",head+"^{tree}"),"baseline_head":base,"baseline_tree":original["tree"],
        "baseline_receipt":[NAV_RECEIPT,NAV_RECEIPT_GIT,4809,sha(before)],"word_count":len(words),
        "columns":["path","delta_status","old_object","current_object","current_mode","current_bytes",
                   "current_sha256","markdown","addresses"],"rows":rows,"blocked_non_md_row_indices":rejected,
        "decision":"record only; all five replacements and associated edits suppressed" if blocked else
                   "the five expected-original-Git replacements may proceed together at this exact head",
        "scope":"All newly present or modified tracked blob bytes relative to the full baseline tree, including symlink targets. For literal IDs and address units see the immutable baseline receipt. Deletions and gitlinks have no tracked file body to scan. The exact baseline receipt itself is the sole non-Markdown match exception."}
    data=(json.dumps(receipt,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=30000:
        raise ValueError("complete navigation delta receipt exceeds 29999 bytes; no replacement applied")
    emit("five_navigation_delta",changed=len(rows),blocked_non_md=len(rejected),head=head)
    return {dest:data},blocked


def install(repo,item,head,when):
    changes,formatted_names=install_formats(repo,item,head,when)
    changes.update(completed_publication_log(repo,item,head,when))
    changes.update(administrative_nav_audit(repo,item,head,when))
    changes.update(audit_four_log_references(repo,item,head,when))
    delta_receipt,blocked=nav_replacement_delta(repo,item,head,when)
    changes.update(delta_receipt)
    if blocked:
        item={**item,"files":[],"edits":[]}
    for f in item.get("files",[]):
        name=path_ok(f["path"])
        if name in changes:
            raise ValueError("overlapping whole-file and formatting operations")
        have=file_at(repo,head,name)
        if have==f["git_blob_sha"]:
            continue
        if "expected_sha" not in f or have!=f["expected_sha"]:
            raise ValueError("upstream whole-file identity changed: "+name+" = "+str(have))
        changes[name]=source(f)
    for e in item.get("edits",[]):
        name=path_ok(e["path"])
        if e["op"] in ("remove_marker","handoff_prefix","root_pull_ledger") and name!=HANDOFF:
            raise ValueError("runner row operation outside HANDOFF")
        dest=safe_destination(repo,name)
        before=changes.get(name)
        if before is None:
            before=dest.read_bytes() if dest.exists() else b""
        before=before.decode("utf8")
        local=dict(e)
        if "text_from" in e:
            local["text"]=source(e["text_from"]).decode("utf8")
        if "text" in local:
            local["text"]=local["text"].replace("{{ACTUAL_PULL_HEAD}}",head).replace("{{ACTUAL_PULL_UTC}}",when)
        after=edit_text(before,local)
        if before!=after:
            changes[name]=after.encode()
    if HANDOFF in changes:
        old=(repo/HANDOFF).read_text()
        remove={e["marker"] for e in item.get("edits",[]) if e["path"]==HANDOFF and e["op"]=="remove_marker"}
        def rows(text):
            return collections.Counter(x for x in text.splitlines() if re.match(r"^<!--[A-Za-z0-9_-]+-->",x)
                                       and not any(x.startswith(m) for m in remove))
        if rows(old)-rows(changes[HANDOFF].decode()):
            raise ValueError("an upstream runner row would be changed without its named retirement")
    delta=0
    for name,data in changes.items():
        dest=safe_destination(repo,name)
        limit=5000000 if name in formatted_names else 10000 if name==HANDOFF else 30000 if name==TOPIC+"open.md" else MAX_FILE
        if not data or len(data)>=limit:
            raise ValueError("empty or oversized result: "+name)
        if name.startswith(TOPIC):
            delta+=len(data)-(dest.stat().st_size if dest.exists() else 0)
    n=topic_bytes(repo,head)
    if n+delta>200000000:
        raise ValueError("topic byte limit: "+str((n,delta)))
    for name,data in changes.items():
        dest=safe_destination(repo,name)
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(data)
    if changes:
        call(repo,"add","--",*changes)
    return n,delta


def remote_head(repo):
    return line(repo,"rev-parse","refs/remotes/origin/main")


def pull(repo):
    result=call(repo,"pull","--rebase","origin","main",safe=False)
    if result.returncode:
        if line(repo,"rev-parse","--is-inside-work-tree")=="true" and any(
            Path(line(repo,"rev-parse","--path-format=absolute","--git-path",s)).exists()
            for s in ("rebase-merge","rebase-apply")):
            call(repo,"rebase","--abort")
            emit("upstream_conflict_rebuild",head=remote_head(repo))
        else:
            raise RuntimeError("git pull --rebase: "+result.stderr.decode(errors="replace")[-2200:])
    head=remote_head(repo)
    # The checkout is this job's disposable clone. Only discard our own unpushed candidate.
    call(repo,"reset","--hard",head)
    return head,timestamp(),read_rules(repo,head)


def previous(repo,base,head,key):
    return line(repo,"log","-1","--format=%H","--fixed-strings","--grep=Visible-Larger-Payload: "+key,base+".."+head)


def main():
    control=Path(os.environ["GITHUB_WORKSPACE"])
    batch=control/CONTROL/"batch.json"
    plan=json.loads(batch.read_bytes())
    base=plan["base_main"]
    if not re.fullmatch("[0-9a-f]{40}",base):
        raise ValueError("batch needs its actual main baseline")
    items=get_input(plan,control)
    paths=set(RULES)
    for item in items:
        prepare_formats(item)
        paths.update(path_ok(e["path"]) for e in item.get("files",[])+item.get("edits",[]))
        paths.update(row[0] for row in item.get("_format_rows",[]))
        if "publication_job_log" in item:
            paths.add(path_ok(item["publication_job_log"]["path"]))
        if "format_json" in item:
            paths.add(path_ok(item["format_json"]["receipt_path"]))
        if "four_historical_log_reference_audit" in item:
            paths.add(path_ok(item["four_historical_log_reference_audit"]["receipt_path"]))
        if "administrative_nav_reference_audit" in item:
            paths.add(path_ok(item["administrative_nav_reference_audit"]["receipt_path"]))
        if "guard_five_navigation_replacements" in item:
            paths.add(path_ok(item["guard_five_navigation_replacements"]["receipt_path"]))
    with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
        repo=Path(tmp)/"main"
        call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=16",
             "--no-checkout","https://github.com/"+REPO+".git",str(repo))
        call(repo,"sparse-checkout","init","--no-cone")
        call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+s+"\n" for s in sorted(paths))).encode())
        call(repo,"checkout","main")
        call(repo,"config","user.name","github-actions[bot]")
        call(repo,"config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
        while call(repo,"merge-base","--is-ancestor",base,remote_head(repo),safe=False).returncode:
            if line(repo,"rev-parse","--is-shallow-repository")!="true":
                raise ValueError("provided baseline is not an ancestor of main")
            call(repo,"fetch","--deepen=128","origin","main")
        for item in items:
            if auth_kind=="builtin" and any(x["path"].startswith(".github/workflows/") for x in item.get("files",[])+item.get("edits",[])):
                raise RuntimeError("only research text publication is configured for this batch with the built-in GITHUB_TOKEN")
            emit("publication_credential_kind",item=item["id"],kind=auth_kind)
            key=sha(json.dumps(item,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())
            attempt=0
            while True:
                attempt+=1
                head,when,reads=pull(repo)
                prior=previous(repo,base,head,key)
                if prior:
                    emit("already_published",item=item["id"],commit=prior,pull_head=head,pull_utc=when)
                    break
                emit("readme_after_true_pull",item=item["id"],attempt=attempt,head=head,utc=when,reads=reads)
                n,delta=install(repo,item,head,when)
                if call(repo,"diff","--cached","--quiet",safe=False).returncode==0:
                    emit("already_satisfied",item=item["id"],head=head)
                    break
                call(repo,"commit","-m",item["message"],"-m","Visible-Larger-Payload: "+key)
                commit=line(repo,"rev-parse","HEAD")
                pushed=call(repo,"push","--porcelain","origin","HEAD:refs/heads/main",safe=False)
                event=(pushed.stdout+pushed.stderr).decode(errors="replace")
                if pushed.returncode==0:
                    emit("published",item=item["id"],source=commit,parent=head,attempt=attempt,pull_utc=when,
                         topic_before=n,topic_after=n+delta,run=os.environ["GITHUB_RUN_ID"])
                    break
                if any(s in event.lower() for s in ("non-fast-forward","fetch first","cannot lock ref","failed to update ref","stale info")):
                    emit("non_fast_forward",item=item["id"],candidate=commit,attempt=attempt)
                    continue
                if any(s in event.lower() for s in ("connection reset","could not resolve host","unable to access","http 502","http 503","http 504","unexpected disconnect")) and not any(s in event.lower() for s in ("403","401","denied","protected branch")):
                    emit("transport_retry_after_checking_main",item=item["id"],candidate=commit)
                    time.sleep(min(20,2*attempt))
                    continue
                raise RuntimeError("ordinary git push failed for "+item["id"]+": "+event[-2200:])


if __name__=="__main__":
    main()
