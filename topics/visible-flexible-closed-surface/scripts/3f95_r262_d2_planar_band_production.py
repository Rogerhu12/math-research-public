"""Run a frozen D2 band proof and refresh both repository rules every forty minutes."""
import argparse
import datetime
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import threading

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("direct",BASE/"3f95_root_complete_direct_run.py")
D=importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
B=D.B


class Run(D.Run):
    def identities(self):
        # Keep private content inside the process. The underlying reader emits
        # only the public README diff and the three rule hashes on a change.
        pub,priv,rules=B.Run.identities(self)
        queue=self.git(self.priv,"show","origin/main:QUEUE.md").stdout
        own=[line for line in queue.splitlines() if "visible-flexible-closed-surface" in line]
        if len(own)!=1 or D.SESSION not in own[0] or "进行中" not in own[0]:
            raise RuntimeError("own private queue entry needs review")
        return pub,priv,rules

    def handoff(self):
        pub,priv,rules=self.identities()
        now=datetime.datetime.now(datetime.timezone.utc)
        pathname=B.TOPIC+"/HANDOFF.md"
        path=self.pub/pathname
        line=("最新规则核对："+now.strftime("%Y-%m-%d %H:%M UTC")+"，D2带证书runner实际公pull/rebase "
              +pub+"；私成功pull "+priv+"。三README无差异，本题QUEUE仍本会话进行中；run"+self.run_id+"。")
        text,n=re.subn(r"^最新规则核对：[^\n]*",line,path.read_text(),flags=re.M)
        if n!=1:
            raise RuntimeError("unique rules record required")
        text=re.sub(r"下一≤[0-9:]+ UTC","下一≤"+(now+datetime.timedelta(minutes=50)).strftime("%H:%M")+" UTC",text)
        if len(text.encode())>=10000:
            raise RuntimeError("handoff requires compaction")
        path.write_text(text)
        B.emit("actual-literal-dual-pull-read",utc=now.isoformat(),public=pub,private=priv,
               readme_blobs=rules,own_queue="verified",private_output="captured")
        return pathname

    def main(self):
        self.clone(self.pub,"https://github.com/Rogerhu12/math-research-public.git")
        self.clone(self.priv,"https://github.com/Rogerhu12/math-research.git")
        self.refresh()
        threading.Thread(target=self.watch,daemon=True).start()
        self.execute("fixed-planar-band",[
            self.python,"-u",str(self.source/Path(__file__).name),
            "--science",str(self.source),"--output",str(self.directory/"proofs"),
            "--case",self.case],report=False)


def scientific(source,output,name):
    output.mkdir(parents=True,exist_ok=True)
    packet=output/"field"
    subprocess.run(["node",str(source/"3f95_r262_d2_planar_band_export.cjs"),name,
                    "128" if name=="eight" else "96","224",str(packet)],check=True)
    header=json.loads((packet/"identity.json").read_text())
    sha=header["sha256"]
    cover=source/"3f95_r262_d2_planar_band_cover.py"
    # Reserve is the primary curvature field. The other cases use their observed
    # diameter budgets and therefore their own admissible curvature limits.
    limits={"reserve":("2.641","3.785"),"smooth":("2.644","3.782"),"eight":("2.647","3.775")}
    k,d=limits[name]
    results={}
    for mode,levels in (
        ("gram",[(1536,8,1),(1536,8,3),(3072,8,3),(3072,8,3)]),
        ("geometry",[(6144,8,1),(12288,8,2),(24576,8,2),(32768,8,2)]),
    ):
        parent=None
        for level,(angles,split,depth) in enumerate(levels):
            report=output/(mode+"-"+str(level)+".json")
            argv=[sys.executable,"-u",str(cover),str(packet),str(report),
                  "--expected",sha,"--mode",mode,"--angles",str(angles),"--split",str(split),
                  "--depth",str(depth),"--diameter-limit",d,"--curvature-limit",k]
            if parent is not None:
                argv+=["--resume",str(parent)]
            proc=subprocess.run(argv)
            if proc.returncode not in (0,1) or not report.is_file():
                raise RuntimeError(mode+" computation did not return its proof receipt")
            row=json.loads(report.read_text())
            if row["identity"]!=sha or row["mode"]!=mode or row["first"]!=0 or row["last"]!=224:
                raise RuntimeError("wrong proof output")
            if bool(row["failed"])!=(proc.returncode==1):
                raise RuntimeError("exit and uncovered partition disagree")
            results[mode]={"sha":B.digest(report),"whole":row["whole"],"failed":len(row["failed"]),
                           "leaves":row["leaves"],"upper_gram":row["max_paid_gram"],
                           "diameter":row["max_paid_diameter"],"min_sylvester":row["min_paid_sylvester"],
                           "max_curvature_goal":k,"material_lower":row["material_lower"]}
            if row["whole"]:
                break
            parent=report
    complete=all(row["whole"] for row in results.values())
    B.emit("D2-actual-fixed-whole-band-terminal",field=sha,case=name,all_complete=complete,
           receipts=results,full_closed_surface=False)
    return int(not complete)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",type=Path);parser.add_argument("--out",type=Path)
    parser.add_argument("--science",type=Path);parser.add_argument("--output",type=Path)
    parser.add_argument("--case",choices=("reserve","smooth","eight"),default="reserve")
    args=parser.parse_args()
    if args.science is not None:
        raise SystemExit(scientific(args.science,args.output,args.case))
    job=Run(args.source,args.out)
    job.case=args.case
    try:
        job.main()
    finally:
        job.stop.set()
