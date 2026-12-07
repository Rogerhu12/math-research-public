"""Complete physical-time and Hermite trial bounds for the R540 source comparison."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from moderate_radial_source import high,low,enclosure

def study(d,side):
    root=Ball.endpoints(*json.loads((d/'roots.json').read_text())[side]['root'])
    mid=(4.671418214845624+6.230920331077978)/2
    l,r=(low(root)+.00002-2e-14,mid+2e-14) if not side else (mid-2e-14,high(root)-.00002+2e-14)
    sub=32;rows=[json.loads(i) for i in (d/'metric.ndjson').read_text().splitlines()]
    charges=[Ball(0.) for _ in range(3)];maxc=0.;count=0
    for row in rows:
        x0,x1=row['l'],row['r'];ll=max(x0,l);rr=min(x1,r)
        if ll>=rr:continue
        pts=np.linspace(ll,rr,sub+1);pts[0]=ll;pts[-1]=rr
        q=(2*enclosure(pts[:-1],pts[1:])-Ball(x0)-Ball(x1))/(Ball(x1)-Ball(x0))
        items=[]
        for name,i in [('k',1),('kp',2)]:
            cf=[Ball.endpoints(*v) for v in row[name]];val=cf[-1]
            for z in reversed(cf[:-1]):val=z+q*val
            items.append(val+Ball(0.,row['remainder'][i]))
        floor=2.27e-6
        # The tighter minimum for the actual pulse support also covers the original.
        kl=np.maximum(floor,-items[0].c-items[0].r);ku=np.minimum(.914,-items[0].c+items[0].r)
        if np.any(kl>ku):raise ArithmeticError('inconsistent conformal-curvature bounds')
        K=enclosure(kl,ku)
        if low(K)<=0:raise ArithmeticError('negative-band separation')
        zi=K.sqrt().recip();width=Ball(pts[1:])-Ball(pts[:-1])
        kp=Ball(np.minimum(20.538000000001,items[1].mag()))  # R535 signed global derivative
        costs=[zi,kp*zi/K,K.sqrt()]
        for j in range(3):charges[j]=charges[j]+(costs[j]*width).sum()
        maxc=max(maxc,high(kp));count+=sub
    trial=d/('body-trial-%d.npz'%side)
    expected=['0b928506bc77d6ae08551e5d5623e7fc39db600d564989c17ebddcdcf2815df6','d8d45505ff487f49bc33e333742030525d8296e6939c19bbb17ecaf7bd3ded6c'][side]
    if hashlib.sha256(trial.read_bytes()).hexdigest()!=expected:raise ValueError('body trial mismatch')
    f=np.load(trial);y=f['y'];m=np.arange(f['b'].shape[1]);wt=np.where(m,2.,1.)
    # |complex coefficient| by the l1 norm of real and imaginary parts with directed sums.
    mag=lambda a:Ball(abs(a.real))+Ball(abs(a.imag))
    h=(Ball(y[1:])-Ball(y[:-1]))*(1.00100000000001/3)
    l0=mag(f['b'][:-1])+Ball(h.c[:,None],h.r[:,None])*mag(f['by'][:-1]);l1=mag(f['b'][1:])+Ball(h.c[:,None],h.r[:,None])*mag(f['by'][1:])
    b=enclosure(0.,np.maximum(l0.mag(),l1.mag()))
    return dict(side=side,subcells=count,invZ=high(charges[0]),KprimeZ3=high(charges[1]),Z=high(charges[2]),Kprime=maxc,polynomialSup=high((b*Ball(wt)).sum(axis=1)),polynomialTheta=high((b*Ball(wt*m)*7.54).sum(axis=1)))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('directory',type=Path);s=p.parse_args()
 print(json.dumps([study(s.directory,j) for j in range(2)],indent=2))
