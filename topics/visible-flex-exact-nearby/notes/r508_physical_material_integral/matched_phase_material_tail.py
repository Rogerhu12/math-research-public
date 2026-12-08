"""Material high-input tail of the scalar conjugacy-mean row at R596."""
from decimal import Decimal as D, getcontext
from pathlib import Path
import json
import sys

import numpy as np

getcontext().prec = 50
inflate = D('1.0000000001')
def dc(v):
    return D.from_float(float(v))

def one(root, name):
    hits = list(root.rglob(name))
    if len(hits)!=1:
        raise ValueError('expected unique '+name)
    return hits[0]

def prices(root):
    tube=np.load(one(root,'tube-0.03.npy'))
    var=np.load(one(root,'variation-0.03.npy'))
    metric=json.loads(one(root,'metric.json').read_text())
    if tube.shape!=(2952,7) or var.shape!=(2952,13) or len(metric)!=2952:
        raise ValueError('incomplete physical comparison')
    cuts=[0,47,355,4096,8192,16384,20480,32768,65536,131072,262144,1048576]
    sums=[[D(0) for j in cuts] for _ in range(3)]
    low=D(1); high=D(0)
    for tt,vv,m in zip(tube,var,metric):
        dt=dc(tt[0])*inflate+D('1e-13')
        q=dc(tt[4])*inflate
        transport=q*D('.006102').exp()
        nort=transport/D('.739814705')
        radius=D('.999999')*min(D('.0029'),D('.02999')/(D('2.356')*transport),
                                  D('.00401975')/(D('1.138')*nort))
        low=min(low,radius); high=max(high,q)
        lam=(3*D('1.042496')*D('1.138')*nort)**2/D('18.84955')
        c=(dc(vv[10])+dc(vv[11])*dc(vv[7]))*inflate
        w2=(D('1.112')**2)
        uc=max(dc(abs(x)) for x in m['u'])+D('.000001')
        plain=lam*dc(vv[9])*inflate
        a0=lam*dc(vv[2])*dc(vv[7])*inflate
        # Separate the finite-label contribution from (h'^2-1).
        # Both are evaluated on the same true current characteristic foot.
        base_radius=D('.999999')*min(D('.0029'),D('.02999')/(D('2.356')*transport),D('.01640')/nort)
        for k,(rr,mass) in enumerate(((radius,D(1)),(base_radius,1/D('1.042496')**2),
                                      (radius,((1+D('.042496'))**2-1)/D('1.042496')**2))):
            for t,j in enumerate(cuts):
                gap=rr/2 if j==0 else min(rr/2,D(1)/j)
                a1=plain*(3/gap+c*uc)+a0*D('4.92')*w2
                a2=plain*(uc+3*c/gap)+a0*D('4.35')*w2
                power=(-2*D(j)*(rr-gap)).exp()
                # Allocate h and h_theta to one joint budget by triangle.
                grad=a2+a0/D(1+9*j*j).sqrt()
                sums[k][t]+=8*dt*power*mass**2*(a1*a1+grad*grad)*inflate
    return dict(min_material_radius=str(low*(2-inflate)),max_initial_Q=str(high),
                upper={str(j):str(min(sums[0][i].sqrt(),sums[1][i].sqrt()+sums[2][i].sqrt())*inflate) for i,j in enumerate(cuts)})

if __name__=='__main__':
    print(json.dumps(prices(Path(sys.argv[1]))))
