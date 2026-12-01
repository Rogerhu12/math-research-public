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
    "engine": ("2026-12-01-unit311-whole-Xi-two-cubic-charts-eight-ordinary-8542.sing",
             "b06dd4264fe30a251a5e9262fafd5603e1bf73ae", 29153,
             "97a5dd60d9ecbcadabf1c3cb2af6b52db9fc3eef87cdcca25865e2f18c214173"),
    "entry": ("2026-12-01-unit311-whole-Xi-two-cubic-charts-eight-entry-8542.py",
             "1108805a39d5f83d3b92b94820d976c11d32e80e", 5262,
             "b725875846bcb0a6ac2633b64a2bd37523ab17470130b6f6bcd59dff74720b4c"),
    "input": ("2026-12-01-unit311-whole-Xi-two-cubic-charts-eight-input-8542.json",
             "c38d618e2cb3332183db273bba77c39fff0973d3", 1959,
             "07601295db7dd5302a08e1c529e262dec8f5cd4ce509890efab2cb0ae71dfa86"),
    "proof": ("2026-12-01-unit311-whole-Xi-two-cubic-charts-eight-ordinary-input-proof-8542.md",
             "3328b4c197d4be790b29b32be2e7a04c1e1de820", 19059,
             "45e7860b68c4d744c077393d46ff4ac25d7982cdc651ad8d1e0bd8fe22c5c6b1"),
}
READMES = {
    "README.md": "7995ed481ede27c17bd5bc67b80604612403a328",
    TOPIC + "README.md": "5fbd905291dd044c88d35bd9c07ac0e586ff795a",
}
VERSION = "1:4.3.2-p10+ds-1.1build1"
CERT = "/tmp/R150-whole-Xi-two-cubics-all-eight-original-module-DAG.txt"
CAP = 65536
ENDINGS = {
    "MEMBER_BOTH_WHOLE_XI_ORDINARY_EIGHT_CHARTS",
    "COMPLETE_WHOLE_XI_EIGHT_CHARTS_WITH_NONMEMBER",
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
          entry.get("pid")==child_pid and entry.get("input_bytes")==1959 and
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
    stage("TRUE_WHOLE_XI_EIGHT_OVER_ORDERED_QUADRATIC")
    vals,sd = take(r"NUMERATOR_DEGREES ([-0-9 ,]+) supportDegree=(\d+)")
    degrees = [int(x.strip()) for x in vals.split(",")]
    check(len(degrees)==8 and all(x>=-1 for x in degrees) and degrees[0]>=3 and degrees[7]>=0,
          "eight unabridged original numerator degrees")
    support_degree=int(sd)
    check(support_degree>0,"ordered physical support")
    stage("ALL_EIGHT_ORDINARY_ORIGINAL_DENOMINATORS")
    rd,width,slots=take(r"GLOBAL_NORM resDegree=(\d+) width=(\d+) nativeSlots=(\d+)")
    res_degree=int(rd)
    check(0<=res_degree<=102 and int(width)==3 and int(slots)==11,"wrong actual global norm census")
    stage("THREE_BY_THREE_GLOBAL_NORM_AND_BOTH_PHYSICAL_ENDPOINTS")
    charts=[]
    for side in (3,0):
        side0,d,r,ks,sl,eh=take(r"CHART_MONIC side=(\d+) pureDegree=(\d+) ambientRank=(\d+) purePower=(\d+) slope=(\d+) supportQDegrees=(\d+)")
        pure_degree,ambient,kstrip,slope,ordered_degrees=map(int,(d,r,ks,sl,eh))
        check(int(side0)==side and 0<=pure_degree<=res_degree and ambient==3*pure_degree
              and 0<=kstrip<=res_degree-pure_degree and 0<=slope<=pure_degree,
              "chart pure resultant or monic rank")
        stage("WHOLE_CHART_"+str(side)+"_NORMALIZED_SOURCE_AND_PHYSICAL_RETURNS")
        side0,src,cols=take(r"CHART_COLUMNS side=(\d+) originalSources=(\d+) products=(\d+)")
        columns=int(cols)
        check(int(side0)==side and int(src)==8 and columns==8*ambient,"complete original product matrix")
        stage("WHOLE_CHART_"+str(side)+"_ALL_ORIGINAL_BASIS_MULTIPLES")
        side0,p,r,b,n,e=take(r"CHART_MODULE side=(\d+) pivots=(\d+) genericRank=(\d+) torsionBound=(\d+) fixedExponent=(\d+) euclidEdges=(\d+)")
        pivots,generic_rank,torsion_bound,exponent,euclid_edges=map(int,(p,r,b,n,e))
        check(int(side0)==side and 0<=pivots<=ambient and generic_rank==ambient-pivots
              and exponent==generic_rank+torsion_bound and (pivots>0 or torsion_bound==0)
              and (columns>0 or euclid_edges==0),"chart actual Hermite and fixed power")
        stage("WHOLE_CHART_"+str(side)+"_HERMITE_AND_ALL_REVERSE_ROWS")
        side0,ne,nb,no,ex,hp,me=take(r"CHART_BINARY side=(\d+) edges=(\d+) bits=(\d+) ones=(\d+) supportExponent=(\d+) physicalPower=(\d+) member=([01])")
        ne,nb,no,ex,hp,me=map(int,(ne,nb,no,ex,hp,me))
        check(int(side0)==side and nb==exponent.bit_length() and no==exponent.bit_count()
              and ne==2+nb+no and ex==exponent and hp==kstrip+(1+(side==0)+ordered_degrees)*exponent
              and (exponent>0 or me==1),"complete binary and physical original powers")
        stage("WHOLE_CHART_"+str(side)+"_ALL_BINARY_EDGES_ORDINARY_GLOBAL_RETURN")
        charts.append({"side":side,"pure_degree":pure_degree,"ambient_rank":ambient,"pure_payment_exponent":kstrip,
                       "slope":slope,"ordered_support_degrees":ordered_degrees,"original_columns":columns,
                       "pivots":pivots,"generic_rank":generic_rank,"torsion_dimension_bound":torsion_bound,
                       "fixed_exponent":exponent,"euclid_edges":euclid_edges,"binary_edges":ne,"binary_bits":nb,
                       "binary_ones":no,"physical_endpoint_power_if_member":hp,"member":bool(me)})
    lead,trail,ge=take(r"JOINT_ORDINARY_COVER leading=([01]) trailing=([01]) glueExponent=(-?\d+)")
    lead,trail,glue_exp=map(int,(lead,trail,ge))
    check(lead==int(charts[0]["member"]) and trail==int(charts[1]["member"]),"joint chart membership mismatch")
    pair=[chart["physical_endpoint_power_if_member"] for chart in charts]
    expected_glue=(0 if 0 in pair else sum(pair)-1) if lead and trail else -1
    check(glue_exp==expected_glue and charts[0]["ordered_support_degrees"]==charts[1]["ordered_support_degrees"],
          "joint original physical endpoint power")
    stage("TWO_FIXED_CHARTS_COMPLETE_ORIGINAL_EIGHT_DAG")
    take(r"CERTIFICATE_HASH_AND_BYTES")
    (digest,) = take(r"([0-9a-f]{64})\s+"+re.escape(CERT))
    (nbytes,) = take(r"(\d+)\s+"+re.escape(CERT))
    outcome,checks = take(r"TERMINAL ([A-Z_]+) checks=(\d+)")
    checks = int(checks)
    check(pos==len(lines) and outcome in ENDINGS,"incomplete or extra terminal output")
    check(checks==last,"terminal checks disagree with final mathematical phase")
    check((outcome=="MEMBER_BOTH_WHOLE_XI_ORDINARY_EIGHT_CHARTS")==bool(lead and trail),
          "terminal inconsistent with one or both charts")
    info = os.lstat(CERT)
    check(stat.S_ISREG(info.st_mode) and info.st_size==int(nbytes)>0,"certificate stat disagrees with hash/size lines")
    return {"outcome":outcome,"phases":phases,"checks":checks,"degrees":degrees,
            "support_degree":support_degree,"global_resultant_degree":res_degree,
            "charts":charts,"physical_glue_exponent":glue_exp,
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
    with tempfile.TemporaryDirectory(prefix="r150-whole-Xi-eight-two-charts-launch-") as scratch:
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
        ("PHASE ","GLOBAL_NORM ","CHART_MONIC ","CHART_COLUMNS ","CHART_MODULE ","CHART_BINARY ",
         "JOINT_ORDINARY_COVER ","NUMERATOR_DEGREES ",
         "FAILED ","TERMINAL ","CERTIFICATE_HASH_AND_BYTES"))]
    diagnostics=[line[:160] for line in raw_lines if re.search(
        r"\?|FAILED|error|fatal|exception|traceback|warning",line,re.I)][:6]
    receipt={"schema":"R150-whole-Xi-eight-two-charts-one-child-receipt-v1","main":commit,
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
    Path("/tmp/R150-whole-Xi-eight-two-charts-small-receipt.json").write_text(
        json.dumps(receipt,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    emit("SINGLE_REGISTERED_PROCESS_RECEIPT",receipt=receipt)
    return 0 if result is not None else 1

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as error:
        emit("TRANSPORT_FAILURE",reason=str(error)[:800])
        sys.exit(10)
