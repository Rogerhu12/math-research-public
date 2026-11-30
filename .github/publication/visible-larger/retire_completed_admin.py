"""Remove only finished, reproducible administrative outputs listed by exact identity."""
import json,re
from pathlib import PurePosixPath

ORIGINAL_CLASSIFICATION="e67813b124a9bdbfc1e5368fb6cc3646c7e4cf30"

def prepare(item,p):
    spec=item.get("retire_completed_administrative_outputs")
    if spec is None: return
    if spec["classification"]["git_blob_sha"]!=ORIGINAL_CLASSIFICATION:
        raise ValueError("This operation only covers the named completed administrative cohort")
    proof=json.loads(p.source(spec["classification"]))
    table=json.loads(p.source(spec["reproduction_map"]))
    if (proof["removable_bytes"]!=662918 or len(proof["removable"])!=51
        or len(proof["excluded"])!=18 or proof["excluded_bytes"]!=138280
        or table["schema"]!="completed-administrative-output-retirement-reproduction-map-v1"
        or table["fixed_read_main"]!=proof["evidence"]["actual_pull"]["head"]
        or table["strict_counts"]!={"removable":51,"old_bytes":662918,"held":18,"held_bytes":138280}):
        raise ValueError("Complete administrative scope differs")
    rows=proof["removable"]
    named={}
    for row in rows:
        path,size,oid,digest=row[:4]
        p.path_ok(path)
        if (not re.fullmatch(re.escape(p.TOPIC)+r"notes/2026-11-(?:29|30)-[a-z0-9-]+\.json",path)
            or re.search(r"(?:^|[/_-])(?:run(?:36|46|48|49)|r48)(?:[/_.-]|$)",path,re.I)
            or not 0<size<100000 or not re.fullmatch(r"[0-9a-f]{40}",oid)
            or not re.fullmatch(r"[0-9a-f]{64}",digest) or path in named):
            raise ValueError("Not an authorized ordinary administrative output")
        if row[6][2] not in proof["recipes"]:
            raise ValueError("No complete fixed reproduction method")
        q=next((r for r in table["rows"] if table["paths_prefix"]+r[0]==path),None)
        if q is None or q[1:5]!=row[1:5] or q[5:7]!=row[5] or q[7:14]!=row[6][:7]:
            raise ValueError("Published reproduction parameters differ")
        named[path]=(size,oid,digest)
    if len(table["rows"])!=len(named) or set(named)&{r[0] for r in proof["excluded"]}:
        raise ValueError("Retired and retained operations overlap")
    if sum(r[0] for r in named.values())!=662918:
        raise ValueError("Exact old administrative byte total differs")
    item["_retired_admin_names"]=list(named)
    item["_retired_admin_rows"]=named
    item["_retired_admin_evidence"]=proof

def check(repo,item,head,when,p):
    spec=item.get("retire_completed_administrative_outputs")
    if spec is None: return {}
    proof=item["_retired_admin_evidence"]
    named=item["_retired_admin_rows"]
    baseline=proof["evidence"]["actual_pull"]["head"]
    if p.call(repo,"merge-base","--is-ancestor",baseline,head,safe=False).returncode:
        # The publisher starts with a shallow partial clone. Fetching a baseline
        # object alone does not reconnect the shallow boundary above that object.
        # Extend actual main commit ancestry; keep blob filtering and the same
        # final is-ancestor condition and all current-reference checks below.
        depth=64
        while p.line(repo,"rev-parse","--is-shallow-repository")=="true":
            p.call(repo,"fetch","--filter=blob:none","--deepen="+str(depth),
                   "origin","refs/heads/main")
            if not p.call(repo,"merge-base","--is-ancestor",baseline,head,safe=False).returncode:
                break
            depth*=2
        if p.call(repo,"merge-base","--is-ancestor",baseline,head,safe=False).returncode:
            raise ValueError("The complete read-only administrative census is not an ancestor")
    old,links=p.nav_tree(repo,baseline)
    current,newlinks=p.nav_tree(repo,head)
    if links or newlinks: raise ValueError("Unexpected Git link in the actual tracked scope")
    for path,(size,oid,digest) in named.items():
        if old.get(path)!=("100644",oid) or current.get(path)!=("100644",oid):
            raise ValueError("Current retired output differs: "+path)
        data=p.safe_destination(repo,path).read_bytes()
        if len(data)!=size or p.gitsha(data)!=oid or p.sha(data)!=digest:
            raise ValueError("Current retired complete bytes differ: "+path)
    # All baseline references were read and classified as historical administrative
    # citations. Examine only new or changed non-Markdown whole files.
    words=[]
    for path,(_,oid,digest) in named.items():
        words.extend(q.encode("ascii") for q in (path,path[len(p.TOPIC):],PurePosixPath(path).name,oid,digest))
    pattern=p.exact_literal_trie_pattern(words)
    retain=max(map(len,words))-1
    scanned={}
    checked=[]
    for path,(mode,oid) in sorted(current.items()):
        if old.get(path)==(mode,oid) or path.lower().endswith((".md",".markdown")):
            continue
        if oid not in scanned:
            scanned[oid]=p.direct_nav_blob(repo,oid,words,pattern,retain)
        size,digest,hits=scanned[oid]
        if hits: raise ValueError("A new current non-Markdown reference needs interpretation: "+path)
        checked.append([path,mode,oid,size,digest])
    # Retain every original scientific record and every named excluded parameter.
    for row in proof["excluded"]:
        path,size,oid,digest=row[:4]
        if current.get(path)!=("100644",oid):
            raise ValueError("A retained original changed before this operation: "+path)
    p.emit("completed_administrative_outputs_retired",
           original_count=51,original_bytes=662918,excluded_count=18,excluded_bytes=138280,
           actual_pull_head=head,actual_pull_utc=when,complete_read_only_baseline=baseline,
           original_census_run=proof["evidence"]["run"],
           reproduction_map=spec["reproduction_map"],
           new_complete_non_markdown_blobs=len(scanned),
           new_reference_rows_sha256=p.sha((json.dumps(checked,separators=(",",":"))+"\n").encode()),
           scope="Only completed administrative output copies. All scientific inputs, outputs, coefficients, prior rejected data, sources, parameters and original terminal states remain at their original paths.")
    return named
