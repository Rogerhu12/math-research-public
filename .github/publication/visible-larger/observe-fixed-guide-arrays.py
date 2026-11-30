"""Read three complete independent scopes of historical scientific measurements."""
import json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
first={"path":"control-only/37-complete-historical-primaries-original-measurement-members-read-only.json","bytes":24103,"git_blob_sha":"bf5cc1de32e64fa98d946fbc879f5f7f7a05cd1b","sha256":"9f18d20f1b893503184cc0d150e7788ce67560744986ea1f1b702118a3af039b"}
second={"path":"control-only/supplementary-53-ended-primaries-measured-member-candidates.json","bytes":28439,"git_blob_sha":"2c238a368d9395a2101ac2948405d32ba30f0264","sha256":"cd4138c7635bcf6b843a36d3a32e434f15957b852cb93a5df9c94d1b54bd60b2"}
third={"path":"control-only/four-keyed-original-measurement-candidates.json","bytes":3319,"git_blob_sha":"718e1aa63af14832ff6004a303bea30153eb71db","sha256":"bfae41c552a9c0e0f83670862205f525de5063ecd3169d1ecdbbf28d9a082d83"}
a=json.loads(p.source(first));b=json.loads(p.source(second));c=json.loads(p.source(third))
def parts(pointer):
    if not pointer.startswith("/"): raise ValueError("explicit pointer absent")
    return [v.replace("~1","/").replace("~0","~") for v in pointer[1:].split("/")]
def normalize(table):
    return [r[:5]+[r[6],[parts(v[0]) for v in r[8]],sum(v[1] for v in r[8])] for r in table["rows"] if r[9]>0]
g26=normalize(a);g15=normalize(b)
old={r[0]:r for r in a["rows"]}
g4=[]
for r in c["rows"]:
    q=old[r[0]]
    if r[:4]!=q[:4] or q[9]!=0: raise ValueError("independent keyed original identity")
    g4.append(r[:4]+[q[4],q[6],[parts(v[0]) for v in r[4]],sum(v[1] for v in r[4])])
if len(g26)!=26 or sum(r[9] for r in a["rows"])!=379833: raise ValueError("first original measurement census differs")
if len(g15)!=15 or sum(r[9] for r in b["rows"])!=73039: raise ValueError("second original measurement census differs")
if len(g4)!=4 or sum(r[5] for r in c["rows"])!=92616: raise ValueError("keyed original census differs")
groups=[("twentysix-original-ended-primary-measurement-arrays",first,g26),("fifteen-further-original-ended-primary-measurement-arrays",second,g15),("four-original-ended-primary-keyed-measurements",third,g4)]
targets=g26+g15+g4
if len({r[0] for r in targets})!=45: raise ValueError("overlapping original primaries")
index={"schema":"three-complete-ended-original-primary-measurement-reference-censuses-v1","scope":"Three separate complete measurement-scope censuses, read only. Complete_rows counts original named-array elements or named-object members and never independent physical phases or new scientific budget. Every original data byte, input, source, parent, coefficient and terminal state remains unchanged.","reports":[]}
for label,job in [("publication61",141568140662),("publication62",141576182492)]:
    q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if q.returncode==0:
        index[label+"_original_log"]={"bytes":len(q.stdout),"sha256":p.sha(q.stdout)}
        if len(q.stdout)<100000: index[label+"_original_log"].update(put(q.stdout))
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
