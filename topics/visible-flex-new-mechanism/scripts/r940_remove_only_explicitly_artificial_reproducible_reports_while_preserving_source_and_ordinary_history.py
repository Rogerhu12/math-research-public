"""Remove only explicitly artificial, reproducible old reports under README section 15.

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
    return sorted(result)


def artificial_report(record,path):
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
        found.append({"path":p,"bytes":len(data),"blob":snapshot[p],
                      "sha256":hashlib.sha256(data).hexdigest(),
                      "schema":str(value.get("schema","")),
                      "classification":"artificial_inputs_only" if value.get("artificial_inputs_only") is True else "toy_passed",
                      "passed":value.get("passed",value.get("completion")),
                      "source_paths":sources,
                      "source_blob_ids":{q:current[q] for q in sources}})
    return found


def main():
    OUT.mkdir(exist_ok=True)
    cfg_path=Path(sys.argv[1]);cfg=json.loads(cfg_path.read_text())
    script=Path(__file__).read_bytes();trigger=os.environ["GITHUB_SHA"]
    if prior.byte_hash(Path(prior.__file__).read_bytes())!=cfg["helper_blob"]:
        raise ArithmeticError("the native git/size helper changed")
    manifest=PROJECT+"/notes/2026-12-10-reproducible-artificial-output-removal-manifest.md"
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
        rows=read_selected(snapshot,current,"notes")
        if sum(x["bytes"] for x in rows)<cfg["minimum_gross_removal_bytes"]:
            rows+=read_selected(snapshot,current,"computations")
        if not rows:raise ArithmeticError("No explicitly artificial source-backed report found")
        prior.git(["sparse-checkout","set","--no-cone","--stdin"],
            data=("\n".join("/"+x for x in fixed+[r["path"] for r in rows])+"\n").encode())
        # Each original output is checked against the actual ordinary parent.
        for row in rows:
            data=Path(row["path"]).read_bytes()
            if prior.byte_hash(data)!=row["blob"] or hashlib.sha256(data).hexdigest()!=row["sha256"]:
                raise ArithmeticError("An old output changed before removal: "+row["path"])
        stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        text=("# Reproducible artificial report removal under root README section 15\n\n"
              f"Actual partial pull: {stamp}, parent {parent}. "
              "The root and topic README blobs match the previously read rules. "
              "Only old JSON reports explicitly marked as artificial inputs or completed toy checks are selected. "
              "Recipes, source code, parameter definitions, actual physical coefficient states and mathematical conclusions are retained. "
              "Each report has source paths still present in the same git tree. No scientific program or old test was rerun.\n\n"
              f"Native run {os.environ['GITHUB_RUN_ID']}, trigger {trigger}; "
              f"maintenance source blob {prior.byte_hash(script)}. "
              "The native receipt records every source path and its git blob. "
              "Original output bytes are retained in the ordinary parent commit above: "
              "use git show PARENT:PATH to retrieve any listed output, including its original complete source-hash map. "
              "This follows the authorized ordinary-commit cleanup in README section 15; history is not rewritten.\n\n"
              "| Original topic-relative path | Original git blob | Original SHA-256 | Bytes | Explicit classification |\n"
              "| --- | --- | --- | ---: | --- |\n")
        for row in rows:
            text+="| "+row["path"][len(PROJECT)+1:]+" | "+row["blob"]+" | "+row["sha256"]+" | "+str(row["bytes"])+" | "+row["classification"]+" |\n"
        if len(text.encode())>=99000:raise ArithmeticError("Removal manifest exceeds the Markdown size rule")
        Path(manifest).write_text(text)
        handoff=Path(PROJECT+"/HANDOFF.md");h=handoff.read_text()
        h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
                 "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+parent+"**。",h,count=1)
        previous="题树342旧notes JSON逐词法无损回收1072679B，48279598922实推445827caf，该次全题198819787B；此前61JSON/a0763037及原字节均保。"
        fresh=("旧JSON词法压缩及全部原字节沿旧H归档保留。01:00实际全题已达200298408B；依根§15由原生run "
               +os.environ["GITHUB_RUN_ID"]+"清理可重算人工输出，来源/哈希/原父详见"
               "[清单](notes/2026-12-10-reproducible-artificial-output-removal-manifest.md)，不删真实物形/源/参数/证明。")
        if previous in h:h=h.replace(previous,fresh)
        else:h=h.replace("§15只存源/参数/结论/run/SHA",fresh+" §15只存源/参数/结论/run/SHA",1)
        if len(h.encode())>=10000:raise ArithmeticError("HANDOFF size gate")
        handoff.write_text(h)
        log=Path(PROJECT+"/log.md")
        message=(f"\n- {stamp} / Astra-new-mechanism-4fe8b2c7-20261202：实际partial pull核双README；按根§15删除"
                 f"{len(rows)}份明确标注人工/玩具检查的可重算旧报告（{sum(r['bytes'] for r in rows)}B），"
                 f"来源、哈希及普通父提交完整留清单；不重科学，run {os.environ['GITHUB_RUN_ID']}，继续共同g与全管。\n")
        log.write_text(log.read_text()+message)
        prior.git(["rm","--"]+[r["path"] for r in rows])
        prior.git(["add","--sparse","--",manifest,str(handoff),str(log)])
        tree=prior.outgit(["write-tree"]).decode().strip();after=prior.tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or before-after<cfg["minimum_net_removal_bytes"]:
            raise ArithmeticError(("Insufficient verified topic recovery",before,after,len(rows)))
        prior.git(["commit","-m","Remove reproducible artificial reports while preserving source and ordinary history [skip ci]"])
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
            print("ACTUAL_ARTIFICIAL_REPORT_MAINTENANCE "+json.dumps(receipt),flush=True);return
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
                print("ACTUAL_ARTIFICIAL_REPORT_MAINTENANCE "+json.dumps(receipt),flush=True);return
        prior.git(["rebase","--abort"],allow_failure=True)
        prior.git(["fetch","--filter=blob:none","origin","main"])
        prior.git(["reset","--hard","FETCH_HEAD"]);prior.check_rules(cfg,saved)
        time.sleep(min(60,2*attempts))


if __name__=="__main__":main()
