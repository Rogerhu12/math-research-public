"""Send every accepted ruled-boundary solution to the live artifact uploader."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main(a):
    out=a.out
    out.mkdir(parents=True,exist_ok=False)
    previous=a.initial
    label=0
    reached=0.0
    first=True
    for target,m in ((.025,4),(.04,5),(.06,6),(.08,6),(.1,8),(.12,8),(.14,10),(.15,10),(.16,10),(.17,12),(.18,12),(.18,16),(.18,20),(.18,24)):
        attempt=target
        while True:
            label+=1
            dest=out/("step-%03d"%label)
            cmd=[sys.executable,"-u",Path(__file__).with_name("ruled_bvp.py"),"--source",a.source,"--restart",previous,"--out",dest,
                 "--q",str(attempt),"--modes",str(m),"--angular","384","--offset",str(a.offset)]
            if first:cmd.append("--original")
            ok=subprocess.run(cmd).returncode==0
            if ok:
                (dest/"accepted-ready").write_text("ready\n")
                previous=dest;first=False;reached=attempt
                if target-attempt<1e-9:break
                attempt=target
            else:
                if first or attempt-reached<.001:
                    raise RuntimeError("No accepted ruled continuation at "+str(attempt))
                attempt=.5*(attempt+reached)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("out","source","initial"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--offset",type=float,default=.008)
    main(p.parse_args())
