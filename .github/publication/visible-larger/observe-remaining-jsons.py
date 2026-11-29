"""Read-only remaining-note census and complete whole-tree literal audit."""
import collections,json,os,subprocess,tempfile
from pathlib import Path,PurePosixPath
import publish as p
def put(raw):
    if not 0<len(raw)<100000: raise ValueError("whole text must fit small API bound")
    obj=p.api("git/blobs",post={"content":raw.decode("utf8"),"encoding":"utf-8"})
    if obj["sha"]!=p.gitsha(raw): raise ValueError("whole Git identity")
    return dict(bytes=len(raw),git_blob_sha=obj["sha"],sha256=p.sha(raw))
receipt={"schema":"remaining-current-json-whitespace-full-reference-census-v2","scope":"Read-only whole local Git objects. No existing state changed, no scientific process cancelled or budget changed."}
receipt["publication56_original_log"]={}
q=subprocess.run(["gh","api","--allow-escape-sequences","repos/"+p.REPO+"/actions/jobs/141528781753/logs"],env=dict(os.environ,GH_TOKEN=p.api_token),stdout=subprocess.PIPE,stderr=subprocess.PIPE)
if q.returncode==0:
    log=q.stdout
    receipt["publication56_original_log"]={"bytes":len(log),"sha256":p.sha(log)}
    if len(log)<100000:
        log.decode("utf8")
        receipt["publication56_original_log"].update(put(log))
    else:
        receipt["publication56_original_log"]["body_not_uploaded"]="Whole original exceeds 100KB; kept local."
else:
    receipt["publication56_original_log"]={"returncode":q.returncode,"diagnostic":q.stderr.decode("utf8",errors="replace")}
if os.environ.get("CENSUS_LOG_ONLY")=="1":
    raw=(json.dumps(receipt,ensure_ascii=True,separators=(",",":"))+"\n").encode()
    meta=put(raw)
    with open(os.environ["GITHUB_OUTPUT"],"a") as out:
        for key,value in meta.items(): out.write(str(key)+"="+str(value)+"\n")
    print(json.dumps(meta),flush=True)
    raise SystemExit(0)
old_desc={"path":p.TOPIC+"notes/2026-11-29-whitespace-zero-reference-full.json","bytes":32147,"git_blob_sha":"c39add01ff6f27a7483c95a988e99cbd7aae3bfa","sha256":"4e0e1ec04e3520186ca530f9f440ac95a2bb0924d5bca11a3ae6b7556d0bc2b9"}
old=json.loads(p.source(old_desc))
excluded={c["path"] for c in old["candidate_rows"]}
with tempfile.TemporaryDirectory(dir=os.environ["RUNNER_TEMP"]) as tmp:
    repo=Path(tmp)/"main"
    p.call(tmp,"clone","--filter=blob:none","--single-branch","--branch","main","--depth=8","--no-checkout","https://github.com/"+p.REPO+".git",str(repo))
    p.call(repo,"sparse-checkout","init","--no-cone")
    p.call(repo,"sparse-checkout","set","--no-cone","--stdin",data=("/README.md\n/"+p.TOPIC+"README.md\n/"+p.TOPIC+"notes/\n").encode())
    p.call(repo,"checkout","main")
    head,when,reads=p.pull(repo)
    receipt["actual_cli_pull"]={"head":head,"utc":when,"readmes":reads}
    tracked,links=p.nav_tree(repo,head)
    if links: raise ValueError("whole tree gitlinks unsupported")
    basename_counts=collections.Counter(PurePosixPath(path).name for path in tracked)
    paths={path:oid for path,(mode,oid) in tracked.items() if mode=="100644" and path.startswith(p.TOPIC+"notes/") and path.endswith(".json")}
    ids=sorted(set(paths.values()))
    packed=p.call(repo,"cat-file","--batch",data=("".join(x+"\n" for x in ids)).encode()).stdout
    at=0; values={}
    for oid in ids:
        end=packed.index(b"\n",at)
        h=packed[at:end].decode().split()
        if len(h)!=3 or h[:2]!=[oid,"blob"]: raise ValueError("whole batch header")
        size=int(h[2]);raw=packed[end+1:end+1+size];at=end+1+size
        if packed[at:at+1]!=b"\n" or p.gitsha(raw)!=oid: raise ValueError("whole JSON bytes")
        at+=1
        if not 0<size<5000000: continue
        try: after=p.json_tokens_unchanged(raw)
        except (ValueError,UnicodeError): continue
        if size-len(after)<250: continue
        values[oid]={"git_blob_sha":oid,"sha256":p.sha(raw),"bytes":size,"formatted_git_blob":p.gitsha(after),"formatted_sha256":p.sha(after),"formatted_bytes":len(after),"whitespace_bytes":size-len(after)}
    if at!=len(packed): raise ValueError("extra batch bytes")
    del packed
    candidates=[]
    for path,oid in paths.items():
        if oid not in values or path in excluded or basename_counts[PurePosixPath(path).name]!=1: continue
        if p.re.search(r"(?:^|[/_-])(?:run(?:36|46|48|49)|r48)(?:[/_.-]|$)",path,p.re.I): continue
        candidates.append(dict(path=path,**values[oid]))
    candidates.sort(key=lambda x:(-x["whitespace_bytes"],x["path"]))
    receipt["whole_note_inventory"]={"paths":len(paths),"whole_blobs":len(ids),"positive_unique_remaining_paths":len(candidates),"potential_remaining_whitespace":sum(c["whitespace_bytes"] for c in candidates),"excluded_prior_whole_audit":old_desc,"minimum_saving":250,"scope":"All current note JSONs read completely in the runner. Protected groups, duplicate basenames, and all 54 previously audited candidates excluded. Every remaining eligible-size record receives a complete all-current-repository reference scan."}
    if not candidates: raise ValueError("no remaining positive formatting candidates")
    words=[]
    for c in candidates:
        words.extend(w.encode("ascii") for w in (c["path"],c["path"][len(p.TOPIC):],PurePosixPath(c["path"]).name,c["git_blob_sha"],c["sha256"]))
    pattern=p.exact_literal_trie_pattern(words);retain=max(map(len,words))-1
    p.nav_scan_cache={}
    p.scan_nav_archive(repo,head,tracked,words,pattern,retain)
    cache=p.nav_scan_cache
    for oid in sorted({oid for _,oid in tracked.values()}-cache.keys()):
        cache[oid]=p.direct_nav_blob(repo,oid,words,pattern,retain)
    known=old["sole_known_nonconsumer"]
    if tracked.get(known["path"])!=("100644",known["git_blob_sha"]): raise ValueError("sole read-only inventory changed")
    nonmd=[set() for c in candidates];md=[set() for c in candidates];refs=[]
    for path,(mode,oid) in tracked.items():
        size,digest,hits=cache[oid]
        if not hits: continue
        matches=sorted({h[0]//5 for h in hits})
        ismd=path.lower().endswith((".md",".markdown"))
        exemption=path==known["path"] and oid==known["git_blob_sha"] and digest==known["sha256"]
        refs.append([path,mode,oid,size,digest,ismd,exemption,matches,len(hits)])
        if exemption: continue
        dest=md if ismd else nonmd
        for i in matches: dest[i].add(path)
    eligible=[dict(c,non_markdown_reference_files=0,markdown_reference_files=len(md[i])) for i,c in enumerate(candidates) if not nonmd[i]]
    receipt.update(head=head,tree=p.line(repo,"rev-parse",head+"^{tree}"),actual_pull_utc=when,run=os.environ["GITHUB_RUN_ID"],attempt=os.environ["GITHUB_RUN_ATTEMPT"],complete_current_tree_scan=True,tracked_blob_paths=len(tracked),distinct_verified_blobs=len(cache),candidate_count=len(candidates),candidate_whitespace_bytes=sum(c["whitespace_bytes"] for c in candidates),all_candidate_identity_rows_sha256=p.sha((json.dumps(candidates,separators=(",",":"))+"\n").encode()),literal_set_sha256=p.sha(b"\0".join(words)),all_reference_aggregation_sha256=p.sha((json.dumps(refs,separators=(",",":"))+"\n").encode()),sole_known_nonconsumer=known,eligible_count=len(eligible),eligible_whitespace_bytes=sum(c["whitespace_bytes"] for c in eligible),selected_columns=["path","old_git_blob","old_sha256","old_bytes","new_bytes","new_sha256","new_git_blob","markdown_reference_files"],selected_rows=[],selected_scope="Complete selected identities by decreasing exact whitespace saving and path. A whole selected administrative table is limited to 84000 bytes; no raw state excerpt or partial scientific source is returned. Every unselected file stays unchanged.",candidate_reference_count_histogram=dict(collections.Counter(str(len(x)) for x in nonmd)))
    for c in eligible:
        row=[c["path"],c["git_blob_sha"],c["sha256"],c["bytes"],c["formatted_bytes"],c["formatted_sha256"],c["formatted_git_blob"],c["markdown_reference_files"]]
        receipt["selected_rows"].append(row)
        if len(json.dumps(receipt,ensure_ascii=True,separators=(",",":")).encode())>84000:
            receipt["selected_rows"].pop()
            break
    receipt["selected_count"]=len(receipt["selected_rows"])
    receipt["selected_whitespace_bytes"]=sum(c[3]-c[4] for c in receipt["selected_rows"])
raw=(json.dumps(receipt,ensure_ascii=True,separators=(",",":"))+"\n").encode("ascii")
if len(raw)>=90000: raise ValueError("whole necessary census exceeds 90KB")
meta=put(raw)
print(json.dumps({"event":"whole_remaining_census",**meta},sort_keys=True),flush=True)
with open(os.environ["GITHUB_OUTPUT"],"a") as out:
    for key,value in meta.items(): out.write(str(key)+"="+str(value)+"\n")
