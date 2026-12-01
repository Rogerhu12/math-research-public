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
RULES = {"README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
         TOPIC + "README.md": "ae89a2f979b9505f32f3c8fe44a30b97d63e249e"}
ACKNOWLEDGED_RULE_CHANGES = {"README.md": {"previous": "99c5ad8d06e939e6cfbbab1afdeffa5463f15f18", "current": "7995ed481ede27c17bd5bc67b80604612403a328", "author_commit": "5188aa23db85b265905638ba215f7a70c3be79d2"}, TOPIC + "README.md": {"previous": "9800ba3be6e2f7d45518aa8b46b385e759be8e53", "current": "ae89a2f979b9505f32f3c8fe44a30b97d63e249e", "author_commit": "a6af41f58d0ea9aecc3ccd4c0bc8ac6623cdd6e0"}}
ACKNOWLEDGED_RULES_PRINTED = set()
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
publication_workspace=Path(env.get("ROOT_PUBLICATION_WORKSPACE") or env["GITHUB_WORKSPACE"])
publication_temp=env.get("ROOT_PUBLICATION_TEMP") or env.get("RUNNER_TEMP") or tempfile.gettempdir()
publication_context=env.get("ROOT_PUBLICATION_CONTEXT") or "public-actions/"+env["GITHUB_RUN_ID"]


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
    prepared=publication_workspace/CONTROL/"blobs"/key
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
    admin=re.fullmatch(r"\.github/administrative/visible-larger-run(?:157|158|159|160|161|163|164)/[A-Za-z0-9_-]+\.(?:py|json|md)",name)
    if not (name.startswith(TOPIC) or workflows or admin) or name in RULES:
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
        for name, note in ACKNOWLEDGED_RULE_CHANGES.items():
            if name in ACKNOWLEDGED_RULES_PRINTED:
                continue
            if name not in RULES or note["current"] != RULES[name]:
                raise ValueError("acknowledged README change is not the actual reviewed rule")
            old=api("git/blobs/"+note["previous"])
            before=base64.b64decode(old["content"])
            after=call(repo,"show",revision+":"+name).stdout
            if max(len(before),len(after))>=MAX_FILE or gitsha(before)!=note["previous"] or gitsha(after)!=note["current"]:
                raise ValueError("reviewed README difference has inconsistent original identities")
            diff=list(difflib.unified_diff(before.decode().splitlines(keepends=True),
                after.decode().splitlines(keepends=True),fromfile=note["previous"]+"/"+name,
                tofile=revision+"/"+name))
            emit("author_readme_difference_applied_after_true_pull",head=revision,
                 pull_utc=timestamp(),path=name,author_commit=note["author_commit"],
                 previous=note["previous"],current=note["current"],diff=diff)
            rows[name]["applied_author_change_from"]=note["previous"]
            ACKNOWLEDGED_RULES_PRINTED.add(name)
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
    # Complete Git tree; cached immutable blob sizes avoid downloading old data.
    sizes=globals().setdefault("BLOB_SIZES",{})
    raw=call(repo,"ls-tree","-r","-z",head+":"+TOPIC.rstrip("/")).stdout
    total=0
    for entry in raw.split(b"\0"):
        if not entry:continue
        mode,kind,blob=entry.split(b"\t",1)[0].split()
        if kind==b"blob":
            key=blob.decode("ascii")
            if key not in sizes:sizes[key]=int(line(repo,"cat-file","-s",key))
            total+=sizes[key]
    return total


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
    if table.get("schema")=="remaining-current-json-whitespace-full-reference-census-v3":
        expected_columns=["relative_path","old_git_blob","old_sha256","old_bytes","new_bytes"]
        if table.get("selected_columns")!=expected_columns or not table.get("complete_current_tree_scan"):
            raise ValueError("complete selected census schema differs")
        table={"schema":"original-zero-reference-record-whitespace-candidates-v1",
               "columns":["repository_path","old_git_blob","old_sha256","old_bytes","new_bytes","scope_evidence"],
               "rows":[[table["path_prefix"]+r[0]]+r[1:5]+[{"whole_current_scan":fmt["input"]["git_blob_sha"],
                        "zero_non_markdown_consumers":True,
                        "scope":"Existing whole historical record; preserve every token at the same path. No scientific completion or state retirement is claimed.",
                        "unchanged_exact_json_tokens":True}]
                       for r in table["selected_rows"]]}
    columns=["repository_path","old_git_blob","old_sha256","old_bytes","new_bytes","terminal_evidence"]
    if table.get("schema")=="original-zero-reference-record-whitespace-candidates-v1":
        columns[-1]="scope_evidence"
    if table.get("schema") not in ("original-completed-report-whitespace-candidates-v1","original-zero-reference-record-whitespace-candidates-v1") or table.get("columns")!=columns:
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
            excerpt_kind="last 1000 decoded UTF-8 characters",
            actual_log_tail=raw.decode("utf8",errors="replace")[-1000:].replace(chr(27),"<ESC>"))
    except Exception as error:
        record["diagnostic_failure"]={"step":step,"type":type(error).__name__,"message":str(error)}
    if spec.get("metadata_only") is True:
        record.pop("actual_log_tail",None)
        record.pop("excerpt_kind",None)
        record["scope"]="Administrative whole-log identity only; root will retrieve the complete original text after this metadata permits it. No scientific computation or log excerpt."
    data=(json.dumps(record,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    if len(data)>=20000:
        record["actual_log_tail"]=record.get("actual_log_tail","")[-1500:]
        record["excerpt_kind"]="last 1500 decoded UTF-8 characters"
        data=(json.dumps(record,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    if len(data)>=20000:
        raise ValueError("administrative diagnostic exceeds bounded report")
    return {dest:data}


# Whole tracked-byte reference scan for 26 fixed historical HANDOFF snapshots; no replacement handler.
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


def four_history_commit(repo,commit):
    if call(repo,"cat-file","-e",commit+"^{commit}",safe=False).returncode:
        call(repo,"fetch","--no-tags","--depth=1","--filter=blob:none","origin",commit)


HISTORICAL_HANDOFF_RECEIPT = TOPIC+"notes/2026-11-29-twentysix-historical-handoff-current-reference-audit.json"
HISTORICAL_HANDOFF_SNAPSHOT = "085765f8d77792314f3c1d2e22876f8ebf14bb7e"
HISTORICAL_HANDOFF_INPUTS = [["notes/2026-11-12-HANDOFF-before-corrected-source.md",9940,"5c63d489a55aa3a04431adc74c0cfe4540bbf41c","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","087ab05b776598b5e0462e87ecd7151b22a4069e96c1d6a9a8123e91564fdc42"],["notes/2026-11-12-HANDOFF-before-final-interface-update.md",9946,"3b214b34c3d5b49ec1486c835ef4affe37180d6b","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","5f7dd59c1cd715b1970644cd1e6a6f6bb78d41a5ece76b78dfc9ea2365f84c2e"],["notes/2026-11-12-HANDOFF-before-r63-far-correction.md",9925,"305aac5e261789a5c1543cf40469b3c52a2ebf13","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","e5dd1fa26fe5627442d9a05e11194f55c959487f899c79dccf2647c32cdb8194"],["notes/2026-11-12-HANDOFF-before-r67-cache-update.md",9823,"422aad0f5cdb29e10fa099c3d562530e030d5f0e","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","6b0897d73795294300a1662ea3bcbe0f991db33748b94f68dd6055325bf5db15"],["notes/2026-11-12-HANDOFF-before-r68-space-checkpoint.md",9761,"f7c86623554e228a6bef43febff83207bf022084","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","a772b47ff66ca3b03cfbb658e938dab80c9eea5287eabc7003c78058031a332f"],["notes/2026-11-12-HANDOFF-before-r70-live-update.md",9881,"56613dfbd419154d891afa54057f2575b88acbde","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","0e158bd2eabec0458f07e524ccc6f6857911117725de14b9ae461b81b3dadf58"],["notes/2026-11-12-HANDOFF-before-r71-r72.md",9814,"bad25f4000cfe8482058f9b1b2c18b38ca24bd3e","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","4841d8cca02be1b27d226258c916d90d39178193a9289e98dbe31d600945ab7d"],["notes/2026-11-12-HANDOFF-before-r74-r78-update.md",9777,"5abb805ca42f508f74a249985ef1259b5e4d3b9e","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","e3bb40959e30a3bb7fc926285a9627b161923c4eb8343925d961da0745f683c5"],["notes/2026-11-12-HANDOFF-before-r74-r79-publication-update.md",9673,"672ed10ebd86a9dec18d86a0c1951c7bf7fdf43c","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","632297f63e4a42a8820235fd67819a8fca3fbcbcdb223899f216fa296461fb78"],["notes/2026-11-12-HANDOFF-before-r80-r82-update.md",9468,"61327c7b5be9548e093af623f777a643a99f04b5","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","9bc2ffd8540b9ad2f8ca8a4e7c9840db2987b5756be3ca06b100a7b511cd884e"],["notes/2026-11-12-HANDOFF-before-r83-cut-update.md",9542,"b638ad7fab21d2cc0296d50baa8e97718bf6ce89","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","3ee977473605e68e6887ef34b34f2df0556edb57b4d57bc702d9f70e8ee00a0d"],["notes/2026-11-12-HANDOFF-before-r84-r86-update.md",9935,"15e88c9c6275895bc7511fa8ffdb1948f281176a","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","0152f659577b6c9a8c6167016c42a1118cd6e46f2e18e4a31fbb637109a49342"],["notes/2026-11-12-HANDOFF-before-r86-complete.md",9849,"bbf1485bc7e54cbbd2f1f8734962e73b5861e3d7","8ef38046e8b04adc6da1093c0730e1fc8747c2c9","56ee11a4587d4c21d8eb3187b4522f43fc2998800b55bc8b2baab9fa228e00e7"],["notes/2026-11-15-handoff-before-actual73-full-readback.md",9905,"928b5141b95f34ac6a09c75ff30835d45fbc18be","526f191f3f9546ee2ed0e3a3b4082b9983726ca5","8de8c5d54e67ff9cbe8cf3ce7cf79116f3aa17cefc537f95c98ffe39ee02ecc6"],["notes/2026-11-15-handoff-before-actual83-87.md",9320,"57761c6c398015e8d242134bc66ca89a9f8b3cf7","7c387d8708d84bc47d159e23344d6bf434ed9e72","d43273a0a0cb4d5a1fd0f22d9717a857a3d841e4525e6ccc7abba9f0188be72b"],["notes/2026-11-15-handoff-before-actual86-byte-appendix.md",9932,"9e1cb35be4524030afbf8b2e3cb469c8d1d9b411","bbd2337bc944e6ef86465b3cb4b6a71e97dd7b6f","43983e64ce107bf08dc0097ed2807ac533d81bc33708203f48fffa03cadc4e7f"],["notes/2026-11-15-handoff-before-actual89-complete.md",9341,"09c374e2156ae19155ed67edd8eb0015382716eb","0e1d714d1b0778872dc009f58d8c40a4327d9276","fa8e1fe58fd401f18a41ea4ba232fa5765507e5f8a7a4b0e3a4f3dad7ef2c622"],["notes/2026-11-15-handoff-before-actual93-formal.md",9554,"0f43301acb3b16bc16bd71794cd6554862a3fba9","71cebcf7a239ab8e3010c9017d230a02e857e7db","5ee3778ff648a7a72bebc41016716f32a3952a7d1db61b8337208577e745883d"],["notes/2026-11-15-handoff-before-actual96-formal.md",9702,"2a1100f1bf059ab402d23ebb2b64f525b846abd1","bf0a3f1b6a8cde8e2ec91e0eaec4b90d0f578d5e","33a3d8da7d75f5b397011832e1b2018fac1880b51f64ef19a75e10206df98091"],["notes/2026-11-15-handoff-before-completed95-live.md",9511,"75219232c82a4c4a59c30978f1f567f790632233","87124fec523045fc57dbd70f0b71b09ce4d7e4aa","738436ae2a2c603ee3c57d97310334b0160bbd07532c23ce3bfd6f8a0f78f0eb"],["notes/2026-11-15-handoff-before-request91.md",9854,"df89c4e057b3addbf4603fc183fb07b6267529e0","9498d32d212464ac7616161bc12adc54e5f4230f","1954b4826d3fbcab5f5ab01bd1f6183d38bd49c662e10e52e1ab19cb9f195819"],["notes/2026-11-15-handoff-before-request92.md",9878,"b663ccf0a45e9c6de9c4a640483ce175bab03864","bf861d0edba1668aa81482670dc2d2eb0f21fae2","76c5bc1bfd0ac05125d2ec5f2f5662a11fe43feb0fe92ad50363a06d30c2643d"],["notes/2026-11-15-handoff-before-request95.md",9359,"898daab25152d07df2de72f4112644dc38e68aaa","c01336362e2c19f6e427f6802d717714b314cbc0","1b0aac43e6ddd714b2a6b942094642dffa1eee84d9519df91ac52e292804b04a"],["notes/2026-11-15-handoff-before-request97.md",9697,"63d82c02d0818f3d9a9f08110bd45076bd521b5e","348f3065942fa62d601f33bea4179f7e8adc6811","23c086f9a37b64ada90f64ae1087ad3dedff7df08bac29cacbccf66cb0828d51"],["notes/2026-11-15-handoff-before-request98.md",9075,"c63ada62597fa953f493ce437026f837025d5e17","f6082859b884d2fba16f39cc0ddf9c2481726c74","2bceb7ca19d8fe511411f337f9f59e1d9a4e0db98eb62ddaede1ba712395d954"],["notes/2026-11-15-handoff-before-request99.md",9450,"c607b4f3f3dbdde04fc89bae039073f5d01a2d18","4f8dee583c72fc8a49115c206f7b8083dd38efa1","968e2e524a741e38e314dfe450a846175d32869f011a6ee1b925a1a2efccefe3"]]
HISTORICAL_HANDOFF_WORDS_SHA = "7c1bdab3732949cabffdeb090d6cd44abfe856241249775d1d86cb0fcbb6a425"
historical_handoff_cache = {}


def audit_historical_handoff_logs(repo,item,head,when):
    global nav_scan_cache
    key="historical_handoff_reference_audit"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key} or item[key]!={"receipt_path":HISTORICAL_HANDOFF_RECEIPT}
            or file_at(repo,head,HISTORICAL_HANDOFF_RECEIPT) is not None):
        raise ValueError("historical-handoff audit may create only its one new receipt")
    tracked,gitlinks=nav_tree(repo,head)
    for rev in sorted({HISTORICAL_HANDOFF_SNAPSHOT,*(r[3] for r in HISTORICAL_HANDOFF_INPUTS)}):
        four_history_commit(repo,rev)
    candidates=[];words=[]
    for index,(relative,size,oid,earlier,digest) in enumerate(HISTORICAL_HANDOFF_INPUTS,1):
        path=TOPIC+relative
        if (tracked.get(path)!=("100644",oid) or file_at(repo,HISTORICAL_HANDOFF_SNAPSHOT,path)!=oid
                or file_at(repo,earlier,path)!=oid):
            raise ValueError("historical-handoff archived path and immutable snapshot identities disagree: "+path)
        identity(call(repo,"cat-file","blob",oid).stdout,{"bytes":size,"git_blob_sha":oid,"sha256":digest})
        candidates.append([index,path,size,oid,digest,earlier,HISTORICAL_HANDOFF_SNAPSHOT])
        words.extend(w.encode("ascii") for w in (path,relative,PurePosixPath(relative).name,oid,digest))
    if len(set(words))!=130 or sha(b"\0".join(words))!=HISTORICAL_HANDOFF_WORDS_SHA:
        raise ValueError("historical-handoff literal set identity changed")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    distinct={oid for _,oid in tracked.values()}
    if len(distinct-historical_handoff_cache.keys())>256:
        old=nav_scan_cache
        try:
            nav_scan_cache=historical_handoff_cache
            scan_nav_archive(repo,head,tracked,words,pattern,retain)
        finally:
            nav_scan_cache=old
    for oid in sorted(distinct-historical_handoff_cache.keys()):
        historical_handoff_cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    rows=[];markdown=[];other=[];addresses=0
    for path,(mode,oid) in tracked.items():
        size,digest,hits=historical_handoff_cache[oid]
        if not hits:
            continue
        md=path.lower().endswith((".md",".markdown"))
        (markdown if md else other).append(len(rows))
        rows.append([path,mode,oid,size,digest,md,hits])
        addresses+=len(hits)
    result=dict(schema="twentysix-historical-handoff-current-tracked-literal-references-v1",
        complete=True,head=head,tree=line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,
        administrative_run=os.environ.get("GITHUB_RUN_ID"),attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
        candidate_columns=["number","repository_path","bytes","git_blob","sha256","verified_public_snapshot_commit","comparison_commit"],
        candidates=candidates,literal_set_sha256=HISTORICAL_HANDOFF_WORDS_SHA,
        literal_order="For each candidate in listed order: full repository path, topic-relative path, basename, Git blob, SHA256. Zero-based ids; ASCII with exactly one NUL between adjacent literals and none at end.",
        tracked_blob_paths=len(tracked),distinct_verified_blobs=len(distinct),gitlinks=gitlinks,
        matched_file_count=len(rows),match_address_count=addresses,markdown_match_rows=markdown,
        non_markdown_match_rows=other,match_columns=["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        address_columns=["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],matched_files=rows,
        scope="All exact byte hits in this tracked Git tree, including symlink target bytes. Both Markdown and non-Markdown matches are reported in full, with no exceptions. Gitlinks reference external trees; decompressed bytes, paths built dynamically, untracked and external references are outside the scan. All twenty-six historical administrative HANDOFF snapshots remain byte-for-byte intact. This audit has no authority to alter them.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=30000:
        raise ValueError("complete historical-handoff receipt exceeds 29999 bytes")
    emit("historical_handoff_references",head=head,files=len(rows),addresses=addresses,non_markdown=len(other))
    return {HISTORICAL_HANDOFF_RECEIPT:data}



HISTORICAL_HANDOFF_BINDING = TOPIC+"notes/2026-11-29-twentysix-historical-handoff-reference-binding.json"


def capture_historical_handoff_audit(repo,item,head,when):
    key="historical_handoff_reference_capture"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key,"files","edits"}
            or item[key]!={"binding_path":HISTORICAL_HANDOFF_BINDING}
            or file_at(repo,head,HISTORICAL_HANDOFF_BINDING) is not None
            or len(item["files"])!=1
            or item["files"][0]["path"]!=TOPIC+"notes/2026-11-29-publication43-actual-diagnostic.json"
            or item["files"][0]["git_blob_sha"]!="aa63b7415379e70abf48d0cfcceea229af417ee0"
            or item["files"][0]["expected_sha"]!="8b7826441390919f2b07347a50cb2ca522afb009"
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md") or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])):
        raise ValueError("reference capture allows only its fixed diagnostic correction, H/log bookkeeping and one small binding")
    prepared={"id":item["id"],"message":item["message"],
              "historical_handoff_reference_audit":{"receipt_path":HISTORICAL_HANDOFF_RECEIPT}}
    raw=audit_historical_handoff_logs(repo,prepared,head,when)[HISTORICAL_HANDOFF_RECEIPT]
    result=json.loads(raw)
    obj=api("git/blobs",post={"content":raw.decode("ascii"),"encoding":"utf-8"})
    if obj.get("sha")!=gitsha(raw):
        raise ValueError("temporary complete audit blob identity mismatch")
    descriptor=dict(schema="twentysix-historical-handoff-reference-binding-v1",
        full_audit=dict(path=HISTORICAL_HANDOFF_RECEIPT,bytes=len(raw),git_blob_sha=obj["sha"],sha256=sha(raw)),
        head=head,tree=result["tree"],actual_pull_utc=when,
        run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        scope="Read-only full tracked audit held as one temporary complete Git blob for root review; all 26 original paths unchanged. A later separately reviewed navigation item must publish the full audit with its actual current-tree guard.")
    data=(json.dumps(descriptor,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=1200:
        raise ValueError("bounded reference capture binding too large")
    return {HISTORICAL_HANDOFF_BINDING:data}



HISTORICAL_HANDOFF_REVIEW = TOPIC+"notes/2026-11-29-twentysix-historical-handoff-reference-review.json"
HISTORICAL_HANDOFF_GUARD = TOPIC+"notes/2026-11-29-twentysix-historical-handoff-publication-guard.json"


def guard_historical_handoff_navigation(repo,item,head,when):
    key="historical_handoff_navigation"
    if key not in item:
        return {}
    spec=item[key]
    if (set(item)!={"id","message",key,"files","edits"}
            or set(spec)!={"baseline","review","receipt_path"}
            or spec["receipt_path"]!=HISTORICAL_HANDOFF_GUARD
            or spec["baseline"]["path"]!=HISTORICAL_HANDOFF_RECEIPT
            or spec["baseline"]["git_blob_sha"]!="e6a52f0118b8efc73dff9e8fa9bcf126d0ccfa63"
            or spec["baseline"]["sha256"]!="c20918b29e827ed05f7792589f483188a99655cdd7766e31a1eb4fa0bc720eaf"
            or spec["review"]["path"]!=HISTORICAL_HANDOFF_REVIEW
            or spec["review"]["git_blob_sha"]!="95527e76eebdf9a803a21497682691b226d6829a"
            or spec["review"]["sha256"]!="482ef1e5153b71dc2324f92089254a752db7db11091c63b37bcf1510c4660fba"
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md")
                   or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])
            or file_at(repo,head,HISTORICAL_HANDOFF_GUARD) is not None):
        raise ValueError("historical navigation is restricted to its reviewed exact payload")
    originals={TOPIC+r[0]:r for r in HISTORICAL_HANDOFF_INPUTS}
    files={f["path"]:f for f in item["files"]}
    if (len(files)!=len(item["files"]) or
            set(files)!=set(originals)|{HISTORICAL_HANDOFF_RECEIPT,HISTORICAL_HANDOFF_REVIEW}):
        raise ValueError("historical navigation has an unexpected or missing file")
    for desc in (spec["baseline"],spec["review"]):
        entry=files[desc["path"]]
        if any(entry[k]!=desc[k] for k in ("bytes","git_blob_sha","sha256")) or entry["expected_sha"] is not None:
            raise ValueError("historical review must be published whole at its original path")
    baseline=json.loads(source(spec["baseline"]))
    review=json.loads(source(spec["review"]))
    if (baseline["schema"]!="twentysix-historical-handoff-current-tracked-literal-references-v1"
            or baseline["head"]!="94c0dcf27c3c3fde26c6d18f2009ca033fe0310c"
            or not baseline["complete"] or baseline["gitlinks"]
            or baseline["matched_file_count"]!=24 or baseline["match_address_count"]!=85
            or review["schema"]!="twentysix-historical-handoff-root-reference-review-v1"
            or len(review["rows"])!=9):
        raise ValueError("historical baseline or root consumer review disagrees")
    nonmd=[baseline["matched_files"][i] for i in baseline["non_markdown_match_rows"]]
    for approved,actual in zip(review["rows"],nonmd):
        if approved[:4]!=[actual[0],actual[3],actual[2],actual[4]]:
            raise ValueError("a non-Markdown consumer lacks its exact whole-file review")
    prepared={"id":item["id"],"message":item["message"],
              "historical_handoff_reference_audit":{"receipt_path":HISTORICAL_HANDOFF_RECEIPT}}
    current=json.loads(audit_historical_handoff_logs(repo,prepared,head,when)[HISTORICAL_HANDOFF_RECEIPT])
    for field in ("candidates","literal_set_sha256","gitlinks","matched_files",
                  "markdown_match_rows","non_markdown_match_rows","match_address_count"):
        if current[field]!=baseline[field]:
            raise ValueError("current historical references changed and require root review: "+field)
    replacements=[]
    for path,row in originals.items():
        relative,size,oid,earlier,digest=row
        entry=files[path]
        if entry["expected_sha"]!=oid or not 0<entry["bytes"]<1500:
            raise ValueError("historical navigation identity or size changed: "+path)
        page=source(entry).decode("utf8")
        oldurl="https://github.com/"+REPO+"/blob/"+earlier+"/"+path
        if (not page.startswith("# 历史 HANDOFF 原文导航\n")
                or oldurl not in page or oid not in page or digest not in page
                or "git show "+earlier+":"+path not in page):
            raise ValueError("historical navigation omits the whole immutable original")
        replacements.append([path,size,oid,digest,earlier,entry["bytes"],entry["git_blob_sha"],entry["sha256"]])
    result=dict(schema="twentysix-historical-handoff-actual-publication-guard-v1",
        complete=True,head=head,actual_pull_utc=when,
        administrative_run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        baseline=spec["baseline"],root_review=spec["review"],
        current_reference_audit=current,
        exact_current_matches_equal_reviewed_baseline=True,
        replacement_columns=["path","old_bytes","old_git_blob","old_sha256","immutable_public_main",
                             "navigation_bytes","navigation_git_blob","navigation_sha256"],
        replacements=replacements,
        original_bytes=sum(r[1] for r in replacements),navigation_bytes=sum(r[5] for r in replacements),
        scope="All 26 original same-path public snapshots verified by whole Git/SHA identity. All tracked current references were scanned after this actual pull and equal the individually reviewed baseline, including all nine unchanged non-Markdown historical metadata consumers. Only the named administrative pages become exact-history navigation; proofs, science, live inputs/parents, unique states and Run46/48/49 are untouched. New or changed references block this item for review. No generic non-Markdown exemption.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=40000:
        raise ValueError("historical navigation guard receipt exceeds bound")
    emit("historical_handoff_navigation_guard",head=head,files=len(replacements),
         original_bytes=result["original_bytes"],navigation_bytes=result["navigation_bytes"],
         full_current_references=current["match_address_count"])
    return {HISTORICAL_HANDOFF_GUARD:data}



JSON_WHITESPACE_INVENTORY = TOPIC+"notes/2026-11-29-current-note-json-whitespace-inventory.json"


def inventory_current_json_whitespace(repo,item,head,when):
    key="current_json_whitespace_inventory"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key,"files","edits"} or item["files"]
            or item[key]!={"receipt_path":JSON_WHITESPACE_INVENTORY}
            or file_at(repo,head,JSON_WHITESPACE_INVENTORY) is not None
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md")
                   or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])):
        raise ValueError("whitespace inventory authorizes no existing note changes")
    tracked,_=nav_tree(repo,head)
    paths={path:oid for path,(mode,oid) in tracked.items()
           if path.startswith(TOPIC+"notes/") and path.endswith(".json") and mode=="100644"}
    distinct=sorted(set(paths.values()))
    packed=call(repo,"cat-file","--batch",data=("".join(x+"\n" for x in distinct)).encode("ascii")).stdout
    at=0
    values={}
    for oid in distinct:
        end=packed.index(b"\n",at)
        header=packed[at:end].decode("ascii").split()
        if len(header)!=3 or header[:2]!=[oid,"blob"]:
            raise ValueError("whole JSON inventory batch header disagrees")
        size=int(header[2])
        raw=packed[end+1:end+1+size]
        at=end+1+size
        if at>=len(packed) or packed[at:at+1]!=b"\n" or len(raw)!=size or gitsha(raw)!=oid:
            raise ValueError("whole JSON inventory object bytes disagree")
        at+=1
        if not 0<size<5000000:
            values[oid]=dict(bytes=size,error="outside permitted single-text formatting bound")
            continue
        oldsha=sha(raw)
        try:
            after=json_tokens_unchanged(raw)
        except (ValueError,UnicodeError) as exc:
            values[oid]=dict(bytes=size,sha256=oldsha,error=type(exc).__name__+": "+str(exc)[:180])
            continue
        values[oid]=dict(bytes=size,sha256=oldsha,new_bytes=len(after),
                         new_git_blob=gitsha(after),new_sha256=sha(after),saved=size-len(after))
    if at!=len(packed):
        raise ValueError("extra whole JSON inventory batch data")
    candidates=[]
    excluded=[]
    invalid=[]
    for path,oid in paths.items():
        v=values[oid]
        if "error" in v:
            invalid.append([path,oid,v["bytes"],v["error"]])
        elif v["saved"]>0:
            row=[path,oid,v["sha256"],v["bytes"],v["new_git_blob"],v["new_sha256"],v["new_bytes"],v["saved"]]
            if re.search(r"(?:^|[/_-])(?:run(?:46|48|49)|r48)(?:[/_.-]|$)",path,re.I):
                excluded.append(row)
            else:
                candidates.append(row)
    candidates.sort(key=lambda r:(-r[-1],r[0]))
    canonical=sorted(candidates,key=lambda r:r[0])
    digest=sha("".join(json.dumps(r,separators=(",",":"))+"\n" for r in canonical).encode("utf8"))
    result=dict(schema="whole-current-note-json-whitespace-inventory-v1",
        complete_path_scan=True,head=head,actual_pull_utc=when,
        administrative_run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        notes=len(paths),distinct_verified_blobs=len(distinct),
        total_note_bytes=sum(values[x]["bytes"] for x in paths.values()),
        positive_saving_paths=len(candidates),total_potential_whitespace_bytes=sum(r[-1] for r in candidates),
        all_candidate_identity_rows_sha256=digest,
        candidate_columns=["path","original_git_blob","original_sha256","original_bytes",
                           "formatted_git_blob","formatted_sha256","formatted_bytes","whitespace_bytes"],
        largest_candidates=candidates[:64],
        largest_candidates_scope="Only the 64 largest positive whitespace savings, sorted by saving then path. Full path scan and total counts include every ordinary note JSON; no modification is approved by this inventory.",
        protected_group_positive_saving_paths=len(excluded),
        unsupported_paths=len(invalid),first_unsupported_paths=invalid[:16],
        unchanged="Every existing note, original token, scientific source, live input/parent, unique state, report and original history remains untouched. A later separate root review must establish eligible completed scope and reference safety before any whitespace-only formatting.",
        method="Validate full UTF-8 JSON with integer and decimal literals retained as strings, then remove only the four ASCII whitespace bytes outside quoted strings. No numeric value, string escape, key order or token spelling is changed or evaluated scientifically.")
    data=(json.dumps(result,ensure_ascii=False,separators=(",",":"))+"\n").encode("utf8")
    if len(data)>=35000:
        raise ValueError("bounded read-only JSON whitespace inventory exceeds size")
    emit("current_json_whitespace_inventory",head=head,notes=len(paths),candidates=len(candidates),
         potential_bytes=result["total_potential_whitespace_bytes"],protected=len(excluded))
    return {JSON_WHITESPACE_INVENTORY:data}



JSON_WHITESPACE_BINDING = TOPIC+"notes/2026-11-29-current-note-json-whitespace-prepared-binding.json"

def capture_current_json_whitespace(repo,item,head,when):
    key="current_json_whitespace_capture"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key,"files","edits"} or item["files"]
            or item[key]!={"binding_path":JSON_WHITESPACE_BINDING}
            or file_at(repo,head,JSON_WHITESPACE_BINDING) is not None
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md")
                   or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])):
        raise ValueError("inventory capture permits only read-only inventory, its binding and H/log bookkeeping")
    prepared={"id":item["id"],"message":item["message"],
              "current_json_whitespace_inventory":{"receipt_path":JSON_WHITESPACE_INVENTORY},
              "files":[],"edits":[]}
    raw=inventory_current_json_whitespace(repo,prepared,head,when)[JSON_WHITESPACE_INVENTORY]
    obj=api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if obj.get("sha")!=gitsha(raw):
        raise ValueError("complete temporary JSON inventory object identity disagrees")
    descriptor=dict(schema="whole-current-note-json-whitespace-prepared-binding-v1",
        full_inventory=dict(path=JSON_WHITESPACE_INVENTORY,bytes=len(raw),git_blob_sha=obj["sha"],sha256=sha(raw)),
        head=head,actual_pull_utc=when,run=os.environ["GITHUB_RUN_ID"],
        attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        scope="Temporary complete read-only administrative inventory for root review; all existing source, proof, state and report bytes remain unchanged. Any later eligible formatting publication must include this complete inventory in the topic. This grants no formatting permission.")
    data=(json.dumps(descriptor,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=1300:
        raise ValueError("inventory binding exceeds its declared bound")
    return {JSON_WHITESPACE_BINDING:data}


CAPACITY_REVIEW_INPUT = {"path":".github/publication/visible-larger/ten-capacity-review-candidates.json","bytes":4535,"git_blob_sha":"1498d442a4b6080f953b1b9d2212ba6b027d910b","sha256":"3e3fe0586cd2e759fd209b8a571bcf3347683703ec93486a1fccd5132ae8ae64"}
CAPACITY_REVIEW_FULL = TOPIC+"notes/2026-11-29-ten-capacity-current-reference-audit.json"
CAPACITY_REVIEW_BINDING = TOPIC+"notes/2026-11-29-ten-capacity-current-reference-binding.json"

def capture_ten_capacity_references(repo,item,head,when):
    global nav_scan_cache
    key="ten_capacity_reference_capture"
    if key not in item:
        return {}
    if (set(item)!={"id","message",key,"files","edits"} or item["files"]
            or item[key]!={"binding_path":CAPACITY_REVIEW_BINDING}
            or file_at(repo,head,CAPACITY_REVIEW_BINDING) is not None
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md")
                   or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])):
        raise ValueError("capacity reference capture is read-only except its exact binding and H/log")
    prepared=json.loads(source(CAPACITY_REVIEW_INPUT))
    candidates=prepared["candidates"]
    if len(candidates)!=10:
        raise ValueError("fixed capacity review requires exactly its ten candidates")
    tracked,gitlinks=nav_tree(repo,head)
    four_history_commit(repo,prepared["public_main"])
    originals=[];words=[]
    for c in candidates:
        path=path_ok(c["path"])
        if (tracked.get(path)!=("100644",c["git_blob_sha"])
                or file_at(repo,prepared["public_main"],path)!=c["git_blob_sha"]):
            raise ValueError("candidate current/history identity changed: "+path)
        # This is an already tracked local Git object, not a connector/API text source.
        # Keep source()/identity() under 100KB; the repository file limit applies here.
        raw=call(repo,"cat-file","blob",c["git_blob_sha"]).stdout
        if (not 0<c["bytes"]<5000000 or len(raw)!=c["bytes"]
                or sha(raw)!=c["sha256"] or gitsha(raw)!=c["git_blob_sha"]):
            raise ValueError("complete local candidate identity mismatch: "+path)
        raw.decode("utf8")
        row=dict(c)
        if c["kind"]=="whitespace-only-review":
            after=json_tokens_unchanged(raw)
            if (len(after)!=c["formatted_bytes"] or sha(after)!=c["formatted_sha256"]
                    or gitsha(after)!=c["formatted_git_blob"]):
                raise ValueError("candidate complete whitespace identity changed")
            obj=json.loads(raw.decode("utf8"),parse_int=str,parse_float=str,parse_constant=reject_json_constant)
            row["whole_json_kind"]=type(obj).__name__
            if isinstance(obj,dict):
                row["all_top_level_keys"]=list(obj)
                row["all_top_level_structure"]={k:dict(type=type(v).__name__,items=len(v) if isinstance(v,(dict,list)) else None) for k,v in obj.items()}
                allowed={"schema","status","success","message","method","run","run_id","attempt","terminal","finished","source_commit","child_returncode","observed_utc","final_observed_utc"}
                row["administrative_top_level_flags"]={k:v for k,v in obj.items()
                    if k in allowed and (v is None or type(v) in (str,bool)) and len(str(v))<2000}
            row["scientific_values_evaluated"]=False
        originals.append(row)
        relative=path[len(TOPIC):]
        words.extend(w.encode("ascii") for w in (path,relative,PurePosixPath(path).name,c["git_blob_sha"],c["sha256"]))
    if len(words)!=50 or len(set(words))!=50:
        raise ValueError("capacity literal set is not distinct")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    prior_cache=nav_scan_cache
    nav_scan_cache={}
    try:
        scan_nav_archive(repo,head,tracked,words,pattern,retain)
        cache=nav_scan_cache
        for oid in sorted({oid for _,oid in tracked.values()}-cache.keys()):
            cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    finally:
        nav_scan_cache=prior_cache
    rows=[];mdrows=[];other=[];addresses=0
    for path,(mode,oid) in tracked.items():
        size,digest,hits=cache[oid]
        if not hits:
            continue
        markdown=path.lower().endswith((".md",".markdown"))
        (mdrows if markdown else other).append(len(rows))
        rows.append([path,mode,oid,size,digest,markdown,hits])
        addresses+=len(hits)
    result=dict(schema="ten-capacity-candidate-complete-current-reference-audit-v1",
        complete=True,head=head,tree=line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,
        run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        candidates=originals,literal_set_sha256=sha(b"\0".join(words)),
        literal_order="Each of the ten listed candidates: full path, topic-relative path, basename, original Git blob, original SHA256; zero-based ids.",
        tracked_blob_paths=len(tracked),distinct_verified_blobs=len({oid for _,oid in tracked.values()}),
        gitlinks=gitlinks,matched_file_count=len(rows),match_address_count=addresses,
        markdown_match_rows=mdrows,non_markdown_match_rows=other,
        match_columns=["path","mode","git_blob","bytes","sha256","markdown","addresses"],
        address_columns=["literal_id","zero_based_byte_offset","one_based_line","one_based_byte_column"],
        matched_files=rows,
        scope="Read-only complete current-tree byte identity and literal-reference audit for these exact ten objects. Every original byte remains unchanged. JSON values are not evaluated scientifically. All matches are reported without exceptions; dynamic path construction, compressed contents, untracked and external uses are outside literal scope. No navigation replacement, formatting, scientific deletion or change is authorized.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=90000:
        raise ValueError("complete capacity audit exceeds small-text bound; no truncated audit emitted")
    obj=api("git/blobs",post={"content":data.decode("ascii"),"encoding":"utf-8"})
    if obj.get("sha")!=gitsha(data):
        raise ValueError("full capacity audit object identity mismatch")
    binding=dict(schema="ten-capacity-candidate-reference-binding-v1",
        full_audit=dict(path=CAPACITY_REVIEW_FULL,bytes=len(data),git_blob_sha=obj["sha"],sha256=sha(data)),
        head=head,actual_pull_utc=when,run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        matched_files=len(rows),matched_addresses=addresses,
        scope="Temporary complete read-only administrative audit for root review; all ten originals and all science unchanged. Any separately approved navigation/formatting publication must include this complete audit in the topic.")
    packed=(json.dumps(binding,separators=(",",":"))+"\n").encode("ascii")
    if len(packed)>=1300:
        raise ValueError("capacity binding exceeds bound")
    emit("complete_ten_capacity_reference_audit",head=head,files=len(rows),addresses=addresses,bytes=len(data))
    return {CAPACITY_REVIEW_BINDING:packed}


CAPACITY_NAV_FORMAT_GUARD = TOPIC+"notes/2026-11-29-six-open-two-json-actual-publication-guard.json"


def guard_capacity_navigation_format(repo,item,head,when):
    key="six_open_two_json_guard"
    if key not in item:
        return {}
    spec=item[key]
    if (set(item)!={"id","message",key,"files","edits","format_json","_format_rows"}
            or set(spec)!={"baseline","review","receipt_path"}
            or spec["receipt_path"]!=CAPACITY_NAV_FORMAT_GUARD
            or file_at(repo,head,CAPACITY_NAV_FORMAT_GUARD) is not None
            or spec["baseline"]["path"]!=CAPACITY_REVIEW_FULL
            or spec["baseline"]["git_blob_sha"]!="25c8230bb341380d438fe50cd0d3644a4c6d88c0"
            or spec["baseline"]["sha256"]!="1de879d68c99b972d26d446f4613a6df7ec3605cbdaf42b3e50c061a4396970e"
            or spec["review"]["git_blob_sha"]!="e2cf0d434b234cda493104af87ba7cdbcc757446"
            or spec["review"]["sha256"]!="58b793f16928362dfe21ea5c72aee287387081665d7fac2f84d86e55e36e69b6"):
        raise ValueError("capacity maintenance is limited to the exact reviewed baseline and decisions")
    baseline=json.loads(source(spec["baseline"]))
    review=json.loads(source(spec["review"]))
    prepared=json.loads(source(CAPACITY_REVIEW_INPUT))
    originals=prepared["candidates"]
    if (baseline["schema"]!="ten-capacity-candidate-complete-current-reference-audit-v1"
            or not baseline["complete"] or baseline["gitlinks"]
            or baseline["matched_file_count"]!=22 or baseline["match_address_count"]!=86
            or baseline["head"]!="999a83edbb2705aad97fbb46a417611ac0584935"
            or review["schema"]!="six-historical-open-and-two-whitespace-only-root-review-v1"
            or review["navigation"]["candidate_indices"]!=list(range(6))
            or review["formatting"]["candidate_indices"]!=[6,7]):
        raise ValueError("capacity review scope differs")
    for old,checked in zip(originals,baseline["candidates"]):
        if any(checked[k]!=v for k,v in old.items()):
            raise ValueError("original candidate identity is not the reviewed identity")
    files={f["path"]:f for f in item["files"]}
    required={c["path"] for c in originals[:6]}|{spec["baseline"]["path"],spec["review"]["path"],
        JSON_WHITESPACE_INVENTORY,item["format_json"]["input"]["path"]}
    if len(files)!=len(item["files"]) or set(files)!=required:
        raise ValueError("unexpected file in six-page/two-token maintenance")
    for desc in (spec["baseline"],spec["review"],item["format_json"]["input"]):
        entry=files[desc["path"]]
        if any(entry[k]!=desc[k] for k in ("bytes","git_blob_sha","sha256")) or entry["expected_sha"] is not None:
            raise ValueError("complete baseline, review and token table must be published as originals")
    expected_format={c["path"]:c for c in originals[6:8]}
    if len(item["_format_rows"])!=2 or {r[0] for r in item["_format_rows"]}!=set(expected_format):
        raise ValueError("only the two reviewed JSON objects may be formatted")
    for name,oid,digest,size,after_size,evidence in item["_format_rows"]:
        c=expected_format[name]
        if ([oid,digest,size,after_size]!=[c["git_blob_sha"],c["sha256"],c["bytes"],c["formatted_bytes"]]
                or evidence.get("new_sha256")!=c["formatted_sha256"]
                or evidence.get("new_git_blob")!=c["formatted_git_blob"]):
            raise ValueError("token formatting identities differ from complete local audit")
    # Complete previous scan plus equality of each unchanged blob proves its
    # current literal result. Scan every new object completely; this is an exact
    # incremental reconstruction of the full current scan, not an indexed search.
    four_history_commit(repo,baseline["head"])
    oldtree,oldlinks=nav_tree(repo,baseline["head"])
    tree,links=nav_tree(repo,head)
    if oldlinks or links or len(oldtree)!=baseline["tracked_blob_paths"]:
        raise ValueError("complete Git tree scope changed")
    words=[]
    for c in originals:
        path=c["path"]
        words.extend(w.encode("ascii") for w in (path,path[len(TOPIC):],
                    PurePosixPath(path).name,c["git_blob_sha"],c["sha256"]))
    if sha(b"\0".join(words))!=baseline["literal_set_sha256"]:
        raise ValueError("literal identity differs")
    pattern=re.compile(b"|".join(map(re.escape,words)))
    retain=max(map(len,words))-1
    known={oid:None for _,oid in oldtree.values()}
    for row in baseline["matched_files"]:
        path,mode,oid,size,digest,markdown,hits=row
        if oldtree.get(path)!=(mode,oid):
            raise ValueError("complete baseline match not in its real tree")
        known[oid]=(size,digest,hits)
    rows=[];scanned=[];changed=[]
    for path,(mode,oid) in tree.items():
        if oldtree.get(path)!=(mode,oid):
            changed.append([path,mode,oid])
        if oid not in known:
            known[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
            scanned.append([oid,known[oid][0],known[oid][1]])
        result=known[oid]
        if result is None or not result[2]:
            continue
        size,digest,hits=result
        rows.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),hits])
    if rows!=baseline["matched_files"]:
        raise ValueError("actual complete current references changed; re-review the changed consumers")
    public=prepared["public_main"]
    four_history_commit(repo,public)
    replacements=[]
    for c in originals:
        path=c["path"]
        if (tree.get(path)!=("100644",c["git_blob_sha"])
                or file_at(repo,public,path)!=c["git_blob_sha"]):
            raise ValueError("current/immutable original candidate changed")
    for c in originals[:6]:
        entry=files[c["path"]]
        raw=call(repo,"cat-file","blob",c["git_blob_sha"]).stdout
        identity(raw,c)
        if entry["expected_sha"]!=c["git_blob_sha"] or not 0<entry["bytes"]<1500:
            raise ValueError("historical navigation source changed")
        page=source(entry).decode("utf8")
        url="https://github.com/"+REPO+"/blob/"+public+"/"+c["path"]
        if (not page.startswith("# 历史 open 原文导航\n") or url not in page
                or c["git_blob_sha"] not in page or c["sha256"] not in page
                or "git show "+public+":"+c["path"] not in page):
            raise ValueError("historical navigation omits complete exact original")
        replacements.append([c["path"],c["bytes"],c["git_blob_sha"],c["sha256"],
                             public,entry["bytes"],entry["git_blob_sha"],entry["sha256"]])
    result=dict(schema="six-open-two-json-actual-publication-guard-v1",complete=True,
        head=head,actual_pull_utc=when,run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        baseline=spec["baseline"],root_review=spec["review"],
        complete_current_reference_rows_equal_baseline=True,matched_files=len(rows),
        matched_addresses=sum(len(r[-1]) for r in rows),current_tracked_paths=len(tree),
        current_distinct_blobs=len({oid for _,oid in tree.values()}),
        unchanged_blob_scan_inherited_only_by_exact_git_identity=True,
        newly_scanned_columns=["git_blob","bytes","sha256"],newly_scanned=scanned,
        changed_tree_path_columns=["path","mode","git_blob"],changed_tree_paths=changed,
        deleted_tree_paths=sorted(set(oldtree)-set(tree)),
        navigation_columns=["path","old_bytes","old_git","old_sha256","immutable_main","new_bytes","new_git","new_sha256"],
        navigation=replacements,token_only_paths=sorted(expected_format),
        token_receipt=item["format_json"]["receipt_path"],
        scope="Six complete historical administrative originals remain at exact same immutable paths. Two whole current JSONs retain every non-whitespace token, key order, number spelling, string and full history; no source, proof, scientific value, live input/parent or protected group is deleted. Run36 and the download-retention record are byte-for-byte unchanged. Complete reference equality was checked after this actual pull; it does not claim arbitrary dynamic/external consumer enumeration.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=90000:
        raise ValueError("complete current guard receipt exceeds 90KB small-text bound")
    emit("six_open_two_json_actual_guard",head=head,changed_paths=len(changed),newly_scanned_blobs=len(scanned),
         references=len(rows),navigation_bytes_saved=sum(r[1]-r[5] for r in replacements))
    return {CAPACITY_NAV_FORMAT_GUARD:data}



WHITESPACE_ZERO_BINDING = TOPIC+"notes/2026-11-29-whitespace-zero-reference-binding.json"
nav_whitespace_cache={}
def exact_literal_trie_pattern(words):
    # The accepted language is precisely the finite literal set. A terminal
    # contributes the empty suffix; every edge consumes its exact byte.
    root={}
    for word in words:
        node=root
        for value in word:
            node=node.setdefault(value,{})
        node[None]=True
    def expression(node):
        terms=([b""] if None in node else [])
        for value in sorted(k for k in node if k is not None):
            terms.append(re.escape(bytes([value]))+expression(node[value]))
        return terms[0] if len(terms)==1 else b"(?:"+b"|".join(terms)+b")"
    return re.compile(expression(root))

def capture_whitespace_zero_references(repo,item,head,when):
    key="whitespace_zero_reference_capture"
    if key not in item:
        return {}
    spec=item[key]
    if (set(item)!={"id","message",key,"files","edits"} or item["files"]
            or set(spec)!={"input","binding_path"}
            or spec["binding_path"]!=WHITESPACE_ZERO_BINDING
            or file_at(repo,head,WHITESPACE_ZERO_BINDING) is not None
            or any(e["path"] not in (HANDOFF,TOPIC+"log.md")
                   or e["op"] not in ("root_pull_ledger","replace","append") for e in item["edits"])):
        raise ValueError("zero-reference calculation changes only its binding and administrative H/log")
    prepared=json.loads(source(spec["input"]))
    if prepared["schema"]!="read-only-whitespace-zero-reference-candidates-v1":
        raise ValueError("unexpected read-only candidate list")
    candidates=prepared["candidates"]
    tracked,gitlinks=nav_tree(repo,head)
    if gitlinks:
        raise ValueError("current Git tree contains unsupported gitlinks")
    known=prepared["known_nonconsumer"]
    if (known["path"]!=JSON_WHITESPACE_INVENTORY
            or known["git_blob_sha"]!="83d657647323677af99c17b24d87c81227a6a21e"
            or known["sha256"]!="22a4e9c09eb53d22855d1c5875410661a9c7148e250d4733d46a8834de24e01e"
            or tracked.get(known["path"])!=("100644",known["git_blob_sha"])):
        raise ValueError("the sole previously reviewed inventory exemption changed")
    knownraw=call(repo,"cat-file","blob",known["git_blob_sha"]).stdout
    if sha(knownraw)!=known["sha256"]:
        raise ValueError("known inventory whole-byte identity mismatch")
    words=[]
    for c in candidates:
        name=path_ok(c["path"])
        if (not name.startswith(TOPIC+"notes/") or not name.endswith(".json")
                or re.search(r"(?:^|[/_-])(?:run(?:36|46|48|49)|r48)(?:[/_.-]|$)",name,re.I)
                or tracked.get(name)!=("100644",c["git_blob_sha"])):
            raise ValueError("original candidate is protected or changed: "+name)
        raw=call(repo,"cat-file","blob",c["git_blob_sha"]).stdout
        if (not 0<c["bytes"]<5000000 or len(raw)!=c["bytes"]
                or sha(raw)!=c["sha256"] or gitsha(raw)!=c["git_blob_sha"]):
            raise ValueError("original complete local candidate identity mismatch")
        after=json_tokens_unchanged(raw)
        if (len(after)!=c["formatted_bytes"] or sha(after)!=c["formatted_sha256"]
                or gitsha(after)!=c["formatted_git_blob"]
                or len(raw)-len(after)!=c["whitespace_bytes"]):
            raise ValueError("complete token-only formatting identity differs")
        words.extend(w.encode("ascii") for w in (name,name[len(TOPIC):],
                    PurePosixPath(name).name,c["git_blob_sha"],c["sha256"]))
    if len(set(words))!=len(words):
        raise ValueError("candidate literals overlap by exact word")
    pattern=exact_literal_trie_pattern(words)
    retain=max(map(len,words))-1
    global nav_scan_cache
    prior=nav_scan_cache
    nav_scan_cache=nav_whitespace_cache.setdefault(sha(b"\0".join(words)),{})
    try:
        scan_nav_archive(repo,head,tracked,words,pattern,retain)
        cache=nav_scan_cache
        for oid in sorted({oid for _,oid in tracked.values()}-cache.keys()):
            cache[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
    finally:
        nav_scan_cache=prior
    nonmd=[set() for c in candidates]
    md=[set() for c in candidates]
    matched_rows=[]
    for path,(mode,oid) in tracked.items():
        size,digest,hits=cache[oid]
        if not hits:
            continue
        ids=sorted({hit[0]//5 for hit in hits})
        ismd=path.lower().endswith((".md",".markdown"))
        excluded=(path==known["path"] and oid==known["git_blob_sha"] and digest==known["sha256"])
        matched_rows.append([path,mode,oid,size,digest,ismd,excluded,ids,len(hits)])
        if excluded:
            continue
        dest=md if ismd else nonmd
        for i in ids:
            dest[i].add(path)
    rows=[]
    eligible=[]
    for i,c in enumerate(candidates):
        row=dict(c,non_markdown_reference_files=len(nonmd[i]),markdown_reference_files=len(md[i]))
        rows.append(row)
        if not nonmd[i]:
            eligible.append(row)
    result=dict(schema="complete-current-zero-nonmarkdown-reference-whitespace-v1",
        head=head,tree=line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,
        run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        complete_current_tree_scan=True,tracked_blob_paths=len(tracked),
        distinct_verified_blobs=len({oid for _,oid in tracked.values()}),
        original_input=spec["input"],sole_known_nonconsumer=known,
        literal_set_sha256=sha(b"\0".join(words)),
        literal_order="For each candidate: full path, topic-relative path, basename, old Git blob, old SHA256.",
        all_reference_aggregation_sha256=sha((json.dumps(matched_rows,separators=(",",":"))+"\n").encode("utf8")),
        candidate_rows=rows,eligible_count=len(eligible),
        eligible_whitespace_bytes=sum(c["whitespace_bytes"] for c in eligible),
        eligible=eligible,
        scope="Complete whole-object literal scan, including every code/workflow/JSON/binary and every original candidate. Only the one exact fully reviewed administrative inventory is exempted. Any other non-Markdown reference excludes that candidate; no excluded file is modified or inferred safe. Markdown references retain exact originals at this immutable main head. Dynamic, compressed, external or untracked consumers are not enumerated. No original state is changed by this read-only calculation.")
    data=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
    if len(data)>=90000:
        raise ValueError("whole zero-reference conclusion exceeds 90KB")
    obj=api("git/blobs",post={"content":data.decode("ascii"),"encoding":"utf-8"})
    if obj.get("sha")!=gitsha(data):
        raise ValueError("whole zero-reference conclusion object mismatch")
    binding=dict(schema="whole-whitespace-zero-reference-binding-v1",
        full_conclusion=dict(path=TOPIC+"notes/2026-11-29-whitespace-zero-reference-full.json",
            bytes=len(data),git_blob_sha=obj["sha"],sha256=sha(data)),
        head=head,actual_pull_utc=when,run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],
        eligible_count=len(eligible),eligible_whitespace_bytes=result["eligible_whitespace_bytes"],
        scope="All original files unchanged. Whole zero-reference conclusion is a temporary small text object for root review before any separately specified token-only formatting.")
    packed=(json.dumps(binding,separators=(",",":"))+"\n").encode("ascii")
    if len(packed)>=1400:
        raise ValueError("zero-reference binding oversized")
    emit("whole_whitespace_zero_reference_calculation",head=head,candidates=len(candidates),
         eligible=len(eligible),whitespace_bytes=result["eligible_whitespace_bytes"],bytes=len(data))
    return {WHITESPACE_ZERO_BINDING:packed}


def guard_three_zero_reference_formats(repo,item,head,when):
    key="three_zero_reference_guard"
    if key not in item:
        return {}
    spec=item[key]
    if file_at(repo,head,spec["receipt_path"]) is not None:
        raise ValueError("new token guard receipt already exists")
    baseline=json.loads(source(spec["baseline"]))
    if (baseline.get("schema")!="complete-current-zero-nonmarkdown-reference-whitespace-v1"
            or not baseline.get("complete_current_tree_scan")
            or baseline["head"]!="2ef817c32b126b9f694882a6e30813edad490035"
            or spec["baseline"]["git_blob_sha"]!="c39add01ff6f27a7483c95a988e99cbd7aae3bfa"
            or spec["baseline"]["sha256"]!="4e0e1ec04e3520186ca530f9f440ac95a2bb0924d5bca11a3ae6b7556d0bc2b9"
            or baseline["eligible_count"]!=3 or baseline["eligible_whitespace_bytes"]!=87610):
        raise ValueError("exact complete zero-reference scope differs")
    targets={c["path"]:c for c in baseline["eligible"]}
    if len(item["_format_rows"])!=3 or {r[0] for r in item["_format_rows"]}!=set(targets):
        raise ValueError("only the three complete eligible JSON records are token-formatted")
    for path,oid,digest,size,newsize,evidence in item["_format_rows"]:
        c=targets[path]
        if ([oid,digest,size,newsize]!=[c["git_blob_sha"],c["sha256"],c["bytes"],c["formatted_bytes"]]
                or evidence["new_sha256"]!=c["formatted_sha256"] or evidence["new_git_blob"]!=c["formatted_git_blob"]
                or c["non_markdown_reference_files"]!=0):
            raise ValueError("complete before/after token identities differ")
    four_history_commit(repo,baseline["head"])
    old,oldlinks=nav_tree(repo,baseline["head"])
    current,links=nav_tree(repo,head)
    if oldlinks or links or len(old)!=baseline["tracked_blob_paths"]:
        raise ValueError("complete baseline tree identity/scope differs")
    known=baseline["sole_known_nonconsumer"]
    if current.get(known["path"])!=("100644",known["git_blob_sha"]):
        raise ValueError("known read-only inventory changed")
    words=[]
    for c in baseline["eligible"]:
        words.extend(w.encode("ascii") for w in (c["path"],c["path"][len(TOPIC):],PurePosixPath(c["path"]).name,c["git_blob_sha"],c["sha256"]))
    pattern=exact_literal_trie_pattern(words)
    retain=max(map(len,words))-1
    scanned={}
    changed=[]
    for path,(mode,oid) in current.items():
        if path.lower().endswith((".md",".markdown")) or path==known["path"]:
            continue
        if old.get(path)==(mode,oid):
            continue
        if oid not in scanned:
            scanned[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
        changed.append([path,mode,oid,scanned[oid][0]])
        if scanned[oid][2]:
            raise ValueError("new current non-Markdown consumer of exact old bytes: "+path)
    for path,c in targets.items():
        if current.get(path)!=("100644",c["git_blob_sha"]):
            raise ValueError("eligible original changed")
    result=dict(schema="three-zero-reference-token-format-actual-current-guard-v1",
        actual_pull_head=head,actual_pull_utc=when,baseline=spec["baseline"],
        complete_current_non_markdown_literal_reference_count=0,
        unchanged_path_and_blob_results_inherited=True,
        changed_non_markdown_paths=len(changed),complete_new_blobs_scanned=len(scanned),
        changed_rows_sha256=sha((json.dumps(changed,separators=(",",":"))+"\n").encode()),
        original_token_paths=sorted(targets),gross_whitespace_bytes=87610,
        scope="The complete original 77675-path scan plus exact same path/mode/Git identities and complete scans of every changed/new non-Markdown path establishes zero current references outside the one exact known read-only inventory. All JSON tokens remain at their current paths, including strings, escapes, key order and numeric spelling. This is no scientific success, deletion, reproducibility claim, or live-state retirement.")
    data=(json.dumps(result,separators=(",",":"))+"\n").encode()
    if len(data)>=6000:
        raise ValueError("zero-reference formatting receipt unexpectedly oversized")
    return {spec["receipt_path"]:data}


def guard_remaining_zero_reference_formats(repo,item,head,when):
    key="remaining_zero_reference_guard"
    if key not in item:
        return {}
    spec=item[key]
    if file_at(repo,head,spec["receipt_path"]) is not None:
        raise ValueError("new current-token guard receipt already exists")
    baseline=json.loads(source(spec["baseline"]))
    expected_columns=["relative_path","old_git_blob","old_sha256","old_bytes","new_bytes"]
    if (baseline.get("schema")!="remaining-current-json-whitespace-full-reference-census-v3"
            or not baseline.get("complete_current_tree_scan")
            or baseline.get("selected_columns")!=expected_columns
            or baseline["head"]!=spec["expected_baseline_head"]
            or baseline["selected_count"]!=spec["expected_count"]
            or baseline["selected_whitespace_bytes"]!=spec["expected_gross_bytes"]
            or spec["baseline"]!=item["format_json"]["input"]):
        raise ValueError("exact whole remaining-census scope differs")
    if baseline.get("path_prefix")!=TOPIC or baseline.get("selected_non_markdown_reference_files")!=0:
        raise ValueError("complete zero-reference selected prefix differs")
    rows=[[TOPIC+r[0]]+r[1:] for r in baseline["selected_rows"]]
    targets={r[0]:r for r in rows}
    if len(targets)!=spec["expected_count"] or {r[0] for r in item["_format_rows"]}!=set(targets):
        raise ValueError("only the complete selected whole JSON group may be formatted")
    for path,oid,digest,size,newsize,evidence in item["_format_rows"]:
        c=targets[path]
        if ([path,oid,digest,size,newsize]!=c[:5]
                or re.search(r"(?:^|[/_-])(?:run(?:36|46|48|49)|r48)(?:[/_.-]|$)",path,re.I)):
            raise ValueError("complete before/after token identity or protection differs")
    four_history_commit(repo,baseline["head"])
    old,oldlinks=nav_tree(repo,baseline["head"])
    current,links=nav_tree(repo,head)
    if oldlinks or links or len(old)!=baseline["tracked_blob_paths"]:
        raise ValueError("complete baseline tree identity/scope differs")
    known=baseline["sole_known_nonconsumer"]
    if current.get(known["path"])!=("100644",known["git_blob_sha"]):
        raise ValueError("sole known read-only inventory changed")
    words=[]
    for c in rows:
        words.extend(w.encode("ascii") for w in (c[0],c[0][len(TOPIC):],PurePosixPath(c[0]).name,c[1],c[2]))
    pattern=exact_literal_trie_pattern(words)
    retain=max(map(len,words))-1
    scanned={}
    changed=[]
    for path,(mode,oid) in current.items():
        if path.lower().endswith((".md",".markdown")) or path==known["path"]:
            continue
        if old.get(path)==(mode,oid):
            continue
        if oid not in scanned:
            scanned[oid]=direct_nav_blob(repo,oid,words,pattern,retain)
        changed.append([path,mode,oid,scanned[oid][0]])
        if scanned[oid][2]:
            raise ValueError("new current non-Markdown consumer of exact old bytes: "+path)
    for path,c in targets.items():
        if current.get(path)!=("100644",c[1]):
            raise ValueError("selected whole original changed")
    result=dict(schema="remaining-zero-reference-token-format-actual-current-guard-v1",
        actual_pull_head=head,actual_pull_utc=when,baseline=spec["baseline"],
        complete_current_non_markdown_literal_reference_count=0,
        unchanged_path_mode_and_blob_results_inherited=True,
        changed_non_markdown_paths=len(changed),complete_new_blobs_scanned=len(scanned),
        changed_rows_sha256=sha((json.dumps(changed,separators=(",",":"))+"\n").encode()),
        selected_count=len(targets),gross_whitespace_bytes=spec["expected_gross_bytes"],
        scope="The complete original all-path scan, unchanged exact path/mode/Git identities and complete scans of every changed or new non-Markdown path establish zero current references outside the one exact read-only inventory. All JSON tokens remain at the same paths, including strings, escapes, key order and numeric spelling. No scientific success, deletion, reproducibility or live-state retirement is asserted.")
    data=(json.dumps(result,separators=(",",":"))+"\n").encode()
    if len(data)>=4000:
        raise ValueError("compact current guard exceeds declared bound")
    return {spec["receipt_path"]:data}


def install(repo,item,head,when):
    if 'verify_ended_format_catalogs' in item:
        from ended_format_catalogs import verify
        verify(repo,item,head,sys.modules[__name__])
    retired={}
    if "retire_completed_administrative_outputs" in item:
        from retire_completed_admin import check
        retired=check(repo,item,head,when,sys.modules[__name__])
    recovered={}
    if "retire_reproducible_outputs" in item:
        from retire_reproducible_outputs import check as recover
        removed,recovered=recover(repo,item,head,when,sys.modules[__name__])
        if set(retired)&set(removed):
            raise ValueError("Overlapping retirement targets")
        retired.update(removed)
    changes,formatted_names=install_formats(repo,item,head,when)
    changes.update(recovered)
    changes.update(completed_publication_log(repo,item,head,when))
    changes.update(audit_historical_handoff_logs(repo,item,head,when))
    changes.update(capture_historical_handoff_audit(repo,item,head,when))
    changes.update(guard_historical_handoff_navigation(repo,item,head,when))
    changes.update(inventory_current_json_whitespace(repo,item,head,when))
    changes.update(capture_current_json_whitespace(repo,item,head,when))
    changes.update(capture_ten_capacity_references(repo,item,head,when))
    changes.update(capture_whitespace_zero_references(repo,item,head,when))
    changes.update(guard_capacity_navigation_format(repo,item,head,when))
    changes.update(guard_three_zero_reference_formats(repo,item,head,when))
    changes.update(guard_remaining_zero_reference_formats(repo,item,head,when))
    if "guide_row_columns" in item:
        from guide_row_migration import install_guide_rows
        changes.update(install_guide_rows(repo,item,head,when,sys.modules[__name__]))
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
            if publication_context.startswith("local-cli/") and (local["op"]=="root_pull_ledger" or name==TOPIC+"log.md"):
                local["text"]=local["text"].replace("公共Actions","本机")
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
    if set(changes)&set(retired):
        raise ValueError("A retirement overlaps a write")
    delta=-sum(row[0] for row in retired.values())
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
    for name in retired:
        safe_destination(repo,name).unlink()
    if changes or retired:
        call(repo,"add","--",*changes,*retired)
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
    global ACKNOWLEDGED_RULE_CHANGES
    control=publication_workspace
    batch=control/CONTROL/"batch.json"
    plan=json.loads(batch.read_bytes())
    own=Path(__file__).read_bytes()
    emit("actual_publication_runtime",context=publication_context,source_bytes=len(own),source_git_blob=gitsha(own),source_sha256=sha(own),batch_sha256=sha(batch.read_bytes()),github_run_id=env.get("GITHUB_RUN_ID"))
    ACKNOWLEDGED_RULE_CHANGES=plan.get("acknowledged_readme_changes",{})
    base=plan["base_main"]
    if not re.fullmatch("[0-9a-f]{40}",base):
        raise ValueError("batch needs its actual main baseline")
    items=get_input(plan,control)
    paths=set(RULES)
    for item in items:
        prepare_formats(item)
        if "retire_completed_administrative_outputs" in item:
            from retire_completed_admin import prepare
            prepare(item,sys.modules[__name__])
            paths.update(item["_retired_admin_names"])
        if "retire_reproducible_outputs" in item:
            from retire_reproducible_outputs import prepare as prepare_recovery
            prepare_recovery(item,sys.modules[__name__])
            paths.update(item["_reproducible_retirement_paths"])
        paths.update(path_ok(e["path"]) for e in item.get("files",[])+item.get("edits",[]))
        paths.update(row[0] for row in item.get("_format_rows",[]))
        if "publication_job_log" in item:
            paths.add(path_ok(item["publication_job_log"]["path"]))
        if "format_json" in item:
            paths.add(path_ok(item["format_json"]["receipt_path"]))
        if "historical_handoff_reference_audit" in item:
            paths.add(path_ok(item["historical_handoff_reference_audit"]["receipt_path"]))
        if "historical_handoff_reference_capture" in item:
            paths.add(path_ok(item["historical_handoff_reference_capture"]["binding_path"]))
        if "historical_handoff_navigation" in item:
            paths.add(path_ok(item["historical_handoff_navigation"]["receipt_path"]))
        if "current_json_whitespace_inventory" in item:
            paths.add(path_ok(item["current_json_whitespace_inventory"]["receipt_path"]))
        if "current_json_whitespace_capture" in item:
            paths.add(path_ok(item["current_json_whitespace_capture"]["binding_path"]))
            paths.add(TOPIC+"notes/")
        if "ten_capacity_reference_capture" in item:
            paths.add(path_ok(item["ten_capacity_reference_capture"]["binding_path"]))
            paths.add(TOPIC+"notes/")
        if "whitespace_zero_reference_capture" in item:
            paths.add(path_ok(item["whitespace_zero_reference_capture"]["binding_path"]))
        if "six_open_two_json_guard" in item:
            paths.add(path_ok(item["six_open_two_json_guard"]["receipt_path"]))
        if "three_zero_reference_guard" in item:
            paths.add(path_ok(item["three_zero_reference_guard"]["receipt_path"]))
        if "remaining_zero_reference_guard" in item:
            paths.add(path_ok(item["remaining_zero_reference_guard"]["receipt_path"]))
        if "guide_row_columns" in item and not item["guide_row_columns"].get("receipt_in_original_job_log_only",False):
            paths.add(path_ok(item["guide_row_columns"]["receipt_path"]))
    with tempfile.TemporaryDirectory(dir=publication_temp) as tmp:
        repo=Path(tmp)/"main"
        call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=16",
             "--no-checkout","https://github.com/"+REPO+".git",str(repo))
        call(repo,"sparse-checkout","init","--no-cone")
        call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+s+"\n" for s in sorted(paths))).encode())
        call(repo,"checkout","main")
        call(repo,"config","user.name",env.get("ROOT_PUBLICATION_AUTHOR_NAME","github-actions[bot]"))
        call(repo,"config","user.email",env.get("ROOT_PUBLICATION_AUTHOR_EMAIL","41898282+github-actions[bot]@users.noreply.github.com"))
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
                         topic_before=n,topic_after=n+delta,execution_context=publication_context)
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
