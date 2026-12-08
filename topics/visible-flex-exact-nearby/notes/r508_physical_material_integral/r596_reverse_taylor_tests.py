"""Directed radial Bernstein and angular triangle bounds for the two fixed P6 tests."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from material_terminal_signed_subspace import TestColumns


def bernstein_coefficients():
    def leg(k):
        return [(-1)**(k-j)*math.comb(k,j)*math.comb(k+j,j) if j<=k else 0 for j in range(7)]
    polynomials=[[1,-1],[0,1]]
    for k in range(2,7):
        polynomials.append([F(x-y,2*k-1) for x,y in zip(leg(k),leg(k-2))])
    return np.array([[float(sum(F(math.comb(i,j),math.comb(6,j))*c[j]
                                for j in range(min(i+1,len(c)))))
                      for c in polynomials] for i in range(7)])


def run(root):
    mesh=next(root.rglob('nodes.npy')).parent
    x=np.load(mesh/'nodes.npy');intervals=np.column_stack((x[:-1],x[1:]))
    frames=[p.parent for p in root.rglob('interiors.npy')]
    U=TestColumns(intervals,mesh,frames,None,1.)
    if len(intervals)!=4119 or np.any(np.diff(x)<=0):
        raise ValueError("physical radial clock")
    B=bernstein_coefficients()
    # Input binary64 values represent exact real dyadics. Seven products,
    # coefficients rounded once, and the two subtractands taken separately.
    n=3*np.arange(355);out=np.zeros((4119,2,3,2))
    cuts=np.zeros((2,2,2))
    for i,(l,r) in enumerate(intervals):
        k=np.searchsorted(U.end,i,side='right');a=0 if not k else U.end[k-1]
        src=np.concatenate((U.val[i:i+2],U.groups[k][i-a]))[:,:,[1,3]].reshape(7,-1)
        m=(B@src).reshape(7,355,2)
        e=((np.abs(B)@np.abs(src))*2e-14+1e-200).reshape(m.shape)
        upper=np.abs(m)+e
        radial=(np.abs(np.diff(m,axis=0))+e[1:]+e[:-1]+2e-16*(upper[1:]+upper[:-1]))*(6/(r-l))
        for c,first in enumerate([0,47]):
            v=upper[:,first:];d=radial[:,first:];j=n[None,first:,None]
            out[i,c,0]=(v.sum(axis=1)).max(axis=0)
            out[i,c,1]=(d.sum(axis=1)).max(axis=0)
            out[i,c,2]=((j*v).sum(axis=1)).max(axis=0)
    out=out*(1+3e-12)+1e-170
    for z,first in enumerate([0,47]):
        cuts[:,z,:]=np.abs(U.val[[0,-1],first:,:][:,:,[1,3]]).sum(axis=1)*(1+3e-12)+1e-170
    np.savez(root/'test-suprema.npz',nodes=x,upper=out,cuts=cuts)
    box=lambda lo,hi:out[(x[:-1]<hi)&(x[1:]>lo)].max(axis=0).tolist()
    print('R596_TEST_SUPREMA',json.dumps(dict(
        order='full or 47..354; value, radial or angular derivative; tests 1,3',
        cuts=cuts.tolist(),south=box(-1e4,4.29),middle=box(4.29,7.11),north=box(7.11,1e4))),flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]))
