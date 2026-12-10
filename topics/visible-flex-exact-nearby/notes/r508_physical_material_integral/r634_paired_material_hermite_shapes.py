"""Joint material absolute bound on the paired pure third derivative at the R607 lock."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
from r508_material_scalar import Scalar
from r634_signed_material_pressure_action import Circle, fields

def up(x):
    return np.nextafter(np.maximum(0., x)*(1+2e-10)+1e-110, np.inf)

def verified(path, digest):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(path)
    return content

def radial_coefficient(scalar, rows, clock, u, t, grid, chunk=32):
    parts = []
    for start in range(0,len(t),chunk):
        ids = u[start:start+chunk]
        local = [rows[j] for j in ids]
        ts = t[start:start+chunk]
        v,p,q,iw=fields(scalar,local,ts,clock)
        k=np.arange(v.c.shape[-1])
        y=grid.read(v)
        yp=grid.read(p)
        dy=grid.read(v*(-k),True)
        # Every Fourier value at an angular cell is enclosed from its center,
        # using the Wiener derivative of the real Blaschke-coordinate series.
        yerr=(v.mag()*k).sum(1)*3.141592653589795/grid.n
        perr=(p.mag()*k).sum(1)*3.141592653589795/grid.n
        derr=(v.mag()*k**2).sum(1)*3.141592653589795/grid.n
        angle=grid.roots.real
        ca=.43
        jac=(1+ca*ca+2*ca*angle)/(1-ca*ca)
        jacerr=2*ca/(1-ca*ca)*3.141592653589795/grid.n+1e-12
        ylo=y.c-y.r-up(yerr[:,None])
        pa=up(yp.mag()+up(perr[:,None])+2.0001e-5)
        aa=up(3*(jac+jacerr)*(dy.mag()+up(derr[:,None]))+2.0001e-5)
        # R607 real field and derivatives compared to R497. The same radial
        # metric is used. The weak residual does not enter this multiplication.
        wmin=np.maximum(.6299,2*ylo-iw.mag()[:,None]*(pa**2+aa**2)-2.001e-6)
        a=up(iw.mag()[:,None]*pa/wmin)
        parts.append(up(np.min(np.stack([np.full(len(local),2.705),a.max(1)]),axis=0)))
    return np.concatenate(parts)

def run(core,radius,output):
    js=verified(core/'actual-r607-bivariate-jets.npz','d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59')
    clk=verified(core/'r607-wave-clock.json','c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599')
    verified(core/'meta.json','ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b')
    verified(core/'jets.bin','55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5')
    met=sorted(json.loads(clk),key=lambda x:x['l'])
    rtxt=gzip.decompress(radius.read_bytes())
    assert hashlib.sha256(rtxt).hexdigest()=='1da65490886be70eea2df5ebe0e78ea05dd7a504a77463e23a6e9573259f0d84'
    rows=json.loads(rtxt)['rows']
    with np.load(core/'actual-r607-bivariate-jets.npz') as n:
        ts=n['nodes']; regular=n['regular']; sleeves=n['sleeve']; left=n['sl']; right=n['sr']
    j=np.flatnonzero((ts>4.671418214846)&(ts<6.230920331076))
    assert len(j)==1943 and j.min()>0 and j.max()<4119
    node=ts[j]
    upper=np.stack((node-right[j-1],left[j]-node),axis=1)
    assert np.min(upper)>0 and np.max(upper)<2e-8
    # The subrows in sl/sr already include an absolute floating endpoint pad.
    delta=up(upper+1e-14)
    r2=np.stack((regular[j-1,2,0],regular[j,2,0]),axis=1)
    # The chosen target is the arithmetic average of the two rounded bare
    # polynomial accelerations. The generous 1e-8 allowance is relative
    # to the full bare second-derivative Bernstein norm, not the jump.
    gap=up(r2+(.50000001*(r2.sum(axis=1)))[:,None])
    m3=np.stack((sleeves[j-1,1,3,0],sleeves[j,0,3,0]),axis=1)
    p3=up(.19632*delta*m3+3.946*gap)
    lo=np.array([v['l'] for v in met]); hi=np.array([v['r'] for v in met])
    zinv=[]
    for x,(dl,dr) in zip(node,delta,strict=True):
        hits=(hi>=x-dl-1e-13)&(lo<=x+dr+1e-13)
        assert hits.any()
        qlo=min(met[i]['q'][0] for i in np.flatnonzero(hits))
        assert qlo>0
        zinv.append(up(1/np.sqrt(qlo)))
    zinv=np.array(zinv)
    tt=np.array([v[0] for v in rows]+[rows[-1][1]])
    ids=np.searchsorted(tt,node,side='right')-1
    assert np.all(tt[ids]<=node) and np.all(node<=tt[ids+1])
    scalar=Scalar(core/'meta.json',core/'jets.bin')
    coef=radial_coefficient(scalar,rows,met,ids,node,Circle(2048))
    # |D_sigma a0| and |partial_theta a0| bound the Eulerian radial change
    # through a sleeve at any physical theta. The fixed real theta derivative
    # costs < 1e5 here by the interval field bounds.
    coef=up(np.minimum(2.705,coef+1e5*delta.max(axis=1)))
    a=np.minimum(3.663752,up(coef/.7369748))[:,None]
    z=zinv[:,None]
    v=up((p3*z*a).sum(axis=1))
    lo_width=upper-2.4e-14
    assert np.min(lo_width)>0
    t2=up(.033734*delta**2*m3+.539*delta*gap)
    t3v=up(2.507*m3+50.17*gap/lo_width)
    regtheta=np.stack((regular[j-1,2,1],regular[j,2,1]),axis=1)
    btheta=up(regtheta+(.50000001*regtheta.sum(axis=1))[:,None])
    h3theta=np.stack((sleeves[j-1,1,3,1],sleeves[j,0,3,1]),axis=1)
    ttheta=up(.19632*delta*h3theta+3.946*btheta)
    rate=up(1.370091**2*1.112**2/.630*z*z*(45+2.65*(30*z*z+121/.630+2.006+50+400000/z)))
    hi=up((np.sqrt(1.6850001)/6*(rate*p3+a*1.370091*z*z*(t3v+10*ttheta))).sum(1))
    vals={}
    whole={}
    for exp in range(14,64):
        J=2**exp
        whole[str(exp)]=float(up((1+1e-8)*np.minimum(v,hi/J).sum()))
        for mult in (1,2,4,16):
            low=up((t2*(2.9e6+6*4.28*a*z*mult*J)).sum(1))
            vals[f'{exp}-{mult}']=float(up(.000199+(1+1e-8)*np.minimum.reduce([v,hi/J,low]).sum()))
    output.write_text(json.dumps(dict(seams=len(node),wholeHigh=whole,frequencyUpper=vals,jointHigh=float(up(hi.sum()*(1+1e-8))),jointAbsolute=float(up(sum(v)*(1+1e-8))),sumWeightedThird=float(up((p3*zinv[:,None]).sum())),maxNode=int(j[np.argmax(v)]),largest=float(v.max()),globalPrice=float(up(2.705/.7369748*(p3*zinv[:,None]).sum()))),indent=2)+'\n')
    print(output.read_text())

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('core','radius','output'):p.add_argument(k,type=Path)
    a=p.parse_args()
    run(a.core,a.radius,a.output)

