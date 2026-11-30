"""Replay a ruled collar from sections of a real finite two-turn solution."""
import argparse
import json
from pathlib import Path

import numpy as np

from audit import read_field
from developable import cosine, propagate
from solve import write


def main(a):
    meta,obj,f,sol=read_field(a.source,a.packet)
    destination=a.out
    destination.mkdir(parents=True,exist_ok=False)
    w=obj.port["cut"]["backgroundSlope"]
    native_end=f.end
    target_r=obj.port["cut"]["radius"]
    endY=sol.sol(native_end)
    endYp=sol.sol(native_end,1)
    exactH=-obj.q*endY[obj.iz:]
    exactHr=obj.q*np.sqrt(1+w*w)*endYp[obj.iz:]
    begin=float(f.actual_turns.pieces[-1,0])
    outer=float(f.profile([begin])[0][0])
    velocity=-1/np.sqrt(1+w*w)
    candidates=np.unique(np.r_[outer,outer-.002,outer-.01,outer-.03,.64,.55,.48,.42,.38,.34])
    candidates=candidates[(candidates>target_r)&(candidates<=outer)]
    reports=[]
    for radius in candidates[::-1]:
        s=begin+(radius-outer)/velocity
        Y=sol.sol(s)
        Yp=sol.sol(s,1)
        partial=[]
        for N in [512,1024,2048]:
            values,stats=propagate(obj,f,s,Y,Yp,N,target_r)
            if values is not None:
                X,Xr=values
                H=cosine(X[:,2],obj.M)
                Hr=cosine(Xr[:,2],obj.M)
                stats.update(max_native_H_difference=float(max(abs(H-exactH))),
                             max_native_Hr_difference=float(max(abs(Hr-exactHr))),H1=float(H[0]),Hr1=float(Hr[0]),
                             physical_terminal_residual=float(max(abs(Hr-np.asarray(obj.port["linearSlope"][:obj.M])*H))))
            stats.update(N=N,physical_s=s)
            partial.append(stats)
        reports.append(partial)
    receipt=dict(actual_primary=meta["actual_primary"],native_modes=obj.M,source_quintic_sha256=meta["quintic_sha256"],
                 native_H1=float(exactH[0]),native_Hr1=float(exactHr[0]),plateau_outer_radius=outer,rows=reports)
    write(destination/"replay.json",receipt)
    for rows in reports:
        print(json.dumps(rows[-1]),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True)
    p.add_argument("--packet",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args())
