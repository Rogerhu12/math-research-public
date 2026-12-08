"""Pair the new meridional transpose row and the physical pulse in one factorization."""
import argparse
import json
import tempfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import solve

from material_terminal_envelope_inertia import Arrow
from material_terminal_load_budget import radial_file
from material_terminal_moments import Bank
from material_terminal_phase_row import digest, only


def run(o):
    rd=radial_file(only(o.inputs,"penalties.bin"))
    nodes=np.r_[rd[:,0],rd[-1,1]]
    phase=json.loads(only(o.inputs,"phase-row.json").read_text())
    fp=only(o.inputs,"phase-body.npy")
    phase_nodes=np.load(fp.with_name("nodes.npy"))
    if digest(fp)!=phase["bodySHA"] or not np.array_equal(phase_nodes,nodes):
        raise ValueError("different projected phase row")
    phase_load=np.load(fp,mmap_mode="r")
    d=np.load(only(o.inputs,"full-d1-physical.npy"))
    info=json.loads(only(o.inputs,"full-d1-physical.json").read_text())
    dref=only(o.inputs,"refined-d1-control.npz")
    if digest(dref)!="ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35":
        raise ValueError("wrong signed compact control refinement")
    ref=np.load(dref);first,end=info["first"],info["end"]
    if (first,end)!=(3142,3159) or not np.array_equal(info["nodes"],nodes[first:end+1]) or not np.array_equal(ref["nodes"],nodes[first:end+1]):
        raise ValueError("different compact support")
    data=o.inputs/"banks"
    banks=list(data.rglob("rows.bin"))
    low=sorted(o.inputs.rglob("spline-low-border-*/border.bin"))
    high=sorted(o.inputs.rglob("spline-high-border-0-*/border.bin"))+sorted(p for p in o.inputs.rglob("spline-border-*/border.bin") if not p.parent.name.startswith("spline-border-0-"))
    if len(banks)!=24 or len(low)!=24 or len(high)!=24:
        raise ValueError("incomplete field and frozen-border inputs")
    clock=data/"ritz-clock.json"
    if digest(clock)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("wrong physical clock")
    bank=Bank(banks,clock,data/"directional-head.json",None,low,high)
    A=Arrow(354,6,0,lambda l,r:np.zeros(4),complete=(nodes,np.zeros((4119,3)),None))
    source=np.zeros((4119,7,355,2))
    source[:,:,:,0]=phase_load
    source[first:end,:,:,1]=d+ref["delta"]
    A.physical_source=SimpleNamespace(body=source,cols=2,scale=1.)
    anchor=bank.head["grid"][bank.head["anchor"]]
    if np.count_nonzero(nodes==anchor)!=1:
        raise ValueError("missing material anchor")
    n=355;k=6
    j=np.arange(n)
    wave=3*j*A.weight
    amplitude=(1-.43**2)*j*.43**np.maximum(0,j-1)
    K=np.diag(.225620999*wave)
    U=np.zeros((n,k));U[0,-2]=1.
    H=np.zeros((k,k))
    o.out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=o.out.parent) as tmp:
        tape=np.memmap(Path(tmp)/"maps.bin",mode="w+",dtype="<f8",shape=(len(rd),n,n+k))
        for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
            ll,lr,rr,fl,fr,inner=A.element(bank,l,r)
            U[:,:4]+=fl;H[:4,:4]+=inner
            if l==anchor:
                U[:,-1]+=amplitude
            pivot=solve(K+ll,np.column_stack((lr,U)),assume_a="sym",check_finite=False)
            tape[i]=-pivot
            H-=U.T@pivot[:,n:]
            U=-lr.T@pivot[:,n:];U[:,:4]+=fr
            K=rr-lr.T@pivot[:,:n];K=(K+K.T)/2
            if i%500==0:print("reduced",i,flush=True)
        K+=np.diag(.143429934*wave)
        U[0,-2]-=1.
        finish=-solve(K,U,assume_a="sym",check_finite=True)
        H+=U.T@finish;H=(H+H.T)/2
        # Column ordering in H=-U.T A^-1 U is B_eta,B_kappa,m,g,C0,C1.
        scalar=np.array([phase["eta16"],0.])
        b=solve(H[:2,-2:],scalar+H[:2,2])
        a=solve(H[-2:,:2],H[-2:,3])
        T=np.zeros((6,2));T[-2:,0]=b;T[2,0]=-1;T[:2,1]=a;T[3,1]=-1
        # Numerical transpose and primal represent the same crossing.
        primal=H[2,:2]@a-H[2,3]+scalar@a
        adjoint=H[3,-2:]@b-H[3,2]
        if abs(primal-adjoint)>2e-10*(1+abs(primal)) or not np.isfinite(H).all():
            raise ArithmeticError("inconsistent two-sided Schur pairing")
        field=np.empty((len(rd)+1,n,2));field[-1]=finish@T
        for i in range(len(rd)-1,-1,-1):
            field[i]=tape[i,:,:n]@field[i+1]+tape[i,:,n:]@T
        del tape
    if not np.isfinite(field).all():
        raise ArithmeticError("unbounded designed traces")
    np.save(o.out/"trace-pair.npy",field,allow_pickle=False)
    np.save(o.out/"nodes.npy",nodes,allow_pickle=False)
    np.save(o.out/"signed-port.npy",H,allow_pickle=False)
    report=dict(scope="reference design; actual R607 phase-density, coefficient, cap and continuous bubble defects outstanding",
        fieldColumns=["transpose mean","positive unit pulse inverse"],phaseRow=phase,
        gaugeAdjoint=b.tolist(),directPhysicalCoordinates=a.tolist(),
        schrPrimal=primal,schrTranspose=adjoint,trialPhasePivot=phase["directXi"]-adjoint,
        directGauge=[field[0,0,1]-field[-1,0,1],amplitude@field[nodes==anchor,:,1].ravel()],
        traceMax=np.max(abs(field),axis=(0,1)).tolist(),files={x:digest(o.out/x) for x in ("trace-pair.npy","nodes.npy","signed-port.npy")})
    (o.out/"two-sided.json").write_text(json.dumps(report)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args())
