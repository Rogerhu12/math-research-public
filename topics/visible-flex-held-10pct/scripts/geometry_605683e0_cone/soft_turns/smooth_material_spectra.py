"""Separate the actual full-field high harmonics of the quintic and smoother compact material tents."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import broad_protected as broad
from broad_transport import read,taper
from metric_ring_test import geometry
from solve import write


def run(a):
    original=broad.compensate
    def smooth(c,*args,**kwargs):
        c.material_tent_order=a.order
        return original(c,*args,**kwargs)
    broad.compensate=smooth
    r,obj,flow,knots,poly=geometry(a.source,a.seed)
    rr,x,yy,p,sc,ss,old=read(a.seed)
    u=2*np.pi*np.arange(16384)/16384;core=obj._core.evaluate(u)
    k=core["kappa"];Phi=core["F"];z=Phi[:,0]+1j*Phi[:,1]
    def tails(f,cut):
        v=abs(np.fft.fft(f,axis=0)/len(f));freq=np.abs(np.fft.fftfreq(len(f))*len(f))
        return [float(v[freq>2*m].sum()) for m in cut]
    indices=[8,12,16,20,24,32,48,64]
    diff=obj.initial(p)-yy[:,0];N=768;B,B1,B2=flow.basis(N);psi=2*np.pi*np.arange(N)/N
    sites=np.unique(np.r_[np.linspace(0,flow.end,247),flow.actual_turns.breaks,1.42936,1.49834,1.106776])
    worst=np.zeros((len(indices),3));where=np.zeros_like(worst);mins=1.
    for j in range(0,len(sites),8):
        s=sites[j:j+8];Y=poly(s)+diff[:,None]*taper(flow,s)
        f=flow.frame(s,obj.q*Y,B1,B2);v=f["V"]-f["geo"]["s1"];mins=min(mins,float(f["margin"].min()))
        xy=(v[:,:,0]+1j*v[:,:,1])*np.exp(-1j*psi)[None,:]
        V=np.stack((xy.real,xy.imag,v[:,:,2].real),axis=2)
        ft=abs(np.fft.rfft(np.asarray(V,float),axis=1))/N;ft[:,1:-1,:]*=2.
        for i,m in enumerate(indices):
            loss=ft[:,2*m+1:,:].sum(axis=1)
            for c in range(3):
                ix=int(loss[:,c].argmax())
                if loss[ix,c]>worst[i,c]:worst[i,c]=loss[ix,c];where[i,c]=s[ix]
    spec=dict(order=a.order,C_class_phase_at_least=a.order+1,q=r["actual_primary"],support=r["axis_support_gap"],
        actual_support=float(obj.physical_core_statistics()["axis_support_gap"]),tent_control=float(obj._core.tent_control),
        min_k=float(k.min()),max_k=float(k.max()),curvature_guard=[obj._core.curvature_lower_bound,obj._core.curvature_upper_bound],
        physical_support_derivative=float(obj._core.tent_derivative),core_velocity_difference=float(np.max(abs(diff))*obj.q),
        cutoffs=indices,curvature_tail=tails(k,indices),inverse_curvature_tail=tails(1/k,indices),planar_curve_tail=tails(z,indices),
        sampled_warm_velocity_tail=worst.tolist(),velocity_where=where.tolist(),minimum_warm_margin=mins)
    write(a.out/f"kernel-{a.order}.json",spec)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","seed","out"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--order",type=int);a=p.parse_args()
    if a.order is not None:run(a)
    else:
        a.out.mkdir(parents=True)
        for n in (2,4,6,8):
            subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--out",a.out,"--order",str(n)],check=True)
        print(json.dumps({"true_tent_spectra":[json.loads((a.out/f"kernel-{n}.json").read_text()) for n in (2,4,6,8)]}),flush=True)
