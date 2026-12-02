"""Run one numerical command while actually pulling and checking the two rules."""
import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import time


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--baseline",required=True)
    p.add_argument("--topic",required=True)
    p.add_argument("--record",type=Path,required=True)
    p.add_argument("--period",type=float,default=1800)
    p.add_argument("command",nargs=argparse.REMAINDER)
    a=p.parse_args()
    command=a.command
    if command and command[0]=="--":command=command[1:]
    if not command:p.error("a command after -- is required")
    records=[]
    def write():
        a.record.parent.mkdir(parents=True,exist_ok=True)
        tmp=a.record.with_suffix(".partial")
        tmp.write_text(json.dumps(records,indent=2)+"\n")
        tmp.replace(a.record)
    def git(*args):
        return subprocess.run(["git","-C",str(a.repo),*args],
                              text=True,stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT,timeout=180)
    def check():
        stamp=time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())
        try:
            pull=git("pull","--rebase","origin","main")
            if pull.returncode:
                records.append({"time":stamp,"actual_pull":False,"error":pull.stdout[-4000:]})
                write();print(records[-1],flush=True)
                return False
            head=git("rev-parse","HEAD")
            if head.returncode:raise RuntimeError(head.stdout)
            diff=git("diff",a.baseline,"HEAD","--","README.md",a.topic+"/README.md")
            if diff.returncode:raise RuntimeError(diff.stdout)
            row={"time":stamp,"actual_pull":True,"head":head.stdout.strip(),
                 "rules_unchanged":not bool(diff.stdout)}
            if diff.stdout:row["rules_diff"]=diff.stdout
            records.append(row);write();print(row,flush=True)
            if diff.stdout:raise ValueError("Research instructions changed; apply the recorded diff before continuing")
            return True
        except ValueError:
            raise
        except (subprocess.TimeoutExpired,OSError,RuntimeError) as e:
            records.append({"time":stamp,"actual_pull":False,"error":str(e)})
            write();print(records[-1],flush=True)
            return False
    retry=5.
    while not check():
        time.sleep(retry);retry=min(60.,2*retry)
    child=subprocess.Popen(command,start_new_session=True)
    due=time.monotonic()+min(a.period,1800)
    status=None
    try:
        while status is None:
            try:
                status=child.wait(timeout=min(30.,max(.1,due-time.monotonic())))
            except subprocess.TimeoutExpired:
                if time.monotonic()>=due:
                    ok=check()
                    due=time.monotonic()+(min(a.period,1800) if ok else 60.)
    except BaseException:
        os.killpg(child.pid,signal.SIGTERM)
        try:child.wait(timeout=20)
        except subprocess.TimeoutExpired:
            os.killpg(child.pid,signal.SIGKILL);child.wait()
        raise
    records.append({"command_finished":status,"time":time.strftime("%Y-%m-%d %H:%M:%S UTC",time.gmtime())})
    write()
    raise SystemExit(status if status>=0 else 128-status)


if __name__=="__main__":
    main()
