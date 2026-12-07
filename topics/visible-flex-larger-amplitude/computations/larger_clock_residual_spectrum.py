"""Inspect the resolved finite Fourier defect of one literal frozen-g clock."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from larger_clock_frozen_metric import FrozenMetricClock
def inspect(path):
    z=np.load(path,allow_pickle=False)
    modes=z['modes'];ns=int(modes[:,1].max());nq=int(modes[:,2].max())+1;nt=int(abs(modes[:,3]).max())
    model=FrozenMetricClock(ns,nq,nt,over=2,mark_s=float(z['mark_s']))
    x=np.zeros(model.count)
    for value,row in zip(z['x'],modes):x[model.index[tuple(map(int,row))]]=value
    model.install_pin(z['pin_frequency'],z['pin_coefficient'])
    _,S,Q=model.first(x)
    gram=np.array([(S*S).sum(0),(S*Q).sum(0),(Q*Q).sum(0)])
    E,F,G=model.pinned
    d=gram-model.pinned;de,df,dg=d
    det=E*G-F*F;tr=(G*de-2*F*df+E*dg)/det
    disc=np.maximum(0,tr*tr-4*(de*dg-df*df)/det)
    error=(abs(tr)+np.sqrt(disc))/2
    em=float(E.mean());gm=float(G.mean());scales=np.array([em,np.sqrt(em*gm),gm])
    coeff=np.fft.fftn(d,axes=(1,2,3))/model.size/scales[:,None,None,None]
    freq=[np.rint(np.fft.fftfreq(n)*n).astype(int) for n in model.shape]
    strength=abs(coeff).sum(0)
    top=np.argsort(strength.ravel())[-36:][::-1]
    modes_top=[]
    for index in top:
        ij=np.unravel_index(index,model.shape);f=tuple(int(freq[a][ij[a]]) for a in range(3))
        if f!=tuple(0 for _ in f) and next(v for v in f if v)!=abs(next(v for v in f if v)):continue
        modes_top.append(dict(frequency=f,weightedAbsSum=float(strength[ij]),
                             coefficient=[[float(v.real),float(v.imag)] for v in coeff[(slice(None),*ij)]]))
    radial=[]
    for lo,hi in [(0,0),(1,8),(9,16),(17,32),(33,64),(65,96),(97,128),(129,192),(193,256)]:
        keep=(abs(freq[0])>=lo)&(abs(freq[0])<=hi)
        radial.append(dict(lo=lo,hi=hi,L1=float(strength[keep].sum())))
    angular=[dict(absFrequency=int(m),L1=float(strength[:,abs(freq[1])==m,:].sum())) for m in np.unique(abs(freq[1]))]
    temporal=[dict(absFrequency=int(k),L1=float(strength[:,:,abs(freq[2])==k].sum())) for k in np.unique(abs(freq[2]))]
    resonant=(freq[1][:,None]+4*freq[2][None,:])==0
    print(json.dumps(dict(stateSHA256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
        wholeMetricSHA256=model.frozen_metric_digest,worldResolution=[ns,nq,nt],grid=model.shape,
        sampledRelativeGramMax=float(error.max()),maxLocation=[float(v[i]) for v,i in zip([model.s,model.q,model.u],np.unravel_index(error.argmax(),model.shape))],
        weightedCoefficientL1=float(strength.sum()),resonantL1=float(strength[:,resonant].sum()),nonresonantL1=float(strength[:,~resonant].sum()),
        topModes=modes_top,radial=radial,angular=angular,temporal=temporal),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('state');inspect(p.parse_args().state)
