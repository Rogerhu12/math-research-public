"""Reuse each prior complete reference census and read all new identity literals."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
groups=[[{"role":"exact original public request projection and complete reversible identity table","path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-26-closed-source-requests-identity-projection-group-1.json","name":"2026-11-30-26-closed-source-requests-identity-projection-group-1.json","bytes":20911,"sha256":"da6403dd04fe8f12bd0c9be1e1de980bbd357389d7077405f156518913028672","git_blob_sha":"49a8aa8ac5a04e38f5d5bd29ec774f0f843d3c35"},{"path":"control-only/current-26-ended-source-record-references.json","bytes":23690,"git_blob_sha":"c98c5f10e0fe2621383cd59866f4a66c036de357","sha256":"c5b4d969a2e8929bccbd012bb55f368e1e0403c482bf0b829b3a288e4df44dc8"}],[{"role":"exact original public request projection and complete reversible identity table","path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-15-closed-source-requests-identity-projection-group-2.json","name":"2026-11-30-15-closed-source-requests-identity-projection-group-2.json","bytes":12741,"sha256":"91dae9c5e59de7ec5c31ef7c747a6c364d0015b605b78f85537c8922cff25d61","git_blob_sha":"cb34c2d6c4ced6ed012b3fa02472ab01025e3339"},{"path":"control-only/other-16-ended-source-record-references.json","bytes":15499,"git_blob_sha":"34b3aa9b0053c4fdd07b13d9e50adbef1d0c11fd","sha256":"109c2f358d9b524ff4cf9445be104c7780b258085e7a62465066f735de9996e8"}],[{"role":"exact original public request projection and complete reversible identity table","path":"topics/visible-flex-larger-amplitude/notes/2026-11-30-24-closed-source-requests-identity-projection-group-3.json","name":"2026-11-30-24-closed-source-requests-identity-projection-group-3.json","bytes":18759,"sha256":"9f43241c2b1f35943deee08c0d3fb5af7e736e9cea0f358c405a8a8e5c11707f","git_blob_sha":"da3e39146449ca406bb4d1b399879dbbf0fde694"},{"path":"control-only/early-28-ended-source-record-references.json","bytes":29441,"git_blob_sha":"c07bcade4407b67e769fed42f3f300839173fb8c","sha256":"5e38739569f3d0e031f0ff8abab2a71d3833ee0d89f20a49d166f48f6a94d11b"}]]
data=[];words=[];new_words=[];new_to_all=[];by_path={}
for table,base in groups:
    t=json.loads(p.source(table));b=json.loads(p.source(base));rows=[]
    for r in t["rows"]:
        candidate=r[:4]+[r[9],r[10],[[z.replace("~1","/").replace("~0","~") for z in k[1:].split("/")] for k in r[7]],r[11]]
        n=len(words);by_path[r[0]]=n
        words.extend(w.encode("ascii") for w in (r[0],r[0][len(p.TOPIC):],PurePosixPath(r[0]).name,r[2],r[3]))
        new_words.extend(words[n+3:n+5]);new_to_all.extend((n+3,n+4))
        rows.append(candidate)
    data.append((table,base,b,rows))
previous={b["head"] for _,_,b,_ in data}
if previous!={"013156c5a23dcee89d93f39dac0c38ac3518b587"} or len(by_path)!=65:
    raise ValueError("known baseline and the 65 unique current originals required")
basehead=next(iter(previous))
out={"schema":"completed-65-original-request-declarations-reference-updates-v1","reports":[]}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    p.four_history_commit(repo,basehead)
    old,olinks=p.nav_tree(repo,basehead)
    current,links=p.nav_tree(repo,head)
    if olinks or links: raise ValueError("unexpected Git link in complete tracked scope")
    changed={v[1] for path,v in current.items() if old.get(path)!=v}
    changedpaths=sum(old.get(path)!=v for path,v in current.items())
    for table,base,b,rows in data:
        if len(old)!=b["tracked_blob_paths"] or not b["complete_current_tree_scan"]: raise ValueError("prior complete census")
        for r in rows:
            if current.get(r[0])!=("100644",r[2]): raise ValueError("current primary identity differs: "+r[0])
    smallpat=p.exact_literal_trie_pattern(new_words);smallkeep=max(map(len,new_words))-1
    pat=p.exact_literal_trie_pattern(words);keep=max(map(len,words))-1
    raw_scan=p.scan_nav_blob
    def incremental(stream,size,oid,unused_words,unused_pattern,unused_keep,keep_digest=False):
        if oid in changed:
            return raw_scan(stream,size,oid,words,pat,keep,keep_digest)
        result=raw_scan(stream,size,oid,new_words,smallpat,smallkeep,keep_digest)
        if result is None: return None
        n,digest,hits=result
        return n,digest,[[new_to_all[i],*site] for i,*site in hits]
    p.scan_nav_blob=incremental
    p.nav_scan_cache={}
    p.scan_nav_archive(repo,head,current,words,pat,keep)
    cache=p.nav_scan_cache
    for oid in sorted({v[1] for v in current.values()}-cache.keys()):
        cache[oid]=p.direct_nav_blob(repo,oid,words,pat,keep)
    oldhits={}
    for _,_,b,_ in data:
        for path,mode,oid,size,digest,md,hits in b["references"]:
            if current.get(path)!=(mode,oid) or oid in changed: continue
            for i,*site in hits:
                if i%5>=3: continue
                target=b["candidates"][i//5][0]
                if target not in by_path: continue
                rec=oldhits.setdefault(path,[digest,[]])
                if digest!=rec[0]: raise ValueError("prior unchanged reference identity mismatch")
                rec[1].append([by_path[target]+i%5,*site])
    offset=0
    for table,base,b,rows in data:
        end=offset+5*len(rows);refs=[]
        for path,(mode,oid) in sorted(current.items()):
            size,digest,hits=cache[oid];before=oldhits.get(path)
            if before: digest=digest or before[0]
            obs=hits+(before[1] if before else [])
            s=sorted(([i-offset,*site] for i,*site in obs if offset<=i<end),key=lambda v:(v[1],v[0]))
            if s: refs.append([path,mode,oid,size,digest,path.lower().endswith((".md",".markdown")),s])
        report={"schema":"complete-current-source-record-references-from-prior-path-and-new-identity-scan-v1",
                "head":head,"actual_cli_pull":{"head":head,"utc":when,"readmes":reads},"tree":p.line(repo,"rev-parse",head+"^{tree}"),
                "run":os.environ["GITHUB_RUN_ID"],"attempt":os.environ["GITHUB_RUN_ATTEMPT"],"original_classification":table,
                "prior_reference_census":base,"prior_head":basehead,"complete_current_tree_scan":True,
                "tracked_blob_paths":len(current),"distinct_verified_blobs":len(cache),"changed_paths_since_previous":changedpaths,
                "new_identity_scope":"New current Git and SHA-256 searched through every verified current distinct blob. The previous exact full-path, relative-path and basename census is reused only for the exact unchanged path/mode/Git. All five literals are searched on any new/modified current blob.",
                "candidate_columns":b["candidate_columns"],"candidates":rows,"reference_columns":b["reference_columns"],"references":refs,
                "hit_columns":b["hit_columns"],"literal_index_rule":b["literal_index_rule"],"literal_set_sha256":p.sha(b"\0".join(words[offset:end]))}
        raw=(json.dumps(report,ensure_ascii=True,separators=(",",":"))+"\n").encode()
        out["reports"].append({"scope":len(rows),"non_md":sum(not r[5] for r in refs),"report":put(raw)})
        offset=end
    out["actual_cli_pull"]={"head":head,"utc":when,"readmes":reads}
raw=(json.dumps(out,separators=(",",":"))+"\n").encode()
meta=put(raw)
print(json.dumps(meta),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as handle:
    for k,v in meta.items(): handle.write(str(k)+"="+str(v)+"\n")
