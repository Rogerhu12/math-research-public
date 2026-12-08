"""Tabulate the physical energies of both fixed meridians and their R596 coefficient prices."""
import argparse
import bisect
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from material_terminal_wave_energy import meridian_forms,digest
from material_terminal_matched_radial_transfer import bank_headers,checked_table


def run(args):
    rows=checked_table(args.remainder,"35f83d264e56584daa1319db69f0badfca1bee950faa7c2a6514a535eb501165")
    bank=bank_headers(args.bank)
    nf=args.trace/"nodes.npy"
    hf=args.trace/"values.npy"
    if digest(nf)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(hf)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":
        raise ValueError("unexpected material meridian traces")
    nodes=np.load(nf)
    heights=np.load(hf,mmap_mode="r")
    with args.output.open("wb") as stream:
        stream.write(b"MEREN001")
        pos=0
        terms=np.zeros((3,4))
        for g in range(8):
            root=args.inside/f"real-meridian-trial-interiors-{g}-47962796091"
            meta=json.loads((root/"summary.json").read_text())
            path=root/"interiors.npy"
            if meta["first"]!=pos or digest(path)!=meta["interiorSha256"]:
                raise ValueError("incomplete or mismatched interior wave")
            interior=np.load(path,mmap_mode="r")
            for k in range(meta["first"],meta["end"]):
                lo,hi=nodes[k:k+2]
                t,a,v=np.sqrt(np.array(meridian_forms(np.concatenate((heights[k:k+2],interior[k-pos]))[:,:,[1,3]],Ball(hi)-lo)))*(1+1e-13)+1e-128
                first=bisect.bisect_right(bank[:,1],lo)
                end=bisect.bisect_left(bank[:,0],hi)
                if first>=end:raise ValueError("uncovered bank cell")
                raw=np.max(bank[first:end,2:6],axis=0)
                plane=np.array([[t[i]*t[j],t[i]*a[j]+a[i]*t[j],a[i]*a[j],v[i]*v[j]]
                                for i,j in ((0,0),(0,1),(1,1))])*(1+1e-13)+1e-145
                cost=raw+rows(lo,hi)[:4]
                terms=(terms+plane*cost)*(1+1e-13)+1e-145
                stream.write(np.r_[lo,hi,t,a,v,raw].astype("<f8").tobytes())
            pos=meta["end"]
    if pos!=4119 or pos+1!=len(nodes) or (bank[0,0],bank[-1,1])!=(nodes[0],nodes[-1]):
        raise ValueError("different physical domain")
    receipt=dict(panels=pos,tapeSha256=digest(args.output),energies=["t1","t3","a1","a3","v1","v3"],
                 radii=terms.tolist(),pairUpper=(np.sum(terms,axis=1)*(1+1e-11)).tolist())
    args.output.with_suffix(".json").write_text(json.dumps(receipt)+"\n")
    print(json.dumps(receipt),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("remainder","bank","trace","inside","output"):
        p.add_argument("--"+k,type=Path,required=True)
    run(p.parse_args())
