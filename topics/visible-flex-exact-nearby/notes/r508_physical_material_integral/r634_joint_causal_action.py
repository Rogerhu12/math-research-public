"""Joint same/opposite-foot cumulative numerator errors on the common R607 cut."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import r634_causal_opposite_body as body


def cap(j, a, b):
    sin_min=2*4.5*min(a,.685-b)/3.14160
    scale=1+3*j/4.59
    return 1+(5/36)/scale, .157/(scale*sin_min), .34*4.59/(scale*sin_min**2)


def partial(c, ds):
    return np.concatenate([np.zeros_like(c[:1]),ds*np.cumsum(c,axis=0)])


def primitive_bound(a, b):
    return np.maximum(np.max(abs(a),axis=1),np.max(abs(b),axis=1))


def same(cprev,cnext,r,m,n):
    ds=(body.STOP-body.START)/body.NS
    best=float("inf")
    count=0
    for parts in (1,2,4,8,16):
        cost=0.
        for k in range(parts):
            l=body.NS*k//parts
            h=body.NS*(k+1)//parts
            am,em,dm=cap(m,body.START+l*ds,body.START+h*ds)
            an,en,dn=cap(n,body.START+l*ds,body.START+h*ds)
            # For each fixed true u retain that single label through all s bins.
            rp=partial(r[l:h],ds).max(axis=1)
            cp=primitive_bound(partial(cprev[l:h],ds),partial(cnext[l:h],ds))
            # Directed absolute forward summation allowance, including cancellation
            # inside the signed comparison primitive. The angular supremum is last.
            rounding=5e-10*ds*np.sum(np.max(np.maximum(abs(cprev[l:h]),abs(cnext[l:h])),axis=1))+1e-75
            cp+=rounding
            rp*=1+5e-10
            variation=dm*an+am*dn
            cost += am*an*rp[-1] + min(em*an+en,en*am+em)*cp[-1]
            # Within an optical bin each center primitive interpolates between
            # its two face values. The defect primitive can grow to its right edge.
            cost += ds*variation*np.sum(rp[1:]+np.maximum(cp[:-1],cp[1:]))
        cost=float(body.upper(cost))
        if cost<best:
            best,count=cost,parts
    return best,count


def norm4(A):
    # Two deterministic bounds on the norm of the nonnegative 4x4 majorant.
    fro=math.sqrt(float(np.sum(A*A)))
    sch=math.sqrt(float(A.sum(axis=0).max()*A.sum(axis=1).max()))
    return float(body.upper(min(fro,sch)))


def joint(c,r,br,low):
    records=[]
    for k in range(len(c)):
        previous=np.zeros_like(c[k]) if k==0 else c[k-1]
        node=np.zeros((4,4))
        bridge=np.zeros((4,4))
        for side in range(2):
            for im,m in enumerate((low,75000)):
                for jn,n in enumerate((low,75000)):
                    i=2*side+im
                    j=2*side+jn
                    node[i,j]=same(c[k,side],c[k,side],r[k,side],m,n)[0]
                    bridge[i,j]=same(previous[side],c[k,side],br[k,side],m,n)[0]
                    j=2*(1-side)+jn
                    node[i,j]=body.certificate(c[k,side],r[k,side],m,n)["rawHS"]
                    cm=np.maximum(abs(previous[side]),abs(c[k,side]))
                    bridge[i,j]=body.certificate(cm,br[k,side],m,n)["rawHS"]
        fac=np.array([1/math.sqrt(.63) if low==0 else 1/math.sqrt(6),
                      1/math.sqrt(6)]*2)*(1+1e-12)
        records.append(dict(prefix=k+1,node=node.tolist(),bridge=bridge.tolist(),
                  weightedNode=norm4(fac[:,None]*node*fac),weightedBridge=norm4(fac[:,None]*bridge*fac)))
    return records


def main(data, out):
    r=json.loads((data/"two-foot-cumulative-body-report.json").read_text())
    path=data/"two-foot-cumulative-body-kernels.npz"
    if body.tm.sha(path)!=r["member"]:
        raise ValueError("different parent kernel")
    with np.load(path) as f:
        c,e,br=f["centers"],f["radius"],f["bridgeRadius"]
    if c.shape!=(8,2,144,128) or c.shape!=br.shape or e.shape!=c.shape:
        raise ValueError("incomplete two-foot input")
    rows={str(low):joint(c,e,br,low) for low in (0,355)}
    out.mkdir(exist_ok=True,parents=True)
    report=out/"four-current-jost-blocks.json"
    report.write_text(json.dumps(dict(source=r["member"],scope="Causal regular central first insertion in the untransformed two-temporal height factorization",bands=rows),indent=2)+"\n")
    print("R634_JOINT_BODY",json.dumps({key:dict(terminal=values[-1]["weightedNode"],
          allCut=max(v["weightedBridge"] for v in values)) for key,values in rows.items()}),
          body.tm.sha(report),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("data",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    main(args.data,args.output)
