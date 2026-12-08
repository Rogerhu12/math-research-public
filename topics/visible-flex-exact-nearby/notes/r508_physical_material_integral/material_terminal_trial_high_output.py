"""Price the C2 trial above the material cutoff."""
from pathlib import Path
from decimal import Decimal,localcontext
import json
import sys
import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import (coefficients,derivative,digest,field_parts,hermite_delta,
                                    original_legendre,power_legendre)
from material_terminal_explicit_trial import geometry,combined_taylor
from material_terminal_joint_source import common_weights

with localcontext() as ctx:
    ctx.prec=75
    width=Decimal(".07158")
    COSH=np.array([float(((2*width*j).exp()+(-2*width*j).exp())/2) for j in range(355)])*(1+2e-15)
    TRANSFER={J:float(Decimal(2).sqrt()*(-width*J).exp())*(1+2e-15) for J in (355,400,512,768,1120,2049,4097)}


def price(energy,real,strip,first):
    prefix=np.cumsum(energy*COSH[:,None],axis=0)*(1+3e-11)
    suffix=np.cumsum(energy[::-1],axis=0)[::-1]*(1+3e-11)
    zero=np.zeros((1,energy.shape[1]))
    analytic=TRANSFER[first]*strip*np.sqrt(np.vstack([zero,prefix]))
    return np.min(analytic+real*np.sqrt(np.vstack([suffix,zero])),axis=0)*(1+2e-10)

def run(root,notes):
    trace=next(root.rglob("values.npy")).parent
    nodes=np.load(trace/"nodes.npy");summary=json.loads((trace/"summary.json").read_text())
    if digest(trace/"nodes.npy")!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":raise ValueError("different trace grid")
    if digest(trace/"values.npy")!=summary["files"]["values.npy"]:raise ValueError("different trace values")
    first=next(root.rglob("selected-first.npy")); report=json.loads((first.parent/"summary.json").read_text())
    assert report["traceSHA"]==summary["files"]["values.npy"]
    for key in ("selected-first.npy","selected-second.npy"):
        if digest(first.parent/key)!=report["files"][key]:raise ValueError("different chosen endpoint derivatives")
    v=np.load(trace/"values.npy",mmap_mode="r");p=np.load(first,mmap_mode="r")
    a=np.load(first.parent/"selected-second.npy",mmap_mode="r")
    md=json.loads((notes/"2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json").read_text())
    lo,hi,den,outer,mats=geometry(nodes,md)
    known=combined_taylor(nodes,lo,hi,den,outer,None,None,None,1.,0.)
    weights=common_weights(root,nodes)
    weighted=np.sqrt(np.sum(known**2/weights))*(1+1e-9)+2e-23/np.sqrt(4.79154174e-10)
    np.savez(root/"known-quintic-squares.npz",nodes=nodes,squared=known**2*(1+2e-10),order=np.array(["radial","angular","value"]))
    d,s,g,vv=mats.T
    op=(d+g+np.hypot(d-g,2*s))*.5*(1+2e-10)
    js=3*np.arange(355)[:,None];mass=np.where(js,.5,1.)
    requested=[355,400,512,768,1120,2049,4097]
    sums=np.zeros((len(requested),2,3))
    per=np.zeros((4119,355,2,3))
    pieces=field_parts(root/"interiors")
    if [[a,m["end"],m["interiorSha256"]] for a,d,m in pieces]!=report["interiors"] or pieces[0][0]!=0 or pieces[-1][2]["end"]!=4119 or any(pieces[k][2]["end"]!=pieces[k+1][0] for k in range(len(pieces)-1)):
        raise ValueError("incomplete physical meridian")
    for left,folder,meta in pieces:
        if digest(folder/"interiors.npy")!=meta["interiorSha256"] or meta["nodalTraceSHA"]!=report["traceSHA"]:
            raise ValueError("different signed P6 interiors")
        x=np.load(folder/"interiors.npy",mmap_mode="r")
        for i in range(left,meta["end"]):
            h=Ball(nodes[i+1])-nodes[i]
            z=Ball(coefficients(v,i,x,left));corr=hermite_delta(z,h,p[i:i+2],a[i:i+2],False,False)
            dl=power_legendre(corr);dt=power_legendre(derivative(corr));lv,ld=original_legendre(z)
            q=Ball(np.zeros((355,3)));u=Ball(np.zeros((355,3)))
            for k,y in enumerate(lv):
                c=y+(dl[k] if k<len(dl) else 0);q=q+c*c/(2*k+1)
            for k,y in enumerate(ld):
                c=y+(dt[k] if k<len(dt) else 0);u=u+c*c/(2*k+1)
            w0=q*mass*h;w1=w0*js*js+u*mass/h
            ev=w0.mag()*(1+2e-12)+1e-145;eg=w1.mag()*(1+2e-12)+1e-145
            per[i,:,0]=eg;per[i,:,1]=ev
            for b,J in enumerate(requested):
                sums[b,0]+=price(eg,op[i],167.985,J)**2
                sums[b,1]+=price(ev,vv[i],134.229,J)**2
    np.save(root/"trial-mode-energies.npy",per,allow_pickle=False)
    prices=np.sqrt(sums)*(1+1e-9)+1e-135
    out={}
    for i,J in enumerate(requested):
        out[str(J)]=dict(gradient=prices[i,0].tolist(),value=prices[i,1].tolist(),
                    weak=((prices[i,0]+prices[i,1]/np.hypot(1,3*J))*(1+1e-9)).tolist())
    print(json.dumps(dict(field="exact C2 trial at the R497 raw differential, four body coefficients",
        powers=out,knownCombined=weighted,knownSquaredSHA=digest(root/"known-quintic-squares.npz"),energiesSHA=digest(root/"trial-mode-energies.npy"),energyAxes=["element","angularOrder","gradient/value","Bernstein"])),flush=True)

if __name__=="__main__":run(Path(sys.argv[1]),Path(sys.argv[2]))
