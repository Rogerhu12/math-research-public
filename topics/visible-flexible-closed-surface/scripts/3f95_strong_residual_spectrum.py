"""Angular Fourier diagnostics of the actual normalized Gram defect on R338 descendants.

Fourier transform the three signed tensor components before taking eigenvalues.
Use the full 2 pi circle so that a possible threefold leakage stays visible.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
ROOT=Path(__file__).resolve().parent

def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

def opnorm(vals):
    e,f,g=vals.transpose(2,0,1)
    return np.abs(e+g)/2+np.hypot((e-g)/2,f)

def peak(x,t,u):
    i,j=np.unravel_index(x.argmax(),x.shape)
    return dict(value=float(x[i,j]),t=float(t[i]),u=float(u[j]))

def run(o):
    loc=load("3f95_strong_local_bridge");rp=loc.replay;stream=load("3f95_strong_streamed_inlet")
    germ=load("3f95_short_anchored_metric");br,_,ends=stream.physical_ports(rp,o.collar,o.port,1.55)
    tag=hashlib.sha256(f"{stream.digest(o.port)}/{float(1.55).hex()}/{stream.digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ref,seed=[rp.read_state(v,stream.digest(o.collar),tag) for v in (o.frozen,o.seed)]
    ts=np.linspace(0,o.end,o.radial);us=np.arange(o.angles)*2*np.pi/o.angles
    refjet=rp.Replay(br,ends,(np.arange(181)+.5)*np.pi/(3*181));target=[]
    for i in range(0,len(ts),9):
        t=ts[i:i+9];v,u=refjet.jets(ref,t,[(1,0),(0,1)])
        raw=np.stack([np.sum(z*z,axis=2).mean(axis=1) for z in (v,u)],axis=1)
        target.append(germ.join_germs(t,raw+2.**-60,seed[0],.0001))
    target=np.concatenate(target)
    states=[]
    for path in o.local:
        with np.load(path) as z:
            if str(z["seedSHA"])!=stream.digest(o.seed) or str(z["frozenSHA"])!=stream.digest(o.frozen):raise ValueError("Foreign state")
            states.append((z["region"].copy(),int(z["modes"]),z["C"].copy()))
    with tempfile.TemporaryDirectory(dir=o.scratch) as tmp:
        mem=[np.memmap(Path(tmp)/str(i),dtype=np.float64,mode="w+",shape=(len(ts),len(us),3)) for i in range(len(states))]
        for j in range(0,len(us),64):
            u=us[j:j+64];observer=rp.Replay(br,ends,u)
            for i in range(0,len(ts),12):
                t=ts[i:i+12];v,w=observer.jets(seed,t,[(1,0),(0,1)])
                e,g=target[i:i+12].T[:,:,None]
                for arr,(reg,m,C) in zip(mem,states):
                    dv,dw=loc.extension(br,reg,m,C,t,u,[(1,0),(0,1)],seed[0]);V=v+dv;W=w+dw
                    arr[i:i+len(t),j:j+len(u),0]=(V*V).sum(axis=2)/e-1
                    arr[i:i+len(t),j:j+len(u),1]=(V*W).sum(axis=2)/np.sqrt(e*g)
                    arr[i:i+len(t),j:j+len(u),2]=(W*W).sum(axis=2)/g-1
        report={}
        freqs=np.arange(len(us)//2+1)
        fw=np.full(len(freqs),2.);fw[0]=1.
        if len(us)%2==0:fw[-1]=1.
        for path,arr in zip(o.local,mem):
            power=np.zeros(len(freqs));ratios={};bands={}
            for group in (12,24,42,54,60,80,96):
                ratios[group]=dict(high=dict(value=-1.),low=dict(value=-1.))
            worst=dict(value=-1.)
            for i in range(0,len(ts),8):
                t=ts[i:i+8];ys=np.array(arr[i:i+8]);sp=np.fft.rfft(ys,axis=1)/len(us)
                weight=(np.diff(ts)[0]/o.end)*np.ones(len(t))
                if i==0:weight[0]/=2
                if i+len(t)==len(ts):weight[-1]/=2
                power+=np.einsum("t,tkc,k,c->k",weight,abs(sp)**2,fw,[1.,2.,1.])
                pk=peak(opnorm(ys),t,us)
                if pk["value"]>worst["value"]:
                    worst=pk
                    row=int(np.argmin(np.abs(t-pk["t"])))
                    have=sp[row:row+1]
                    j=int(np.argmin(np.abs(us-pk["u"])))
                    vals_at_peak={}
                    for group in ratios:
                        high=np.fft.irfft(have*(freqs>3*group)[None,:,None],n=len(us),axis=1)*len(us)
                        vals_at_peak[group]=dict(components=high[0,j].tolist(),norm=float(opnorm(high)[0,j]))
                for group,pair in ratios.items():
                    high=np.fft.irfft(sp*(freqs>3*group)[None,:,None],n=len(us),axis=1)*len(us)
                    for key,field in (("high",high),("low",ys-high)):
                        pk=peak(opnorm(field),t,us)
                        if pk["value"]>pair[key]["value"]:pair[key]=pk
            for group in ratios:
                ratios[group]["relativeFrobeniusEnergyAbove"]=float(power[freqs>3*group].sum()/power.sum())
                ratios[group]["highPartAtOverallPeak"]=vals_at_peak[group]
            for a,b in zip([0,1,13,25,43,55,61,81,97],[0,12,24,42,54,60,80,96,int(freqs[-1]//3)]):
                bands[f"{a}:{b}"]=float(power[(freqs>=3*a)&(freqs<=3*b)].sum()/power.sum())
            order=np.argsort(power)[::-1][:15]
            report[stream.digest(path)]=dict(peak=worst,bands=ratios,bandEnergy=bands,
                 strongest=[dict(k=int(k),fraction=float(power[k]/power.sum())) for k in order],
                 nonThreefoldEnergy=float(power[freqs%3!=0].sum()/power.sum()))
    return dict(angles=o.angles,radial=o.radial,end=o.end,sourceSHA=stream.digest(Path(__file__)),states=report)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ("collar","port","frozen","seed","out"):ap.add_argument(n,type=Path)
    ap.add_argument("--scratch",type=Path,default=None);ap.add_argument("--local",type=Path,nargs="+",required=True)
    ap.add_argument("--angles",type=int,default=1536);ap.add_argument("--radial",type=int,default=181);ap.add_argument("--end",type=float,default=.36)
    args=ap.parse_args();out=run(args)
    with args.out.open("x") as f:json.dump(out,f,indent=2);f.write("\n")
    for key,val in out["states"].items():print(key,val["peak"],{k:round(v["relativeFrobeniusEnergyAbove"],6) for k,v in val["bands"].items()})
