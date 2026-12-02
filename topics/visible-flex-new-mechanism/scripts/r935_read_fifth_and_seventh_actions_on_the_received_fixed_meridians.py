"""Read the actual ODE selected state and evaluate fifth and seventh rotation actions.
Every level keeps all nine profile coefficients, x, q and the same material g.
The weak formula uses no second derivatives of the fourth-order source.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from r935_continue_the_received_fifth_roots_with_ode_jets import EnergyGrid
from r935_seventh_work_from_the_global_rotation_action import ActionSeventh


def run(old, received, cfg, out, group):
    started, excluded = monotonic_ns(), 0
    fixed = received["selected"]
    modes, indices = received["modes"], received["indices"]
    doc = dict(identity=cfg["identity"], group=group, received=cfg["received"][group],
               static=cfg["static"], selected=fixed, modes=modes, indices=indices,
               frozen=[], status="continuing")
    def io(fn):
        nonlocal excluded
        now=monotonic_ns()
        try:
            return fn()
        finally:
            excluded+=monotonic_ns()-now
    def emit(label,data):
        io(lambda:print("R935_ROTATION_ACTION",group,label,
           json.dumps(data,separators=(",",":"),allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-started-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(doc,separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)
    try:
        emit("fixed",fixed)
        for n,length,angles in cfg["frozen_levels"]:
            grid=EnergyGrid(old,cfg,n,length)
            grid.set(np.array(fixed["coefficients"],dtype=float))
            work=ActionSeventh(grid,angles,modes,indices,Fraction(old["sigma"]))
            value=work.value(fixed["x"],fixed["q"],modes[2:])
            row=dict(count=n,length=length,angles=angles,work=value,
                     eigenvalue_energy={str(j):grid.energy_records[j,i]
                                        for j,i in zip(modes,indices)},
                     linear=work.linear_diagnostic())
            doc["frozen"].append(row)
            emit("frozen",row)
            save()
            del work,grid
        doc["status"]="Actual fixed-metric fifth/seventh rotation actions returned; inspect lower-order defects"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
        doc["error"]=repr(err)
        doc["status"]="Actual action evaluation failed; keep already returned same-input levels"
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
            summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("static","received","config","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--group",type=int,required=True)
    a=p.parse_args()
    run(json.loads(a.static.read_text()),json.loads(a.received.read_text()),
        json.loads(a.config.read_text()),a.out,a.group)
