"""Pair four current endpoint cubics over the complete physical turning circle."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix
from r508_material_field import scalar_fields
from verified_material_wave_panels import basis,ScalarAngular
from verified_finite_cap_trial import metric
from finite_cap_trace_error import trace_fee

def trace_rows(z,root):
    dt=Ball(z['times'][1])-Ball(z['times'][0]);x=(root-Ball(z['times'][0]))/dt
    out=[]
    for row in z['raw']:
        v0,d0,v1,d1=map(Ball,row)
        d=v1-v0;a=dt*d0;b=dt*d1
        out.append(v0+x*(a+x*(3*d-2*a-b+x*(-2*d+a+b))))
    return out

def pair(cap,own,opp,side):
    T=[4.671418214845624,6.230920331077978][side]
    low=float(np.nextafter(T-3e-15,-np.inf));high=float(np.nextafter(T+3e-15,np.inf))
    root=Ball.endpoints(low,high)
    records=[json.loads(s) for s in (cap/'clock.ndjson').read_text().splitlines()]
    rows=[r for r in records if r['l']<=low and r['r']>=high]
    if len(rows)!=1:raise ValueError('split the root')
    w=metric(rows[0],low,high)[2].rng();J=w*w;N=2048;cs=root_table(N)
    Z=Scalar(cap/'meta.json',cap/'jets.bin');A=ScalarAngular(Z,N,cs)
    i=Z.times.searchsorted(low,'right')-1
    if Z.times[i+1]<high:raise ValueError('split the scalar at the root')
    (v,a,_,_),(p,_,_,_)=scalar_fields(A,i,low,high,'before' if not side else 'after')
    v,a,p=v.rng(),a.rng(),p.rng();W=2*v-(p*p+a*a)/J
    weight=A.weight/(J*W*W.sqrt());C=basis(268,N,cs,1)[0]
    own_fee=trace_fee(own,64,side,cap/'cols.npz')
    own=np.load(own);opp=np.load(opp)
    if list(own['orders'])!=[10,13] or list(opp['orders'])!=[10,13]:raise ValueError('unexpected orders')
    selfrows=[dot_matrix(x,C) for x in trace_rows(own,root)]
    other=[dot_matrix(x,C) for x in trace_rows(opp,root)]
    def price(v):
        z=(v*weight).sum()/N;xx=(v*v).sum()/N
        # Degree<=536, |weight|<100 on .044. The flat L2 norm is exactly integrated.
        eps=1e-21*np.sqrt(xx.mag())+1e-20
        return [float(np.nextafter(z.c-z.r-eps,-np.inf)),float(np.nextafter(z.c+z.r+eps,np.inf))]
    signed=[];mom=[]
    for sl in [0,1]:
        for nr in [0,1]:
            l=other[sl] if side else selfrows[sl]
            r=selfrows[nr] if side else other[nr]
            # Negative Wronskian expressed with increasing tau on both inputs.
            signed.append(price(l.at(1)*r.at(0)-l.at(0)*r.at(1)))
            # Additional term for the true cap replacement in the negative Wronskian.
            mom.append(price(-l.at(1)*r.at(0) if not side else r.at(1)*l.at(0)))
    return dict(side=side,matrixOrder='(10,10),(10,13),(13,10),(13,13)',
                minusTrialW=signed,signedOwnMomentumTest=mom,ownExactCompactFee=own_fee)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('cap',type=Path);p.add_argument('own',type=Path)
    p.add_argument('opp',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',required=True,type=int)
    a=p.parse_args();z=pair(a.cap,a.own,a.opp,a.side)
    a.out.write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z),flush=True)
