"""Record the original completed administrative original logs and current reference census and actual current main pull."""
import hashlib,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole UTF8 report must be under 100KB")
    r=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if r["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=r["sha"],sha256=p.sha(raw))
def capture(job,run,control):
    out={"publication_run":run,"publication_job":job,"control":control}
    with tempfile.TemporaryFile() as buf:
        done=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/"+str(job)+"/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=buf,stderr=subprocess.PIPE)
        buf.seek(0,2); n=buf.tell(); buf.seek(0)
        if done.returncode:
            out["capture_error"]={"returncode":done.returncode,"text":done.stderr.decode("utf-8",errors="replace")[:480]}
        else:
            h=hashlib.sha256(); gid=hashlib.sha1(("blob "+str(n)+"\0").encode())
            commits=[];readouts=[];errors=[]
            for raw in buf:
                h.update(raw);gid.update(raw)
                line=raw.decode("utf8",errors="replace").rstrip("\r\n")
                offset=line.find("{")
                try: obj=json.loads(line[offset:]) if offset!=-1 else {}
                except (ValueError,TypeError): obj={}
                event=obj.get("event") if isinstance(obj,dict) else None
                if event=="published":
                    commits.append({k:obj[k] for k in ("item","source","parent","attempt","pull_utc","topic_before","topic_after")})
                if event=="complete_original_tables_actual_restoration_receipt":
                    readouts.append({k:obj[k] for k in ("schema","count","actual_pull_head","complete_original_rows","gross_saved_bytes","all_original_bytes_equal_after_independent_python_restore","restored_identity_rows_sha256","complete_changed_non_markdown_paths")})
                if ("##[error]" in line or "Error:" in line or "Traceback " in line) and len(line)<1400:
                    errors.append(line[:750])
            identity=dict(bytes=n,sha256=h.hexdigest(),git_blob_sha=gid.hexdigest())
            if n<100000:
                buf.seek(0)
                published=put(buf.read())
                if published!=identity: raise ValueError("complete administrative log identity mismatch")
            out.update(whole_original_log=identity,original_blob_returnable=n<100000,
                       published=commits,source_projection_receipts=readouts,errors=errors[-10:])
    return out
groups=[{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-1.json","name":"closed-delivery-whole-scope-1.json","bytes":4806,"sha256":"6c051f5efbd291ee21578983508559ee6d8e85f69662aed693fe6a98b4c3215a","git_blob_sha":"8a6d40c0c6fe85ec61fa54b8c8437fd9902db245"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-2.json","name":"closed-delivery-whole-scope-2.json","bytes":3930,"sha256":"d20851801b5544fbe06cf9bd1a67d1838b08f478fea019e10ec7a49d72fb9ace","git_blob_sha":"49b839b74236d256bba4acd7edc8e48aeb4e22df"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-3.json","name":"closed-delivery-whole-scope-3.json","bytes":3893,"sha256":"b346e6428e86fb53e7bf2cbc008d29cad65ec52252dc0b5f7d22962c7c25f437","git_blob_sha":"7a7cb53a0dea24f3a501d4e6d911eb0722275c23"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-4.json","name":"closed-delivery-whole-scope-4.json","bytes":4561,"sha256":"0530657d72e768a223391df0823f945cfd5ef1c06a8e2f4d8f149e4cdc6684b2","git_blob_sha":"76ba111677fbb5e7772a63b7708f2a8cd2d43f32"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-5.json","name":"closed-delivery-whole-scope-5.json","bytes":4652,"sha256":"5875f0054958f356f1c10628604bad874b74bc54ac5d6615a311e39e84a43ba1","git_blob_sha":"b83a3b5e7af4476f66d26b315c684a89ca4f432e"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-6.json","name":"closed-delivery-whole-scope-6.json","bytes":4776,"sha256":"5b5a1548379d968183984f5dffd779565fbe50da75b4384f4353c51e8473741f","git_blob_sha":"dc979d601a62c4ddec20105438a38f146371d0db"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-delivery-whole-scope-7.json","name":"closed-delivery-whole-scope-7.json","bytes":1559,"sha256":"6f3f4f164c40b04b7e1b5a91278d7b033154cf94a5b5e0598e3a9736017447f1","git_blob_sha":"42563d2fc8b8bd6e34113c478caa5eb4d5017492"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-1.json","name":"closed-source-rules-whole-scope-1.json","bytes":3733,"sha256":"7163568c99f67d5cbb402265a48ac62906c8f8f262c4aa0040520a4609aebf95","git_blob_sha":"9c3736446ac184495cc5e1bfe6598fbe963dc050"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-2.json","name":"closed-source-rules-whole-scope-2.json","bytes":3618,"sha256":"1df53cefd378a25d0f880c5d03460acc043435964fbd6848f648688ff97bb212","git_blob_sha":"74715abb50c6767d2d8d069867415a682120bc03"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-3.json","name":"closed-source-rules-whole-scope-3.json","bytes":3227,"sha256":"a7e466de8753b0873e9844926d187554e187cf37ee8a938930c3c8a3c412bf14","git_blob_sha":"0be3ea0ae11a8a31523f253d5fac67fd0ce3aa42"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-4.json","name":"closed-source-rules-whole-scope-4.json","bytes":3519,"sha256":"5b0c10cce1ce54ce43b39d0afb9e489b04b0826be624faf55eb04289ff5803ab","git_blob_sha":"75052fad7006721de50397f44f8dc59941abbf8f"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-5.json","name":"closed-source-rules-whole-scope-5.json","bytes":3529,"sha256":"9d49126010f33725929419546545539431ad4f118b85cf949d223f7fa3ef02da","git_blob_sha":"693739f0db9c9f7e4709f58b241ca38dc97a131f"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-6.json","name":"closed-source-rules-whole-scope-6.json","bytes":3704,"sha256":"58cc6e5648f531262f63f04e8a1cb33f6538a7517a26fe56a071b8cd73c20a7f","git_blob_sha":"8202610d236b951b56c38fb5ad21a04f2b28376e"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-7.json","name":"closed-source-rules-whole-scope-7.json","bytes":3687,"sha256":"ec57888d09aefdeb4449ee5377ecbc16831c46382377bae9b830408feeebc437","git_blob_sha":"5ca42bc78b382ef75f57636ac4a04efd2c839c06"},{"role":"immutable current whole-file identity for reference audit","path":"control-only/closed-source-rules-whole-scope-8.json","name":"closed-source-rules-whole-scope-8.json","bytes":1729,"sha256":"75c1bb047f711b015606426ca17328b03a8adc96e54a4c5ccb7767f1b5fdba7a","git_blob_sha":"6a6af5460d75062cc2cd4cf37a45ae515b3df7b4"}]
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
out["publication_logs"]=[capture(141632675443,46353667909,"02be947c668348156298ad5a4868844c1a8f9239"),capture(141635831305,46354656911,"05ee1f7704df89ac48002afe4acc981700d79d6f")]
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
