"""Install a fully reversible column layout for a fixed set of old scientific tables."""
import json
from pathlib import PurePosixPath

def install_guide_rows(repo,item,head,when,p):
    spec=item.get("guide_row_columns")
    if spec is None:
        return {}
    table=json.loads(p.source(spec["table"]))
    rawrows=table.get("rows",table.get("reports"))
    if not isinstance(rawrows,list) or any(len(r) not in (9,10) for r in rawrows):
        raise ValueError("unsupported complete identity table")
    rows=[r if len(r)==10 else r[:8]+[None,r[8]] for r in rawrows]
    if len(rows)!=spec["expected_count"] or sum(r[1]-r[4] for r in rows)!=spec["expected_gross_bytes"]:
        raise ValueError("complete original and columnar table group differs")
    if len({r[0] for r in rows})!=len(rows):
        raise ValueError("duplicate original table")
    receipt=p.path_ok(spec["receipt_path"])
    if not receipt.startswith(p.TOPIC+"notes/") or p.file_at(repo,head,receipt) is not None:
        raise ValueError("new actual restoration receipt differs")
    baseline=json.loads(p.source(spec["baseline"]))
    if not baseline.get("complete_current_tree_scan") or baseline["head"]!=spec["expected_baseline_head"]:
        raise ValueError("complete reference baseline differs")
    candidates=baseline["candidates"]
    positions={r[0]:i for i,r in enumerate(candidates)}
    for r in rows:
        b=candidates[positions[r[0]]]
        if [r[0],r[1],r[2],r[3]]!=b[:4] or r[9]!=r[3]:
            raise ValueError("original full identities differ")
        if not 0<r[4]<r[1]<100000:
            raise ValueError("only the completely read small original tables may be recoded")
        if p.re.search(r"(?:^|[/_-])(?:run(?:36|46|48|49)|r48)(?:[/_.-]|$)",r[0],p.re.I):
            raise ValueError("protected state is not eligible")
    wanted={positions[r[0]] for r in rows}
    actual_nonmd={}
    for path,mode,oid,size,digest,ismd,hits in baseline["references"]:
        if not ismd and any(h[0]//5 in wanted for h in hits):
            actual_nonmd[path]=(mode,oid,size,digest)
    allowed={r["path"]:("100644",r["git_blob_sha"],r["bytes"],r["sha256"]) for r in spec["reviewed_historical_metadata"]}
    if actual_nonmd!=allowed:
        raise ValueError("the complete historical reference body set differs")
    p.four_history_commit(repo,baseline["head"])
    old,oldlinks=p.nav_tree(repo,baseline["head"])
    current,links=p.nav_tree(repo,head)
    if oldlinks or links or len(old)!=baseline["tracked_blob_paths"]:
        raise ValueError("complete tracked tree differs")
    for path,(_,oid,_,_) in allowed.items():
        if current.get(path)!=("100644",oid):
            raise ValueError("a reviewed historical index or record changed")
    words=[]
    for r in rows:
        words.extend(w.encode("ascii") for w in (r[0],r[0][len(p.TOPIC):],PurePosixPath(r[0]).name,r[2],r[3]))
    pattern=p.exact_literal_trie_pattern(words);retain=max(map(len,words))-1
    scanned={};changed=[]
    for path,(mode,oid) in current.items():
        if path.lower().endswith((".md",".markdown")) or old.get(path)==(mode,oid):
            continue
        # This exact complete read-only reference conclusion may have been installed
        # by the preceding independent group. It is not a scientific byte consumer.
        if path==spec["baseline"]["path"] and mode=="100644" and oid==spec["baseline"]["git_blob_sha"]:
            continue
        if oid not in scanned:
            scanned[oid]=p.direct_nav_blob(repo,oid,words,pattern,retain)
        changed.append([path,mode,oid,scanned[oid][0]])
        if scanned[oid][2]:
            raise ValueError("new current non-Markdown reference requires review: "+path)
    decoder=spec["decoder"]
    namespace={"__name__":"exact_guide_row_restore"}
    exec(compile(p.source(decoder),decoder["path"],"exec"),namespace)
    if not callable(namespace.get("restore")):
        raise ValueError("complete independent restoring function absent")
    files={f["path"]:f for f in item.get("files",[])}
    restored=[]
    for r in rows:
        path,oldsize,oldgit,oldsha,newsize,newgit,newsha,phases,ncolumns,restoredsha=r
        if p.file_at(repo,head,path)!=oldgit:
            raise ValueError("current whole original changed")
        before=p.safe_destination(repo,path).read_bytes()
        if len(before)!=oldsize or p.gitsha(before)!=oldgit or p.sha(before)!=oldsha:
            raise ValueError("actual original whole bytes differ")
        desc=files[path]
        if [desc["bytes"],desc["git_blob_sha"],desc["sha256"],desc["expected_sha"]]!=[newsize,newgit,newsha,oldgit]:
            raise ValueError("whole replacement identity differs")
        after=p.source(desc)
        data=namespace["restore"](after)
        if data!=before or p.sha(data)!=oldsha or p.gitsha(data)!=oldgit or len(data)!=oldsize:
            raise ValueError("independent exact original-byte restoration failed")
        document=json.loads(after)
        encoded=document["rows"]
        if encoded["schema"]!="exact-json-row-columns-v1" or encoded["row_count"]!=phases or (ncolumns is not None and len(encoded["columns"])!=ncolumns):
            raise ValueError("complete row scope differs")
        restored.append([path,oldgit,oldsha,oldsize,newgit,newsha,newsize,phases])
    report=dict(schema="complete-scientific-row-columns-actual-restoration-v1",
        actual_pull_head=head,actual_pull_utc=when,baseline=spec["baseline"],identities=spec["table"],
        decoder=decoder,count=len(restored),original_bytes=sum(r[3] for r in restored),
        columnar_bytes=sum(r[6] for r in restored),complete_original_rows=sum(r[7] for r in restored),
        gross_saved_bytes=spec["expected_gross_bytes"],all_original_bytes_equal_after_independent_python_restore=True,
        restored_identity_rows_sha256=p.sha((json.dumps(restored,separators=(",",":"))+"\n").encode()),
        complete_changed_non_markdown_paths=len(changed),complete_new_blobs_scanned=len(scanned),
        changed_identity_rows_sha256=p.sha((json.dumps(changed,separators=(",",":"))+"\n").encode()),
        reviewed_historical_metadata=spec["reviewed_historical_metadata"],
        scope="Every original scientific scalar token, string, escape, key order, array position and final LF is recoverable byte for byte from the same current file. Historical run indexes keep their original produced-byte identities, verified by the decoder. No result, parameter, state, row, coefficient or scientific source is removed, approximated or relabelled as successful. Protected groups are unchanged.")
    data=(json.dumps(report,separators=(",",":"))+"\n").encode()
    if len(data)>=spec["receipt_max_bytes"]:
        raise ValueError("complete actual restoration receipt exceeds declared limit")
    p.emit("complete_original_tables_restored",count=len(rows),rows=report["complete_original_rows"],gross_saved_bytes=spec["expected_gross_bytes"])
    return {receipt:data}
