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


# The four-log baseline and this delta use their own literal namespace. The
# single audited receipt is supplied by the publication item after its real run.
FOUR_PAGE_IDENTITIES = [["log-archive-before-1930-2026-11-14.md","66aba2d1486dd193474e062aae05bb1c841c9981",1243,"3aee6bae2b8b04f66154e89f20308d76589ce082","595bbfcdd0a58c324a088d4c4e9d19bbde451e3c5852c81fab746260ba1e9f70"],["log-archive-before-request17-2026-11-14.md","2914d103ff055a7dc2422d8b7e182dcb3ec6a2e5",1267,"5c849d9c8df3ff8ce8743649d6cd59d4f12c53e0","f1aecfc6522e6660433d8d3cf29956816340e9981c48a0db5016f61c09d8ce40"],["log-checkpoint-before-R431.md","83a22ad53209cf2d7f284384b043c48cfce4070b",1368,"38218869491b6ae94e86495a1c231249ba2ae6ff","33c0bec19df04bf1966a39265c694f1a29aee813468cdad19c4d585e0bc699c8"],["log-through-R478-2026-11-16.md","4ced3974068226e6c64a7eec331b6b587a762363",1444,"47ac9675821e33a97836a07eb93159024e82dc6f","0c1bd282f64c9764c2ed0b654a1c827ea70f937af81b703d816c247c1c1162f9"]]
FOUR_DELTA_RECEIPT = TOPIC+"notes/2026-11-29-four-historical-log-navigation-replacement-delta.json"
four_delta_cache = {}


def four_nav_delta(repo,item,head,when):
    cfg=item.get("guard_four_historical_log_replacements")
    if cfg is None:
        return {},False
    if (set(item)!={"id","message","files","guard_four_historical_log_replacements"}
            or set(cfg)!={"baseline","receipt_path"} or cfg["receipt_path"]!=FOUR_DELTA_RECEIPT
            or file_at(repo,head,FOUR_DELTA_RECEIPT) is not None):
        raise ValueError("the four-page item requires four exact files and a new separate delta receipt")
    files=item["files"]
    supplied=sorted((f["path"],f.get("expected_sha"),f["bytes"],f["git_blob_sha"],f["sha256"]) for f in files)
    expected=sorted((TOPIC+n,old,size,oid,digest) for n,old,size,oid,digest in FOUR_PAGE_IDENTITIES)
    if supplied!=expected or any(file_at(repo,head,n)!=old for n,old,_,_,_ in expected):
        raise ValueError("one of the four original archives or its proposed whole navigation page changed")
    bound=cfg["baseline"]
    if (set(bound)!={"path","bytes","sha256","git_blob_sha"} or bound["path"]!=FOUR_LOG_RECEIPT
            or not 0<bound["bytes"]<30000 or file_at(repo,head,FOUR_LOG_RECEIPT)!=bound["git_blob_sha"]):
        raise ValueError("the root-approved four-log baseline receipt is missing or changed")
    body=identity(call(repo,"cat-file","blob",bound["git_blob_sha"]).stdout,bound)
    base=json.loads(body)
    start=base["head"]
    four_history_commit(repo,start)
    if (base["schema"]!="four-historical-log-current-tracked-literal-references-v1" or base["complete"] is not True
            or line(repo,"rev-parse",start+"^{tree}")!=base["tree"]):
        raise ValueError("invalid four-log baseline or original Git tree")
    # The source constants, rather than unverified metadata in that receipt,
    # determine all sixteen exact literal bytes.
    words=[]
    for i,(name,size,oid,digest,*_) in enumerate(FOUR_LOG_SOURCES):
        if base["candidates"][i][:5]!=[i+1,TOPIC+name,size,oid,digest]:
            raise ValueError("four-log baseline candidate mismatch")
        words.extend(v.encode("ascii") for v in (TOPIC+name,name,oid,digest))
    signature=sha(b"\0".join(words))
    if signature!="8d15f40236d8eaae899c375155f60c91349bb15864276f8f7616cc18ea3c2931" or base["ordered_literal_bytes_sha256"]!=signature:
        raise ValueError("four-log word identity mismatch")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    def historical(path,oid,size,digest,hits):
        return (path==FOUR_HISTORY_RECEIPT and oid==FOUR_HISTORY_OID and size==4809 and digest==FOUR_HISTORY_SHA256
                and [(r[0],r[1]) for r in hits]==[(8,2989),(9,3026),(10,3067),(11,3116)])
    old_unexpected=[]
    for i,(path,mode,oid,size,digest,md,hits) in enumerate(base["matched_files"]):
        if md!=path.lower().endswith((".md",".markdown")):
            raise ValueError("four-log original file classification mismatch")
        if not md and not historical(path,oid,size,digest,hits):
            old_unexpected.append(i)
    if old_unexpected!=base["other_non_markdown_rows"]:
        raise ValueError("four-log baseline classifications disagree")
    tree=line(repo,"rev-parse",head+"^{tree}")
    fields=call(repo,"diff-tree","-r","--raw","-z","--no-commit-id","--no-abbrev",
                "--no-renames",base["tree"],tree,"--").stdout.split(b"\0")
    if fields[-1]!=b"" or len(fields)%2!=1:
        raise ValueError("unexpected four-log raw changed-tree listing")
    rows=[]
    rejected=[]
    for header,pathbytes in zip(fields[:-1:2],fields[1::2]):
        oldmode,mode,previous,oid,status=header.decode("ascii").removeprefix(":").split()
        path=os.fsdecode(pathbytes)
        row=[path,status,previous,None if mode=="000000" else oid,mode,None,None,None,[]]
        if mode in ("100644","100755","120000"):
            if oid not in four_delta_cache:
                four_delta_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain,keep_digest=True)
            size,digest,hits=four_delta_cache[oid]
            md=path.lower().endswith((".md",".markdown"))
            row[5:]=[size,digest,md,hits]
            exempt=(path==FOUR_LOG_RECEIPT and oid==bound["git_blob_sha"] and size==bound["bytes"] and digest==bound["sha256"])
            if hits and not md and not exempt and not historical(path,oid,size,digest,hits):
                rejected.append(len(rows))
        elif mode not in ("000000","160000"):
            raise ValueError("unexpected changed tracked mode "+mode)
        rows.append(row)
    blocked=bool(old_unexpected or rejected)
    def canonical(value):
        return json.dumps(value,ensure_ascii=True,separators=(",",":")).encode("ascii")+b"\n"
    receipt=dict(schema="four-historical-log-delta-and-replacement-decision-v1",
        head=head,tree=tree,actual_pull_utc=when,baseline_head=start,baseline_tree=base["tree"],baseline_receipt=bound,
        ordered_literal_bytes_sha256=signature,baseline_non_md_blockers=old_unexpected,changed_count=len(rows),
        blocked=blocked,delta_blocker_count=len(rejected),delta_blocker_indices=rejected,
        columns=["path","delta_status","old_object","current_object","current_mode","current_bytes","current_sha256","markdown","addresses"],
        all_rows_sha256=sha(canonical(rows)),rows=rows,rows_inline=True,
        decision="record only; four files suppressed" if blocked else "four pinned reading pages permitted at this pull head",
        scope="Full raw recursive tree diff with renames disabled. Tracked regular and symlink bytes are searched. New non-Markdown references may only be the exact baseline itself or the four already documented offsets of the fixed first-five receipt. Indexes are zero-based; see baseline for literal IDs and address units.")
    data=canonical(receipt)
    if len(data)>=30000:
        # Count, bounded concrete evidence, full identity and deterministic
        # reconstruction are retained even when a busy upstream tree is large.
        receipt.update(rows_inline=False,rows=None,delta_blocker_indices=None,
            blocker_index_list_sha256=sha(canonical(rejected)),
            first_delta_blocker=(dict(index=rejected[0],path=rows[rejected[0]][0],oid=rows[rejected[0]][3],
                hit_count=len(rows[rejected[0]][8]),first_hit=rows[rejected[0]][8][0]) if rejected else None),
            reconstruction="Use the two recorded trees with git diff-tree -r --raw -z --no-commit-id --no-abbrev --no-renames; apply the published sixteen-literal scanner to changed blobs, preserve returned order, encode rows using compact ensure_ascii=True JSON followed by LF. The digest above binds every identity and matching address.")
        data=canonical(receipt)
    if len(data)>=30000:
        raise ValueError("four-log delta receipt exceeds its size bound")
    emit("four_historical_logs_delta",head=head,changed=len(rows),original_blockers=len(old_unexpected),new_blockers=len(rejected))
    return {FOUR_DELTA_RECEIPT:data},blocked


# Historical identity and current read-only consumer scan for seven rotated work logs.
SEVEN_RECEIPT = TOPIC+"notes/2026-11-29-seven-rotated-work-logs-current-reference-audit.json"
SEVEN_SNAPSHOT = "a8a4bd8907019b1fb0ad171551cb3c74c73ca50e"
SEVEN_SOURCES = [["log/2026-11-26-astra-e4e2a2bf-1905-through-20261127-0005.md",41877,"1fbe980360dbf1681bd96a1d40358a66e26addd2","47443a778f7af8d02d2bea10382fcf5eb6460fde98d40221f4f0187113e78a69","77f0c12b569065641e6bbcc6249c82d137e585bc",97495,"04fc705d104ecb7d25e02779f294be1642ff5921","bf6b7d77e6e19ec7ec1c3e8f31b8712515c55a91252e14e6931b787e7fa8c4c6"],["log/2026-11-26-resume-through-restoration-attribution.md",93750,"8757677b44525e99db07118b02e68c193146bcc3","07302494a53d14c4a89daca9390e500c442ca02dd4d3a9d265e12c615d79ae61","92d43f4eec2abb934d781b941428d81fe136b38f",93750,"8757677b44525e99db07118b02e68c193146bcc3","07302494a53d14c4a89daca9390e500c442ca02dd4d3a9d265e12c615d79ae61"],["log/2026-11-27-session-through-fejer-closed.md",96562,"21cc760fa9de2dcfc63e94c3ee94434213eed7c5","51b80a28516e38f3f23168aaa1a992022a6cf563729aea49aee54b43f5bdc85b","a20c1446867982b8c85c89a4147c712d7160ac15",96562,"21cc760fa9de2dcfc63e94c3ee94434213eed7c5","51b80a28516e38f3f23168aaa1a992022a6cf563729aea49aee54b43f5bdc85b"],["log/2026-11-27-session-through-run20-first-input.md",92173,"1ae4b9ebe4308faa959109764a52db6b6eacb185","c1a281db6609adb79a158737be67e82075e228b072b151b0a29964ac9481f741","7a8c068ac39f7f7697192139be5d6afdba7e4a68",92173,"1ae4b9ebe4308faa959109764a52db6b6eacb185","c1a281db6609adb79a158737be67e82075e228b072b151b0a29964ac9481f741"],["log/2026-11-28-session-through-R736.md",95536,"9f49662bce70b6051e4d0194ba1a8ea0ac5853ce","fa73025c4ac90272f5a6de23655010304188d7408cbfe1c947f421b99694df90","f9ff5a8685fad08bf1fce295a17325fc51ce2625",95533,"7dd6137958a319b20b8f248abd4090ed77b8bc5f","cbd1320718ec540906eb1367e6a6fc3738fef8470af2bc239afc87128b615d90"],["log/2026-11-28-session-through-run51-source-binding.md",98684,"2e9979db0cacf213624bda0828e0175415aa0540","03c819a4c86710d21d7833292b73f94762d210f90768a478d1fe3f2883c02a24","949f09ab8fa42f99f9c27367ad11a25bb843fda4",98684,"2e9979db0cacf213624bda0828e0175415aa0540","03c819a4c86710d21d7833292b73f94762d210f90768a478d1fe3f2883c02a24"],["log/2026-11-29-through-R890.md",96334,"3167eec1cc1b9d14798cc806a20a5439417cb9e5","eb8091ccbcb585a26915a6c8ebd0372e4a8bc404bdf7bd714635861bc6b54dd1","2951139b3918f8cecb56fffc9bdbf9a6b3dce15b",96334,"3167eec1cc1b9d14798cc806a20a5439417cb9e5","eb8091ccbcb585a26915a6c8ebd0372e4a8bc404bdf7bd714635861bc6b54dd1"]]
SEVEN_WORDS_SHA = "0712a44444b08961ed0bee3d7d307cce6ae0167a01865f60a6fd82565054a0ab"
seven_scan_cache = {}


def seven_rotation_copy(i,copy,primary):
    if i==0:
        return (len(copy[:469])==469 and copy[469:]==primary[37689:79097]
                and sha(copy[469:])=="029b660abf61d039e721d34f8ebaaf7369dfb8b26126f1dcb53df523b0a36a7d")
    if i==4:
        old=b"(notes/2026-11-28-log-archive-through-ret71.md)"
        lines=primary.splitlines(keepends=True)
        if lines[2].count(old)!=1:
            return False
        lines[2]=lines[2].replace(old,b"(../notes/2026-11-28-log-archive-through-ret71.md)")
        return copy==b"".join(lines)
    return copy==primary


def audit_seven_rotated_logs(repo,item,head,when):
    global nav_scan_cache
    cfg=item.get("seven_rotated_log_reference_audit")
    if cfg is None:
        return {}
    if (set(item)!={"id","message","seven_rotated_log_reference_audit"} or cfg!={"receipt_path":SEVEN_RECEIPT}
            or file_at(repo,head,SEVEN_RECEIPT) is not None):
        raise ValueError("the seven-log audit has one new receipt as its only changed file")
    tracked,gitlinks=nav_tree(repo,head)
    four_history_commit(repo,SEVEN_SNAPSHOT)
    candidates=[]
    words=[]
    for i,(relative,size,oid,digest,commit,psize,poid,pdigest) in enumerate(SEVEN_SOURCES):
        path=TOPIC+relative
        if tracked.get(path)!=("100644",oid) or file_at(repo,SEVEN_SNAPSHOT,path)!=oid:
            raise ValueError("seven-log snapshot or current archive changed: "+path)
        four_history_commit(repo,commit)
        if file_at(repo,commit,TOPIC+"log.md")!=poid:
            raise ValueError("seven-log primary identity differs: "+relative)
        copy=identity(call(repo,"cat-file","blob",oid).stdout,{"bytes":size,"sha256":digest,"git_blob_sha":oid})
        primary=identity(call(repo,"cat-file","blob",poid).stdout,{"bytes":psize,"sha256":pdigest,"git_blob_sha":poid})
        if not seven_rotation_copy(i,copy,primary):
            raise ValueError("seven-log historical relation failed: "+relative)
        candidates.append([i+1,path,size,oid,digest,SEVEN_SNAPSHOT,commit,TOPIC+"log.md",psize,poid,pdigest,
            "469-byte preface plus exact primary bytes [37689,79097)" if i==0 else
            "line 3 adds ../ to the single ret71 link" if i==4 else "identical bytes"])
        words.extend(x.encode("ascii") for x in (path,relative,PurePosixPath(relative).name,oid,digest))
    if len(set(words))!=35 or sha(b"\0".join(words))!=SEVEN_WORDS_SHA:
        raise ValueError("seven-log administrative literal identity mismatch")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    distinct={oid for _,oid in tracked.values()}
    if len(distinct-seven_scan_cache.keys())>256:
        previous_cache=nav_scan_cache
        try:
            nav_scan_cache=seven_scan_cache
            scan_nav_archive(repo,head,tracked,words,pattern,retain)
        finally:
            nav_scan_cache=previous_cache
    for oid in sorted(distinct-seven_scan_cache.keys()):
        seven_scan_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    rows=[];historical=[];other=[];addresses=0
    for path,(mode,oid) in tracked.items():
        size,digest,hits=seven_scan_cache[oid]
        if not hits:
            continue
        md=path.lower().endswith((".md",".markdown"))
        if not md:
            group=historical if (path==FOUR_HISTORY_RECEIPT and oid==FOUR_HISTORY_OID and size==4809
                and digest==FOUR_HISTORY_SHA256 and [(h[0],h[1]) for h in hits]==[(20,3445),(21,3482),(22,3486)]) else other
            group.append(len(rows))
        rows.append([path,mode,oid,size,digest,md,hits]);addresses+=len(hits)
    result=dict(schema="seven-rotated-work-log-current-tracked-literal-references-v1",complete=True,
        actual_pull_utc=when,head=head,tree=line(repo,"rev-parse",head+"^{tree}"),
        administrative_run=os.environ.get("GITHUB_RUN_ID"),attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
        candidate_columns=["number","path","bytes","git_blob","sha256","archive_commit","primary_commit","primary_path",
                           "primary_bytes","primary_git_blob","primary_sha256","verified_relation"],
        candidates=candidates,ordered_literal_bytes_sha256=SEVEN_WORDS_SHA,
        literal_encoding="For each candidate in listed order: repository path, topic-relative path, basename, Git blob, SHA256. ASCII with one NUL between neighboring literals and no trailing NUL; the first literal has id 0.",
        all_tracked_blob_paths=len(tracked),unique_verified_blobs=len(distinct),gitlinks=gitlinks,
        matched_file_count=len(rows),literal_addresses=addresses,known_historical_receipt_rows=historical,
        other_non_markdown_rows=other,match_columns=["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        address_columns=["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],matched_files=rows,
        scope="This is a literal audit of the named current Git tree, including symlink target bytes. The exact 4809-byte first-five audit has three R736 filename literals in its historical Markdown-referrer row. Every other matched non-Markdown file is reported separately, regardless of purpose or directory. External/untracked or constructed references and decompressed content lie outside this literal search; this item changes no historical entry file.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=30000:
        raise ValueError("complete seven-log read-only receipt exceeds 29999 bytes")
    emit("seven_rotated_log_references",head=head,files=len(rows),addresses=addresses,historical=len(historical),other_non_md=len(other))
    return {SEVEN_RECEIPT:data}


# The immutable seven-log audit and its changing-tree guard are separate from both previous groups.
SEVEN_PAGE_IDENTITIES = [["log/2026-11-26-astra-e4e2a2bf-1905-through-20261127-0005.md","1fbe980360dbf1681bd96a1d40358a66e26addd2",1870,"979f4bf7e6e69d79d1001faafcc652fd507b6ffa","05503a357e1471a14f18d3a811fd72f986122acb0acfc4d24f1916f5e661ac36"],["log/2026-11-26-resume-through-restoration-attribution.md","8757677b44525e99db07118b02e68c193146bcc3",1304,"3462019a528bc44e221e0a134e5694cc52006c37","9f7738095e66d454ee3045079b3e03c06d717e1cba267b15e650830472cb0652"],["log/2026-11-27-session-through-fejer-closed.md","21cc760fa9de2dcfc63e94c3ee94434213eed7c5",1264,"22d7315ea83be6e532d5561c6dd74ad9f314a47f","71d86fe4015ffab7a063439bee5715c0c34f788163148973842184b24dcd7e1d"],["log/2026-11-27-session-through-run20-first-input.md","1ae4b9ebe4308faa959109764a52db6b6eacb185",1284,"76e7ac916da94e7d535bb06341d3175cfd399788","de64978c4a2d670c1b3dcad65815c978fb6baee35debb7c0e420ecaaa8959436"],["log/2026-11-28-session-through-R736.md","9f49662bce70b6051e4d0194ba1a8ea0ac5853ce",1364,"4393266c4be3e1e897ba23cd499df859506261bb","0c17c90264be8a00b8ee6931e752c096cc599a7d1e90252a2ce558c7f476e2ed"],["log/2026-11-28-session-through-run51-source-binding.md","2e9979db0cacf213624bda0828e0175415aa0540",1296,"6a696b738b167728485b1fcc28ca8f07ef2a1066","e05b6aab3a226b37acce81408d14af74ec141ebeaa1a0ac06b54c648d6170082"],["log/2026-11-29-through-R890.md","3167eec1cc1b9d14798cc806a20a5439417cb9e5",1200,"8ffece4573b464a23c619fd44e9c943595bdabe9","059ced1a866d3f52b36856ba4ad68ef99f764b7e81f91846c4a0eccd73b6658a"]]
SEVEN_ACTUAL_BASE = {"path":"topics/visible-flex-larger-amplitude/notes/2026-11-29-seven-rotated-work-logs-current-reference-audit.json","git_blob_sha":"50c95a883dc2d18d9b9af0580cbe32f2892e9bb8","bytes":6467,"sha256":"2dfbd874ce3598e0ab8a82ef1abf6e2bbb53d90c6d8fec3db5bc8b6bb427a8e6"}
SEVEN_DELTA_RECEIPT = TOPIC+"notes/2026-11-29-seven-rotated-work-log-navigation-replacement-delta.json"
seven_delta_cache = {}


def seven_nav_delta(repo,item,head,when):
    cfg=item.get("guard_seven_rotated_log_replacements")
    if cfg is None:
        return {},False
    if (set(item)!={"id","message","files","guard_seven_rotated_log_replacements"}
            or set(cfg)!={"baseline","receipt_path"} or cfg["receipt_path"]!=SEVEN_DELTA_RECEIPT
            or file_at(repo,head,SEVEN_DELTA_RECEIPT) is not None):
        raise ValueError("the seven-page item requires seven exact files and a new separate delta receipt")
    files=item["files"]
    supplied=sorted((f["path"],f.get("expected_sha"),f["bytes"],f["git_blob_sha"],f["sha256"]) for f in files)
    expected=sorted((TOPIC+n,old,size,oid,digest) for n,old,size,oid,digest in SEVEN_PAGE_IDENTITIES)
    if supplied!=expected or any(file_at(repo,head,n)!=old for n,old,_,_,_ in expected):
        raise ValueError("one of the seven original archives or its proposed whole navigation page changed")
    bound=cfg["baseline"]
    if (bound!=SEVEN_ACTUAL_BASE or bound["path"]!=SEVEN_RECEIPT
            or not 0<bound["bytes"]<30000 or file_at(repo,head,SEVEN_RECEIPT)!=bound["git_blob_sha"]):
        raise ValueError("the root-approved seven-log baseline receipt is missing or changed")
    body=identity(call(repo,"cat-file","blob",bound["git_blob_sha"]).stdout,bound)
    base=json.loads(body)
    start=base["head"]
    four_history_commit(repo,start)
    if (base["schema"]!="seven-rotated-work-log-current-tracked-literal-references-v1" or base["complete"] is not True
            or line(repo,"rev-parse",start+"^{tree}")!=base["tree"]):
        raise ValueError("invalid seven-log baseline or original Git tree")
    # The source constants, rather than unverified metadata in that receipt,
    # determine all thirty-five exact literal bytes.
    words=[]
    for i,(name,size,oid,digest,*_) in enumerate(SEVEN_SOURCES):
        if base["candidates"][i][:5]!=[i+1,TOPIC+name,size,oid,digest]:
            raise ValueError("seven-log baseline candidate mismatch")
        words.extend(v.encode("ascii") for v in (TOPIC+name,name,PurePosixPath(name).name,oid,digest))
    signature=sha(b"\0".join(words))
    if signature!="0712a44444b08961ed0bee3d7d307cce6ae0167a01865f60a6fd82565054a0ab" or base["ordered_literal_bytes_sha256"]!=signature:
        raise ValueError("seven-log word identity mismatch")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    def historical(path,oid,size,digest,hits):
        return (path==FOUR_HISTORY_RECEIPT and oid==FOUR_HISTORY_OID and size==4809 and digest==FOUR_HISTORY_SHA256
                and [(r[0],r[1]) for r in hits]==[(20,3445),(21,3482),(22,3486)])
    old_unexpected=[]
    for i,(path,mode,oid,size,digest,md,hits) in enumerate(base["matched_files"]):
        if md!=path.lower().endswith((".md",".markdown")):
            raise ValueError("seven-log original file classification mismatch")
        if not md and not historical(path,oid,size,digest,hits):
            old_unexpected.append(i)
    if old_unexpected!=base["other_non_markdown_rows"]:
        raise ValueError("seven-log baseline classifications disagree")
    tree=line(repo,"rev-parse",head+"^{tree}")
    fields=call(repo,"diff-tree","-r","--raw","-z","--no-commit-id","--no-abbrev",
                "--no-renames",base["tree"],tree,"--").stdout.split(b"\0")
    if fields[-1]!=b"" or len(fields)%2!=1:
        raise ValueError("unexpected seven-log raw changed-tree listing")
    rows=[]
    rejected=[]
    for header,pathbytes in zip(fields[:-1:2],fields[1::2]):
        oldmode,mode,previous,oid,status=header.decode("ascii").removeprefix(":").split()
        path=os.fsdecode(pathbytes)
        row=[path,status,previous,None if mode=="000000" else oid,mode,None,None,None,[]]
        if mode in ("100644","100755","120000"):
            if oid not in seven_delta_cache:
                seven_delta_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain,keep_digest=True)
            size,digest,hits=seven_delta_cache[oid]
            md=path.lower().endswith((".md",".markdown"))
            row[5:]=[size,digest,md,hits]
            exempt=(path==SEVEN_RECEIPT and oid==bound["git_blob_sha"] and size==bound["bytes"] and digest==bound["sha256"])
            if hits and not md and not exempt and not historical(path,oid,size,digest,hits):
                rejected.append(len(rows))
        elif mode not in ("000000","160000"):
            raise ValueError("unexpected changed tracked mode "+mode)
        rows.append(row)
    blocked=bool(old_unexpected or rejected)
    def canonical(value):
        return json.dumps(value,ensure_ascii=True,separators=(",",":")).encode("ascii")+b"\n"
    receipt=dict(schema="seven-rotated-work-log-delta-and-replacement-decision-v1",
        head=head,tree=tree,actual_pull_utc=when,baseline_head=start,baseline_tree=base["tree"],baseline_receipt=bound,
        ordered_literal_bytes_sha256=signature,baseline_non_md_blockers=old_unexpected,changed_count=len(rows),
        blocked=blocked,delta_blocker_count=len(rejected),delta_blocker_indices=rejected,
        columns=["path","delta_status","old_object","current_object","current_mode","current_bytes","current_sha256","markdown","addresses"],
        all_rows_sha256=sha(canonical(rows)),rows=rows,rows_inline=True,
        decision="record only; seven files suppressed" if blocked else "seven pinned reading pages permitted at this pull head",
        scope="Full raw recursive tree diff with renames disabled. Tracked regular and symlink bytes are searched. New non-Markdown references may only be the exact baseline itself or the three already documented offsets of the fixed first-five receipt. Indexes are zero-based; see baseline for literal IDs and address units.")
    data=canonical(receipt)
    if len(data)>=30000:
        # Count, bounded concrete evidence, full identity and deterministic
        # reconstruction are retained even when a busy upstream tree is large.
        receipt.update(rows_inline=False,rows=None,delta_blocker_indices=None,
            blocker_index_list_sha256=sha(canonical(rejected)),
            first_delta_blocker=(dict(index=rejected[0],path=rows[rejected[0]][0],oid=rows[rejected[0]][3],
                hit_count=len(rows[rejected[0]][8]),first_hit=rows[rejected[0]][8][0]) if rejected else None),
            reconstruction="Use the two recorded trees with git diff-tree -r --raw -z --no-commit-id --no-abbrev --no-renames; apply the published thirty-five-literal scanner to changed blobs, preserve returned order, encode rows using compact ensure_ascii=True JSON followed by LF. The digest above binds every identity and matching address.")
        data=canonical(receipt)
    if len(data)>=30000:
        raise ValueError("seven-log delta receipt exceeds its size bound")
    emit("seven_rotated_logs_delta",head=head,changed=len(rows),original_blockers=len(old_unexpected),new_blockers=len(rejected))
    return {SEVEN_DELTA_RECEIPT:data},blocked


# Read-only current-tree audit for three distinct pre-session administrative log copies.
THREE_LEGACY_RECEIPT = TOPIC+"notes/2026-11-29-twelve-historical-open-current-reference-audit.json"
THREE_LEGACY_SNAPSHOT = "8812271350a322be655c783715399cab216a5c5e"
THREE_LEGACY_INPUTS = [["open-checkpoint-before-request79-publication-2026-11-15.md",28616,"7e32ede95f89ad76cd2cd8a1edc93b6c4c00b651","8812271350a322be655c783715399cab216a5c5e","79be0ec9c0a4f05cb1447314f52a18afa388dd3ed08a8e8c4a3630b776d72933"],["open-checkpoint-through-actual112-2026-11-15.md",22033,"bf58135277abf5ffc7c3acb9149547c99c41d41b","8812271350a322be655c783715399cab216a5c5e","eb41ecd39ab51f670b46126edd69a1ef0717ca7a9af3051788871e0629db793e"],["open-checkpoint-through-request105-dispatch-2026-11-15.md",29919,"fb4f3bde04267c67fdc228d97301c0f2365aa2d3","8812271350a322be655c783715399cab216a5c5e","da3f0f982aeffafc809e22eded08b12ae223a176268cfe83482b2a114e575cf5"],["open-checkpoint-through-request126-2026-11-15.md",27992,"0eff8eab917bf46d71a80056d3df5ce5c361df2d","8812271350a322be655c783715399cab216a5c5e","5cbd59e64e9cf3dc1ca9814e30aa9d6f29ddd94faa82f29e10db42393f82f2dd"],["open-checkpoint-through-request134-2026-11-15.md",27648,"4c50aac3199621bc8eb377de92d19944878d84ee","8812271350a322be655c783715399cab216a5c5e","d6d1034478133e069c772b940f1654b055a5d67cdb6fd28e02a1fa9640a962ab"],["open-checkpoint-through-request155-2026-11-15.md",30007,"2044b4d60015111f60debe16faaf8cfc714786f3","8812271350a322be655c783715399cab216a5c5e","7f18d55d6aeaf90e0cbd753141f41468c7ebe4823ec742965bf92b19e51280a4"],["open-checkpoint-through-request163-2026-11-15.md",29240,"c870a4d57998c8c532a48a5ba35ad70e5448b139","8812271350a322be655c783715399cab216a5c5e","6bf178f786353d2c0652bb6f4dab5e33371fbed5d4d0119808775555e706fb52"],["open-checkpoint-through-request34-2026-11-14.md",27550,"170a6072a59148e8e25fb03287df7323adaed05a","8812271350a322be655c783715399cab216a5c5e","d9705818f6d4b110349739cd5a493f9bed29da850bfb83cf8ec2d63f98f6731b"],["open-checkpoint-through-request49-2026-11-14.md",28863,"0308bbedd2e36d93f4765ee7acb6177c0d0a1911","8812271350a322be655c783715399cab216a5c5e","945a313ad74589f255b2773d5cdfa4b60ce36858588b1190e784d61f9f541ca5"],["open-checkpoint-through-request67-2026-11-14.md",29179,"53e90bfec50338cefcc31f2b5b51b49b0bec6bd5","8812271350a322be655c783715399cab216a5c5e","6a56bd94dd8d3c84b6c30e3226ce14f3f870e518d367399eb5b27491d1cab582"],["open-checkpoint-through-request92-2026-11-15.md",29729,"8820301ef2f204fe9e28014293c0cf799255694d","8812271350a322be655c783715399cab216a5c5e","81d0f74b00871bc643283d0c30dc22fb26b09a027147ba98b5d6e79e3de6a6c1"],["open-checkpoint-through-request97-2026-11-15.md",29214,"815d973f1aec65619762a6842ae9580c80d9e017","8812271350a322be655c783715399cab216a5c5e","be7e4cb92ab0e28f7263260b2c813edde1ee0bc33e94c2b0796fd1dbd597237d"]]
THREE_LEGACY_WORDS_SHA = "8d03772d446aef27d6f1dc3fcaccd95df92aa4a9a51e17b0c5541084e216c363"
three_legacy_cache = {}


def audit_three_legacy_logs(repo,item,head,when):
    global nav_scan_cache
    key="three_legacy_log_reference_audit"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key} or item[key]!={"receipt_path":THREE_LEGACY_RECEIPT}
            or file_at(repo,head,THREE_LEGACY_RECEIPT) is not None):
        raise ValueError("historical-open audit may create only its one new receipt")
    tracked,gitlinks=nav_tree(repo,head)
    for rev in sorted({THREE_LEGACY_SNAPSHOT,*(r[3] for r in THREE_LEGACY_INPUTS)}):
        four_history_commit(repo,rev)
    candidates=[];words=[]
    for index,(relative,size,oid,earlier,digest) in enumerate(THREE_LEGACY_INPUTS,1):
        path=TOPIC+relative
        if (tracked.get(path)!=("100644",oid) or file_at(repo,THREE_LEGACY_SNAPSHOT,path)!=oid
                or file_at(repo,earlier,path)!=oid):
            raise ValueError("historical-open archived path and immutable snapshot identities disagree: "+path)
        identity(call(repo,"cat-file","blob",oid).stdout,{"bytes":size,"git_blob_sha":oid,"sha256":digest})
        candidates.append([index,path,size,oid,digest,earlier,THREE_LEGACY_SNAPSHOT])
        words.extend(w.encode("ascii") for w in (path,relative,PurePosixPath(relative).name,oid,digest))
    if len(set(words))!=48 or sha(b"\0".join(words))!=THREE_LEGACY_WORDS_SHA:
        raise ValueError("historical-open literal set identity changed")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    distinct={oid for _,oid in tracked.values()}
    if len(distinct-three_legacy_cache.keys())>256:
        old=nav_scan_cache
        try:
            nav_scan_cache=three_legacy_cache
            scan_nav_archive(repo,head,tracked,words,pattern,retain)
        finally:
            nav_scan_cache=old
    for oid in sorted(distinct-three_legacy_cache.keys()):
        three_legacy_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    rows=[];markdown=[];other=[];addresses=0
    for path,(mode,oid) in tracked.items():
        size,digest,hits=three_legacy_cache[oid]
        if not hits:
            continue
        md=path.lower().endswith((".md",".markdown"))
        (markdown if md else other).append(len(rows))
        rows.append([path,mode,oid,size,digest,md,hits])
        addresses+=len(hits)
    result=dict(schema="twelve-historical-open-current-tracked-literal-references-v1",
        complete=True,head=head,tree=line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,
        administrative_run=os.environ.get("GITHUB_RUN_ID"),attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
        candidate_columns=["number","repository_path","bytes","git_blob","sha256","verified_public_snapshot_commit","comparison_commit"],
        candidates=candidates,literal_set_sha256=THREE_LEGACY_WORDS_SHA,
        literal_order="For each candidate in listed order: full repository path, topic-relative path, basename, Git blob, SHA256. Zero-based ids; ASCII with exactly one NUL between adjacent literals and none at end.",
        tracked_blob_paths=len(tracked),distinct_verified_blobs=len(distinct),gitlinks=gitlinks,
        matched_file_count=len(rows),match_address_count=addresses,markdown_match_rows=markdown,
        non_markdown_match_rows=other,match_columns=["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        address_columns=["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],matched_files=rows,
        scope="All exact byte hits in this tracked Git tree, including symlink target bytes. Both Markdown and non-Markdown matches are reported in full, with no exceptions. Gitlinks reference external trees; decompressed bytes, paths built dynamically, untracked and external references are outside the scan. All twelve historical open snapshots remain byte-for-byte intact. This audit has no authority to alter them.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=30000:
        raise ValueError("complete historical-open receipt exceeds 29999 bytes")
    emit("three_legacy_log_references",head=head,files=len(rows),addresses=addresses,non_markdown=len(other))
    return {THREE_LEGACY_RECEIPT:data}


THREE_LEGACY_PAGES = [["open-checkpoint-before-request79-publication-2026-11-15.md","7e32ede95f89ad76cd2cd8a1edc93b6c4c00b651",1783,"79591d5ddfb2bab4b40a94b96d8e37638c9c99f2","7ae1bc083328e87f308856c2065230d9192e8a327ce0e94bd1629e028ee2f6cb"],["open-checkpoint-through-actual112-2026-11-15.md","bf58135277abf5ffc7c3acb9149547c99c41d41b",1750,"3c2858ed8f175698a8826617d870a768d2b6de48","68dd2a723bb253edf799e65b2665bd6352a8cb786d0c7ed74ef20f16008ceb25"],["open-checkpoint-through-request105-dispatch-2026-11-15.md","fb4f3bde04267c67fdc228d97301c0f2365aa2d3",1780,"e3b9d61ad6a2c4a688cd983d99f522ec33e9562e","d41e94ec1bad9f52af5b574a445b1316f856a3892f468c6ffc2304d763d25bbf"],["open-checkpoint-through-request126-2026-11-15.md","0eff8eab917bf46d71a80056d3df5ce5c361df2d",1753,"a5ac86facfb54c16876ff7881e2f0823eb888142","06fea7db6d192d3405901e0ecba9dd99abb56b4ae7d77d3d50f8ff9a9327574b"],["open-checkpoint-through-request134-2026-11-15.md","4c50aac3199621bc8eb377de92d19944878d84ee",1753,"b3d522504b41582db707a74005c6d09f6fda9f3b","e98383fa0e2f75bd828ed5c46608a571d526471c708a8d70e4199ff9c9b2eab1"],["open-checkpoint-through-request155-2026-11-15.md","2044b4d60015111f60debe16faaf8cfc714786f3",1753,"005edf0b70ac0143d624bfd1434c42939d1525c0","3c3a5c8083c128d163fa5e3dce3af3b2082e6709cb099a84e31cdc089b7cac97"],["open-checkpoint-through-request163-2026-11-15.md","c870a4d57998c8c532a48a5ba35ad70e5448b139",1753,"69c5fbdaae95aed0d0d89e6c45d5d458309885e7","be9784a5d85608637c337bdd881a9c0544573d5bbdb0e04799f7aceb0839346f"],["open-checkpoint-through-request34-2026-11-14.md","170a6072a59148e8e25fb03287df7323adaed05a",1750,"ac56954427b3784c10cf48b95a9f9afa827d3f83","baf8bd1dcf201860d19c09f8ace8dc5bdb3efa67ef18664430fa015cafac6f25"],["open-checkpoint-through-request49-2026-11-14.md","0308bbedd2e36d93f4765ee7acb6177c0d0a1911",1750,"8e166967dde3a8317e518d097f3b6212e36f3491","0706f0c139b2967aec0f9b154ae487fa10421bfa96a86e033b30d9eb6674890c"],["open-checkpoint-through-request67-2026-11-14.md","53e90bfec50338cefcc31f2b5b51b49b0bec6bd5",1750,"b3803dd660dcc17bbcc267ef46f42f915207f110","cd286df1abad195a87cf384c246c4f7832effc8e0ea047a5ed57d458e655452d"],["open-checkpoint-through-request92-2026-11-15.md","8820301ef2f204fe9e28014293c0cf799255694d",1750,"f46ae8212b8c3dd2bb1a7565d4a7238c3a2a243c","494b5dc078347c2839a20bd3b071dafb0046e8948425403dcf55ab6e51072aa6"],["open-checkpoint-through-request97-2026-11-15.md","815d973f1aec65619762a6842ae9580c80d9e017",1750,"fe2d1abc5f63331a435baf65e70d968090d374e6","461c7f91fbcda2baeb8d5ee37bead69180190254e10e22509879ea1b6eac087c"]]
THREE_LEGACY_BASE = {"path":"topics/visible-flex-larger-amplitude/notes/2026-11-29-twelve-historical-open-current-reference-audit.json","git_blob_sha":"c74811b6b56efdcad95a7440e1c9ff8bf38fb718","bytes":9039,"sha256":"cb379fe87acead65955c6c73bd4004cbecc26a6faac8749025b1d1f369821b0d"}
THREE_LEGACY_DELTA = TOPIC+"notes/2026-11-29-twelve-historical-open-navigation-delta.json"
three_legacy_delta_cache = {}


def three_legacy_delta_guard(repo,item,head,when):
    key="guard_three_legacy_log_replacements"
    if key not in item:
        return {},False
    if (set(item)!={"id","message","files",key}
            or item[key]!={"baseline":THREE_LEGACY_BASE,"receipt_path":THREE_LEGACY_DELTA}
            or file_at(repo,head,THREE_LEGACY_DELTA) is not None):
        raise ValueError("historical-open item requires only the twelve fixed pages and one new delta receipt")
    expected=sorted((TOPIC+name,old,size,new,digest) for name,old,size,new,digest in THREE_LEGACY_PAGES)
    supplied=sorted((f["path"],f.get("expected_sha"),f["bytes"],f["git_blob_sha"],f["sha256"]) for f in item["files"])
    if supplied!=expected or any(file_at(repo,head,name)!=old for name,old,_,_,_ in expected):
        raise ValueError("old archives or proposed twelve reading pages differ from the approved list")
    bound=THREE_LEGACY_BASE
    if bound["path"]!=THREE_LEGACY_RECEIPT or file_at(repo,head,bound["path"])!=bound["git_blob_sha"]:
        raise ValueError("historical-open reference audit changed")
    base=json.loads(identity(call(repo,"cat-file","blob",bound["git_blob_sha"]).stdout,bound))
    start="3e82f22c8317fc2efa3e208003817f368bb104dd"
    original_tree="b4432d351116c1256113e8803e2736807b53f756"
    four_history_commit(repo,start)
    if (base["schema"]!="twelve-historical-open-current-tracked-literal-references-v1"
            or base["complete"] is not True or base["head"]!=start or base["tree"]!=original_tree
            or line(repo,"rev-parse",start+"^{tree}")!=original_tree
            or base["non_markdown_match_rows"]!=[3]
            or [base["matched_files"][i][:5] for i in base["non_markdown_match_rows"]]!=[["topics/visible-flex-larger-amplitude/notes/2026-11-29-five-navigation-copies-current-reference-audit.json","100644","71f6b3962a3545189537edc6acd167f89567dc4f",4809,"d658e1a4df2a86c241f93efb3939bef88b99ea087ec645cda87d7104dbea42dc"]]
            or any(row[5] is not True for i,row in enumerate(base["matched_files"]) if i!=3)):
        raise ValueError("unexpected pinned historical-open baseline or original reference classification")
    if file_at(repo,head,"topics/visible-flex-larger-amplitude/notes/2026-11-29-five-navigation-copies-current-reference-audit.json")!="71f6b3962a3545189537edc6acd167f89567dc4f":
        raise ValueError("previous literal-only historical audit changed; reassess its exact references")
    words=[]
    for i,(relative,size,oid,earlier,digest) in enumerate(THREE_LEGACY_INPUTS,1):
        path=TOPIC+relative
        if base["candidates"][i-1]!=[i,path,size,oid,digest,earlier,THREE_LEGACY_SNAPSHOT]:
            raise ValueError("historical-open original candidate identity differs")
        words.extend(v.encode("ascii") for v in (path,relative,PurePosixPath(relative).name,oid,digest))
    if (len(set(words))!=48 or sha(b"\0".join(words))!=THREE_LEGACY_WORDS_SHA
            or base["literal_set_sha256"]!=THREE_LEGACY_WORDS_SHA):
        raise ValueError("historical-open exact literal bytes differ")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    tree=line(repo,"rev-parse",head+"^{tree}")
    fields=call(repo,"diff-tree","-r","--raw","-z","--no-commit-id","--no-abbrev",
                "--no-renames",original_tree,tree,"--").stdout.split(b"\0")
    if fields[-1]!=b"" or len(fields)%2!=1:
        raise ValueError("unexpected historical-open raw changed-tree listing")
    rows=[]
    blockers=[]
    for header,path_bytes in zip(fields[:-1:2],fields[1::2]):
        old_mode,mode,previous,oid,status=header.decode("ascii").removeprefix(":").split()
        path=os.fsdecode(path_bytes)
        row=[path,status,old_mode,previous,mode,None if mode=="000000" else oid,None,None,None,[]]
        if mode in ("100644","100755","120000"):
            if oid not in three_legacy_delta_cache:
                three_legacy_delta_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain,keep_digest=True)
            size,digest,hits=three_legacy_delta_cache[oid]
            markdown=path.lower().endswith((".md",".markdown"))
            row[6:]=[size,digest,markdown,hits]
            exact_audit=(path==bound["path"] and oid==bound["git_blob_sha"] and mode=="100644"
                         and size==bound["bytes"] and digest==bound["sha256"])
            if hits and not markdown and not exact_audit:
                blockers.append(len(rows))
        elif mode not in ("000000","160000"):
            raise ValueError("unexpected changed tracked mode "+mode)
        rows.append(row)
    def canonical(value):
        return json.dumps(value,ensure_ascii=True,separators=(",",":")).encode("ascii")+b"\n"
    blocked=bool(blockers)
    receipt=dict(schema="twelve-historical-open-navigation-delta-v1",baseline=bound,
        baseline_head=start,baseline_tree=original_tree,head=head,tree=tree,actual_pull_utc=when,
        literal_set_sha256=THREE_LEGACY_WORDS_SHA,changed_count=len(rows),blocked=blocked,
        delta_blocker_count=len(blockers),delta_blocker_indices=blockers,
        columns=["path","status","old_mode","old_object","current_mode","current_object","bytes","sha256","markdown","addresses"],
        address_columns=base["address_columns"],all_rows_sha256=sha(canonical(rows)),rows_inline=True,rows=rows,
        decision="only this receipt" if blocked else "twelve pinned reading pages and this receipt",
        scope="Full recursive Git-tree delta with renames disabled. Search current tracked regular and symlink bytes; gitlinks refer to other trees. Only the pinned baseline receipt at its original path and mode may carry a new non-Markdown reference.")
    data=canonical(receipt)
    if len(data)>=30000:
        receipt.update(rows_inline=False,rows=None,delta_blocker_indices=None,
            all_blocker_indices_sha256=sha(canonical(blockers)),
            first_blocker=(dict(index=blockers[0],path=rows[blockers[0]][0],oid=rows[blockers[0]][5],
                hit_count=len(rows[blockers[0]][9]),first_hit=rows[blockers[0]][9][0]) if blockers else None),
            reconstruction="git diff-tree -r --raw -z --no-commit-id --no-abbrev --no-renames BASELINE_TREE TREE --; process rows in Git order with this three_legacy_delta_guard and its pinned literal list. Hash compact ensure_ascii=True JSON array followed by a single LF.")
        data=canonical(receipt)
    if len(data)>=30000:
        raise ValueError("historical-open delta receipt exceeds 29999 bytes")
    emit("three_legacy_log_replacement_delta",head=head,changed=len(rows),non_md_blockers=len(blockers))
    return {THREE_LEGACY_DELTA:data},blocked


def install(repo,item,head,when):
    changes,formatted_names=install_formats(repo,item,head,when)
    changes.update(completed_publication_log(repo,item,head,when))
    changes.update(administrative_nav_audit(repo,item,head,when))
    changes.update(audit_four_log_references(repo,item,head,when))
    changes.update(audit_seven_rotated_logs(repo,item,head,when))
    changes.update(audit_three_legacy_logs(repo,item,head,when))
    delta_receipt,blocked=nav_replacement_delta(repo,item,head,when)
    changes.update(delta_receipt)
    four_changes,four_blocked=four_nav_delta(repo,item,head,when)
    changes.update(four_changes)
    seven_changes,seven_blocked=seven_nav_delta(repo,item,head,when)
    changes.update(seven_changes)
    three_changes,three_blocked=three_legacy_delta_guard(repo,item,head,when)
    changes.update(three_changes)
    if three_blocked:
        item={**item,"files":[],"edits":[]}
    if blocked or four_blocked or seven_blocked:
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
        if "three_legacy_log_reference_audit" in item:
            paths.add(path_ok(item["three_legacy_log_reference_audit"]["receipt_path"]))
        if "seven_rotated_log_reference_audit" in item:
            paths.add(path_ok(item["seven_rotated_log_reference_audit"]["receipt_path"]))
        if "four_historical_log_reference_audit" in item:
            paths.add(path_ok(item["four_historical_log_reference_audit"]["receipt_path"]))
        if "administrative_nav_reference_audit" in item:
            paths.add(path_ok(item["administrative_nav_reference_audit"]["receipt_path"]))
        if "guard_three_legacy_log_replacements" in item:
            paths.add(path_ok(item["guard_three_legacy_log_replacements"]["receipt_path"]))
        if "guard_seven_rotated_log_replacements" in item:
            paths.add(path_ok(item["guard_seven_rotated_log_replacements"]["receipt_path"]))
        if "guard_four_historical_log_replacements" in item:
            paths.add(path_ok(item["guard_four_historical_log_replacements"]["receipt_path"]))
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
