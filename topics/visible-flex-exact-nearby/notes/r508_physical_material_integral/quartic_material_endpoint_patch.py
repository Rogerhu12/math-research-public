"""Match a newly certified radial wave to the recorded physical endpoint basis."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball

def patch(data, known, actual, bubbles, body, side, j):
    spec=json.loads((actual/f'spec-{side}.json').read_text())[0]
    val=json.loads(body.read_text())
    if spec['order']!=j or val['hash']!=spec['full'] or spec['steps']!=18113 or val['steps']!=spec['steps']:
        raise ValueError('different full radial wave')
    with bubbles.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=val['bubbleHash']:raise ValueError('different quartic field')
    u=np.load(bubbles,mmap_mode='r')
    if u.shape!=(18113,2,269):raise ValueError('incomplete temporal bubble')
    def evaluated(raw,times,t,delta=None):
        v0,d0,v1,d1=[Ball(v) for v in raw]
        if delta is not None:
            v0,d0,v1,d1=[x-Ball(y) for x,y in zip([v0,d0,v1,d1],delta)]
        dt=Ball(times[1])-Ball(times[0]); d=v1-v0; da=dt*d0; db=dt*d1
        return v0+t*(da+t*(3*d-2*da-db+t*(-2*d+da+db)))
    def measured(z):
        k=Ball(np.arange(269,dtype=float))
        def norms(f):
            f=Ball(f.mag());d=(f*k).sum()
            return [float(np.nextafter(g.mag(),np.inf)) for g in (f.sum(),7.53*d,7.53**2*(f*k*k).sum()+24*d)]
        return norms(z.at(0))+norms(z.at(1))[:2]
    out={}
    for name in ['own','opposite']:
        end=side if name=='own' else 1-side
        with np.load(actual/f'{name}-{side}.npz') as a, np.load(known/f'{name}-{side}.npz') as b:
            if not np.array_equal(a['times'],b['times']):raise ValueError('different reference clocks')
            t0,t1=a['times']; raw=a['raw'][list(a['orders']).index(j)]
            root=Ball([4.671418214845624,6.230920331077978][end],3.2e-15)
            t=(root-Ball(t0))/(Ball(t1)-Ball(t0))
            if name=='opposite' or j in (10,13):
                dif=evaluated(raw,(t0,t1),t,b['raw'][list(b['orders']).index(j)])
            else:
                with np.load(data/'cols.npz') as v:
                    ix=list(v['orders']).index(j); exact=np.zeros((2,269))
                    exact[0,:65]=v['boundary'][:,ix];exact[1,:145]=(2*side-1)*v['flux'][0,0,:,ix]
                dif=evaluated(raw,(t0,t1),t)-Ball(exact)
            # The radial quartic correction is symmetric under reversing the clock.
            dif=dif+(t*t*(1-t)*(1-t))*Ball(u[-1 if end else 0])
            out[name]=measured(dif)
    return dict(side=side,order=j,cubicSHA=spec['full'],bubbleSHA=val['bubbleHash'],patches=out)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ['data','known','actual','bubbles','body']:p.add_argument(n,type=Path)
    p.add_argument('side',type=int,choices=[0,1]);p.add_argument('order',type=int)
    a=p.parse_args();print(json.dumps(patch(a.data,a.known,a.actual,a.bubbles,a.body,a.side,a.order)))
