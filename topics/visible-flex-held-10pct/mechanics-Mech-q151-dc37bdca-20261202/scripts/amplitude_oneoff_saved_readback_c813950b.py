"""One-time, bounded readback of the existing first field in the named recovery run."""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time

RUN = "46938303361"
RUN_SOURCE = "ebf6a7ad69d49e404cdea196db470dff6f229060"
READER = "ba75cd5651227ff8dc56f1089092c85d5b457148"
NATIVE = "3113481806aa69944447f742b4eb166532e0c4b0"
STATE = "25c6df9172d083430b6c85e5f1ede83d4fd02aebf38e7cddd029b1de23cf30d4"
RECEIPT_BLOB = "8546e07fbfe2ea88601e97d852ab8f76d7020661"
LABEL = "H150-h060-P-F24-L12x16-S32-a30-native-recovery"
TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
TOPIC_SCRIPTS = "topics/visible-flex-held-10pct/scripts"
PREFIX = "oneoff_ba75_saved_readback_c813950b"


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def atomic_json(path, data):
    tmp=path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    os.replace(tmp,path)


def eligible(args):
    env=os.environ
    if (env.get("GITHUB_RUN_ID")!=RUN or env.get("GITHUB_SHA")!=RUN_SOURCE or
            env.get("GITHUB_JOB")!="recover" or env.get("GITHUB_ACTIONS")!="true" or
            env.get("GITHUB_REPOSITORY","").lower()!="rogerhu12/math-research-public" or
            env.get("CASE")!="H150-h060" or env.get("LEVEL")!="P-F24-L12x16-S32" or
            getattr(args,"mode","fixed")!="fixed" or
            env.get("LABEL")!=LABEL or args.label!=LABEL or args.stage not in ("progress","finish") or
            not env.get("RUNNER_TEMP") or not env.get("WORK")):
        return None
    work=(Path(env["RUNNER_TEMP"])/"q151-recover").resolve()
    if (Path(env["WORK"]).resolve()!=work or Path(args.out).resolve()!=work/"out" or
            Path(args.states).resolve()!=work/"states"):
        return None
    return work


def clean_environment():
    # The public git fetch uses its own bare repository and no checkout credentials.
    env={k:os.environ[k] for k in ("PATH","LANG","LC_ALL","LD_LIBRARY_PATH","SSL_CERT_FILE") if k in os.environ}
    env.update(GITHUB_RUN_ID=RUN,GITHUB_SHA=READER,GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0",PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
               NUMEXPR_NUM_THREADS="1",MALLOC_ARENA_MAX="1")
    return env


def run_stage(name, argv, cwd, env, timeout, history):
    started=time.monotonic()
    with tempfile.TemporaryFile() as log:
        with subprocess.Popen(argv,cwd=cwd,env=env,stdin=subprocess.DEVNULL,stdout=log,
                              stderr=subprocess.STDOUT,start_new_session=True) as child:
            timed_out=False
            try:
                code=child.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                timed_out=True
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(child.pid,signal.SIGKILL)
                code=child.wait()
        log.seek(0)
        history.append(dict(stage=name,returncode=code,timed_out=timed_out,
                            elapsed_s=round(time.monotonic()-started,3),
                            output_sha256=hashlib.file_digest(log,"sha256").hexdigest()))
    if timed_out or code:
        raise RuntimeError("child stage failed")


def original(work):
    path=work/"first"/"first_native.json"
    name="H150-h060_P-F24-L12x16-S32_a30_from_A_f0.00000000.npy"
    field=work/"first"/"states"/name
    if not path.is_file() or not field.is_file():
        return None
    data=path.read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode("ascii")+b"\0"+data).hexdigest()
    if blob!=RECEIPT_BLOB:
        return None
    doc=json.loads(data)
    if len(doc.get("records",[]))!=1:
        return None
    row=doc["records"][0]
    if (str(doc.get("run_id"))!=RUN or doc.get("source_commit")!=NATIVE or
            row.get("state",{}).get("file")!=name or not row.get("converged") or
            row["state"].get("sha256")!=STATE or row.get("native_readback",{}).get("state_sha256")!=STATE or
            row.get("native_polish",{}).get("state_sha256")!=STATE or sha(field)!=STATE):
        return None
    return hashlib.sha256(data).hexdigest()


def archive_code(area, env, history):
    bare=area/"public.git"
    commands=[("init_public",["git","init","--bare",str(bare)],20),
              ("public_origin",["git","--git-dir",str(bare),"remote","add","origin","https://github.com/Rogerhu12/math-research-public.git"],20),
              ("partial_clone",["git","--git-dir",str(bare),"config","remote.origin.promisor","true"],20),
              ("blob_filter",["git","--git-dir",str(bare),"config","remote.origin.partialclonefilter","blob:none"],20),
              ("fetch_public",["git","--git-dir",str(bare),"fetch","--no-tags","--depth=1","--filter=blob:none","origin",READER],90),
              ("archive",["git","--git-dir",str(bare),"archive","--format=tar","--output",str(area/"reader.tar"),
                          READER,TASK+"/scripts",TOPIC_SCRIPTS],120)]
    for stage,argv,limit in commands:
        run_stage(stage,argv,area,env,limit,history)
    with tarfile.open(area/"reader.tar",mode="r") as archive:
        archive.extractall(area/"source",filter="data")
    return area/"source"/TASK/"scripts"


def run_once(work, receipt_hash):
    area=work/PREFIX
    area.mkdir(exist_ok=True)
    with (area/"lock").open("a") as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return
        started=area/"started.json"
        if started.exists():
            return
        status=work/"out"/(PREFIX+"_status.json")
        record=dict(run_id=RUN,workflow_source=RUN_SOURCE,reader_source=READER,launcher_sha256=sha(Path(__file__)),
                    source_receipt_git_blob=RECEIPT_BLOB,source_receipt_sha256=receipt_hash,
                    source_state_sha256=STATE,native_source=NATIVE,stages=[],outputs_sha256={},status="started")
        atomic_json(started,record)
        atomic_json(status,record)
        current="archive"
        try:
            env=clean_environment()
            scripts=archive_code(area,env,record["stages"])
            common=["--cache",str(work/"cache")]
            state_args=["--receipt",str(work/"first"/"first_native.json"),"--states",str(work/"first"/"states"),"--index","0"]
            tasks=[("selfcheck","check_amplitude_saved_field_c813950b.py",common,90),
                   ("five_thicknesses","amplitude_fixed_field_thickness_c813950b.py",common+state_args,600),
                   ("phase_and_B","amplitude_phase_distance_c813950b.py",common+state_args,600)]
            for current,script,options,limit in tasks:
                dest=area/(current+".json")
                run_stage(current,[sys.executable,str(scripts/script),*options,"--out",str(dest)],
                          scripts.parent,env,limit,record["stages"])
                d=json.loads(dest.read_text())
                if current=="selfcheck":
                    if d.get("equilibria_solved")!=0 or len(d.get("exact_saved_jets",[]))!=2:
                        raise ValueError("Unexpected selfcheck output")
                else:
                    source=d.get("reader_source_commit",d.get("source_commit"))
                    rows=d.get("records",[])
                    state=d.get("state") if current=="five_thicknesses" else (rows[0].get("state") if len(rows)==1 else None)
                    if (source!=READER or str(d.get("source_run"))!=RUN or d.get("source_receipt_sha256")!=receipt_hash or
                            not state or state.get("sha256")!=STATE or
                            (current=="five_thicknesses" and [r["h_mm"] for r in rows]!=[.1,.2,.4,.6,.8])):
                        raise ValueError("Unexpected readback provenance")
                target=work/"out"/(PREFIX+"_"+current+".json")
                # The generic publisher interprets a top-level records[].state
                # as a pointer into WORK/states. This readback used first/states.
                if current=="phase_and_B":
                    atomic_json(target,dict(reader_result_sha256=sha(dest),reader_source=READER,result=d))
                else:
                    tmp=target.with_name(target.name+".tmp")
                    shutil.copyfile(dest,tmp)
                    os.replace(tmp,target)
                record["outputs_sha256"][target.name]=sha(target)
                atomic_json(status,record)
            record["status"]="completed"
        except Exception as e:
            record.update(status="failed",failed_stage=current,error_type=type(e).__name__)
        atomic_json(status,record)
        print(json.dumps(dict(event=PREFIX,status=record["status"],stage=record.get("failed_stage"),
                              outputs=len(record["outputs_sha256"]))),flush=True)


def maybe_saved_readback(args):
    """Non-throwing optional call before the normal small-receipt publisher."""
    try:
        work=eligible(args)
        if work is None:
            return
        receipt_hash=original(work)
        if receipt_hash is not None:
            run_once(work,receipt_hash)
    except Exception as e:
        print(json.dumps(dict(event=PREFIX,status="launcher_error",error_type=type(e).__name__)),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ("stage","label","out","states"):
        parser.add_argument("--"+arg,required=True)
    maybe_saved_readback(parser.parse_args())
