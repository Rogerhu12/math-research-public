"""Price each polar trial flux jump with its actual material angular coefficient."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from strong_polar_conormal import Ball,Scalar,root_table,dot_matrix,Taylor,ScalarAngular,Height,metric,scalar_at,weighted_square,safe_sqrt,lo,hi

def price(folder,clock,trial,side):
    digest=hashlib.sha256(trial.read_bytes()).hexdigest()
    if digest!=['aee39a7d7715aa80c6f25b158b812b2db15a385a8c812c473dec0fb41a122463','2a3dd5de41fc0cecec3da450e08821ee0a5f6d0443c7364c9d7ca3f61f73fd37'][side]:raise ValueError('different compact trial')
    n=4096;Z=Scalar(folder/'meta.json',folder/'jets.bin');cs=root_table(n);AF=ScalarAngular(Z,n,cs)
    T=Height(trial,cs,[10,13]);rows=[json.loads(s) for s in clock.read_text().splitlines()]
    left=np.array([r['l'] for r in rows]);sg=2*side-1
    root=Ball([4.671418214845624,6.230920331077978][side],3e-15)
    total=[Ball(0.),Ball(0.)];unc=[Ball(0.),Ball(0.)]
    for j in range(1,len(T.grid)):
        dl=Ball(T.grid[j])-Ball(T.grid[j-1]);b=(Ball(T.val[j-1,-1])-Ball(T.val[j-1,-2]))*T.deg/dl
        if j+1<len(T.grid):
            dr=Ball(T.grid[j+1])-Ball(T.grid[j]);b=b-(Ball(T.val[j,1])-Ball(T.val[j,0]))*T.deg/dr
        c=root+sg*Ball(T.grid[j]);l,r=lo(c),hi(c)
        edges=sorted(set([l,r]+[float(x) for x in Z.times[Z.times.searchsorted(l,'right'):Z.times.searchsorted(r,'left')]]
                         +[float(x) for x in left[left.searchsorted(l,'right'):left.searchsorted(r,'left')]]))
        vals=[0.,0.]
        for v,w in zip(edges[:-1],edges[1:]):
            i=Z.times.searchsorted(v,'right')-1;k=left.searchsorted(v,'right')-1
            if i<0 or w>Z.times[i+1] or k<0 or w>rows[k]['r']:raise ValueError('uncovered flux seam')
            u,kap,rad=metric(rows[k],v,w);J=rad*rad
            z,za,zaa,_,p,*_=scalar_at(AF,i,v,w,sg==1)
            W=2*z-(p*p+za*za)/J;C=zaa+u*p-J
            wr=W.rng();PP=(J.rng()*wr*wr.sqrt()).recip()
            if lo(rad.rng())<=.27:raise ValueError('outside analytic quadrature radius')
            for col in (0,1):
                data=Ball(b.c[:,col],b.r[:,col]);jump=dot_matrix(data,T.matrix[0])
                hit=safe_sqrt(weighted_square(C*Taylor.const(jump),AF.weight*PP*PP,n,1e-25))
                vals[col]=max(vals[col],hi(hit))
        for col in (0,1):
            data=Ball(b.c[:,col],b.r[:,col]);j0=safe_sqrt(2.51*((data*data).sum()+data.at(0)*data.at(0))/2)
            # R542 gives |delta C_normalized|<1.007e-9, |delta W|<7.203e-11
            # on the two positive collars, with -C_normalized<7.54, W>.63156.
            fee=Ball(5e-9)*j0;total[col]+=Ball(vals[col])+fee;unc[col]+=fee
    return dict(side=side,orders=[10,13],trialSHA=digest,seams=len(T.grid)-1,angularNodes=n,
        actualJumps=[hi(x) for x in total],mediumChangeInJumps=[hi(x) for x in unc])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);p.add_argument('clock',type=Path);p.add_argument('trial',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,required=True);a=p.parse_args()
    z=price(a.folder,a.clock,a.trial,a.side);a.out.write_text(json.dumps(z)+'\n');print('SEAMS',json.dumps(z),flush=True)
