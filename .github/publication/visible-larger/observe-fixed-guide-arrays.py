"""Audit current consumers of six completed measurements and seventy historical source-role receipts."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
declarations = [{"path":"control-only/six-completed-125-132-source-identified-measurement-receipts-audit-candidates.json","bytes":4364,"git_blob_sha":"7ad6a08e8d6c282e4fc9a2a8b0c351df4aa702d2","sha256":"23a78393de43c9f92b63f3cd84ad0670b2365f1b58b28b21400e05d6f7b0bf89"},{"path":"control-only/current26-completed-primary-source-role-records-v4-readonly.json","bytes":11630,"git_blob_sha":"d77319fb03b6889f4038011f56684fc70c394aa6","sha256":"26eee4f92cd40261c6f8ac327cf990b7d9dffe91268e961eb883244b5c8e4e4a"},{"path":"control-only/other-completed-primary-source-role-records-post-publication64-v4-readonly.json","bytes":7916,"git_blob_sha":"634663dae882ad5cd224f0a40d41e23f46e5d174","sha256":"8572403447cdbcd63019ebb313a5c62295f08cf2e2c79d50ec10122e3b9b150e"},{"path":"control-only/early-completed-primary-source-role-records-v4-readonly.json","bytes":12006,"git_blob_sha":"dcdab3f3a91b3d6e9b73b80638f9ca2bfcfee24d","sha256":"1457c6e623c725b03bc25b9f6929ae7d8293816e2d2574c0472a9555a5d244fc"}]
def parts(pointer):
    if not pointer.startswith("/"):
        raise ValueError("explicit pointer absent")
    return [v.replace("~1", "/").replace("~0", "~") for v in pointer[1:].split("/")]

def normalized(table, measurements):
    for r in table["rows"]:
        if measurements:
            yield r[:6] + [[parts(pointer) for pointer in r[6]], r[7]]
        else:
            if not r[5] or any(job[1] != "completed" for job in r[5]):
                raise ValueError("source-role observation has no final official jobs")
            yield r[:5] + [r[6], [parts(member[0]) for member in r[7]], sum(member[1] for member in r[7])]

groups = []
for i,(label,n,gain) in enumerate([
    ("six-run125-and-run132-ended-measurement-receipts", 6, 112233),
    ("twentysix-current-representations-original-source-role-identities", 26, 41299),
    ("sixteen-post-publication64-original-source-role-identities", 16, 25120),
    ("twentyeight-early-ended-original-source-role-identities", 28, 42188),
]):
    original = declarations[i]
    table = json.loads(p.source(original))
    rows = list(normalized(table, i == 0))
    if len(rows) != n or table["gross"] != gain:
        raise ValueError("declared candidate census differs for "+label)
    groups.append((label, original, rows))
targets = [r for _,_,rows in groups for r in rows]
if len({r[0] for r in targets}) != 76:
    raise ValueError("overlapping original primary receipts")
index={"schema":"four-complete-ended-scientific-result-and-role-reference-censuses-v1","scope":"Four independent complete current main reference censuses. Counts refer to original table members. The first group selects measurement receipts; the other three select declared and frozen source identity outputs.","reports":[]}
for label,job in [("publication63",141579849948),("publication64",141586547133)]:
    q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if q.returncode==0:
        index[label+"_original_log"]={"bytes":len(q.stdout),"sha256":p.sha(q.stdout)}
        if 0 < len(q.stdout) < 100000:
            index[label+"_original_log"].update(put(q.stdout))
    else: index[label+"_original_log"]={"returncode":q.returncode,"diagnostic":q.stderr.decode("utf8",errors="replace")}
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
    for r in targets:
        size,digest,hits=cache[r[2]]
        if digest is None:
            size,digest,hits=p.direct_nav_blob(repo,r[2],words,pattern,retain,keep_digest=True)
            cache[r[2]]=(size,digest,hits)
        if size!=r[1] or digest!=r[3]:
            raise ValueError("original byte count or whole SHA256 changed: "+r[0])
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
