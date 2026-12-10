"""Keep the complete earlier handoffs locally and their original readable links."""
import gzip,hashlib,json,os,re,sys,time
from pathlib import Path
import r940_preserve_every_computation_json_token_while_recovering_layout_space_in_the_exact_current_tree as prior
from r940_preserve_every_computation_json_token_while_recovering_layout_space_in_the_exact_current_tree import (PROJECT,OUT,git,outgit,blob,byte_hash,metadata,tree_bytes,
    initialize_exact_baseline,raw_topic_entries,check_rules,safe)

def main():
    OUT.mkdir(exist_ok=True)
    cfg_path=Path(sys.argv[1]);cfg_raw=cfg_path.read_bytes();cfg=json.loads(cfg_raw);source_raw=Path(__file__).read_bytes()
    trigger=os.environ["GITHUB_SHA"];note_path=PROJECT+"/notes/2026-12-10-readable-original-links-and-lossless-offline-archives-of-older-session-handoffs.md"
    fixed=[cfg["helper"],"README.md",PROJECT+"/README.md",PROJECT+"/HANDOFF.md",PROJECT+"/log.md",note_path,cfg["source_script"],cfg["configuration_path"]]
    receipt=dict(status="started",run=os.environ["GITHUB_RUN_ID"],trigger=trigger,source_blob=byte_hash(source_raw),
        config_sha256=hashlib.sha256(cfg_raw).hexdigest(),no_old_scientific_task_repeated=True,
        exact_size_baseline_commit=cfg["exact_size_baseline_commit"],exact_size_baseline_bytes=cfg["exact_size_baseline_bytes"],
        no_github_rest_metadata_request=True,no_credential_identity_change=True)
    (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    git(["config","user.name","Astra research maintenance"])
    git(["config","user.email","astra-research-maintenance@users.noreply.github.com"])
    git(["config","core.autocrlf","false"])
    git(["fetch","--filter=blob:none","origin","main"])
    git(["checkout","-B","main","FETCH_HEAD"])
    git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+x for x in fixed)+"\n").encode())
    check_rules(cfg,trigger)
    initialize_exact_baseline(cfg)
    attempts=0
    while True:
        attempts+=1;before=outgit(["rev-parse","HEAD"]).decode().strip()
        p=git(["pull","--rebase","origin","main"],allow_failure=True)
        if p.returncode:
            git(["rebase","--abort"],allow_failure=True);git(["fetch","--filter=blob:none","origin","main"]);git(["reset","--hard","FETCH_HEAD"])
        parent=check_rules(cfg,before);baseline=tree_bytes("HEAD")
        entries=raw_topic_entries("HEAD")
        candidates=[p for p,s in entries.items() if s==prior.BASELINE_ENTRIES.get(p)
            and re.fullmatch(PROJECT+r"/notes/2026-12-0[2-8]-(?:state-before|handoff-before)-[a-zA-Z0-9_.-]+\.md",p)
            and p+".gz" not in entries]
        if not candidates:raise ArithmeticError("No eligible archived handoffs")
        git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+x for x in fixed+candidates)+"\n").encode())
        rows=[];changed=[];skipped=[]
        for path in sorted(candidates):
            f=Path(path);data=f.read_bytes();current=entries[path]
            if byte_hash(data)!=current:raise ArithmeticError("Changed source")
            if b"Astra-new-mechanism-4fe8b2c7-20261202" not in data or not (b"HANDOFF" in data[:1700] or "交接".encode() in data[:1700]):
                skipped.append(path);continue
            dest=Path(path+".gz");raw=gzip.compress(data,compresslevel=9,mtime=0)
            link=(f"# 早期交接快照 · {f.stem[:10]}\n\n"
                f"[直接阅读完整原文](https://github.com/Rogerhu12/math-research-public/blob/{parent}/{path})"
                f" · [同目录无损副本]({dest.name})（gzip，展开后 {len(data)} B）。\n\n"
                f"原始 Git blob {current}；SHA256 {hashlib.sha256(data).hexdigest()}。\n").encode()
            if len(raw)+len(link)>=len(data):skipped.append(path);continue
            with dest.open("xb") as out:out.write(raw)
            if gzip.decompress(dest.read_bytes())!=data:raise ArithmeticError("Roundtrip")
            f.write_bytes(link);changed.extend([path,str(dest)])
            rows.append(dict(path=path,old=metadata(data),new=metadata(raw),link=metadata(link)))
        gain=sum(x["old"]["bytes"]-x["new"]["bytes"]-x["link"]["bytes"] for x in rows)
        if gain<cfg["minimum_gain_bytes"]:raise ArithmeticError(("Insufficient gain",len(rows),gain))
        now=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        note=("# 早期交接快照：原位阅读入口与逐字无损离线副本\n\n"
            f"{now}，实际双README检查与pull父{parent}。对本会话12月2至8日旧交接快照中与07:42核对树相同的{len(rows)}份，"
            f"只改存储方式，原路径均可打开当时完整原文；同目录的.md.gz逐份展开等于原始字节，净回收{gain}B（未计本条/日志）。"
            f"现用交接、科学笔记、参数、脚本、全部普通历史仍保留。run {os.environ['GITHUB_RUN_ID']}，触发{trigger}，源blob {byte_hash(source_raw)}。"
            "原文SHA256及blob已记入每份原位入口。完整题树按07:42全树加精确blob差量核算。\n")
        Path(note_path).parent.mkdir(parents=True,exist_ok=True)
        Path(note_path).write_text(note);changed.append(note_path)
        handoff=Path(PROJECT+"/HANDOFF.md");h=handoff.read_text()
        h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
            "公开最近成功的终端 pull／双 README 检查为 **"+now+" / "+parent+"**。",h,count=1)
        if len(h.encode())>=10000:raise ArithmeticError("HANDOFF size gate")
        handoff.write_text(h);changed.append(str(handoff))
        log=Path(PROJECT+"/log.md");log.write_text(log.read_text()+
            f"\n- {now} / Astra-new-mechanism-4fe8b2c7-20261202：实际partial pull并核双README后，原位保留{len(rows)}份旧交接的可读链接和无损离线副本，回收{gain}B；完整参数/原字节/源和历史全保，维护run {os.environ['GITHUB_RUN_ID']}，零旧科学重算，继续整域g与法管。\n")
        changed.append(str(log));git(["add","--sparse","--"]+sorted(set(changed)))
        tree=outgit(["write-tree"]).decode().strip();after=tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or after>=baseline:
            raise ArithmeticError(("Topic size gate",baseline,after))
        git(["commit","-m","Preserve complete archived handoffs with original links and lossless offline copies [skip ci]"])
        receipt.update(status="ready",parent=parent,topic_bytes_before=baseline,topic_bytes_after=after,
            compacted_files=len(rows),saved_bytes=baseline-after,candidates=len(candidates),skipped=skipped,
            attempts=attempts,all_original_bytes_preserved=True)
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip())
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ACTUAL_EARLIER_HANDOFF_STORAGE_RESULT",json.dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",safe(pushed.stderr.decode(errors="replace"))[:500],flush=True)
        old=outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            check_rules(cfg,old)
            head=outgit(["rev-parse","origin/main"]).decode().strip()
            h=handoff.read_text();stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
            h=re.sub(r"公开最近成功的终端 pull／双 README 检查为 \*\*.*?\*\*。",
                "公开最近成功的终端 pull／双 README 检查为 **"+stamp+" / "+head+"**。",h,count=1)
            handoff.write_text(h);git(["add","--sparse",str(handoff)]);git(["commit","--amend","--no-edit"])
            check_rules(cfg,head)
            if tree_bytes("HEAD")>=cfg["maximum_topic_bytes"]:raise ArithmeticError("Rebased topic exceeds the exact size gate")
            retry=git(["push","origin","HEAD:main"],allow_failure=True)
            if retry.returncode==0:
                receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip(),
                    topic_bytes_after=tree_bytes("HEAD"),actual_pull_rebase_used=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ACTUAL_EARLIER_HANDOFF_STORAGE_RESULT",json.dumps(receipt),flush=True);return
        git(["rebase","--abort"],allow_failure=True);git(["fetch","--filter=blob:none","origin","main"])
        git(["reset","--hard","FETCH_HEAD"]);check_rules(cfg,old);time.sleep(min(60,2*attempts))
if __name__=="__main__":main()
