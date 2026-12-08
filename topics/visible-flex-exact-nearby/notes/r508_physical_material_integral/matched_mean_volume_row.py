"""Cauchy-free scalar mean row for the actual matched two-foot field."""
from decimal import Decimal as D, getcontext
import json
from pathlib import Path
import sys
import numpy as np

getcontext().prec=60
F=D('1.0000000001')
cuts=[0,47,355,4096,8192,16384,20480,32768,65536,131072,262144,1048576]
def ff(x):return D.from_float(float(x))
def prices(folder):
    def arr(name):
        paths=list(folder.rglob(name))
        if len(paths)!=1:raise ValueError(name)
        return np.load(paths[0])
    t=arr('tube-0.03.npy');v=arr('variation-0.03.npy')
    if t.shape!=(2952,7) or v.shape!=(2952,13):raise ValueError('incomplete acoustic tube')
    cp=(D(92)*(D(92)*D('.0771')).exp())
    h1=D('1.042496');hreal=D('1.007342')
    factor=9*D('1.138')**2*D('.012204').exp()/(D('18.84955')*D('.739814705')**2)
    acc=[[D(0)]*len(cuts) for _ in range(3)]
    real=D(0)
    for row,vr in zip(t,v):
        q=ff(row[4])*F
        volume=min(ff(vr[0])/cp,sum(ff(x)**2 for x in vr[2:5]))*F
        mix=q*factor
        dt=ff(row[0])*F+D('1e-13')
        real+=4*dt*volume*(mix*hreal**2)**2*F
        tr=q*D('.006102').exp();nor=tr/D('.739814705')
        rb=D('.999999')*min(D('.0029'),D('.02999')/(D('2.356')*tr),D('.01640')/nor)
        rr=min(rb,D('.999999')*D('.00401975')/(D('1.138')*nor))
        for k,(radius,mass) in enumerate(((rr,h1**2),(rb,D(1)),(rr,h1**2-1))):
            for i,j in enumerate(cuts):
                acc[k][i]+=8*dt*volume*(mix*mass)**2*(-2*j*radius).exp()*F
    return {j:str(min(real.sqrt(),acc[0][i].sqrt(),acc[1][i].sqrt()+acc[2][i].sqrt())*F) for i,j in enumerate(cuts)}
if __name__=='__main__':
    value=prices(Path(sys.argv[1]))
    text=json.dumps(value)+'\n';Path(sys.argv[2]).write_text(text);print(text)
