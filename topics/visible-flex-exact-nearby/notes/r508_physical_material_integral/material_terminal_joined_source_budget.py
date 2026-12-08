"""Measure the signed reference-force error in the actual retained comparison weight."""
import argparse
import json
from pathlib import Path
import numpy as np

from material_terminal_load_budget import prepare, radial_file
from material_terminal_moments import Bank
from material_terminal_wave_energy import digest


def run(o):
    if digest(o.clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different meridian clock")
    bank=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    rd=radial_file(o.radial)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    Q=np.empty((4119,355))
    hashes=[]
    for tag,lo,hi in (("low",0,25),("middle",25,47),("high",47,355)):
        path,=o.prices.rglob("signed-q-integrals-"+tag+".npz")
        hashes.append(digest(path))
        with np.load(path,allow_pickle=False) as tape:
            if not np.array_equal(tape["nodes"], nodes):
                raise ValueError("different physical source elements")
            orders=np.asarray(tape["order"]).ravel()
            vals=tape["q2"]
            if vals.shape!=(4119,hi-lo) or not np.isfinite(vals).all() or np.min(vals)<0:
                raise ValueError("incomplete signed-force price")
            if not np.array_equal(orders,np.arange(lo,hi)):
                raise ValueError("wrong physical angular indices")
            Q[:,lo:hi]=vals
    floors=np.array([1e-10,1e-10,1e-9])
    j=np.arange(355);mass=np.where(j,.5,1.)
    result=[]
    for path in o.local:
        scope=digest(path)
        if scope not in ("e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848",
                         "fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff"):
            raise ValueError("different physical coefficient tube")
        arr=np.array([json.loads(line) for line in path.read_text().splitlines()])
        def table(l,r):
            return np.max(arr[(arr[:,0]<r)&(arr[:,1]>l),2:],axis=0)
        aux,_,_=prepare(bank,table,rd)
        K=(aux-floors+1e-21)/1.05*(1+1e-9)
        if K.min()<=0:
            raise ValueError("nonpositive comparison coefficient")
        weight=(.05*K+floors)*(1-1e-12)
        den=mass[None,:]*(weight[:,2,None]+weight[:,1,None]*(3*j)**2)*(1-1e-12)
        costs=Q/den
        parts=[float(np.sum(costs[:,s:e]))*(1+1e-9)+1e-140 for s,e in ((0,25),(25,47),(47,355))]
        result.append(dict(coefficientSHA=scope,bandSquared=parts,fullWeightedDual=float(np.sqrt(sum(parts)))*(1+1e-12),
                           minimumWeight=weight.min(axis=0).tolist(),maximumWeight=weight.max(axis=0).tolist(),
                           physicalHSquares=float(np.sum(Q/(mass*(1+(3*j)**2))))*(1+1e-9)))
    print(json.dumps(dict(signedErrorTapeSHA=hashes,rows=result)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","prices","radial"):
        p.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border","local"):
        p.add_argument("--"+k,type=Path,action="append",required=True)
    run(p.parse_args())
