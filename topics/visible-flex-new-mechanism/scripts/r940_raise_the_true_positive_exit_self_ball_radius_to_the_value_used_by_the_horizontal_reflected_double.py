"""Close the only new edge gate for the radius .410 reflected-double hard pieces."""
from pathlib import Path
import json
import numpy as np
from flint import arb

S=10_000_000
R=arb(41)/100
B=arb(2415662)/1000000
ordinary=arb(4108)/10000
pi=arb.pi()
rball=4_100_000


def iround(x):
    k=int(round(float(x.mid())*S))
    assert abs(x-arb(k)/S)<1/arb(S)
    return k


def ceildiv(x,y):
    return -((-x)//y)


def main():
    assert B*ordinary<1 and arb(14014)/10000<(pi+2*(B*ordinary).acos())/B
    assert 2*ordinary<arb(949)/1000
    assert 4*arb(2).sqrt()*ordinary/3>arb(75)/100
    assert arb(8594)/10000-2*(R-arb(399)/1000)>2*R
    # Terminal radial enclosure of the OLD disk, copied outwards from the source proof.
    P=arb('1.4515625 +/- .000063')
    K=arb('.04792 +/- .00015')
    w=1/(1-P**2/4).sqrt()
    a=2*w/5
    c=(4*w**4/25-K).sqrt()
    b=c/w
    beta=(R*c/((1-R*a)**2-(R*b)**2).sqrt()).atan()
    omega=arb(2146477)/1000000
    assert beta<arb(45)/100 and 2*beta+arb(3)/10*omega < pi/2
    assert 73*2*pi/1536<arb(3)/10
    signrows={i:[] for i in (-1,1)}
    labels=[]
    covers=[]
    for f in sorted(Path('input').glob('*/source.npz')):
        with np.load(f) as d:
            ids=d['polar_index']
            values=d['scaled_local_xyz_n'][:,-1].astype(np.int64)
            errors=d['scaled_radius_errors'][:,-1].astype(np.int64)
            pr=int(d['price_radius'][-1])
        for row,ep,k0 in zip(values,errors,ids):
            k0=int(k0)
            th=(2*k0+1)*pi/1536
            co,si=th.cos(),th.sin()
            center={}
            for sign in (-1,1):
                v=[arb(int(x))/S+sign*R*arb(int(n))/S for x,n in zip(row[:3],row[3:])]
                center[sign]=np.array([iround(co*v[0]-si*v[1]),iround(si*v[0]+co*v[1]),iround(v[2])],dtype=np.int64)
            e=int(ep[0])+ceildiv(41*int(ep[1]),100)+ceildiv(pr*2046*(100000000+41*2415662),10**14)+2
            for slot,array in ((k0,[1,1,1]),(767-k0,[-1,1,1]),(768+k0,[-1,-1,1]),(1535-k0,[1,-1,1])):
                for sign in (-1,1):signrows[sign].append(center[sign]*array)
                labels.append(slot)
                covers.append(e)
    idx=np.argsort(labels)
    assert len(idx)==1536 and np.array_equal(np.array(labels)[idx],np.arange(1536))
    pos=np.asarray(signrows[1])[idx];neg=np.asarray(signrows[-1])[idx]
    ep=np.asarray(covers,dtype=np.int64)[idx]
    least=10**18
    min_s=10**12
    witness=None
    total=0
    for i in range(1536):
        di=np.abs(np.arange(1536)-i); mask=np.minimum(di,1536-di)>=73
        dsq=np.sum((pos[i]-neg)**2,axis=1)
        req=2*rball+ep[i]+ep
        spare=dsq-req**2
        take=int(np.argmin(np.where(mask,spare,4*10**18)))
        if spare[take]<least:least=int(spare[take]);witness=[i,take]
        min_s=min(min_s,int(dsq[mask].min()))
        total+=int(mask.sum())
    assert least>0,(least,witness)
    print('WHOLE_RADIUS_410',dict(ordinary=.4108,opposite=.410,beta_up=float(beta.upper()),count=total,
          max_per_center_cost=int(ep.max()),integer_min_squared=min_s,minimum_squared_surplus=least,witness=witness))
    m=json.loads(Path('horizontal/complete-horizontals.json').read_text())
    for v in m:
        if v['m']==410 and v['center_sign']==1 and v['side']=='below':
            print('ALL_HARD_DOUBLE',json.dumps(v,sort_keys=True))
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'new-edge.json').write_text(json.dumps(dict(total=total,maximum_error=int(ep.max()),least=least,
        min_s=min_s,witness=witness,beta=float(beta.upper())),indent=1)+'\n')


if __name__=='__main__':
    main()
