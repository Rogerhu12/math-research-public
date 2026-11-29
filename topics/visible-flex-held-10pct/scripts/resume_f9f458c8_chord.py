#!/usr/bin/env python3
"""Continue the original fixed-J Newton iteration after a full accepted step."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name]="2"
import numpy as np
import resume_f9f458c8_newton as newton


def save(path,data):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,indent=2)+"\n")
    tmp.replace(path)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("candidate","qr","first_accepted_trial","outdir"):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    c=json.loads(args.candidate.read_text())
    cmd=c["actual_command"]
    opt=lambda k:cmd[cmd.index(k)+1]
    tol,bc_tol=float(opt("--tol")),float(opt("--bc-tol"))
    previous=args.first_accepted_trial.resolve()
    root=args.outdir.resolve()
    root.mkdir(exist_ok=True)
    for iteration in range(1,24):
        decision=json.loads((previous/"decision.json").read_text())
        if not decision["accepted"]:
            raise ValueError("The source is not an accepted complete trial")
        raw=previous/"iterate.npz"
        if decision["alpha"]!=1.:
            save(root/"return.json",dict(reason="fresh_J_required",iterate=str(raw),iteration=iteration))
            return
        with np.load(raw) as state:
            x,y,p=(state[k] for k in ("x","y","p"))
        with np.load(previous/"node.npz") as nodes, np.load(previous/"mid.npz") as middle:
            f,fm=nodes["rhs"],middle["rhs"]
            h=np.diff(x)
            mid=x[:-1]+.5*h
            ym=.5*(y[:,1:]+y[:,:-1])-.125*h*(f[:,1:]-f[:,:-1])
            if nodes["identity"].item()!=newton.fingerprint(x,y,p) or middle["identity"].item()!=newton.fingerprint(mid,ym,p):
                raise ValueError("Saved collocation fields have different inputs")
            coll=y[:,1:]-y[:,:-1]-h/6*(f[:,:-1]+f[:,1:]+4*fm)
            coll_pass=bool(np.all(abs(coll)<h*(tol/30.)*(1+abs(fm))))
        if coll_pass:
            model=newton.make_model(cmd[cmd.index("--")+1:])
            bc=model.bc(y[:,0],y[:,-1],p)
            if np.all(abs(bc)<bc_tol):
                save(root/"return.json",dict(reason="original_local_Newton_criteria_passed",
                     iterate=str(raw),iteration=iteration,previous_trial=str(previous),
                     boundary_max=float(np.max(abs(bc)))))
                return
        directory=root/f"iteration-{iteration:02d}"
        base=directory/"base"
        base.mkdir(parents=True,exist_ok=True)
        source=previous/"next-step.npz"
        with np.load(source) as archive:
            step=archive["step"]
            value_sha=archive["rhs_sha256"].item()
        stepfile=base/"step.npz"
        if not stepfile.exists():
            os.link(source,stepfile)
        elif newton.sha(stepfile)!=newton.sha(source):
            raise ValueError("Prior chord direction differs")
        record=dict(dimension=len(step),direction_inf=float(np.max(abs(step))),
                    residual_inf=decision["residual_inf"],cost=float(step@step),
                    residual_sha256=value_sha,direction_sha256=newton.fingerprint(step),
                    pre_jacobian_sha256=c["actual_pre_J_checkpoint"]["sha256"],
                    matrix_hashes=c["actual_manifest"]["statistics"]["post_original_zero_compaction_CSR_hashes"],
                    current_iterate=dict(path=str(raw),sha256=newton.sha(raw)))
        if record["cost"]!=decision["cost"]:
            raise ValueError("Previously returned trial cost differs")
        save(base/"direction.json",record)
        command=[sys.executable,"-u",str(Path(__file__).with_name("resume_f9f458c8_trials.py")),
                 str(args.candidate.resolve()),str(args.qr.resolve()),str(directory)]
        subprocess.run(command,check=True)
        accepted=[v for v in sorted(directory.glob("trial-*/decision.json"))
                  if json.loads(v.read_text())["accepted"]]
        if not accepted:
            save(root/"return.json",dict(reason="original_line_search_no_step",iterate=str(raw),iteration=iteration))
            return
        previous=accepted[0].parent
        save(root/"latest.json",dict(iteration=iteration,trial=str(previous),decision=str(accepted[0]),
                                    iterate=str(previous/"iterate.npz"),sha256=newton.sha(previous/"iterate.npz")))
    save(root/"return.json",dict(reason="original_24_iteration_cap",iterate=str(previous/"iterate.npz")))


if __name__=="__main__":
    main()
