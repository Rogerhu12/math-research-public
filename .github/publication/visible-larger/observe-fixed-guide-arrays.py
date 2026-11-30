"""Record the original completed administrative original logs and current reference census and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
groups=[{"role":"original completed administrative delivery identity for current-reference audit","path":"control-only/earlier-ended-delivery-reference-group-1.json","name":"earlier-ended-delivery-reference-group-1.json","bytes":3381,"sha256":"9c078afc9fa3855337ca4b08f4631bb18b2aa3bc82c1faeb7f1ea8ce27e6d571","git_blob_sha":"5bc6ae3171b6129a51b4673f87cc9041de9cd754"},{"role":"original completed administrative delivery identity for current-reference audit","path":"control-only/earlier-ended-delivery-reference-group-2.json","name":"earlier-ended-delivery-reference-group-2.json","bytes":3474,"sha256":"005738e40dbebba132d8b78ee7900243d60ec7743e18b2ce80c158130b376fc8","git_blob_sha":"87a64de088dccd256d0ca05f81e07d15cf30ce76"},{"role":"original completed administrative delivery identity for current-reference audit","path":"control-only/earlier-ended-delivery-reference-group-3.json","name":"earlier-ended-delivery-reference-group-3.json","bytes":2911,"sha256":"a2fea083c3025dfa6de1be1eed6a34588f41adeb67d2e6d65ff70ada3b22e484","git_blob_sha":"169542c29fe3a000ae24ae9e93590040278a1d67"}]
batches=[]; words=[]
for table in groups:
    data=json.loads(p.source(table))
    rows=data["rows"]
    if not rows: raise ValueError("missing candidate list")
    start=len(words)
    for path,size,oid,digest,run,source,paths,count in rows:
        if not 0<size<100000 or not paths or not count>0: raise ValueError("invalid candidate")
        words.extend(s.encode("ascii") for s in (path,path[len(p.TOPIC):],PurePosixPath(path).name,oid,digest))
    batches.append((table,rows,start,len(words)))
out={"schema":"current-closed-delivery-and-finished-source-rules-references-v1","reports":[]}
out["purpose"]="current real consumers of twenty-three completed administrative deliveries"
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    current,links=p.nav_tree(repo,head)
    if links: raise ValueError("unexpected repository submodule")
    for _,rows,_,_ in batches:
        for r in rows:
            if current.get(r[0])!=("100644",r[2]): raise ValueError("original changed: "+r[0])
    pat=p.exact_literal_trie_pattern(words);keep=max(map(len,words))-1
    p.nav_scan_cache={};p.scan_nav_archive(repo,head,current,words,pat,keep)
    cache=p.nav_scan_cache
    for oid in sorted({v[1] for v in current.values()}-cache.keys()):
        cache[oid]=p.direct_nav_blob(repo,oid,words,pat,keep)
    for table,rows,offset,end in batches:
        def census(rows,offset,end):
            refs=[]
            for path,(mode,oid) in sorted(current.items()):
                size,digest,hits=cache[oid]
                sites=sorted(([i-offset,*site] for i,*site in hits if offset<=i<end),key=lambda v:(v[1],v[0]))
                if sites: refs.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),sites])
            report={"schema":"complete-current-delivery-and-source-record-references-v1","head":head,
                    "actual_cli_pull":{"head":head,"utc":when,"readmes":reads},"tree":p.line(repo,"rev-parse",head+"^{tree}"),
                    "run":os.environ["GITHUB_RUN_ID"],"attempt":os.environ["GITHUB_RUN_ATTEMPT"],"original_classification":table,
                    "complete_current_tree_scan":True,"tracked_blob_paths":len(current),"distinct_verified_blobs":len(cache),
                    "candidate_columns":["path","bytes","git_blob_sha","sha256","actual_run","source","member_paths","complete_record_count"],
                    "candidates":rows,"reference_columns":["path","mode","git_blob_sha","bytes","sha256","is_markdown","hits"],
                    "references":refs,"hit_columns":["literal_index","byte_offset","line"],"literal_index_rule":"5*i + [absolute repo path, topic-relative path, basename, Git blob, whole SHA256]",
                    "literal_set_sha256":p.sha(b"\0".join(words[offset:end]))}
            raw=(json.dumps(report,ensure_ascii=True,separators=(",",":"))+"\n").encode()
            if len(raw)>=99000 and len(rows)>1:
                n=len(rows)//2
                census(rows[:n],offset,offset+5*n);census(rows[n:],offset+5*n,end)
            else:
                out["reports"].append({"source":table["git_blob_sha"],"scope":len(rows),"non_md":sum(not r[5] for r in refs),"report":put(raw)})
        census(rows,offset,end)
    out["actual_cli_pull"]=dict(head=head,utc=when,readmes=reads)
raw=(json.dumps(out,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as f:
    for key,value in meta.items(): f.write(str(key)+"="+str(value)+"\n")
