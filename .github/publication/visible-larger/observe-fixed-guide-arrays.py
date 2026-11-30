"""Audit current references to historical administrative reports in four independently complete scopes."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
declarations = [{"path":"control-only/audit-current-administrative-output-group-1.json","bytes":6913,"git_blob_sha":"39a27252a12dd163182bd758d8e81c4e0cd78f24","sha256":"cfd8f31a1cda4a365a1fe0ed261d651a06011f3489d3ecfe75ed2b85b8d07b1b"},{"path":"control-only/audit-current-administrative-output-group-2.json","bytes":7697,"git_blob_sha":"9bc2f0522a25205c764cbe227bb07785bc094a22","sha256":"402d7559e1fe79f4f3a89fec295f8cde97ca2c18c3730fa3f68c5185bc714b08"},{"path":"control-only/audit-current-administrative-output-group-3.json","bytes":8815,"git_blob_sha":"d8f93437de4e8812b1a2e7fdf47af1d73fc9da88","sha256":"d383d2b8d6d78972ee26442910d28474f917fb68b8be91eb874b8910b545b785"},{"path":"control-only/audit-current-administrative-output-group-4.json","bytes":4829,"git_blob_sha":"074a65813a310f441058042bc6c322e1406fe3ef","sha256":"40f0360df666306fb022141a3503d901744129b260fa8505a4ecf81819cafb44"}]
groups = []
for i, (label, count, total) in enumerate([
    ("complete-current-reference-and-census-outputs",16,305037),
    ("complete-applied-guards-and-restoration-receipts",19,238448),
    ("complete-historical-format-and-identity-copies",22,244225),
    ("complete-other-runtime-bindings-and-diagnostics",12,13488),
]):
    original = declarations[i]
    table = json.loads(p.source(original))
    rows = table["rows"]
    if table["scope"] != label or len(rows) != count or sum(r[1] for r in rows) != total:
        raise ValueError("complete administrative occurrence census differs for "+label)
    if any(len(r)!=9 or not r[0].startswith(p.TOPIC+"notes/") or r[1]>=100000 for r in rows):
        raise ValueError("administrative occurrence and identity columns")
    groups.append((label, original, rows))
targets = [r for _,_,rows in groups for r in rows]
if len({r[0] for r in targets})!=69:
    raise ValueError("overlapping administrative records")
index={"schema":"four-complete-current-administrative-output-reference-censuses-v1","scope":"Read-only full current main tree reference observations for 69 administrative output paths. A historical run field on a candidate is preserved without assuming it is the generating administrative job. No original data, operational input, producer or science changes.","reports":[]}
for label,job in [("publication65",141590492702)]:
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
        report=dict(schema="complete-administrative-output-whole-current-reference-audit-v1",scope=name,
            actual_cli_pull=dict(head=head,utc=when,readmes=reads),head=head,tree=p.line(repo,"rev-parse",head+"^{tree}"),
            run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],complete_current_tree_scan=True,
            tracked_blob_paths=len(current),distinct_verified_blobs=len(cache),original_classification=original,
            candidate_columns=["path","bytes","git","sha256","publication_run_if_identified","publication_control_or_original_commit","known_main_creation_commit","original_schema","recorded_run_field_if_present"],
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
