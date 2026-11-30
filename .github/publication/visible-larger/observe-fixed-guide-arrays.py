"""Classify existing gzip artifacts by current references without changing any original."""
import gzip,hashlib,json,os,re,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
scope={"path":"control-only/closed-historical-gzip33-artifact-reference-census.json","bytes":6842,"git_blob_sha":"c88ecb1e11ed16aee7e9bc3f541feedd0feaeb7a","sha256":"f3dcec16b7d00c501155770b5e7e96a72d4d7b18333a9f44a0ef30ec312a6897"}
source=json.loads(p.source(scope))
def identity(raw):
    return {"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
def layout(obj):
    if isinstance(obj,dict):
        keys=list(obj.keys())
        return {"type":"object","keys":keys[:60],"key_count":len(keys),"all_key_names_sha256":p.sha(json.dumps(keys,ensure_ascii=True,separators=(",",":")).encode())}
    if isinstance(obj,list):
        return {"type":"array","length":len(obj),"first_member_type":type(obj[0]).__name__ if obj else None}
    return {"type":type(obj).__name__}
def github_json(endpoint,query=()):
    cmd=["gh","api","--method","GET","repos/"+p.REPO+"/"+endpoint]
    for key,value in query: cmd += ["-f",key+"="+value]
    q=subprocess.run(cmd,env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60)
    if q.returncode: return {"unavailable":q.returncode,"diagnostic":q.stderr.decode(errors="replace")[:220]}
    return json.loads(q.stdout)
def history(head,path):
    j=github_json("commits",(("path",path),("sha",head),("per_page","12")))
    if not isinstance(j,list): return j
    return [[c["sha"],c["commit"]["committer"]["date"],c["commit"]["message"].splitlines()[0][:220]] for c in j]
def producer(n):
    j=github_json("actions/runs/"+n)
    if "id" not in j: return j
    return {k:j.get(k) for k in ("id","run_attempt","path","head_sha","status","conclusion","created_at","updated_at","name")}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    current,links=p.nav_tree(repo,head)
    if links: raise ValueError("unexpected git links in repository tree")
    words=[]; rows=[]; runs={}
    actual={s for s in current if s.startswith(p.TOPIC) and s.endswith(".gz")}
    if actual!={v[0] for v in source["rows"]}: raise ValueError("current gzip path set changed")
    for path,n,oid in source["rows"]:
        if current[path]!=("100644",oid): raise ValueError("gzip identity changed: "+path)
        # Local original object streamed from its exact Git object. Only structural/whole identity metadata can leave the runner.
        raw=subprocess.check_output(["git","-C",repo,"cat-file","blob",oid])
        if len(raw)!=n or p.gitsha(raw)!=oid: raise ValueError("original GNU gzip Git identity")
        content=gzip.decompress(raw)
        record={"path":path,"git_blob_sha":oid,"compressed":identity(raw),"original_uncompressed":identity(content),
                "gzip_mtime_le":int.from_bytes(raw[4:8],"little"),"gzip_flags":raw[3],"gzip_xfl":raw[8],"gzip_os":raw[9]}
        # Never publish original numeric payloads or scientific source text.
        try:
            obj=json.loads(content)
            record["layout"]=layout(obj)
            if isinstance(obj,dict):
                record["top_member_layout"]={k:layout(v) for k,v in list(obj.items())[:60]}
        except (UnicodeError,ValueError) as exc: record["non_json"]=type(exc).__name__
        record["current_path_commit_history_first12"]=history(head,path)
        hit=re.search(r"/public-actions-(\d+)-(\d+)-",path)
        if hit:
            nrun,attempt=hit.groups()
            if nrun not in runs: runs[nrun]=producer(nrun)
            record["path_embedded_run"]=[nrun,attempt]
        rows.append(record)
        words.extend(w.encode("ascii") for w in (path,path[len(p.TOPIC):],PurePosixPath(path).name,oid,record["compressed"]["sha256"],path[:-3],path[len(p.TOPIC):-3],PurePosixPath(path).name[:-3],record["original_uncompressed"]["sha256"]))
    pattern=p.exact_literal_trie_pattern(words);retain=max(map(len,words))-1
    p.nav_scan_cache={}
    p.scan_nav_archive(repo,head,current,words,pattern,retain)
    cache=p.nav_scan_cache
    for obj in sorted({oid for mode,oid in current.values()}-cache.keys()):
        cache[obj]=p.direct_nav_blob(repo,obj,words,pattern,retain)
    idx=dict(schema="read-only-gzip33-complete-current-provenance-census-v1",classification_scope=scope,
             actual_cli_pull=dict(head=head,utc=when,readmes=reads),tree=p.line(repo,"rev-parse",head+"^{tree}"),
             original_job=[os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_RUN_ATTEMPT"]],
             tracked_paths=len(current),distinct_blobs=len(cache),runs_fetched_by_explicit_path=runs,
             reference_columns=["current_path","mode","git_blob_sha","bytes","sha256","is_markdown","hits"],
             hit_columns=["local_literal_index","byte_offset","line","column"],
             literal_order=["full path","topic-relative path","basename","actual compressed Git blob","actual compressed SHA256","full uncompressed name","topic-relative uncompressed name","uncompressed basename","uncompressed whole SHA256"],artifacts=[])
    for i,row in enumerate(rows):
        refs=[];first=i*9
        for path,(mode,oid) in sorted(current.items()):
            size,digest,hits=cache[oid]
            local=[[j-first,*site] for j,*site in hits if first<=j<first+9]
            if local: refs.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),local])
        result=dict(head=head,artifact=row,references=refs)
        bs=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode()
        if len(bs)>=100000:
            # Each reference class is an independent administrative result with exact repository-tree addresses.
            separate=[]
            for markdown in (True,False):
                part=[x for x in refs if x[5]==markdown]
                group=(json.dumps({"head":head,"path":row["path"],"is_markdown":markdown,"references":part},separators=(",",":"))+"\n").encode()
                if len(group)<100000: separate.append({"markdown":markdown,"complete":put(group)})
                else: separate.append({"markdown":markdown,"path_count":len(part),"full_result":identity(group),"too_large_for_transfer":True})
            result={"head":head,"artifact":row,"reference_groups":separate}
            bs=(json.dumps(result,ensure_ascii=True,separators=(",",":"))+"\n").encode()
        idx["artifacts"].append([row["path"],row["compressed"]["bytes"],row["git_blob_sha"],row["compressed"]["sha256"],len(refs),sum(not x[5] for x in refs),put(bs)])
raw=(json.dumps(idx,ensure_ascii=True,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for k,v in meta.items(): f.write(str(k)+"="+str(v)+"\n")
