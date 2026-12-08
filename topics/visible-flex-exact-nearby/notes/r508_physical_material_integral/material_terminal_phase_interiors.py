"""Recover the meridional transpose and unit-pulse interiors and their paired actions."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from material_terminal_load_budget import radial_file
from material_terminal_moments import Bank, MomentMeridian
from material_terminal_phase_row import digest, only
from material_terminal_physical_source_interiors import recover
from material_terminal_wave_energy import meridian_forms
from r508_material_scalar import Ball


def run(o):
    phase=json.loads(only(o.inputs,"phase-row.json").read_text())
    fp=only(o.inputs,"phase-body.npy")
    record=json.loads(only(o.inputs,"two-sided.json").read_text())
    sol=only(o.inputs,"trace-pair.npy")
    dest=sol.parent
    for key,expected in record["files"].items():
        if digest(dest/key)!=expected:
            raise ValueError("changed two-sided edge response")
    if record["phaseRow"]!=phase or digest(fp)!=phase["bodySHA"]:
        raise ValueError("different phase row")
    nodes=np.load(dest/"nodes.npy")
    rd=radial_file(only(o.inputs,"penalties.bin"))
    if not np.array_equal(nodes,np.r_[rd[:,0],rd[-1,1]]) or digest(dest/"nodes.npy")!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":
        raise ValueError("incomplete material mesh")
    field=np.load(sol,mmap_mode="r")
    if field.shape!=(4120,355,2):
        raise ValueError("different trace pair")
    pulse=only(o.inputs,"full-d1-physical.npy")
    compact=json.loads(pulse.with_suffix(".json").read_text())
    refined=only(o.inputs,"refined-d1-control.npz")
    if (compact["first"],compact["end"])!=(3142,3159) or digest(refined)!="ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35":
        raise ValueError("different signed unit pulse")
    source=np.zeros((4119,7,355,2))
    source[...,0]=np.load(fp,mmap_mode="r")
    source[3142:3159,:,:,1]=np.load(pulse)+np.load(refined)["delta"]
    b=record["gaugeAdjoint"]
    params=np.zeros((2,2));params[:,1]=record["directPhysicalCoordinates"]
    base=o.inputs/"banks"
    rows=list(base.rglob("rows.bin"))
    low=sorted(o.inputs.rglob("spline-low-border-*/border.bin"))
    high=sorted(o.inputs.rglob("spline-high-border-0-*/border.bin"))+sorted(p for p in o.inputs.rglob("spline-border-*/border.bin") if not p.parent.name.startswith("spline-border-0-"))
    if (len(rows),len(low),len(high))!=(24,24,24):
        raise ValueError("incomplete body or scalar data")
    bank=Bank(rows,base/"ritz-clock.json",base/"directional-head.json",None,low,high)
    anchor=bank.head["grid"][bank.head["anchor"]]
    j=np.arange(355)
    gauge=(1-.43**2)*j*.43**np.maximum(0,j-1)
    i0,i1=o.part*4119//8,(o.part+1)*4119//8
    o.out.mkdir(exist_ok=True,parents=True)
    n=i1-i0
    interiors=np.lib.format.open_memmap(o.out/"interiors.npy",mode="w+",dtype="<f8",shape=(n,5,355,2))
    ends=np.zeros((n+1,355,2))
    endpoint_abs=np.zeros_like(ends)
    energy=np.zeros((n,3,2))
    bubble=np.zeros((n,2))
    pairing=np.zeros((n,2))
    border=np.zeros((n,2))
    ld=np.longdouble
    e=MomentMeridian(354,6)
    for k,i in enumerate(range(i0,i1)):
        l,r=nodes[i:i+2]
        v,raw,bubble[k]=recover(bank,e,i,l,r,field[i:i+2],params,SimpleNamespace(body=source))
        interiors[k]=v
        y=np.concatenate((field[i:i+2],v),axis=0)
        energy[k]=meridian_forms(y,Ball(r)-l)
        yl=y.astype(ld)
        for col in (0,1):
            pairing[k,col]=np.sum(yl[:,:,1-col]*source[i,:,:,col].astype(ld))
        border_row=np.zeros(2,dtype=ld)
        for t,w,d,z in zip(e.nodes,e.weights,e.der,e.val):
            _,_,_,fl,val=e.forms(bank,l+(r-l)*t)
            dq=d.astype(ld)@yl[:,:,0];q=z.astype(ld)@yl[:,:,0]
            border_row+=ld(w)*(dq@fl.astype(ld)+(ld(r)-ld(l))*(q@val.astype(ld)))
        border[k]=border_row
        ends[k:k+2]+=raw
        endpoint_abs[k:k+2]+=abs(raw)
        if l==anchor:
            ends[k,:,0]+=b[1]*gauge
            endpoint_abs[k,:,0]+=abs(b[1]*gauge)
        if k%128==0:print("recovered matched trial pair",i,flush=True)
    for active,idx,side,alpha,sign in ((i0==0,0,0,.225620999,1),(i1==4119,-1,-1,.143429934,-1)):
        if active:
            cap=(alpha*3*j*e.weight)[:,None]*field[side]
            ends[idx]+=cap;endpoint_abs[idx]+=abs(cap)
            ends[idx,0,0]+=sign*b[0]
            endpoint_abs[idx,0,0]+=abs(b[0])
    interiors.flush()
    if not all(np.all(np.isfinite(a)) for a in (interiors,ends,energy,bubble,border,pairing)):
        raise ArithmeticError("nonfinite trial or residual")
    np.savez(o.out/"weak-actions.npz",endpoints=ends,endpointSum=endpoint_abs,
             energy=energy,bubble=bubble,pairing=pairing,physicalBorder=border,
             first=i0,end=i1)
    info=dict(first=i0,end=i1,traceSHA=digest(sol),interiorSHA=digest(o.out/"interiors.npy"),
              actionsSHA=digest(o.out/"weak-actions.npz"),columns=["adjoint phase","positive pulse"],
              localNormSquaredUp="energy[cell,radial/angular/value,column]",
              localP6="both actual physical borders in primal; both gauge rows acting on the adjoint",
              scope="reference polynomial and reference boundary multiplier; actual phase and unrestricted radial source still required",
              energySquaredUpper=(energy.sum(axis=0)*(1+1e-10)+1e-130).tolist(),
              pairedCenters=pairing.sum(axis=0).tolist(),adjointBorder=border.sum(axis=0).tolist())
    (o.out/"part.json").write_text(json.dumps(info)+"\n")
    print("PHASE_INTERIOR_PAIR",json.dumps(info),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--part",type=int,choices=range(8),required=True)
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args())
