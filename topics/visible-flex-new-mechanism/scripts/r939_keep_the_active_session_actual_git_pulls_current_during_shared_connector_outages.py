"""Keep the authorized active session synchronized despite connector outages.

This job has a finite lifetime and creates no recurring schedule. Each cycle
runs real sparse git clones/pulls and the previously used README comparisons.
The only repository mutation is the existing two-field HANDOFF update.
"""
import datetime,json,os,subprocess,sys,tempfile,time
from pathlib import Path

def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

source=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
started=time.monotonic();deadline=started+320*60
report=dict(started_at=utc(),run_id=os.environ["GITHUB_RUN_ID"],
            interval_seconds=1200,maximum_minutes=320,scientific_evaluations=0,cycles=[])
def checkpoint():
    (out/"maintainer-summary.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
number=0;retry_delay=60;next_at=started
while time.monotonic()<deadline:
    while time.monotonic()<min(next_at,deadline):
        time.sleep(min(30,max(0,min(next_at,deadline)-time.monotonic())))
    if time.monotonic()>=deadline:break
    number+=1;cycle=out/("cycle-"+str(number).zfill(3));cycle.mkdir()
    begin=time.monotonic();row=dict(cycle=number,started_at=utc())
    print("NATIVE_MAINTAINER_CYCLE_BEGIN",json.dumps(row),flush=True)
    with tempfile.TemporaryDirectory(prefix="visible-native-session-",dir=os.environ["RUNNER_TEMP"]) as scratch:
        env=dict(os.environ,RUNNER_TEMP=scratch,STAGED_BRANCH="main")
        answer=subprocess.run([sys.executable,str(source)],env=env,cwd=cycle)
    row.update(exit_code=answer.returncode,completed_at=utc(),elapsed_seconds=time.monotonic()-begin)
    receipt=cycle/"publication-receipt.json"
    saved=json.loads(receipt.read_text()) if receipt.exists() else {}
    row["native_receipt"]=saved
    report["cycles"].append(row);checkpoint()
    print("NATIVE_MAINTAINER_CYCLE_END",json.dumps(row,ensure_ascii=False,separators=(",",":")),flush=True)
    if saved.get("pushed"):
        retry_delay=60;next_at=begin+1200
    else:
        reason=saved.get("error","")
        if "README changed" in reason or "Queue no longer records this ongoing session" in reason:
            report["stop_reason"]=reason
            break
        next_at=time.monotonic()+retry_delay
        retry_delay=min(300,2*retry_delay)
report["completed_at"]=utc()
report.setdefault("stop_reason","finite 320-minute session task ended; the active researcher must continue synchronization")
checkpoint()
print("NATIVE_MAINTAINER_STOPPED",json.dumps(report,ensure_ascii=False,separators=(",",":")),flush=True)
