"""Bind a closed bridge's accepted controls to an entire certified finite disk.

The actual prior rim and the actual dense nonlinear increment are retained as
separate literal binary coefficients. Positive outward meridian arclength on
the disk has the opposite sign from the bridge coordinate.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import subprocess
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parent


def module(stem):
    sp=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    value=importlib.util.module_from_spec(sp);sp.loader.exec_module(value)
    return value


IV=module("3f95_strong_smyth_rim_certificate")
CLOSED=module("3f95_strong_smyth_darboux_closed_search")


def rim_scalars():
    h=IV.iv.mpf(1)/IV.NS
    lam,p=IV.origin_jet(IV.iv.mpf(1)/8,1,IV.make_origin())
    for j in range(IV.NS//8,IV.NS):
        t=IV.iv.mpf(j)/IV.NS;cell=IV.iv.mpf([j,j+1])/IV.NS
        a,b=IV.scalar_jet(t,lam,p,IV.J)
        ar,br=IV.scalar_jet(cell,lam+IV.iv.mpf([-2,2])*h,p+IV.iv.mpf([-6,6])*h,IV.J+1)
        lam=IV.horner(a,h)+ar[-1]*h**(IV.J+1)
        p=IV.horner(b,h)+br[-1]*h**(IV.J+1)
    inva=1/(IV.R*IV.iv.exp(lam))
    return inva,p


def h_bound(d,a):
    # Bernstein controls on the entire unit interval, differentiated exactly.
    rows=[[0,0,0,1,1,1],[0,0,0,Q(-2,5),Q(-1,5),0],[0,0,0,Q(1,20),0,0]]
    y=list(map(Q,rows[d]))
    for _ in range(a):y=[(len(y)-1)*(v-u) for u,v in zip(y,y[1:])]
    return max(map(abs,y))


def compare(ends,delta,disk):
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    spec=json.loads((disk/"disk.json").read_text())
    dims=spec["shape"];m=dims[3]-1
    path=disk/spec["filename"]
    if sha(path)!=spec["sha256"]:raise ValueError("Complete disk identity changed")
    last=np.fromfile(path,dtype="<f8").reshape(dims)[-1]
    maxm=max(m,delta.shape[-1]-1,max(k//3 for _,k in ends.rm))
    prior={(c,k//3):col for col,(c,k) in enumerate(ends.rm)}
    inva,p=rim_scalars();iv=IV.iv
    err=[[Q(0) for _ in range(3)] for _ in range(3)]
    def literal(x):return IV.exact(Q(float(x)))
    for j in range(maxm+1):
        for c in range(3):
            if c==1 and j==0:continue
            if j<=m:
                raw=[literal(last[d,c,j]) for d in range(3)]
                physical=(raw[0],raw[1]*inva,(raw[2]-p*raw[1])*inva**2)
            else:physical=(iv.mpf(0),)*3
            old=prior.get((c,j))
            for d in range(3):
                v=physical[d]
                if old is not None:v=v-literal(ends.rc[d,old])
                if j<delta.shape[-1]:v=v-literal(delta[d,c,j])
                upper=Q(float(IV.span(abs(v))[1]))
                for b in range(3):err[d][b]+=(3*j+1)**b*upper
    # The field class uses the literal binary bridge length.
    L=Q(float(CLOSED.S.L))
    bound=[[sum(h_bound(d,a)*L**(d-a)*err[d][b] for d in range(3))
            for b in range(3-a)] for a in range(3)]
    def up(x):return float(np.nextafter(float(x),np.inf))
    return dict(rawRim=[[up(x) for x in row] for row in err],
                wholeLift=[[up(x) for x in row] for row in bound],allAngularHarmonics=maxm,
                fieldSHA=spec["sha256"],nativeShape=dims,
                parentLiteralSHA=ends.port_sha,oneOverA=IV.span(inva),lambdaPrime=IV.span(p))


def certify(work,checkpoint,scalar_pair):
    b,ends,ph,tg,_=CLOSED.JO.inputs(work,True,True)
    with np.load(checkpoint) as z:
        if str(z["target"])!=tg.sha or str(z["parent"])!=ends.parent_sha:
            raise ValueError("Changed bridge target or parent field")
        alpha=z["alpha"].copy();shift=float(z["shift"]);expected=str(z["cap"])
    p,q=scalar_pair
    bank=CLOSED.Provider(work/"darboux-closed",p,q,192,384,64)
    raw,selected=bank.get([np.zeros_like(alpha),alpha])
    if selected["fileSHA"]!=expected:raise ValueError("The accepted physical cap changed")
    delta=CLOSED.position(selected,shift,raw)
    disk=checkpoint.parent/(checkpoint.stem+"-finite")
    build=ROOT/"3f95_strong_smyth_finite_disk.cjs"
    subprocess.run(["node",str(build),str(disk),"--controls",json.dumps(alpha.tolist()),
                    "--shift",repr(shift),"--scalar-modes",str(max(p,11)),
                    "--scalar-bands",str(max(q,12))],check=True)
    entry=compare(ends,delta,disk)
    node=subprocess.run(["node",str(ROOT/"3f95_strong_smyth_finite_disk_proof.cjs"),
                         str(disk/"disk.json"),entry["fieldSHA"]],check=True,text=True,stdout=subprocess.PIPE)
    proof=json.loads(node.stdout.strip())
    if proof["fieldSHA"]!=entry["fieldSHA"]:raise ArithmeticError("Compared a different cap")
    print(json.dumps(dict(stage="certified-finite-receiver",state=ph.digest(checkpoint),
        target=tg.sha,prior=ends.parent_sha,control=alpha.tolist(),shift=shift,
        selectedDenseSHA=expected,deltaLiteralSHA=ph.bytes_sha(delta),
        finiteProof=proof,**entry)),flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("work",type=Path)
    ap.add_argument("checkpoint",type=Path)
    ap.add_argument("--scalar",nargs=2,type=int,required=True)
    args=ap.parse_args()
    certify(args.work,args.checkpoint,args.scalar)
