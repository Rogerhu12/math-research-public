"""Read two complete, independently scoped original-result reference censuses."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
first={"path":"control-only/official-historical-recursive-row-results-reference-candidates.json","bytes":13432,"git_blob_sha":"326084654c0c9bb544da46064c1cf7093957cea5","sha256":"8d5152f99074de2b61c04939a591475cf36ec6d9c88490dfc451154fc2a588d8"}
second={"path":"control-only/closed-physical-and-budget-measurement-row-report-reference-candidates.json","bytes":17731,"git_blob_sha":"3f188e62b6c559ad216e0377221e97a392059983","sha256":"02af981a58bf360f318d634b0087bca476073f30d4d5105dfe1e882a6b6ec1f0"}
a=json.loads(p.source(first));b=json.loads(p.source(second))
g21=[r[:5]+[a["official_runs"][r[4]]["source"],[v[0] for v in r[6]],sum(v[1] for v in r[6])] for r in a["files"]]
g19=[r["original"]+["original-resource-records" if r["producer_resources"] else "original-finished-record",(r["additional_completion"] or [None,None,None])[2],[v[0] for v in r["tables"]],sum(v[1] for v in r["tables"])] for r in b["records"]]
if len(g21)!=21 or sum(r[1] for r in g21)!=594012: raise ValueError("whole official result group differs")
if len(g19)!=19 or sum(r[1] for r in g19)!=493620: raise ValueError("whole original resource result group differs")
groups=[("twentyone-original-official-result-tables",first,g21),("nineteen-original-resource-measurement-tables",second,g19)]
targets=g21+g19
index={"schema":"two-complete-original-result-current-reference-censuses-v1","scope":"Two separately declared producer classes, each with a complete current-tree reference census. Read only; every original science byte remains unchanged.","reports":[]}
q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/141565437497/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
if q.returncode==0:
    index["publication60_original_log"]={"bytes":len(q.stdout),"sha256":p.sha(q.stdout)}
    if len(q.stdout)<100000: index["publication60_original_log"].update(put(q.stdout))
else: index["publication60_original_log"]={"returncode":q.returncode,"diagnostic":q.stderr.decode("utf8",errors="replace")}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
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
    offset=0
    for name,original,rows in groups:
        end=offset+5*len(rows)
        references=[]
        for path,(mode,oid) in sorted(current.items()):
            size,digest,hits=cache[oid]
            selected=[[h[0]-offset]+h[1:] for h in hits if offset<=h[0]<end]
            if selected: references.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),selected])
        report=dict(schema="complete-original-result-members-whole-current-reference-audit-v1",scope=name,
            actual_cli_pull=dict(head=head,utc=when,readmes=reads),head=head,tree=p.line(repo,"rev-parse",head+"^{tree}"),
            run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],complete_current_tree_scan=True,
            tracked_blob_paths=len(current),distinct_verified_blobs=len(cache),original_classification=original,
            candidate_columns=["path","bytes","git_blob","sha256","actual_original_producer_class_or_run","source_commit_if_observed","complete_named_member_paths","complete_rows"],
            candidates=rows,reference_columns=["path","mode","git_blob","bytes","sha256","markdown","hits"],
            hit_columns=["literal_index","byte_offset","line","column"],
            literal_index_rule="Five consecutive literals per candidate: full path, topic-relative path, basename, original Git, original SHA256.",
            references=references,literal_set_sha256=p.sha(b"\0".join(words[offset:end])),raw_originals_unchanged=True)
        raw=(json.dumps(report,ensure_ascii=True,separators=(",",":"))+"\n").encode()
        if len(raw)>=90000: raise ValueError("complete "+name+" report exceeds 90KB; no excerpt uploaded")
        index["reports"].append(dict(name=name,count=len(rows),original=original,report=put(raw)))
        offset=end
    index["actual_cli_pull"]=dict(head=head,utc=when,readmes=reads)
raw=(json.dumps(index,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
