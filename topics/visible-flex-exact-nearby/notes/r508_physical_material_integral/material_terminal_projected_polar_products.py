"""Price angular multiplication on the remaining five complete physical elements."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_physical_robin_height import calculate, measured
from material_terminal_positive_green_pressure import bounds, tube, PAY, LAMBDA, SQ


PAST=[85,86,88,396,397,398,399,4116,4117,4118]
CURRENT=[88,398,399,4116,4117]


def install(root):
    def add(values,nodes):
        measured(root)(values,nodes)
        archives=list((root/'robin').rglob('positive-robin.npz'))
        seen=[]
        for archive in archives:
            with np.load(archive,allow_pickle=False) as data:
                if not np.array_equal(nodes,data['nodes']):
                    raise ValueError('different polar clock')
                i=data['indices'];p=data['physical']
                if p.shape!=(len(i),8) or not np.isfinite(p).all() or np.any(p>values[i]*PAY):
                    raise ValueError('different complete polar measurements')
                values[i]=np.minimum(values[i],p)
                seen.extend(i.tolist())
        if len(archives)!=5 or sorted(seen)!=PAST:
            raise ValueError('incomplete first physical Robin layer')
    return add


def price_products(local,nodes,rows,hull):
    for i,v in local.items():
        row=rows[i];g=row['G'];c=np.asarray(row['C'])
        delta=np.array([g['dA'],g['dE'],g['dD']])
        if min(nodes[i+1],nodes[-1]-nodes[i])<.51:
            delta=np.minimum(delta,tube(hull,nodes,i,v['side']==0)[:3])
        residual=(c[:,0]+delta)*PAY
        # The true coefficient is positive. The original lower gate forces
        # the signed median's constant Fourier coefficient to be positive.
        for index,median,error,operator in [(0,'a','da','supA'),(2,'d','dd','supD')]:
            center,radius=bounds(row,index)
            slack=max(1.e-12,2.e-6*center)
            v[median]=center-radius
            v[error]=(radius+slack+residual[index])*PAY
            # For each order j the angular band loses at most |j| Fourier
            # terms in projecting a shifted product. For the constant median
            # c-r the constant difference and all nonzero terms total <=r+slack.
            v[operator]=((radius+slack+c[index,2]/3)*PAY+SQ*residual[index])*PAY
        v['supE']=(min(LAMBDA*c[1,1],c[1,1]+c[1,2]/3)*PAY+SQ*residual[1])*PAY
        if min(v['a'],v['d'])<=0:
            raise ValueError('positive comparison median')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--part',type=int,required=True);p.add_argument('--parts',type=int,required=True)
    args=p.parse_args()
    calculate(args.root,args.out,args.part,args.parts,install=install,refine=price_products,
              expected=CURRENT,name='finite-band-polar-prices.npz')

    with np.load(args.out/'finite-band-polar-prices.npz',allow_pickle=False) as data:
        for k,i in enumerate(data['indices']):
            fields={n:data[n][k].tolist() for n in ('physical','coefficients','continuous','selection')}
            print('PROJECTED_POLAR_COMPARISON',int(i),json.dumps(fields),flush=True)
