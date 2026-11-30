"""Install a fully reversible column layout for a fixed set of old scientific tables."""
import json,re,sys,types
from pathlib import PurePosixPath

def complete_identities(table,baseline):
    columns=table.get("columns")
    raw=table.get("rows",table.get("reports"))
    if not isinstance(columns,list) or len(set(columns))!=len(columns) or not isinstance(raw,list):
        raise ValueError("declared complete identity columns absent")
    first=[("path","repository_path","original_path"),("old_bytes","original_bytes"),
           ("old_git","original_git_blob"),("old_sha256","original_sha256"),
           ("new_bytes","columnar_bytes","represented_bytes"),("new_git","columnar_git_blob","represented_git_blob"),
           ("new_sha256","columnar_sha256","represented_sha256")]
    if len(columns)<9 or any(columns[i] not in names for i,names in enumerate(first)):
        raise ValueError("whole identity field declarations differ")
    def column(*names,optional=False):
        found=[columns.index(n) for n in names if n in columns]
        if len(found)==1: return found[0]
        if not found and optional: return None
        raise ValueError("ambiguous complete identity column")
    restored=column("restored_sha256","independently_restored_original_sha256","independent_restored_original_sha256")
    pointers=column("exact_json_pointers",optional=True)
    originals={r[0]:r for r in baseline["candidates"]}
    fitted=column("fitted_count",optional=True)
    intermediate=column("intermediate_count",optional=True)
    shared=column("shared_exact_scalars",optional=True)
    named=fitted is not None or intermediate is not None
    if named and (fitted is None or intermediate is None or shared is None):
        raise ValueError("complete named member identities absent")
    nrow=None if named or pointers is not None else column("row_count","rows","original_phases")
    if named and pointers is not None:
        raise ValueError("named-v2 and recursive-v3 scopes must be distinct")
    ncol=column("distinct_materialized_columns",optional=True)
    rows=[];scopes={};pools={}
    for r in raw:
        if not isinstance(r,list) or len(r)!=len(columns):
            raise ValueError("complete identity row length differs")
        if pointers is not None:
            scope=r[pointers]
            original=originals.get(r[0])
            if not isinstance(scope,list) or not scope or len(set(scope))!=len(scope) or original is None:
                raise ValueError("complete recursive named member identities absent")
            declared=["/" + "/".join(str(k).replace("~","~0").replace("/","~1") for k in v) for v in original[6]]
            if len(declared)!=len(scope) or set(declared)!=set(scope):
                raise ValueError("explicit original member pointers differ")
            if any(not isinstance(v,str) or not v.startswith("/") or re.search(r"~(?![01])",v) for v in scope):
                raise ValueError("invalid original JSON pointer")
            count=original[7]
            if type(count) is not int or count<=0:
                raise ValueError("complete original recursive row count absent")
        else:
            scope={"fitted":r[fitted],"intermediate":r[intermediate]} if named else {"rows":r[nrow]}
            if any(type(n) is not int or n<0 for n in scope.values()) or not sum(scope.values()):
                raise ValueError("complete original member counts differ")
            count=sum(scope.values())
        rows.append(r[:7]+[count,None if ncol is None else r[ncol],r[restored]])
        scopes[r[0]]=scope
        if named:
            if type(r[shared]) is not int or r[shared]<0:
                raise ValueError("exact scalar pool identity differs")
            pools[r[0]]=r[shared]
    return rows,scopes,pools

def json_pointer(document,pointer):
    current=document
    for part in pointer[1:].split("/"):
        key=part.replace("~1","/").replace("~0","~")
        if isinstance(current,dict):
            current=current[key]
        elif type(current) is list and re.fullmatch(r"0|[1-9][0-9]*",key):
            current=current[int(key)]
        else:
            raise ValueError("original JSON pointer does not select a member")
    return current

def restoring_namespace(repo,head,spec,p):
    saved={};missing=object()
    projection=spec.get("member_kind")=="completed-original-request-projection"
    names=("restore_guide_rows","restore_recursive_result_tables")
    if projection:
        names=names+("encode_recursive_result_tables","restore_keyed_measurement_tables","encode_keyed_measurement_tables")
        required=("886e91dbe9fbebe91917d873e13d420facdd2562","ffc0c31dc4b6c611314d5c0f4b0bce7c1cdaf5ba",
                  "86a2a457cbedb2de1aa898f367b51a58fb8ead36","571b67e7792c8831368fc5b7bcbfb95497929750",
                  "18636b7d5f3424edcab3af4efca5f7c9c8897a38")
        dependencies=spec.get("decoder_dependencies",[])
        if ([(d["path"],d["git_blob_sha"]) for d in dependencies]!=
                [(p.TOPIC+"scripts/"+name+".py",oid) for name,oid in zip(names,required)] or
                spec["decoder"]["git_blob_sha"]!="8af97c24e0c6b6bab3f85cb470d1e8b6e6c8d14a"):
            raise ValueError("original-request projection decoder or ordered base modules differ")
    fixed_metadata = spec.get("member_kind") in {"completed-delivery-repeated-input-members", "ended-source-and-ordered-rule-pulls"}
    if fixed_metadata:
        expected = [(p.TOPIC+"scripts/restore_guide_rows.py","886e91dbe9fbebe91917d873e13d420facdd2562")]
        supplied = [(d["path"],d["git_blob_sha"]) for d in spec.get("decoder_dependencies",[])]
        if supplied != expected or spec["decoder"]["git_blob_sha"] != "91bf423b37b027a6c49d9222eaeb69c09efdbee8":
            raise ValueError("complete original publication metadata decoder closure differs")
    try:
        for dep in spec.get("decoder_dependencies",[]):
            name=PurePosixPath(dep["path"]).stem
            if name not in names or name in saved:
                raise ValueError("only the immutable lexical and recursive base decoders may be imported")
            if p.file_at(repo,head,dep["path"])!=dep["git_blob_sha"]:
                raise ValueError("current immutable base decoder identity differs")
            module=types.ModuleType(name)
            module.__file__=dep["path"]
            exec(compile(p.source(dep),dep["path"],"exec"),module.__dict__)
            saved[name]=sys.modules.get(name,missing)
            sys.modules[name]=module
        decoder=spec["decoder"]
        namespace={"__name__":"exact_guide_row_restore"}
        exec(compile(p.source(decoder),decoder["path"],"exec"),namespace)
        if not callable(namespace.get("restore")):
            raise ValueError("complete independent restoring function absent")
        return namespace
    finally:
        for name,previous in saved.items():
            if previous is missing: sys.modules.pop(name,None)
            else: sys.modules[name]=previous

# The unchanged full reference census fixes file identities. Additional measured
# members of exactly those same identities come from the separately fixed table.
def scope_with_finished_measurements(spec,baseline,p):
    descriptor=spec.get("additional_measured_member_scope")
    if descriptor is None:
        return baseline
    if (spec.get("member_kind")!="keyed-measurement" or
        descriptor.get("git_blob_sha")!="fbe473da2c5e41a1eaa5286cc11646fa61ebd563" or
        descriptor.get("sha256")!="a9e3624be363a6e82b4ac8ca1d5e1a2fd4c8055488fdaaf36d5b536d588f5a67" or
        descriptor.get("bytes")!=13615):
        raise ValueError("unknown additional completed measurement declaration")
    declaration=json.loads(p.source(descriptor))
    extras={r[0]:r for r in declaration["rows"]}
    if len(declaration["rows"])!=29 or len(extras)!=29:
        raise ValueError("additional completed measurement scope differs")
    combined=[]
    for original in baseline["candidates"]:
        r=extras.get(original[0])
        if r is None:
            combined.append(original)
            continue
        if (r[:4]!=original[:4] or str(r[4])!=str(original[4]) or r[6]!=original[5]):
            raise ValueError("additional measured sections mix original fields")
        members=list(original[6])
        count=original[7]
        for pointer,rows,gain in r[7]:
            if (not pointer.startswith("/scientific_documents/") or re.search(r"~(?![01])",pointer)
                or type(rows) is not int or rows<1 or type(gain) is not int or gain<1):
                raise ValueError("invalid completed measurement member")
            path=[key.replace("~1","/").replace("~0","~") for key in pointer[1:].split("/")]
            if path in members:
                raise ValueError("overlapping completed measurement declaration")
            members.append(path)
            count+=rows
        combined.append(original[:6]+[members,count]+original[8:])
    return dict(baseline,candidates=combined)


def completed_admin_retirements(spec,repo,current,allowed,p):
    recorded=spec.get("completed_admin_retirement")
    if recorded is None:
        return set()
    commit="772ed0091daec870bf98a4d2c9e0f965cf1aa0ff"
    parent="c68d37a6bf96799a9f36a891734821aa1e514019"
    path=p.TOPIC+"notes/2026-11-30-reproducible-administrative-outputs-source-and-parameters.json"
    if (recorded.get("commit")!=commit or recorded.get("parent")!=parent or
        recorded.get("path")!=path or recorded.get("git_blob_sha")!="3d8ffac48214b6f8250fda053089b75ec5b1dc9f" or
        recorded.get("sha256")!="6732b19ec7711e5ad89dfe1100dce3f99d6338459fe87c3d2e9a6b2a3bbfef7d" or
        recorded.get("bytes")!=39501):
        raise ValueError("unknown finished administrative retirement")
    for revision in (commit,parent):
        p.four_history_commit(repo,revision)
    if (p.file_at(repo,commit,path)!=recorded["git_blob_sha"] or
        current.get(path)!=("100644",recorded["git_blob_sha"])):
        raise ValueError("fixed retained source map differs")
    document=json.loads(p.source(recorded))
    rows=document["rows"]
    prefix=document["paths_prefix"]
    if (prefix!=p.TOPIC+"notes/" or len(rows)!=51 or
        sum(r[1] for r in rows)!=662918 or
        document["whole_classification"]["git_blob_sha"]!="e67813b124a9bdbfc1e5368fb6cc3646c7e4cf30"):
        raise ValueError("published finished administrative identity map differs")
    missing=set()
    for r in rows:
        name=prefix+r[0]
        identity=("100644",r[2],r[1],r[3])
        if allowed.get(name)!=identity or name in current:
            continue
        if p.file_at(repo,parent,name)!=r[2] or p.file_at(repo,commit,name) is not None:
            raise ValueError("historical retirement is not the exact removed original")
        missing.add(name)
    if set(recorded["reviewed_missing_paths"])!=missing:
        raise ValueError("complete reviewed historical retirement set differs")
    return missing


def install_guide_rows(repo,item,head,when,p):
    spec=item.get("guide_row_columns")
    if spec is None:
        return {}
    table=json.loads(p.source(spec["table"]))
    baseline=json.loads(p.source(spec["baseline"]))
    rows,scopes,pools=complete_identities(table,scope_with_finished_measurements(spec,baseline,p))
    recursive="exact_json_pointers" in table["columns"]
    keyed=spec.get("member_kind")=="keyed-measurement"
    projection=spec.get("member_kind")=="completed-original-request-projection"
    completed_metadata=spec.get("member_kind") in {"completed-delivery-repeated-input-members","ended-source-and-ordered-rule-pulls"}
    projection_rows={}
    if projection or completed_metadata:
        fields=table["columns"]
        projection_rows={r[0]:dict(zip(fields,r)) for r in table["rows"]}
        if not recursive or not spec.get("receipt_in_original_job_log_only"):
            raise ValueError("explicit closed-result source record scope is required")
    if keyed and not recursive:
        raise ValueError("explicit keyed member pointers absent")
    if len(rows)!=spec["expected_count"] or sum(r[1]-r[4] for r in rows)!=spec["expected_gross_bytes"]:
        raise ValueError("complete original and columnar table group differs")
    if len({r[0] for r in rows})!=len(rows):
        raise ValueError("duplicate original table")
    log_only=spec.get("receipt_in_original_job_log_only",False)
    if type(log_only) is not bool: raise ValueError("invalid actual receipt destination")
    receipt=None if log_only else p.path_ok(spec["receipt_path"])
    if not log_only and (not receipt.startswith(p.TOPIC+"notes/") or p.file_at(repo,head,receipt) is not None):
        raise ValueError("new actual restoration receipt differs")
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
    retired=completed_admin_retirements(spec,repo,current,allowed,p)
    for path,(_,oid,_,_) in allowed.items():
        if path not in retired and current.get(path)!=("100644",oid):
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
    namespace=restoring_namespace(repo,head,spec,p)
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
        if completed_metadata:
            declared=projection_rows[path]
            delivery=spec["member_kind"]=="completed-delivery-repeated-input-members"
            ending="delivery.json" if delivery else "-1.json"
            directory="computations/" if delivery else "notes/"
            if not path.startswith(p.TOPIC+directory+"run") or not path.endswith(ending):
                raise ValueError("only explicitly declared completed production metadata is eligible")
            identities=declared["unchanged_input_identities"]
            inputs={}
            for label, identity in identities.items():
                src=p.path_ok(identity["path"])
                if (label not in ("request","parameters") or not src.startswith(p.TOPIC+"computations/") or
                    not src.endswith(".json") or src in files or not 0<identity["bytes"]<100000 or
                    p.file_at(repo,head,src)!=identity["git_blob_sha"]):
                    raise ValueError("unchanged fixed production input differs: "+src)
                body=p.call(repo,"cat-file","blob",identity["git_blob_sha"]).stdout
                if len(body)!=identity["bytes"] or p.gitsha(body)!=identity["git_blob_sha"] or p.sha(body)!=identity["sha256"]:
                    raise ValueError("whole immutable production input bytes differ")
                inputs[label]=body
            if not delivery:
                src=identities["request"]
                if json.loads(before)["request"]!={key:src[key] for key in ("path","bytes","sha256")}:
                    raise ValueError("primary did not declare this complete original request")
            data,checked_count=namespace["restore"](after,identities,inputs,scopes[path])
            if checked_count!=phases or checked_count!=declared["complete_record_or_subtree_count"]:
                raise ValueError("complete restored metadata member count differs")
        elif projection:
            declared=projection_rows[path]
            request_path=p.path_ok(declared["request_path"])
            expected_request={"path":request_path,"bytes":declared["request_bytes"],"sha256":declared["request_sha256"]}
            request_git=declared["request_git"]
            if (json.loads(before)["request"]!=expected_request or not request_path.startswith(p.TOPIC+"computations/")
                    or not request_path.endswith(".json") or request_path in files or
                    not 0<expected_request["bytes"]<100000 or p.file_at(repo,head,request_path)!=request_git):
                raise ValueError("current unchanged original request and complete old report declaration differ")
            request=p.call(repo,"cat-file","blob",request_git).stdout
            if (len(request)!=expected_request["bytes"] or p.sha(request)!=expected_request["sha256"] or
                    p.gitsha(request)!=request_git or declared["complete_original_source_records"]!=phases):
                raise ValueError("whole request source, count or exact byte identity differs")
            data=namespace["restore"](after,request_data=request,table_paths=scopes[path])
        else:
            data=namespace["restore"](after,table_paths=scopes[path]) if recursive else namespace["restore"](after)
        if data!=before or p.sha(data)!=oldsha or p.gitsha(data)!=oldgit or len(data)!=oldsize:
            raise ValueError("independent exact original-byte restoration failed")
        document=json.loads(after)
        named=path in pools
        if completed_metadata:
            pass  # The independent decoder returned the exact scope and count above.
        elif recursive:
            original=json.loads(before)
            counts=[]
            for pointer in scopes[path]:
                original_member=json_pointer(original,pointer)
                encoded=json_pointer(document,pointer)
                if projection:
                    if (original_member.get("schema")!="keyed-measurement-columns-v4" or
                            encoded.get("schema")!="original-request-identity-projection-v1" or
                            encoded.get("request_git")!=request_git):
                        raise ValueError("only previously keyed complete source rows may be projected")
                    counts.append(len(original_member["row_keys"]))
                    continue
                if type(original_member) is not (dict if keyed else list) or not original_member:
                    raise ValueError("original named member is not a complete scientific table")
                count=len(original_member)
                actual_count=len(encoded["row_keys"]) if keyed else encoded["count"]
                expected_schema="keyed-measurement-columns-v4" if keyed else "recursive-row-columns-v3"
                if encoded["schema"]!=expected_schema or actual_count!=count:
                    raise ValueError("complete recursive or keyed row scope differs")
                counts.append(count)
            if sum(counts)!=phases:
                raise ValueError("all original recursive rows differ from the complete census")
        else:
            for member,count in scopes[path].items():
                encoded=document[member]
                expected_schema="exact-json-named-columns-v2" if named else "exact-json-row-columns-v1"
                if encoded["schema"]!=expected_schema or encoded["row_count"]!=count or (ncolumns is not None and len(encoded["columns"])!=ncolumns):
                    raise ValueError("complete row scope differs")
            if named and len(document["fitted"]["shared_scalar_tokens"])!=pools[path]:
                raise ValueError("complete scalar pool differs")
        restored.append([path,oldgit,oldsha,oldsize,newgit,newsha,newsize,phases])
    report=dict(schema="complete-scientific-row-columns-actual-restoration-v4" if keyed else ("complete-scientific-row-columns-actual-restoration-v3" if recursive else "complete-scientific-row-columns-actual-restoration-v2"),
        actual_pull_head=head,actual_pull_utc=when,baseline=spec["baseline"],identities=spec["table"],
        decoder=decoder,decoder_dependencies=spec.get("decoder_dependencies",[]),count=len(restored),original_bytes=sum(r[3] for r in restored),
        columnar_bytes=sum(r[6] for r in restored),complete_original_rows=sum(r[7] for r in restored),
        declared_count_unit=spec.get("count_unit","complete rows in the explicitly declared original tables"),
        gross_saved_bytes=spec["expected_gross_bytes"],all_original_bytes_equal_after_independent_python_restore=True,
        restored_identity_rows_sha256=p.sha((json.dumps(restored,separators=(",",":"))+"\n").encode()),
        complete_changed_non_markdown_paths=len(changed),complete_new_blobs_scanned=len(scanned),
        changed_identity_rows_sha256=p.sha((json.dumps(changed,separators=(",",":"))+"\n").encode()),
        reviewed_historical_metadata=spec["reviewed_historical_metadata"],
        scope="Every original scientific scalar token, string, escape, key order, array position and final LF is recoverable byte for byte from the same current file. Historical run indexes keep their original produced-byte identities, verified by the decoder. No result, parameter, state, row, coefficient or scientific source is removed, approximated or relabelled as successful. Protected groups are unchanged.")
    if completed_metadata:
        report.update(schema="exact-ended-publication-metadata-v1",
                      scope="The actual unchanged inputs and independent decoder reproduced the entire previous file, its ordered UTC/head observations and all original identities. No scientific input, request, parameter, measurement, coefficient or state was removed.")
    if projection:
        report.update(schema="complete-closed-result-original-request-restoration-v1",
                      scope="The three explicit closed-run source declaration or frozen-match members restore the previous entire report using its current byte-identical original request, fixed decoder and captured worker prefix. Every original measurement, time, path, scientific value and process fact is recoverable exactly.")
    data=(json.dumps(report,separators=(",",":"))+"\n").encode()
    if len(data)>=spec["receipt_max_bytes"]:
        raise ValueError("complete actual restoration receipt exceeds declared limit")
    p.emit("complete_original_tables_restored",count=len(rows),rows=report["complete_original_rows"],gross_saved_bytes=spec["expected_gross_bytes"])
    if log_only:
        p.emit("complete_original_tables_actual_restoration_receipt",**report)
        return {}
    return {receipt:data}
