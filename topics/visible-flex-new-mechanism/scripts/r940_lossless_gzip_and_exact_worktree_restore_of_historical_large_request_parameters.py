"""Archive only obsolete large input requests. --restore recreates every input byte at the original path."""
import gzip,hashlib,json,os,re,sys,time
from pathlib import Path
def restore():
    cfg=Path(__file__).resolve().parents[1]/'computations/20261210-preserve-large-original-requests-of-r566-r582-and-r618-without-any-change-of-tokens.json'
    for name in json.loads(cfg.read_text())["dated_archives"]:
        dst=cfg.parents[1]/name
        packed=Path(str(dst)+'.gz')
        if not packed.is_file():continue
        data=gzip.decompress(packed.read_bytes())
        json.loads(data)
        if dst.exists():
            if dst.read_bytes()!=data:raise FileExistsError(dst)
            continue
        with dst.open("xb") as out:out.write(data)
        print("restored",name,len(data))

if __name__=="__main__" and sys.argv[1:]==["--restore"]:
    restore();sys.exit(0)

import r940_preserve_every_computation_json_token_while_recovering_layout_space_in_the_exact_current_tree as prior
from r940_preserve_every_computation_json_token_while_recovering_layout_space_in_the_exact_current_tree import (PROJECT,OUT,git,outgit,blob,byte_hash,metadata,tree_bytes,
    initialize_exact_baseline,raw_topic_entries,check_rules,safe)

def main():
    OUT.mkdir(exist_ok=True)
    cfg_path=Path(sys.argv[1]);cfg_raw=cfg_path.read_bytes();cfg=json.loads(cfg_raw);source_raw=Path(__file__).read_bytes()
    trigger=os.environ["GITHUB_SHA"];note_path=PROJECT+"/notes/2026-12-10-readable-original-links-and-lossless-offline-archives-of-dated-log-archives.md"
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
            and p in {PROJECT+"/"+s for s in cfg["dated_archives"]}
            and p+".gz" not in entries]
        if not candidates:raise ArithmeticError("No eligible dated indexes and archives")
        git(["sparse-checkout","set","--no-cone","--stdin"],data=("\n".join("/"+x for x in fixed+candidates)+"\n").encode())
        rows=[];changed=[];skipped=[]
        for path in sorted(candidates):
            f=Path(path);data=f.read_bytes();current=entries[path]
            if byte_hash(data)!=current:raise ArithmeticError("Changed source")
            if len(data)<=150000 or not re.fullmatch(re.escape(PROJECT)+r"/computations/request-r(566|582|618)-.+-2026112[678]\.json",path):
                raise ArithmeticError("Not a historical request")
            json.loads(data)
            dest=Path(path+".gz");raw=gzip.compress(data,compresslevel=9,mtime=0)
            if len(raw)>=len(data):skipped.append(path);continue
            with dest.open("xb") as out:out.write(raw)
            if gzip.decompress(dest.read_bytes())!=data:raise ArithmeticError("Roundtrip")
            f.unlink();changed.extend([path,str(dest)])
            rows.append(dict(path=path,old=metadata(data),new=metadata(raw),link=dict(bytes=0)))
        gain=sum(x["old"]["bytes"]-x["new"]["bytes"]-x["link"]["bytes"] for x in rows)
        if gain<cfg["minimum_gain_bytes"]:raise ArithmeticError(("Insufficient gain",len(rows),gain))
        handoff=Path(PROJECT+"/HANDOFF.md");h=handoff.read_text()
        h=re.sub("^最近已读公开根与本题 README 的提交：.*$","最近已读公开根与本题 README 的提交："+parent+"。",h,count=1,flags=re.M)
        if len(h.encode())>=10000:raise ArithmeticError("HANDOFF size gate")
        handoff.write_text(h);changed.append(str(handoff))
        git(["add","--sparse","--"]+sorted(set(changed)))
        tree=outgit(["write-tree"]).decode().strip();after=tree_bytes(tree)
        if after>=cfg["maximum_topic_bytes"] or after>=baseline:
            raise ArithmeticError(("Topic size gate",baseline,after))
        git(["commit","-m","Losslessly gzip old R566 R582 R618 request parameters with exact worktree restore [skip ci]"])
        receipt.update(status="ready",parent=parent,topic_bytes_before=baseline,topic_bytes_after=after,
            compacted_files=len(rows),saved_bytes=baseline-after,candidates=len(candidates),skipped=skipped,
            attempts=attempts,all_original_bytes_preserved=True)
        (OUT/"files.json").write_text(json.dumps(rows,indent=2)+"\n")
        (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
        pushed=git(["push","origin","HEAD:main"],allow_failure=True)
        if pushed.returncode==0:
            receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip())
            (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
            print("ARCHIVED_INDEX_STORAGE_RESULT",json.dumps(receipt),flush=True);return
        print("NONFASTFORWARD_OR_NETWORK_RETRY",safe(pushed.stderr.decode(errors="replace"))[:500],flush=True)
        old=outgit(["rev-parse","HEAD"]).decode().strip()
        rebased=git(["pull","--rebase","origin","main"],allow_failure=True)
        if rebased.returncode==0:
            check_rules(cfg,old)
            head=outgit(["rev-parse","origin/main"]).decode().strip()
            h=handoff.read_text();stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
            h=re.sub("^最近已读公开根与本题 README 的提交：.*$","最近已读公开根与本题 README 的提交："+head+"。",h,count=1,flags=re.M)
            handoff.write_text(h);git(["add","--sparse",str(handoff)]);git(["commit","--amend","--no-edit"])
            check_rules(cfg,head)
            if tree_bytes("HEAD")>=cfg["maximum_topic_bytes"]:raise ArithmeticError("Rebased topic exceeds the exact size gate")
            retry=git(["push","origin","HEAD:main"],allow_failure=True)
            if retry.returncode==0:
                receipt.update(status="completed",pushed_commit=outgit(["rev-parse","HEAD"]).decode().strip(),
                    topic_bytes_after=tree_bytes("HEAD"),actual_pull_rebase_used=True)
                (OUT/"receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
                print("ARCHIVED_INDEX_STORAGE_RESULT",json.dumps(receipt),flush=True);return
        git(["rebase","--abort"],allow_failure=True);git(["fetch","--filter=blob:none","origin","main"])
        git(["reset","--hard","FETCH_HEAD"]);check_rules(cfg,old);time.sleep(min(60,2*attempts))
if __name__=="__main__":main()
