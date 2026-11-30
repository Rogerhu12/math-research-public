"""Evaluate a new material map obtained by true ring arclength, always against the original metric."""
import argparse
import json
from pathlib import Path

import numpy as np
from metric_ring_test import geometry
from solve import write


def primitive(vals):
    n=vals.shape[-1];k=2*np.pi*np.fft.fftfreq(n,d=2*np.pi/n)
    hat=np.fft.fft(vals,axis=-1);out=np.zeros_like(hat);out[...,1:]=hat[...,1:]/(1j*k[1:])
    out[...,n//2]=0.
    periodic=np.fft.ifft(out,axis=-1).real
    return periodic-periodic[...,:1]+vals.mean(axis=-1,keepdims=True)*(2*np.pi*np.arange(n)/n)


def run(a):
    a.out.mkdir(parents=True,exist_ok=True);r,obj,flow,knots,poly=geometry(a.source,a.seed)
    ss=np.unique(np.r_[np.linspace(0,flow.end,211),knots,flow.actual_turns.breaks,(knots[:-1]+knots[1:])/2])
    runs=[]
    for N in (768,1536):
        B,B1,B2=flow.basis(N);records=[]
        for i in range(0,len(ss),8):
            s=ss[i:i+8];Y=poly(s);Yp=poly(s,1)
            fr=flow.frame(s,obj.q*Y,B1,B2);g=fr["geo"];rad,ap,_=flow.profile(s)
            d=np.asarray(fr["d"].real,float)
            W=np.asarray((g["s1"]+obj.q*flow.values(Yp,B)).real,float)
            W[:,:,2]+=np.mean(fr["V"][:,:,2].real,axis=1)[:,None]
            Wp=np.asarray((g["sp"]+obj.q*flow.values(Yp,B1)).real,float)
            length=np.linalg.norm(d,axis=2);Ls=(d*Wp).sum(axis=2)/length
            mean=length.mean(axis=1,keepdims=True);means=Ls.mean(axis=1,keepdims=True)
            beta=primitive(length)/mean;bp=length/mean;bs=primitive(Ls)/mean-beta*means/mean
            Fs=W-(bs/bp)[:,:,None]*d;Fu=d/bp[:,:,None]
            Fs0=W-g["v"][:,:,None]*d;Fu0=d/g["rho"][:,:,None]
            def metric(s,t):
                return np.stack(((s*s).sum(axis=2)-1.,(s*t).sum(axis=2)/rad[:,None],
                                 (t*t).sum(axis=2)/rad[:,None]**2-1.),axis=2)
            e0=metric(Fs0,Fu0);e=metric(Fs,Fu)
            cc=mean[:,0]/rad-1.
            if abs(e[:,:,2]-(2*cc+cc**2)[:,None]).max()>1e-10:raise ValueError("True ring material speed failed direct 3D check")
            rec=np.c_[abs(e0).max(axis=1),abs(e).max(axis=1),cc,
                      abs(beta-g["theta"]).max(axis=1),abs(bs-g["v"]*g["rho"]).max(axis=1),
                      bp.min(axis=1)]
            records.extend(rec)
        z=np.asarray(records);np.savez_compressed(a.out/f"arclength-{N}.npz",s=ss,records=z)
        def peaks(start):
            result={}
            for j,key in enumerate(("E","F","G")):
                v=start+j;ix=int(abs(z[:,v]).argmax())
                result[key]=dict(s=float(ss[ix]),sup=float(abs(z[ix,v])))
            return result
        runs.append(dict(N=N,original=peaks(0),arclength=peaks(3),cut_original=z[-1,:3].tolist(),
            cut_actual=z[-1,3:6].tolist(),cut_relative_circumference=float(z[-1,6]),
            maximal_angle_change=float(z[:,7].max()),maximal_angular_radial_change=float(z[:,8].max()),
            positive_new_angle_jacobian=float(z[:,9].min()),true_inlet_offset=float(z[0,7])))
    row=dict(raw=r["raw_sha256"],lam=r["protection_homotopy"],M=r["modes"],radial_samples=len(ss),runs=runs,
             scope="New actual shoulder material map on the same physical meridian; the old cap map is not part of this test.")
    write(a.out/"physical-arclength-readback.json",row);print(json.dumps({"physical_arclength_map":row}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):p.add_argument("--"+n,type=Path,required=True)
    run(p.parse_args())
