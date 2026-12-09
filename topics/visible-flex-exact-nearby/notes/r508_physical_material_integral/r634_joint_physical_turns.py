"""Verified joint physical Cauchy projections at the two actual R607 turning circles."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

SHA = [
    ['2dc8a9d9fbe33f76ea6fafca068a57ac1cc32b7705cca1678a55e01676b55b96',
     '9f3ba3d85b29530655319e3edaaeaefbecb86a5e8530c3f4d57dfbe041b01f3a'],
    ['c6daa26aaade5d182a0b9bfac2ad84d2d021c383d5a56e6c455f9aacd594eda1',
     '199607cff8583147a309f549f5424fa181f00ace07a96b685b7487d62c6230da'],
]
RANK = [0,1,2,4,8,12,16,24,32,64,128,256]
CUT = RANK[:9]
UP = 1. + 1e-11
TINY = 1e-60


def up(x):
    return (x + TINY)*UP


def norm_upper(a):
    if a.size == 0:
        return 0.
    b = abs(a)
    square = a.T @ a
    fee = 1e-13*(b.T @ b) + TINY
    return up(np.sqrt(up(np.max(up(np.sum(abs(square)+fee,axis=1))))))


def read(root):
    parts = {}
    for e in range(2):
        for par in range(2):
            name = f'physical-true-root-{e}-{par}.npz'
            f, = root.rglob(name)
            if hashlib.sha256(f.read_bytes()).hexdigest() != SHA[e][par]:
                raise ValueError(name)
            with np.load(f,allow_pickle=False) as z:
                y = z['endpointTrial']
                h,p = z['heightError'], z['pressureError']
                if (list(z['ranks'])!=RANK or y.shape!=(257,66-2*par,2)
                    or h.shape!=(13,66-2*par) or h.shape!=p.shape
                    or not all(np.isfinite(a).all() for a in (h,p,y))
                    or min(h.min(),p.min()) <= 0):
                    raise ValueError('incomplete signed physics')
                parts[e,par] = (y,h,p)
    return parts


def norm_price(invrows, err, par, r):
    # Every cut error is a joint Euclidean row norm for ONE input column.
    # Dynamic partition of the TRUE output test into consecutive disjoint
    # shells. Prices always retain the full error through the shell's top.
    ks = [k for k in CUT if par<=k<=r]
    best = [np.zeros(err.shape[1])]
    for stop,k in enumerate(ks):
        choices = []
        for start in range(stop+1):
            offset = 0 if start==0 else ks[start-1]+1-par
            n = norm_upper(invrows[:,offset:k+1-par])
            choices.append(up(best[start] + n*err[RANK.index(k)]))
        best.append(np.min(choices,axis=0))
    return best[-1]


def compare(parts,ends,par,r,subsplit):
    n = r+1-par
    if n == 0:
        return {'singularLower':1e99,'radius':0.}
    mats,errs = [],[]
    for side,slot in ends:
        y,eh,ep = parts[side,par]
        cols = np.r_[np.arange(0,2*n,2),np.arange(1,2*n,2)]
        mats.append(y[par:par+n,cols,slot])
        errs.append((eh,ep)[slot][:,cols])
    A = np.concatenate(mats)
    inverse = np.linalg.inv(A)  # a literal binary64 preconditioner candidate
    if not np.isfinite(inverse).all():
        return {}
    num=2*n
    delta = abs(np.eye(num)-inverse@A)+1e-13*(abs(inverse)@abs(A)+np.eye(num))+TINY
    if subsplit:
        raw=[0]+[k+1-par for k in CUT if par<=k<=r]
    else:
        raw=[0,n]
    br=raw+[v+n for v in raw[1:]]
    groups=[slice(l,k) for l,k in zip(br,br[1:])]
    err=np.zeros((len(groups),len(groups)))
    target=np.zeros((len(groups),2))
    for i,ix in enumerate(groups):
        col=np.zeros(num)
        for j in range(2):
            x=inverse[ix,j*n:(j+1)*n]
            col=up(col+norm_price(x,errs[j],par,r))
            target[i,j]=norm_upper(x)
        for j,jx in enumerate(groups):
            err[i,j]=up(norm_upper(delta[ix,jx])+up(np.sqrt(up(np.sum(col[jx]**2)))))
    # Positive witness: Bx<=rho*x, rho<1 bounds the exact resolvent.
    b=err
    eye=np.eye(len(groups))
    x=np.linalg.solve(eye-b,np.ones(len(groups)))
    if min(x)<=0. or not np.isfinite(x).all():
        return {}
    rho=up(np.max(up(b@x)/x))
    if rho>=1.:
        return {}
    # Compute an upper matrix Y >= target + B Y.  In exact arithmetic
    # this is proved by the last componentwise comparison, independent
    # of the accuracy of the approximate matrix solves.
    y=np.maximum(0.,np.linalg.solve(eye-b,target))
    for repeat in range(3):
        rem=np.maximum(0.,up(target+up(b@y))-y)
        add=up(np.max(up(rem)/x[:,None],axis=0)/(1-rho))
        y=up(y+x[:,None]*add)
        if np.all(y>=up(target+up(b@y))):
            break
    else:
        return {}
    g=norm_upper(y)
    return {'inverseUpper':float(g),'singularLower':float(np.nextafter(1./g,0.)),
            'radius':float(rho),'rowGroups':len(groups)}


def run(root,out):
    parts=read(root)
    endpoint={'south':[(0,0),(0,1)],'north':[(1,0),(1,1)],
              'height-height':[(0,0),(1,0)],'height-pressure':[(0,0),(1,1)],
              'pressure-height':[(0,1),(1,0)],'pressure-pressure':[(0,1),(1,1)]}
    rows=[]
    for label,slots in endpoint.items():
        for r in CUT:
            got=[]
            for par in range(2):
                attempts=[compare(parts,slots,par,r,split) for split in (False,True)]
                usable=[d for d in attempts if d]
                got.append(max(usable,key=lambda d:d['singularLower']) if usable else None)
            lo=min(d['singularLower'] for d in got) if all(got) else 0.
            rows.append(dict(group=label,rank=r,singularLower=lo,parities=got))
    out.mkdir(parents=True,exist_ok=True)
    ans=dict(inputMembers=SHA,inputCoordinates='midpoint h,p',rows=rows)
    (out/'joint-physical-turn-reads.json').write_text(json.dumps(ans,sort_keys=True)+'\n')
    print('R634_TRUE_JOINT_TURN',json.dumps(rows,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    run(args.root,args.out)
