"""Cauchy-free phase row on the full matched harmonic nodal lift."""
from decimal import Decimal as D, getcontext
import json
from pathlib import Path
import sys
import numpy as np

getcontext().prec=60
F=D('1.0000000001')
cuts=[0,47,355,1024,2048,3072,4096,8192,12000,16384,18432,20480]
def ff(x):return D.from_float(float(x))
def prices(folder):
    def arr(name):
        paths=list(folder.rglob(name))
        if len(paths)!=1:raise ValueError(name)
        return np.load(paths[0])
    t=arr('tube-0.03.npy');v=arr('variation-0.03.npy')
    mfile=list(folder.rglob('metric.json'))
    if len(mfile)!=1:raise ValueError('missing actual clock')
    times=json.loads(mfile[0].read_text())
    if t.shape!=(2952,7) or v.shape!=(2952,13):raise ValueError('incomplete acoustic tube')
    cp=(D(92)*(D(92)*D('.0771')).exp())
    h1=D('1.042496');hreal=D('1.007342')
    factor=9*D('1.138')**2*D('.012204').exp()/(D('18.84955')*D('.739814705')**2)
    acc=[[D(0)]*len(cuts) for _ in range(3)]
    real=D(0); store=[]
    for row,vr,m in zip(t,v,times):
        q=ff(row[4])*F
        volume=min(ff(vr[0])/cp,sum(ff(x)**2 for x in vr[2:5]))*F
        mix=q*factor
        dt=ff(row[0])*F+D('1e-13')
        real+=4*dt*volume*(mix*hreal**2)**2*F
        tr=q*D('.006102').exp();nor=tr/D('.739814705')
        rb=D('.999999')*min(D('.0029'),D('.02999')/(D('2.356')*tr),D('.01640')/nor)
        rr=min(rb,D('.999999')*D('.00401975')/(D('1.138')*nor))
        store.append((ff(m['l']),ff(m['r']),rb,rr,dt,volume,mix))
    centers=[x[0] for x in store]; ends=[x[1] for x in store]
    if any(b<a for a,b in zip(centers,centers[1:])) or any(b<a for a,b in zip(ends,ends[1:])):raise ValueError('clock order')
    from bisect import bisect_left,bisect_right
    for l,r,rb,rr,dt,volume,mix in store:
        margin=D(1)/8192+D('1e-8')
        left=bisect_left(ends,l-margin);right=bisect_right(centers,r+margin)
        nearby=store[left:right]
        rbmin=min(x[2] for x in nearby);rrmin=min(x[3] for x in nearby)
        for k,(radius,minrad,mass) in enumerate(((rr,rrmin,h1**2),(rb,rbmin,D(1)),(rr,rrmin,h1**2-1))):
            lift=D('4.117994')*(radius/D('.012')*(D(623)/D('4.117994')).ln()).exp()
            for i,j in enumerate(cuts):
                acc[k][i]+=8*dt*volume*(lift*mix*mass)**2*(-2*j*minrad).exp()*F
    return {j:str(min(D("4.117994")*real.sqrt(),acc[0][i].sqrt(),acc[1][i].sqrt()+acc[2][i].sqrt())*F) for i,j in enumerate(cuts)}
if __name__=='__main__':
    value=prices(Path(sys.argv[1]))
    text=json.dumps(value)+'\n';Path(sys.argv[2]).write_text(text);print(text)
