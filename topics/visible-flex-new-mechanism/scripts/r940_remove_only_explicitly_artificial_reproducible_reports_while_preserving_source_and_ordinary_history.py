"""Remove explicitly classified reproducible old reports under README section 15.

All original bytes remain in ordinary git history. Source code, parameter files,
actual physical states and mathematical notes are retained. No old science or
test is re-executed; skip-ci prevents obsolete workflows from being triggered.
"""
import hashlib,json,os,re,sys,time
from pathlib import Path
import r940_preserve_all_old_notes_json_tokens_while_removing_only_layout_whitespace as prior

PROJECT=prior.PROJECT
OUT=Path("native-reproducible-artificial-report-maintenance")
prior.OUT=OUT
REPORT_KIND="artificial"


def native_provenance(record):
    if not isinstance(record,dict):return None
    contexts=[record]+[record[k] for k in ("provenance","receipt","native")
                       if isinstance(record.get(k),dict)]
    artifact=next((v.get("artifact") for v in contexts if isinstance(v.get("artifact"),dict)),None)
    if artifact is None:return None
    wr=artifact.get("workflow_run",{})
    def get(names):
        for name in names:
            for q in contexts:
                if q.get(name) is not None:return q[name]
        return None
    run=get(("run","run_id"))
    if isinstance(run,str) and run.isdigit():run=int(run)
    if not isinstance(run,int) or run<=0:return None
    trigger=get(("trigger","head_sha","source_commit"))
    if not trigger:trigger=wr.get("head_sha")
    if not re.fullmatch(r"[0-9a-f]{40}",str(trigger or "")):return None
    aid=artifact.get("id",artifact.get("artifact_id"))
    if not isinstance(aid,int):return None
    digest=artifact.get("digest","")
    if not digest:
        raw=artifact.get("sha256",artifact.get("zip_sha256",""))
        if re.fullmatch(r"[0-9a-f]{64}",str(raw)):digest="sha256:"+raw
    if not re.fullmatch(r"sha256:[0-9a-f]{64}",str(digest)):return None
    if wr.get("id",run)!=run or wr.get("head_sha",trigger)!=trigger:return None
    return {"run":run,"trigger":trigger,"artifact_id":aid,"artifact_digest":digest,
            "source_identifiers":{k:v for q in contexts for k,v in q.items()
                                  if "source" in k and isinstance(v,str)}}


def native_output_report(record,path):
    if not isinstance(record,dict):return False
    if not any(path.startswith(PROJECT+"/"+p+"/") for p in ("computations","notes")):return False
    if not path.endswith(".json"):return False
    # These are recipe/state schemas, even if they also cite previous runs.
    excluded=("files","commands","command","argv","configuration_path","source_script",
              "parameters","params","physical_coefficients","state","state_decimal",
              "integral_parameters","controls","basis_config","original_config",
              "hard_inputs","restore","restore_members","common_parameters","lanes",
              "entry","programs","actual_request","parent_index","solver_settings")
    if any(k in record for k in excluded):return False
    if native_provenance(record) is None:return False
    return any(k in record for k in ("summary","report","steps","native","receipt",
                                    "result","results","trials","actual_result",
                                    "accepted_steps","actual","initial","final"))


def native_identity(record):
    return native_provenance(record) if REPORT_KIND=="native-output" else None


def verify_native_artifact(identity):
    import urllib.request
    url="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(identity["artifact_id"])
    request=urllib.request.Request(url,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],
        "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"native-retained-report-maintenance"})
    with urllib.request.urlopen(request,timeout=90) as response:value=json.load(response)
    wr=value.get("workflow_run",{})
    if (value.get("id")!=identity["artifact_id"] or value.get("digest")!=identity["artifact_digest"]
        or wr.get("id")!=identity["run"] or wr.get("head_sha")!=identity["trigger"]
        or value.get("expired") is not False):
        raise ArithmeticError(("native artifact provenance differs",identity["artifact_id"]))
    return True


def source_paths(record,entries):
    result=set()
    def walk(value,key=""):
        if isinstance(value,dict):
            if isinstance(value.get("filename"),str):
                name=value["filename"]
                path=name if name.startswith(PROJECT+"/") else PROJECT+"/scripts/"+name
                if path in entries:result.add(path)
            for k,v in value.items():
                if isinstance(k,str) and k.endswith((".py",".cpp",".mjs",".js",".cjs")):
                    path=k if k.startswith(PROJECT+"/") else PROJECT+"/scripts/"+k
                    if path in entries:result.add(path)
                walk(v,k)
        elif isinstance(value,list):
            for v in value:walk(v,key)
    for key in ("source_files_sha256","source_hashes","sources","source_sha256"):
        if key in record:walk(record[key])
    if REPORT_KIND=="native-output":
        index={}
        for path,blob in entries.items():
            if path.startswith(PROJECT+"/scripts/") and path.endswith((".py",".cpp",".mjs",".js",".cjs")):
                index.setdefault(blob,[]).append(path)
        preferred=set()
        for key in ("source","source_git_blob","child_source","geometry_residual_git_blob","source_blob"):
            value=record.get(key)
            if isinstance(value,str):
                for path in index.get(value,[]):preferred.add(path)
        for key in ("native","receipt","provenance"):
            value=record.get(key,{})
            if isinstance(value,dict):
                for path in index.get(str(value.get("source_blob","")),[]):preferred.add(path)
        if preferred:return sorted(preferred)
    return sorted(result)


def artificial_report(record,path):
    if REPORT_KIND=="native-output":return native_output_report(record,path)
    if not isinstance(record,dict):return False
    # A recipe, request, parameter definition or physical input is never removed.
    if any(k in record for k in ("files","commands","command","argv","configuration_path",
                                "source_script","parameters","params","physical_coefficients",
                                "state","state_decimal","integral_parameters","controls")):
        return False
    if record.get("research_candidate_geometry_evaluated_or_optimized") is True:return False
    if record.get("artificial_inputs_only") is True:return True
    toy=record.get("completion") in ("toy_passed","artificial_passed")
    return toy and ("artificial" in path or "development" in path)


def read_selected(snapshot,current,prefix):
    paths=[p for p,s in snapshot.items() if p.startswith(PROJECT+"/"+prefix+"/")
           and p.endswith(".json") and current.get(p)==s]
    prior.ensure_blob_sizes(snapshot[p] for p in paths)
    found=[]
    for p in paths:
        data=prior.outgit(["show","HEAD:"+p])
        try:value=json.loads(data)
        except (ValueError,UnicodeDecodeError):continue
        if not artificial_report(value,p):continue
        sources=source_paths(value,current)
        if not sources:continue
        if REPORT_KIND=="native-output":
            try:verify_native_artifact(native_identity(value))
            except Exception as error:
                print("RETAIN_UNVERIFIED_OLD_REPORT",p,str(error)[:180],flush=True)
                continue
        found.append({"path":p,"bytes":len(data),"blob":snapshot[p],
                      "sha256":hashlib.sha256(data).hexdigest(),
                      "schema":str(value.get("schema","")),
                      "classification":"native-output-from-pinned-source" if REPORT_KIND=="native-output" else ("artificial_inputs_only" if value.get("artificial_inputs_only") is True else "toy_passed"),
                      "native_identity":native_identity(value),
                      "passed":value.get("passed",value.get("completion")),
                      "source_paths":sources,
                      "source_blob_ids":{q:current[q] for q in sources}})
    return found


def main():
    global REPORT_KIND
    OUT.mkdir(exist_ok=True)
    cfg_path=Path(sys.argv[1]);cfg=json.loads(cfg_path.read_text())
    REPORT_KIND=cfg.get("report_kind","artificial")
    if REPORT_KIND not in ("artificial","native-output"):raise ValueError("unknown output classification")
    script=Path(__file__).read_bytes();trigger=os.environ["GITHUB_SHA"]
    if prior.byte_hash(Path(prior.__file__).read_bytes())!=cfg["helper_blob"]:
        raise ArithmeticError("the native git/size helper changed")
    manifest=cfg.get("manifest_path",PROJECT+"/notes/2026-12-10-reproducible-artificial-output-removal-manifest.md")
    if not manifest.startswith(PROJECT+"/notes/") or not manifest.endswith(".md"):raise ValueError("invalid manifest path")
    fixed=["README.md",PROJECT+"/README.md",PROJECT+"/HANDOFF.md",PROJECT+"/log.md",
           manifest,cfg["source_script"],cfg["configuration_path"],cfg["helper_script"]]
    prior.git(["config","user.name","Astra research maintenance"])
    prior.git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    prior.git(["config","core.autocrlf","false"])
    prior.git(["fetch","--filter=blob:none","origin","main"])
    prior.git(["checkout","-B","main","FETCH_HEAD"])
    prior.git(["sparse-checkout","set","--no-cone","--stdin"],
              data=("\n".join("/"+x for x in fixed)+"\n").encode())
    prior.check_rules(cfg,trigger)
    prior.initialize_exact_baseline(cfg)
    selection=cfg["selection_commit"]
    probe=prior.git(["cat-file","-e",selection+"^{tree}"],allow_failure=True,
                    env_extra={"GIT_NO_LAZY_FETCH":"1"})
    if probe.returncode:
        prior.git(["fetch","--filter=blob:none","--depth=1","--no-tags","--no-write-fetch-head","origin",selection])
    snapshot=prior.raw_topic_entries(selection)
    attempts=0
    while True:
        attempts+=1
        old=prior.outgit(["rev-parse","HEAD"]).decode().strip()
        pulled=prior.git(["pull","--rebase","origin","main"],allow_failure=True)
        if pulled.returncode:
            prior.git(["rebase","--abort"],allow_failure=True)
            prior.git(["fetch","--filter=blob:none","origin","main"])
            prior.git(["reset","--hard","FETCH_HEAD"])
        parent=prior.check_rules(cfg,old)
        current=prior.raw_topic_entries("HEAD")
        before=prior.tree_bytes("HEAD")
        rows=read_selected(snapshot,current,"computations" if REPORT_KIND=="native-output" else "notes")
        if REPORT_KIND=="native-output":
            rows+=read_selected(snapshot,current,"notes")
            rows=sorted(rows,key=lambda q:-q["bytes"])[:cfg.get("maximum_report_removals",80)]
        if REPORT_KIND!="native-output" and sum(x["bytes"] for x in rows)<cfg["minimum_gross_removal_bytes"]:
            rows+=read_selected(snapshot,current,"computations")
        if not rows:raise ArithmeticError("No output satisfying the explicit source and provenance classification found")
        prior.git(["sparse-checkout","set","--no-cone","--stdin"],
            data=("\n".join("/"+x for x in fixed+[r["path"] for r in rows])+"\n").encode())
        # Each original output is checked against the actual ordinary parent.
        for row in rows:
            data=Path(row["path"]).read_bytes()
            if prior.byte_hash(data)!=row["blob"] or hashlib.sha256(data).hexdigest()!=row["sha256"]:
                raise ArithmeticError("An old output changed before removal: "+row["path"])
        stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        report_scope=("Only old JSON outcome reports with a native run, trigger, a live API-verified matching artifact ID/digest and a retained source blob are selected. "
                      if REPORT_KIND=="native-output" else
                      "Only old JSON reports explicitly marked as artificial inputs or completed toy checks are selected. ")
        text=("# Reproducible output removal under root README section 15\n\n"
              f"Actual partial pull: {stamp}, parent {parent}. "
              "The root and topic README blobs match the previously read rules. "
              +report_scope+
              "Recipes, source code, parameter definitions, actual physical coefficient input files and mathematical conclusions are retained. "
              "Each report has source paths still present in the same git tree. No scientific program or old test was rerun.\n\n"
              f"Native run {os.environ['GITHUB_RUN_ID']}, trigger {trigger}; maintenance source blob {prior.byte_hash(script)}. "
              "The native receipt records source paths and blobs. Original output bytes and all original source/configuration metadata remain "
              "in the ordinary parent commit above: use git show PARENT:PATH to retrieve any listed output. "
              "This is the ordinary-commit cleanup authorized by README section 15; history is not rewritten.\n\n"
              "| Original topic-relative path | Original git blob | Original SHA-256 | Bytes | Classification |\n"
              "| --- | --- | --- | ---: | --- |\n")
        for row in rows:
            text+="| "+row["path"][len(PROJECT)+1:]+" | "+row["blob"]+" | "+row["sha256"]+" | "+str(row["bytes"])+" | "+row["classification"]+" |\n"
        if REPORT_KIND=="native-output":
            text+="\n## Native identities and retained sources\n\n"
            for row in rows:
                n=row["native_identity"]
                text+="- "+row["path"][len(PROJECT)+1:]+": run "+str(n["run"])+", trigger "+n["trigger"]+", artifact "+str(n["artifact_id"])+", ZIP "+n["artifact_digest"]+". Sources: "+", ".join(p+" @ "+row["source_blob_ids"][p] for p in row["source_paths"])+".\n"
        if len(text.encode())>=99000:raise ArithmeticError("Removal manifest exceeds the Markdown size rule")
        Path(manifest).parent.mkdir(parents=True,exist_ok=True)
        Path(manifest).write_text(text)
        handoff=Path(PROJECT+"/HANDOFF.md");h=handoff.read_text()
        h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
                 "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+parent+"**。",h,count=1)
        if REPORT_KIND=="native-output":
            fresh=("根§15已清49人工报告459403B（a20a7753/199897972B），"
                   "本次run "+os.environ["GITHUB_RUN_ID"]+"续清有真实run/ZIP/保留源哈希的旧输出；"
                   "[人工清单](notes/2026-12-10-reproducible-artificial-output-removal-manifest.md)及"
                   "[原生清单](notes/2026-12-10-reproducible-native-output-removal-manifest.md)保存全部普通历史入口。"
                   "不删实际输入/源/参数/证明。")
            h=re.sub(r"旧JSON及原字节沿旧H归档保留。根§15清理.*?§15只存源/参数/结论/run/SHA",
                     fresh+"§15只存源/参数/结论/run/SHA",h,count=1,flags=re.S)
        else:
            fresh=("旧JSON及原字节沿旧H归档保留。根§15清理run "+os.environ["GITHUB_RUN_ID"]+
                   "已保存来源/哈希/原父到[清单](notes/2026-12-10-reproducible-artificial-output-removal-manifest.md)。")
            h=h.replace("§15只存源/参数/结论/run/SHA",fresh+"§15只存源/参数/结论/run/SHA",1)
        if len(h.encode())>=10000:raise ArithmeticError("HANDOFF size gate")
        handoff.write_text(h)
        log=Path(PROJECT+"/log.md")
        message=(f"\n- {stamp} / Astra-new-mechanism-4fe8b2c7-20261202：实际partial pull核双README；按根§15删除"
                 f"{len(rows)}份按{REPORT_KIND}明确分类的可重算旧输出（{sum(r['bytes'] for r in rows)}B），"
                 f"来源、哈希及普通父提交完整留清单；不重科学，run {os.environ['GITHUB_RUN_ID']}，继续共同g与全管。\n")
        log.write_text(log.read_text()+message)
        prior.git(["rm","--"]+[r["path"] for r in rows])
        prior.git(["add","--sparse","--",manifest,str(handoff),str(log)])
        tree=prior.outgit(["write-tree"]).decode().strip();after=prior.tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or before-after<cfg["minimum_net_removal_bytes"]:
            raise ArithmeticError(("Insufficient verified topic recovery",before,after,len(rows)))
        prior.git(["commit","-m","Remove classified reproducible outputs while preserving source and ordinary history [skip ci]"])
        receipt={"status":"ready","run":os.environ["GITHUB_RUN_ID"],"trigger":trigger,
                 "parent":parent,"before":before,"after":after,"removed":len(rows),
                 "bytes_removed":sum(r["bytes"] for r in rows),"attempts":attempts,
                 "source_blob":prior.byte_hash(script),"selection":selection,
                 "root_readme_blob":cfg["root_readme_blob"],"topic_readme_blob":cfg["topic_readme_blob"]}
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=prior.git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",commit=prior.outgit(["rev-parse","HEAD"]).decode().strip())
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_REPRODUCIBLE_REPORT_MAINTENANCE "+json.dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",prior.safe(pushed.stderr.decode(errors="replace"))[:500],flush=True)
        saved=prior.outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=prior.git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            prior.check_rules(cfg,saved)
            fresh=prior.outgit(["rev-parse","origin/main"]).decode().strip()
            h=handoff.read_text();stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
            h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
                     "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+fresh+"**。",h,count=1)
            handoff.write_text(h);prior.git(["add","--sparse",str(handoff)])
            prior.git(["commit","--amend","--no-edit"])
            prior.check_rules(cfg,fresh)
            if prior.tree_bytes("HEAD")>=cfg["maximum_topic_bytes"]:
                raise ArithmeticError("Rebased topic still exceeds its size limit")
            pushed=prior.git(["push","origin","HEAD:main"],allow_failure=True)
            if pushed.returncode==0:
                receipt.update(status="completed",commit=prior.outgit(["rev-parse","HEAD"]).decode().strip(),
                               after=prior.tree_bytes("HEAD"),actual_pull_rebase_used=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_REPRODUCIBLE_REPORT_MAINTENANCE "+json.dumps(receipt),flush=True);return
        prior.git(["rebase","--abort"],allow_failure=True)
        prior.git(["fetch","--filter=blob:none","origin","main"])
        prior.git(["reset","--hard","FETCH_HEAD"]);prior.check_rules(cfg,saved)
        time.sleep(min(60,2*attempts))


if __name__=="__main__":main()
