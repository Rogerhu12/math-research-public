"""Refine an accepted ruled prefix while preserving its physical meridian and radial metric."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main(a):
    origin=a.initial.resolve()
    one=json.loads((origin/"summary.json").read_text())
    if not one["solver_success"] or one["modes"]!=10:
        raise ValueError("Accepted M10 ruled field required")
    a.out.mkdir(parents=True,exist_ok=False)
    prev=origin
    for i,(m,tol) in enumerate(((10,2e-7),(11,2e-7),(12,2e-7),(14,1e-7),(16,5e-8),(20,2e-8),(24,2e-8),(24,5e-9))):
        dest=a.out/("step-%03d"%(i+1))
        cmd=[sys.executable,"-u",Path(__file__).with_name("ruled_bvp.py"),"--source",a.source,"--restart",prev,
             "--freeze",origin,"--out",dest,"--q",str(one["actual_primary"]),"--modes",str(m),"--angular","512",
             "--offset",str(one["offset"]),"--tol",str(tol)]
        subprocess.run(cmd,check=True)
        rec=json.loads((dest/"summary.json").read_text())
        if not rec["solver_success"] or rec["peak"]!=one["peak"] or not rec["fixed"]:
            raise RuntimeError("The imposed fixed-metric refinement was not recovered")
        (dest/"accepted-ready").write_text("ready\n")
        prev=dest


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("out","source","initial"):p.add_argument("--"+key,type=Path,required=True)
    main(p.parse_args())
