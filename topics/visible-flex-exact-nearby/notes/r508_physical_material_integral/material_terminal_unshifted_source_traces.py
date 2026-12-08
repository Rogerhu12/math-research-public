"""Recover the three unshifted reference meridian responses on all 355 physical modes."""
import argparse
import json
import tempfile
from pathlib import Path
import numpy as np
from scipy.linalg import solve

from material_terminal_envelope_inertia import Arrow
from material_terminal_load_budget import radial_file
from material_terminal_matched_endpoint import PhysicalSource
from material_terminal_moments import Bank
from material_terminal_wave_energy import digest


def run(o):
    if digest(o.clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different material clock")
    bank=Bank(o.bank,o.clock,o.head,None,o.low_border,o.high_border)
    rd=radial_file(o.radial)
    nodes=np.r_[rd[:,0],rd[-1,1]]
    anchor=bank.head["grid"][bank.head["anchor"]]
    hits=np.flatnonzero(nodes==anchor)
    if len(hits)!=1: raise ValueError("missing amplitude gauge circle")
    src=PhysicalSource(o.source_arrays,o.source_hashes,o.source_scale)
    n=355;k=src.cols;p=4+k;N=len(rd)
    E=Arrow(n-1,6,0,lambda l,r:np.zeros(4),complete=(nodes,np.zeros((N,3)),None))
    E.physical_source=src
    j=np.arange(n);wave=3*j*E.weight
    amplitude=(1-.43**2)*j*.43**np.maximum(0,j-1)
    K=np.diag(.225620999*wave)
    C=np.zeros((n,p));C[0,-2]=1.
    C[:,2:2+k]=src.cut[0]/src.scale
    H=np.zeros((p,p))
    o.out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=o.out.parent) as tmp:
        tape=np.memmap(Path(tmp)/"transitions.bin",dtype="<f8",mode="w+",shape=(N,n,n+p))
        for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
            ll,lr,rr,fl,fr,hh=E.element(bank,l,r)
            C[:,:-2]+=fl;H[:-2,:-2]+=hh
            if i==hits[0]: C[:,-1]+=amplitude
            X=solve(K+ll,np.column_stack((lr,C)),assume_a="sym",check_finite=False)
            tape[i]=-X
            H-=C.T@X[:,n:]
            C=-lr.T@X[:,n:];C[:,:-2]+=fr
            K=rr-lr.T@X[:,:n];K=(K+K.T)*.5
            if (i+1)%450==0:print("reduced",i+1,"elements",flush=True)
        K+=np.diag(.143429934*wave)
        C[0,-2]-=1.;C[:,2:2+k]+=src.cut[1]/src.scale
        final=-solve(K,C,assume_a="sym",check_finite=False)
        H+=C.T@final;H=(H+H.T)*.5
        # H=-[B F Cg]^T A^-1 [B F Cg], with both interior Schur loads.
        # A z + B a = F and Cg^T z = g give H_gB a = H_gF + g.
        y=solve(H[-2:,:2],H[-2:,2:2+k]+src.gauges/src.scale,
                assume_a="gen",check_finite=True)
        c=np.vstack((y,-np.eye(k),np.zeros((2,k))))
        values=np.empty((N+1,n,k));values[-1]=final@c
        for i in range(N-1,-1,-1):
            values[i]=tape[i,:,:n]@values[i+1]+tape[i,:,n:]@c
        del tape
    values*=src.scale
    y*=src.scale
    direct=np.vstack((values[0,0]-values[-1,0],amplitude@values[hits[0]]))
    if not np.isfinite(values).all() or not np.isfinite(y).all():
        raise ArithmeticError("nonfinite trial")
    np.save(o.out/"nodes.npy",nodes,allow_pickle=False)
    np.save(o.out/"values.npy",values,allow_pickle=False)
    np.save(o.out/"parameters.npy",y,allow_pickle=False)
    info=dict(operator="R497 signed reference cubic, both reference |D| caps",
        equations="A z+B parameter=joined physical load; C^T z=joined physical gauges",
        sign="positive inverse; Newton correction carries the opposite sign",
        bodySHA=src.sha[0],cutSHA=src.sha[1],gaugeSHA=src.sha[2],materialModes=n,
        elements=N,amplitudeAnchor=int(hits[0]),gaugeBorder=H[-2:,:2].tolist(),
        scaledParameters=y.tolist(),actualGaugeResidual=(direct-src.gauges).tolist(),
        largestNodalAbs=np.max(abs(values),axis=(0,1)).tolist(),
        files={f:digest(o.out/f) for f in ("nodes.npy","values.npy","parameters.npy")})
    (o.out/"summary.json").write_text(json.dumps(info)+"\n")
    print(json.dumps(info),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("clock","head","radial","out"):
        p.add_argument("--"+key,type=Path,required=True)
    for key in ("bank","low-border","high-border"):
        p.add_argument("--"+key,type=Path,action="append",required=True)
    p.add_argument("--source-arrays",nargs=3,type=Path,required=True)
    p.add_argument("--source-hashes",nargs=3,required=True)
    p.add_argument("--source-scale",type=float,default=2.**-38)
    run(p.parse_args())
