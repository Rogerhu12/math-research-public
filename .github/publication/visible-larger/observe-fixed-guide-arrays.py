"""Read-only full references of fifty-seven completed scientific tables; original publication59 log."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
out={"schema":"fiftyseven-complete-scientific-tables-whole-current-reference-audit-v1","scope":"Read-only classification. No scientific file is changed, retired, reconstructed or deleted."}
q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/141555588003/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
if q.returncode==0:
    out["publication59_original_log"]={"bytes":len(q.stdout),"sha256":p.sha(q.stdout)}
    if len(q.stdout)<100000: out["publication59_original_log"].update(put(q.stdout))
else: out["publication59_original_log"]={"returncode":q.returncode,"diagnostic":q.stderr.decode("utf8",errors="replace")}
inp={"path":"control-only/next-33-complete-row-tables-for-full-reference-audit.json","bytes":20356,"git_blob_sha":"cd83b79b4298d2cecf289aabcbf1e751bcd5f418","sha256":"3107a3e2817f25a92692788f3dfb539b981d09cbb7b6166fc5c41be805ca6685"}
manifest=json.loads(p.source(inp))
targets=[r[:6]+[["rows"],r[6]] for r in manifest["rows"]]
extra_desc={"path":"control-only/next-24-named-fitted-intermediate-report-candidates.json","bytes":15534,"git_blob_sha":"da1f4f7af05e4b37e48ff647a6f73d6ba19fd66e","sha256":"66a72343d18bc698b1bf57cdf8c8877f42b95889ec7de450e4ccfc15e053dbd5"}
extra=json.loads(p.source(extra_desc))
targets.extend(r[:6]+[r[6],13] for r in extra["old"])
out["additional_original_classification"]=extra_desc
columns=["path","bytes","git_blob","sha256","original_run","original_source","complete_named_members","complete_rows"]
if len(targets)!=57 or sum(r[1] for r in targets)!=2299749: raise ValueError("complete fifty-seven original group")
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
    out.update(head=head,tree=p.line(repo,"rev-parse",head+"^{tree}"),run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],complete_current_tree_scan=True,tracked_blob_paths=len(current),distinct_verified_blobs=len(cache),original_classification=inp,candidate_columns=columns,candidates=targets,reference_columns=["path","mode","git_blob","bytes","sha256","markdown","hits"],hit_columns=["literal_index","byte_offset","line","column"],literal_index_rule="Five consecutive literals per candidate: full path, topic-relative path, basename, original Git, original SHA256.",references=references,literal_set_sha256=p.sha(b"\0".join(words)),raw_originals_unchanged=True)
raw=(json.dumps(out,ensure_ascii=True,separators=(",",":"))+"\n").encode()
if len(raw)>=90000: raise ValueError("complete necessary reference report exceeds 90KB; no excerpt uploaded")
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
