"""Check the actual a946 position on narrow transition centers and a matched independent mesh."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('protected',HERE/'3f95_short_cooriented_protected_turn.py')
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)


def audit(log):
    P.install();seed=P.M.N.Surface(8).s
    with log.open(errors='replace') as f:
        rows=[json.loads(l[l.index('{'):]) for l in f if '{"stage": "protected_independent"' in l]
    if len(rows)!=1:raise ValueError('one complete original signed observation required')
    row=rows[0];c=np.ascontiguousarray(row['controls'],'<f8')
    want='a946f2d5fd25dce537fdfb7578b91630df12a8b380fadc616451176d33f80939'
    if c.shape!=(2,7,6,5) or row['sha']!=want or hashlib.sha256(c.tobytes()).hexdigest()!=want:
        raise ValueError('true parent control')
    x,y,t=P.C.points(29,53,12,.37)
    use=np.r_[x[::2],.16821827586206897,.27477,.252,.30301775,.3648678947]
    pos=[]
    for c0,h in zip(P.CENTERS,P.HALF_WIDTHS):
        pos.extend((c0+h*np.linspace(-1,1,17))*seed.WIDTH)
    y=np.unique(np.r_[y,pos,seed.Y_KNOTS,.009594,.0096])
    x=np.unique(use);t=np.unique(np.r_[t,np.linspace(0,np.pi,13)])
    g=P.C.Grid(seed,x,y,t,5);R=g.rule;gt=g.target;e,f,gg=np.moveaxis(gt,-1,0)
    metrics={}
    for factor in (0.,.25,.5,.75,1.):
        R.coefficient=factor*c;kmax=peak=0;ks=None;gs=None
        for z in t:
            j,_=R.phase(z,g.gg);V,U=j[1:3];N=np.cross(V,U);sq=np.einsum('xyi,xyi->xy',N,N);N/=np.sqrt(sq)[:,:,None]
            l,m,n=[(N*q).sum(axis=-1) for q in j[3:6]];E,F,G=np.moveaxis(seed.first_form(j),-1,0)
            mean=(l*G+n*E-2*m*F)/(2*sq);K=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(l*n-m*m)/sq))
            mu=f/e;d=gg-mu*f;a=(E-e)/e;b=(F-f-mu*(E-e))/np.sqrt(e*d);cc=(G-gg-2*mu*(F-f)+mu*mu*(E-e))/d
            v=(abs(a+cc)+np.hypot(a-cc,2*b))/2
            for key,array in [('K',K),('gram',v)]:
                val=float(array.max())
                if key=='K' and val>kmax:kmax=val;ii,jj=np.unravel_index(K.argmax(),K.shape);ks=[float(x[ii]),float(y[jj]),float(z)]
                if key=='gram' and val>peak:peak=val;ii,jj=np.unravel_index(v.argmax(),v.shape);gs=[float(x[ii]),float(y[jj]),float(z)]
        metrics[str(factor)]=dict(scale=factor,K=kmax,curvature_site=ks,peak=peak,gram_site=gs,held=P.end_support(seed,R.coefficient)['held_support'])
        print(json.dumps(dict(stage='a946_density_guard',grid=g.name,**metrics[str(factor)])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('original_log',type=Path);a=p.parse_args();audit(a.original_log)
