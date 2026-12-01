#!/usr/bin/env python3
# Transport only. No mathematical import, pilot, AST or retry.
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import selectors
import signal
import stat
import subprocess
import sys
import tempfile
import time

TOPIC = "topics/invariant-subspace-problem/"
NOTES = TOPIC + "notes/"
PINS = {
    "engine": ("2026-12-01-unit311-single-N-qX-nine-module-ordinary-8542.sing",
             "17148c07b9f13bc7ea76ebf50654611c91c52306", 21773,
             "d775783dad296dd3dcc894cdfd675607ecfb021a10f7a262c4dee81a3355eb53"),
    "entry": ("2026-12-01-unit311-single-N-qX-nine-module-entry-8542.py",
             "20998c2b639df73004a4b6eb884bc731a9cc4f44", 4809,
             "df751fe87a452be22dae3558f92acc0f975c72d71792b044f65120061241f3db"),
    "input": ("2026-12-01-unit311-single-N-qX-nine-module-input-8542.json",
             "6659e6358788baaf96ce31285df3c8397f9ab047", 1776,
             "8c7f48cca00a15546ad204d265de28d81781f118da6da5e13bd8e944fcdb786f"),
    "proof": ("2026-12-01-unit311-single-N-qX-nine-module-ordinary-input-proof-8542.md",
             "9aa18c071504569385f233f05e84bd8600034ae1", 19633,
             "c7a8be2b74dc253010c8fcf76663db79e97c8b61c50eb95d42e7196128757669"),
}
READMES = {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    TOPIC + "README.md": "5fbd905291dd044c88d35bd9c07ac0e586ff795a",
}
VERSION = "1:4.3.2-p10+ds-1.1build1"
CERT = "/tmp/R150-single-N-qX-nine-full-ordinary-module-DAG.txt"
CAP = 65536
ENDINGS = {
    "MEMBER_FULL_NINE_ORDINARY_MODULE_DAG",
    "NONMEMBER_COMPLETE_NINE_ORDINARY_MODULE_FORM",
}

def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def emit(phase, **fields):
    print(json.dumps({"phase":phase,"utc":utc(),**fields},sort_keys=True,
                     separators=(",",":")),flush=True)

def meta(data):
    return {"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}

def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def check(ok, message):
    if not ok:
        raise ValueError(message)

def run_text(argv):
    proc = subprocess.run(argv,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,check=False)
    check(proc.returncode==0,"transport command failed: "+argv[0]+" "+str(proc.returncode))
    return proc.stdout.decode("utf-8","strict").strip()

def validate(stdout, stderr, child_pid, input_hash, row_pins):
    check(not stderr, "child wrote stderr")
    txt = stdout.decode("utf-8","strict")
    check(not re.search(r"\?|FAILED|(?:^|[^a-z])(?:error|fatal|exception|traceback|warning)(?:[^a-z]|$)",
                        txt,re.IGNORECASE),"full stdout contains interpreter diagnostic")
    lines = [s.strip() for s in txt.splitlines() if s.strip()]
    check(bool(lines),"empty stdout")
    entry = json.loads(lines[0])
    check(entry.get("phase")=="EXACT_JSON_CONSUMED_SINGLE_PID_EXEC" and
          entry.get("pid")==child_pid and entry.get("input_bytes")==1776 and
          entry.get("input_sha256")==input_hash and
          entry.get("entry_sha256")==row_pins["entry"]["sha256"] and
          entry.get("engine_sha256")==row_pins["engine"]["sha256"] and
          0<=entry.get("elapsed_seconds",-1)<900,"wrong actual stdin/entry identity")
    pos = 1
    def take(pattern):
        nonlocal pos
        check(pos<len(lines),"missing "+pattern)
        match = re.fullmatch(pattern,lines[pos])
        check(match is not None,"unexpected stage at line "+str(pos+1)+": "+lines[pos][:160])
        pos += 1
        return match.groups()
    last = 0
    phases = []
    def stage(name):
        nonlocal last
        (count,) = take(r"PHASE "+name+r" checks=(\d+)")
        count = int(count)
        check(count>last,"nonincreasing stage checks")
        last = count
        phases.append({"phase":name,"checks":count})
    stage("TRUE_NINE_SINGLE_SELF_ORDERED_PARENTS")
    vals,sd = take(r"NUMERATOR_DEGREES ([-0-9 ,]+) supportDegree=(\d+)")
    degrees = [int(x.strip()) for x in vals.split(",")]
    check(len(degrees)==9 and all(x>=-1 for x in degrees) and degrees[0]>=3 and degrees[1]>=5,
          "nine real source degrees and unabridged physical resultant parents")
    support_degree=int(sd)
    check(support_degree>=1,"actual ordered support degree")
    stage("ALL_NINE_AND_TWELVE_PHYSICAL_DENOMINATORS")
    rd,dd,ar,ps,sl = take(r"MONIC_CORE resDegree=(\d+) pureDegree=(\d+) ambientRank=(\d+) purePower=(\d+) slope=(\d+)")
    res_degree,pure_degree,ambient,strip_count,slope=map(int,(rd,dd,ar,ps,sl))
    check(0<=pure_degree<=res_degree<=38 and ambient==3*pure_degree and
          0<=strip_count<=res_degree-pure_degree and 0<=slope<=pure_degree,
          "wrong true residual/ambient rank or pure factor payment")
    stage("EIGHT_SYLVESTER_COFACTORS_AND_SUPPORTED_MONIC_CORE")
    stage("BOTH_STRUCTURE_ROWS_AND_ALL_HOMOGENEOUS_PHYSICAL_RETURNS")
    rank0,sources0,cols0=take(r"IDEAL_COLUMNS ambientRank=(\d+) originalSources=(\d+) products=(\d+)")
    columns=int(cols0)
    check(int(rank0)==ambient and int(sources0)==9 and columns==9*ambient,
          "full products of all nine parents by every basis vector")
    stage("ALL_NINE_TIMES_EVERY_AMBIENT_BASIS_AND_STRUCTURE_QUOTIENTS")
    piv,rh,bt,fp,eu = take(r"MODULE_BASIS pivots=(\d+) genericRank=(\d+) torsionBound=(\d+) fixedExponent=(\d+) euclidEdges=(\d+)")
    pivots,generic_rank,torsion_bound,exponent,euclid_edges=map(int,(piv,rh,bt,fp,eu))
    check(0<=pivots<=ambient and generic_rank==ambient-pivots and exponent==generic_rank+torsion_bound and
          (pivots>0 or torsion_bound==0) and (columns>0 or euclid_edges==0),
          "actual one-variable module pivot and complete support-power census")
    stage("TRUE_IDEAL_HERMITE_BASIS_AND_EVERY_ORIGINAL_REVERSE_EDGE")
    ne,nb,no,ex,kp=take(r"ALL_BINARY_EDGES count=(\d+) bits=(\d+) ones=(\d+) supportExponent=(\d+) pureExponent=(\d+)")
    n_edges,n_bits,n_ones=map(int,(ne,nb,no))
    check(n_bits==exponent.bit_length() and n_ones==exponent.bit_count() and
          n_edges==2+n_bits+n_ones and int(ex)==exponent and int(kp)==strip_count,
          "wrong full binary exponent, ordinary DAG edges or physical support powers")
    stage("EVERY_BINARY_EDGE_HAS_ONE_COMMON_PAYMENT_AND_ORIGINAL_DAG")
    take(r"CERTIFICATE_HASH_AND_BYTES")
    (digest,) = take(r"([0-9a-f]{64})\s+"+re.escape(CERT))
    (nbytes,) = take(r"(\d+)\s+"+re.escape(CERT))
    outcome,checks = take(r"TERMINAL ([A-Z_]+) checks=(\d+)")
    checks = int(checks)
    check(pos==len(lines) and outcome in ENDINGS,"incomplete or extra terminal output")
    check(checks==last,"terminal checks disagree with final mathematical phase")
    check(exponent>0 or outcome=="MEMBER_FULL_NINE_ORDINARY_MODULE_DAG",
          "unit basis cannot yield nonzero normal form")
    info = os.lstat(CERT)
    check(stat.S_ISREG(info.st_mode) and info.st_size==int(nbytes)>0,"certificate stat disagrees with hash/size lines")
    return {"outcome":outcome,"phases":phases,"checks":checks,"degrees":degrees,
            "support_degree":support_degree,"eliminant_degree":res_degree,
            "stripped_pure_degree":pure_degree,"ambient_rank":ambient,"slope":slope,
            "pure_payment_exponent":strip_count,"original_columns":columns,"pivots":pivots,
            "generic_rank":generic_rank,"torsion_dimension_bound":torsion_bound,"euclid_edges":euclid_edges,
            "binary_edges":n_edges,"binary_bits":n_bits,"binary_ones":n_ones,"support_exponent":exponent,
            "certificate_bytes":int(nbytes),"certificate_sha256":digest}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",required=True)
    parser.add_argument("--launcher-sha256",required=True)
    args=parser.parse_args()
    repo=Path(args.repo).resolve()
    launcher_path=Path(__file__).resolve()
    check(repo in launcher_path.parents,"launcher must be checked out from main")
    before=launcher_path.read_bytes()
    check(meta(before)["sha256"]==args.launcher_sha256,"unregistered outer launcher")
    def git(*args):
        return run_text(["git","-C",str(repo),*args])
    check(git("branch","--show-current")=="main","not on the actual main branch")
    started_pull=utc()
    pull_output=git("pull","--rebase","origin","main")
    pull_done=utc()
    commit=git("rev-parse","HEAD")
    check(launcher_path.read_bytes()==before,"main pull changed running launcher")
    read_records=[]
    for rel,expected in READMES.items():
        data=(repo/rel).read_bytes()
        actual=blob(data)
        tracked=git("rev-parse","HEAD:"+rel)
        read_records.append({"path":rel,"blob":actual,"expected_blob":expected,
                             "tracked_blob":tracked,"utc":utc(),**meta(data)})
    if any(r["blob"]!=r["expected_blob"] or r["blob"]!=r["tracked_blob"] for r in read_records):
        emit("RULES_CHANGED_NO_MATH",main=commit,readmes=read_records,
             pull_started_utc=started_pull,pull_completed_utc=pull_done)
        return 13
    records={}
    paths={}
    input_bytes=None
    for label,(leaf,expected,size,digest) in PINS.items():
        rel=NOTES+leaf
        path=repo/rel
        paths[label]=path
        data=path.read_bytes()
        check(blob(data)==expected and len(data)==size and meta(data)["sha256"]==digest
              and git("rev-parse","HEAD:"+rel)==expected,"wrong "+label+" bytes in main")
        records[label]={"blob":expected,"path":rel,**meta(data)}
        if label=="input":
            input_bytes=data
    require_version={}
    for package in ("singular","singular-ui"):
        version=run_text(["dpkg-query","-W","-f="+chr(36)+"{Version}",package])
        check(version==VERSION,"unregistered Ubuntu package "+package)
        require_version[package]=version
    check(run_text(["dpkg","--print-architecture"])=="amd64","wrong package architecture")
    os_release=Path("/etc/os-release").read_text()
    check('VERSION_ID="24.04"' in os_release,"wrong Ubuntu version")
    parsed=json.loads(input_bytes)
    check(parsed["certificate"]==CERT and not os.path.lexists(CERT),"certificate path precondition")
    check(parsed["engine_sha256"]==records["engine"]["sha256"] and
          parsed["entry_sha256"]==records["entry"]["sha256"],"JSON binding")
    emit("REGISTERED_PULL_AND_READ_COMPLETE",main=commit,
         pull_started_utc=started_pull,pull_completed_utc=pull_done,
         pull_output=pull_output[-400:],readmes=read_records,registered=records,
         launcher=meta(before),packages=require_version)
    # Positive allow-list. The algebra child gets no Actions token/secret, Git
    # auth variable, Python user path, SSH agent socket, or Git checkout config.
    child_env={"PATH":"/usr/bin:/bin","LANG":"C","LC_ALL":"C","PYTHONUNBUFFERED":"1",
               "PYTHONNOUSERSITE":"1","OMP_NUM_THREADS":"1","OPENBLAS_NUM_THREADS":"1"}
    if os.environ.get("LD_LIBRARY_PATH"):
        child_env["LD_LIBRARY_PATH"]=os.environ["LD_LIBRARY_PATH"]
    clock=time.monotonic()
    start_utc=utc()
    streams={k:{"bytes":0,"hash":hashlib.sha256(),"prefix":bytearray()} for k in ("stdout","stderr")}
    captured=0
    total=0
    limit_hit=False
    timed_out=False
    kill_sent=False
    stdin_returned=None
    stdin_closed=False
    stdin_error=None
    with tempfile.TemporaryDirectory(prefix="r150-single-N-qX-nine-launch-") as scratch:
        child=subprocess.Popen([sys.executable,"-I","-u",str(paths["entry"]),str(paths["engine"])],
                               cwd=scratch,env=child_env,stdin=subprocess.PIPE,
                               stdout=subprocess.PIPE,stderr=subprocess.PIPE,bufsize=0,
                               start_new_session=True)
        try:
            stdin_returned=child.stdin.write(input_bytes)
            child.stdin.close()
            stdin_closed=True
        except (BrokenPipeError,OSError) as error:
            stdin_error=type(error).__name__+": "+str(error)
            try: child.stdin.close()
            except OSError: pass
        status=None
        usage=None
        with selectors.DefaultSelector() as sel:
            for key,pipe in (("stdout",child.stdout),("stderr",child.stderr)):
                os.set_blocking(pipe.fileno(),False)
                sel.register(pipe,selectors.EVENT_READ,key)
            while status is None or sel.get_map():
                now=time.monotonic()
                if now-clock>=960 and not timed_out:
                    timed_out=True
                if (limit_hit or timed_out) and not kill_sent:
                    try: os.killpg(child.pid,signal.SIGKILL)
                    except ProcessLookupError: pass
                    kill_sent=True
                if status is None:
                    pid,st,ru=os.wait4(child.pid,os.WNOHANG)
                    if pid==child.pid:
                        status,usage=st,ru
                        child.returncode=os.waitstatus_to_exitcode(status)
                if not sel.get_map():
                    if status is None: time.sleep(0.02)
                    continue
                for ready,_ in sel.select(0.05):
                    try: data=os.read(ready.fileobj.fileno(),16384)
                    except BlockingIOError: continue
                    if not data:
                        sel.unregister(ready.fileobj)
                        ready.fileobj.close()
                        continue
                    stream=streams[ready.data]
                    stream["hash"].update(data); stream["bytes"]+=len(data)
                    total+=len(data)
                    keep=min(max(0,CAP-captured),len(data))
                    stream["prefix"].extend(data[:keep])
                    captured+=keep
                    if total>CAP: limit_hit=True
    end_utc=utc()
    elapsed=time.monotonic()-clock
    stream_meta={k:{"bytes":v["bytes"],"sha256":v["hash"].hexdigest()} for k,v in streams.items()}
    out=bytes(streams["stdout"]["prefix"])
    err=bytes(streams["stderr"]["prefix"])
    result=None
    rejection=None
    try:
        check(not limit_hit and total<=CAP,"combined full child streams exceed 65536 bytes")
        check(not timed_out and child.returncode==0,"nonzero process exit or external timeout")
        check(stdin_returned==len(input_bytes) and stdin_closed and stdin_error is None,
              "exact stdin was not written and closed")
        result=validate(out,err,child.pid,records["input"]["sha256"],records)
    except (OSError,ValueError,TypeError,IndexError) as error:
        rejection=str(error)
    # Short registered metadata only. Never print arbitrary non-protocol child
    # lines, which might contain a huge polynomial after an interpreter error.
    raw_lines=out.decode("utf-8","replace").splitlines()
    stage_lines=[line[:256] for line in raw_lines if line.startswith(
        ("PHASE ","MONIC_CORE ","IDEAL_COLUMNS ","MODULE_BASIS ","ALL_BINARY_EDGES ","NUMERATOR_DEGREES ",
         "FAILED ","TERMINAL ","CERTIFICATE_HASH_AND_BYTES"))]
    diagnostics=[line[:160] for line in raw_lines if re.search(
        r"\?|FAILED|error|fatal|exception|traceback|warning",line,re.I)][:6]
    receipt={"schema":"R150-single-N-qX-nine-module-one-child-receipt-v1","main":commit,
             "process_attempt":1,"pid":child.pid,"start_utc":start_utc,"end_utc":end_utc,
             "wall_seconds":elapsed,"returncode":child.returncode,"outer_killed":timed_out,
             "stream_cap":CAP,"stream_cap_exceeded":limit_hit,"streams":stream_meta,
             "stdin_bytes":len(input_bytes),"stdin_write_returned":stdin_returned,
             "stdin_close_succeeded":stdin_closed,"stdin_error":stdin_error,
             "maximum_RSS_KiB":usage.ru_maxrss,"user_seconds":usage.ru_utime,
             "system_seconds":usage.ru_stime,"readmes":read_records,"registered":records,
             "packages":require_version,"launcher":meta(before),"observed_protocol":stage_lines,
             "diagnostics":diagnostics,"stderr_excerpt":err[:512].decode("utf-8","replace"),
             "terminal":result,"rejection":rejection,
             "payload_policy":"certificate only in runner /tmp, no artifact or repository upload"}
    Path("/tmp/R150-single-N-qX-nine-module-small-receipt.json").write_text(
        json.dumps(receipt,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    emit("SINGLE_REGISTERED_PROCESS_RECEIPT",receipt=receipt)
    return 0 if result is not None else 1

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as error:
        emit("TRANSPORT_FAILURE",reason=str(error)[:800])
        sys.exit(10)
