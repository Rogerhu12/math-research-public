"""Run the native two-turn branch, persisting full accepted fields between continuation steps."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time


def parameters(path):
    return json.loads((path/"summary.json").read_text())


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--turn-caps",nargs=2,type=float,default=[1.5,1.9])
    ap.add_argument("--linear-peak",type=float,default=.5457011374237413)
    ap.add_argument("--source-step",type=Path)
    ap.add_argument("--regular-pole",action="store_true")
    a=ap.parse_args()
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    solver=Path(__file__).with_name("polar_shoulder.py" if a.regular_pole else "solve.py")
    count=0
    def attempt(q,modes,tol,prior,freeze=None):
        nonlocal count
        count+=1
        dest=out/("step-%03d"%count)
        cmd=[sys.executable,"-u",solver,"--source",a.source,"--out",dest,"--q",str(q),
             "--modes",str(modes),"--tol",str(tol),"--turn-caps",*map(str,a.turn_caps),"--linear-peak",str(a.linear_peak)]
        if prior is not None:
            cmd.extend(["--restart",prior])
        if freeze is not None:
            cmd.extend(["--fixed","--freeze",freeze])
        print(json.dumps(dict(event="begin",step=count,q=q,m=modes,fixed=freeze is not None)),flush=True)
        p=subprocess.run(cmd)
        if p.returncode or not (dest/"summary.json").is_file() or not parameters(dest)["solver_success"]:
            return None
        # The uploader reads this ready marker only after both full arrays and their SHA manifest exist.
        (dest/"accepted-ready").write_text("ready\n")
        print(json.dumps(dict(event="accepted",directory=str(dest),step=count)),flush=True)
        return dest

    prev=None
    qold=0.0
    mold=0
    if a.source_step:
        prev=a.source_step.resolve()
        initial=parameters(prev)
        if initial["fixed"] or list(initial.get("turn_caps",(1.5,1.9)))!=a.turn_caps:
            raise ValueError("Incompatible source family")
        qold,mold=initial["requested_q"],initial["modes"]
        for higher in (12,16):
            lift=attempt(qold,higher,1e-6,prev)
            if lift is None:
                raise RuntimeError(f"Unable to lift accepted field from M={mold} to M={higher}")
            prev,mold=lift,higher
    for target,requested_modes in ((.025,4),(.045,6),(.06,6),(.08,8),(.10,8),(.12,8),(.14,10),
                             (.15,10),(.16,10),(.17,12),(.18,12)):
        requested_modes=max(mold,requested_modes)
        while target-qold>1e-9:
            nxt=target
            result=None
            while nxt-qold>=.001-1e-10:
                result=attempt(nxt,requested_modes,4e-6,prev)
                if result:
                    break
                if prev and requested_modes!=mold:
                    lift=attempt(qold,requested_modes,4e-6,prev)
                    if lift:
                        prev,mold=lift,requested_modes
                        continue
                nxt=(qold+nxt)/2
            if not result:
                raise RuntimeError(f"No accepted continuation to {target} from {qold}")
            prev,qold,mold=result,nxt,requested_modes

    freeze=prev
    fixed_results=[]
    # All these runs use the same radial metric, meridian angle and cut. The original fixed
    # formulation solves the primary support amplitude together with the higher coefficients.
    for modes,tol in ((12,5e-7),(16,1e-7),(20,5e-8),(24,2e-8),(24,5e-9)):
        stage=attempt(.18,modes,tol,prev,freeze)
        if stage is None:
            raise RuntimeError(f"Fixed-profile refinement missed its tolerances at M={modes}")
        prev=stage
        fixed_results.append(str(stage))
    (out/"final.json").write_text(json.dumps(dict(frozen_design=str(freeze),fixed_refinements=fixed_results),indent=2)+"\n")


if __name__=="__main__":
    main()
