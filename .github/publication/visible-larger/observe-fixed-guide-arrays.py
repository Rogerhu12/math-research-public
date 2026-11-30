"""Read-only full references of twelve completed fixed-guide diagnostics; original publication58 log."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
out={"schema":"completed-surface-and-guide-tables-whole-current-reference-audit-v1","scope":"Read-only classification. No scientific file is changed, retired, reconstructed or deleted."}
q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/141540908505/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
if q.returncode==0:
    out["publication58_original_log"]={"bytes":len(q.stdout),"sha256":p.sha(q.stdout)}
    if len(q.stdout)<100000: out["publication58_original_log"].update(put(q.stdout))
else: out["publication58_original_log"]={"returncode":q.returncode,"diagnostic":q.stderr.decode("utf8",errors="replace")}
inp={"path":"control-only/r771-r774-uncorrected-chart-array-and-r766-derived-output-identities.json","bytes":12140,"git_blob_sha":"11df4341ac24c564b7532e10ec30c66932015a17","sha256":"5cdd0f241494e2988e74a445f5d8842aab0a77138c168f25932ea257ed4ecdc6"}
manifest=json.loads(p.source(inp))
targets=[r for g in manifest["groups"][:2] for r in g["paths"]]
extra_desc={"path":"control-only/r766-twelve-post-fit-finite-surface-table-candidates.json","bytes":6081,"git_blob_sha":"d3ee52a22b6d84e9614a20e57a09c1a6efbe89aa","sha256":"71bed935bddd75e5a3d1be4d314aa821fec3e612c12c8cdd07edef5e738f6ded"}
extra=json.loads(p.source(extra_desc))
targets.extend([r[0],r[1],r[3],r[4],"R766",str(i),[]] for i,r in enumerate(extra["rows"]))
out["additional_original_classification"]=extra_desc
if len(targets)!=24 or sum(r[1] for r in targets)!=1077279: raise ValueError("complete twenty-four original group")
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    out["actual_cli_pull"]={"head":head,"utc":when,"readmes":reads}
    current,links=p.nav_tree(repo,head)
    if links: raise ValueError("whole tracked scope has Git links")
    words=[]
    for r in targets:
        if current.get(r[0])!=("100644",r[2]): raise ValueError("original identity changed")
        words.extend(w.encode("ascii") for w in (r[0],r[0][len(p.TOPIC):],PurePosixPath(r[0]).name,r[2],r[3]))
    pattern=p.exact_literal_trie_pattern(words);retain=max(map(len,words))-1
    p.nav_scan_cache={}
    p.scan_nav_archive(repo,head,current,words,pattern,retain)
    cache=p.nav_scan_cache
    for oid in sorted({v[1] for v in current.values()}-cache.keys()):
        cache[oid]=p.direct_nav_blob(repo,oid,words,pattern,retain)
    references=[]
    for path,(mode,oid) in sorted(current.items()):
        size,digest,hits=cache[oid]
        if hits:
            references.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),hits])
    out.update(head=head,tree=p.line(repo,"rev-parse",head+"^{tree}"),run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],complete_current_tree_scan=True,tracked_blob_paths=len(current),distinct_verified_blobs=len(cache),original_classification=inp,candidate_columns=manifest["columns"],candidates=targets,reference_columns=["path","mode","git_blob","bytes","sha256","markdown","hits"],hit_columns=["literal_index","byte_offset","line","column"],literal_index_rule="Five consecutive literals per candidate: full path, topic-relative path, basename, original Git, original SHA256.",references=references,literal_set_sha256=p.sha(b"\0".join(words)),raw_originals_unchanged=True)
raw=(json.dumps(out,ensure_ascii=True,separators=(",",":"))+"\n").encode()
if len(raw)>=90000: raise ValueError("complete necessary reference report exceeds 90KB; no excerpt uploaded")
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
