"""Find true current source sharing in complete, small historical topic documents."""
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from datetime import datetime,timezone
import publish as p

PREVIOUS="7e57206cd4d1a26ac3f5b731aaca9c93854c0315"
T=p.TOPIC
OMIT=re.compile(r"(?:^|[./_-])(?:part[-_.]?\d+|chunk[-_.]?\d*|run(?:36|39b?|40|41|46|48|49)|r48)(?:[_.-]|$)",re.I)
FENCE=re.compile(r"^(\x60{3})([^\n]*)\n(.*?)^\1[ \t]*$",re.M|re.S)
MAX=100000
def h(a):
    return hashlib.sha256(a).hexdigest()
def normalized(v):
    return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=True).encode()
def label(k):
    return str(k).replace("~","~0").replace("/","~1")
def values(v, path="", depth=0):
    if not isinstance(v,(dict,list)) or not v:
        return
    yield path,v
    if depth>=5:
        return
    if isinstance(v,dict):
        for k,z in v.items():
            yield from values(z,path+"/"+label(k),depth+1)
    elif len(v)<=48:
        for i,z in enumerate(v):
            yield from values(z,path+"/"+str(i),depth+1)
def git_ls(repo,head):
    result={}
    for record in p.call(repo,"ls-tree","-r","-l","-z",head,"--",T).stdout.split(b"\0"):
        if not record:
            continue
        meta,path=record.split(b"\t",1)
        mode,typ,oid,n=meta.split()
        if mode!=b"100644" or typ!=b"blob" or not 0<int(n)<MAX:
            continue
        path=path.decode("utf8")
        if OMIT.search(path) or re.search(r"(?:retention|archive)[^/]*/.*(?:part|chunk)",path,re.I):
            continue
        rel=path[len(T):]
        if not re.fullmatch(r"(?:notes|computations)/[^/]+\.(?:md|json|py|mjs|sh)",rel,re.I):
            continue
        if any(c in path for c in "*?[\\"):
            continue
        result[path]=(oid.decode(),int(n))
    return result
def date():
    return datetime.now(timezone.utc).isoformat()
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    readmes=["README.md",T+"README.md"]
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+q+"\n" for q in readmes)).encode())
    p.call(repo,"checkout","main")
    p.call(repo,"pull","--rebase","origin","main")
    head=p.line(repo,"rev-parse","HEAD")
    stamp=date()
    p.call(repo,"fetch","--filter=blob:none","--depth=1","origin",PREVIOUS)
    diff=p.call(repo,"diff",PREVIOUS,head,"--",*readmes).stdout.decode("utf8")
    rows=git_ls(repo,head)
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("".join("/"+q+"\n" for q in sorted(set(rows)|set(readmes)))).encode())
    # Restrict all candidate observations to complete known small UTF-8 files.
    target=collections.defaultdict(list)
    literal=collections.defaultdict(list)
    def get(path):
        data=(repo/path).read_bytes()
        oid,n=rows[path]
        if len(data)!=n or p.gitsha(data)!=oid:
            raise ValueError("tracked worktree differs "+path)
        return data.decode("utf8")
    for name in sorted(rows):
        if not name.startswith(T+"notes/") or not name.endswith(".md") or rows[name][1]<2000:
            continue
        doc=get(name)
        for i,m in enumerate(FENCE.finditer(doc)):
            raw=m[3]
            if len(raw.encode())<1800:
                continue
            info=(name,i,"",len(raw.encode()))
            for z in (raw,raw.removesuffix("\n"),raw.removesuffix("\n").removesuffix("\n")):
                literal[h(z.encode())].append(info)
            if m[2].strip().lower() not in ("json","jsonc",""):
                continue
            try:
                obj=json.loads(raw)
            except ValueError:
                continue
            for ptr,v in values(obj):
                key=normalized(v)
                if len(key)>=1600:
                    target[h(key)].append((name,i,ptr,len(key)))
    found={}
    def save(idkey,src,sp,kind):
        n,i,tp,w=idkey
        if src==n:
            return
        if not src.endswith(".json") and kind!="exact-file":
            return
        key=n,i,tp
        score=(0 if kind=="exact-file" else 1,0 if not sp else 1,0 if "/computations/" in src else 1,len(src)+len(sp))
        if key not in found or score<found[key][0]:
            found[key]=(score,(n,i,tp,w,src,sp,kind))
    for name in sorted(rows):
        if name.endswith(".md"):
            continue
        try:
            s=get(name)
        except UnicodeDecodeError:
            continue
        for t in literal.get(h(s.encode()),[]):
            save(t,name,"","exact-file")
        if not name.endswith(".json"):
            continue
        try:
            obj=json.loads(s)
        except (ValueError,UnicodeError):
            continue
        for sp,v in values(obj):
            key=normalized(v)
            if len(key)<1600:
                continue
            for idkey in target.get(h(key),[]):
                save(idkey,name,sp,"whole-named-current-JSON-subtree")
    ordered=sorted((v[1] for v in found.values()),key=lambda r:(r[0],r[1],len(r[2]),-r[3]))
    roots=collections.defaultdict(list)
    for r in ordered:
        scopes=roots[r[0],r[1]]
        if any(r[2]==q[2] or r[2].startswith(q[2]+"/") for q in scopes):
            continue
        scopes.append(r)
    items=sorted((r for group in roots.values() for r in group),key=lambda r:-r[3])
    out={"schema":"whole-small-historical-note-current-source-matches-v1",
         "basis":{"actual_pull_head":head,"actual_pull_utc":stamp,"previous":PREVIOUS,
                  "rules_diff":diff,"readmes":{q:p.line(repo,"rev-parse",head+":"+q) for q in readmes}},
         "searched_whole_small_paths":len(rows),"distinct_named_matched_notes":len({r[0] for r in items}),
         "distinct_nonoverlapping_candidates":len(items),"total_lower_size_of_matched_values":sum(r[3] for r in items),
         "scope":"Read-only discovery. No historical record or source has been modified. Each actual replacement still uses the original current bytes and original job identity. Same JSON values do not certify identical original text.",
         "columns":["historical_note","zero_based_fence","historical_pointer","matched_min_bytes","current_source","source_pointer","match"],
         "large_candidates":[]}
    for row in items:
        r=list(row);r[0]=r[0][len(T):];r[4]=r[4][len(T):]
        out["large_candidates"].append(r)
        if len(json.dumps(out,ensure_ascii=False,separators=(",",":")).encode())>86000:
            out["large_candidates"].pop()
            break
    data=(json.dumps(out,ensure_ascii=False,separators=(",",":"))+"\n").encode()
    receipt=p.api("git/blobs",post={"content":data.decode("utf8"),"encoding":"utf-8"})
    if receipt["sha"]!=p.gitsha(data):
        raise ValueError("Report Git identity differs")
    ident={"bytes":len(data),"sha256":p.sha(data),"git_blob_sha":receipt["sha"]}
    print(json.dumps(ident),flush=True)
    with open(os.environ["GITHUB_OUTPUT"],"a") as f:
        for k,v in ident.items():
            print(f"{k}={v}",file=f)
