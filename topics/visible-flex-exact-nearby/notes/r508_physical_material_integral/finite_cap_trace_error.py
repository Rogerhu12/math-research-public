"""Interval transfer from each true-root Hermite trace to its low cap Dirichlet row."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball

def trace_fee(path,m,side,actual_basis=None):
    z=np.load(path);times=z['times'];h=z['raw'];dy=np.arange(h.shape[-1])
    root=Ball([4.671418214845624,6.230920331077978][side],3.e-15)
    tau=root-Ball(times[0]);dt=Ball(times[1])-Ball(times[0]);x=tau/dt
    ans=[]
    basis=np.load(actual_basis) if actual_basis is not None else None
    for j,rule in zip(z['orders'],h):
        H0,H0p,H1,H1p=(Ball(rule[k,0]) for k in range(4))
        q=H1-H0;p1=dt*H0p;p2=3*q-dt*(2*H0p+H1p);p3=-2*q+dt*(H0p+H1p)
        d=x*(p1+x*(p2+x*p3))
        rawlow=H0.c[:m+1] if basis is None else basis['boundary'][:,list(basis['orders']).index(j)]
        if len(rawlow)!=m+1:raise ValueError('different cut order')
        d=d+(H0-Ball(np.pad(rawlow,(0,len(H0.c)-len(rawlow)))))
        da=d*dy
        norm=lambda a:(a*a).sum()/2+(a.at(0)*a.at(0))/2
        retained=Ball(rawlow);h2=norm(d)*2.51;dh2=norm(da)*22.59
        prices=[]
        for L in (.50,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            l=Ball(L)
            B=(Ball(30.1)/l)+10.1*l+1.72
            prices.append(float((B*h2+7.19*l*dh2).mag()))
        fee=np.nextafter(np.sqrt(min(prices)),np.inf)
        ans.append(dict(order=int(j),lowHeightL2=float(np.nextafter(np.sqrt((norm(retained)*2.51).mag()),np.inf)),L2=float(np.nextafter(np.sqrt(h2.mag()),np.inf)),
                        Htheta=float(np.nextafter(np.sqrt(dh2.mag()),np.inf)),wholePortEnergy=float(fee)))
    return ans
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('traces',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--m',type=int,default=64);p.add_argument('--side',type=int,required=True)
    p.add_argument('--basis',type=Path,help='compare to this exact stored compact-trial trace')
    a=p.parse_args();v=trace_fee(a.traces,a.m,a.side,a.basis);a.out.write_text(json.dumps(v,indent=2)+'\n')
    print(json.dumps(v),flush=True)
