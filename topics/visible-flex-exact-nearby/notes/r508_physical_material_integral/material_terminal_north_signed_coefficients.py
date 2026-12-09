"""Restrict three signed R497 angular coefficient polynomials to the actual north cells."""
import argparse
import bisect
from pathlib import Path
import numpy as np

from material_terminal_cut_adjoint_prices import first
from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA


def restrict(c,mid,radius):
    # Taylor's formula is exact for each stored cubic. All interval and
    # polynomial arithmetic guards are attached to their harmonic here.
    p0,p1,p2,p3=np.moveaxis(c,1,0)
    center=((p3*mid+p2)*mid+p1)*mid+p0
    linear=(3*p3*mid+2*p2)*mid+p1
    quad=3*p3*mid+p2
    norm=np.abs(c).sum(axis=1)
    rem=radius*(np.abs(linear)+radius*(np.abs(quad)+radius*np.abs(p3)))
    return center,(rem+1e-11*norm+1e-220)*1.000000003


def measure(root,archive,out):
    with np.load(first(root,'true-positive-cell-energy.npz'),allow_pickle=False) as data:
        nodes=data['nodes']
    start=3469
    if len(nodes)!=4120 or not np.all(np.diff(nodes)>0):
        raise ValueError('different original north domain')
    bank=CollarBank(archive,float(nodes[start]),float(nodes[-1]))
    expected={f'material-eight-shard-{i}-47927124421':sha for i,sha in enumerate(BANK_SHA)}
    if bank.files!=expected:raise ValueError('different 24 signed physical tapes')
    bound=np.zeros((4119-start,3,709))
    lo=np.full((4119-start,3),np.inf);hi=np.full_like(lo,-np.inf)
    true_error=np.zeros_like(lo);leaves=0
    for at,i in enumerate(range(start,4119)):
        l,r=nodes[i:i+2]
        k=max(0,bisect.bisect_right(bank.starts,l)-1)
        end=bisect.bisect_left(bank.starts,r)
        upto=l
        for row in range(k,end):
            meta=np.asarray(bank.rows[row][0])
            a,b=meta[:2];left=max(l,a);right=min(r,b)
            if right<=left:continue
            if left!=upto or b-a<1e-8:raise ValueError('uncovered physical time')
            # A sixteen-ulp allowance on material endpoints is included in
            # the size of the local clock interval before evaluating the cubic.
            w=b-a
            center=((left-a)+(right-a))/w-1
            width=(right-left)/w+5e-14*(1+1/w)
            c=np.asarray(bank.coeff(row)[:3,:,:709])
            if c.shape!=(3,4,709):raise ValueError('different signed coefficients')
            val,err=restrict(c,center,width)
            bound[at]=np.maximum(bound[at],(np.abs(val)+err)*1.00000001)
            # On the genuine positive branch the radial and angular principal
            # coefficients are -D and -G. Only absolute values of S are used.
            low=-val[:,0]-err[:,0];high=-val[:,0]+err[:,0]
            lo[at]=np.minimum(lo[at],low);hi[at]=np.maximum(hi[at],high)
            true_error[at]=np.maximum(true_error[at],8.63*meta[2:5]+4e-14)
            upto=right;leaves+=1
        if upto!=r:raise ValueError('missing final physical time')
    out.mkdir(parents=True,exist_ok=True)
    if not np.isfinite(bound).all() or np.any(lo>hi):raise ValueError('invalid signed intervals')
    np.savez_compressed(out/'north-709-coefficients.npz',nodes=nodes,first=start,amplitude=bound,
                        meanLow=lo,meanHigh=hi,modelError=true_error*1.000002)
    print('TRUE_NORTH_709_INTERVALS',start,4119,leaves,np.max(true_error,axis=0).tolist(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=('measure','propagate'))
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--archive',type=Path);p.add_argument('--part',type=int)
    v=p.parse_args()
    if v.mode=='measure':
        measure(v.root,v.archive,v.out)
    else:
        from material_terminal_variable_north_robin import variable_kernels
        from material_terminal_north_robin_transport import run
        run(v.root,v.out,v.part,kernel=variable_kernels,spectrum=True)
