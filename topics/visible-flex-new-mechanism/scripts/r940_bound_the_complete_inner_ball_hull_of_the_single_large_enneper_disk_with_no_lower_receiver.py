"""Bound the diameter of the hard inward-ball hull by a certified support cover of all world directions."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import numpy as np
from flint import arb
from price import radial_tables,produce,rounded,S


def estimate(R):
    n=960
    rt,tf,err=radial_tables(R,n,n)
    x,y,z=produce(rt,tf,-1,np.arange(n+1))
    # Each of the two coordinate sign changes in x and y preserves the physical source.
    X=np.column_stack((abs(x.ravel()),abs(y.ravel()),z.ravel()))
    na,nb,ns=34,40,100_000
    az=[arb.pi()*i/(2*na) for i in range(na+1)]
    el=[arb.pi()*i/(2*nb) for i in range(nb+1)]
    masks=np.array([[rounded(a.cos()*b.cos(),ns),rounded(a.sin()*b.cos(),ns),rounded(b.sin(),ns)]
                    for a in az for b in el],np.int64)
    # At endpoints exact zeros must round to zero. Other rounded nonnegative components
    # need no sign adjustment for the full coordinate-reflection group.
    assert masks.min()>=0
    h1=np.full(len(masks),-10**18,np.int64);h2=h1.copy();minus=masks.copy();minus[:,2]*=-1
    for block in np.array_split(X,100):
        for j in range(0,len(masks),96):
            sl=slice(j,j+96)
            h1[sl]=np.maximum(h1[sl],np.max(block@masks[sl].T,axis=0))
            h2[sl]=np.maximum(h2[sl],np.max(block@minus[sl].T,axis=0))
    # The exact spherical grid covers all direction octants within this proved chord bound;
    # rounding each mask component adds at most sqrt(3)/ns in norm.
    H=F(22,7)*(F(1,4*na)+F(1,4*nb))
    coslo=1-H*H/2-F(2,ns)
    eunit=F(err,S)*(1+F(2,ns))
    width=F(int((h1+h2).max()),ns*S)+2*eunit
    upper=2*F(R,S)+width/coslo
    # An actual sample-pair witness gives a lower diameter without using a floating hull.
    i=int(np.argmax(h1+h2));m=masks[i];v=minus[i]
    a=X[np.argmax(X@m)];b=X[np.argmax(X@v)];dev=np.array([a[0]+b[0],a[1]+b[1],a[2]-b[2]],np.int64)
    low=2*F(R,S)+F(isqrt(int(dev@dev))-2*err,S)
    assert upper<F(9,2),float(upper)
    return dict(R=R,directions=len(masks),radial_and_quarter_angular_nodes=n+1,
                directed_point_cover=err,lower=str(low),upper=str(upper),max_width_mask=m.tolist())


def main():
    out=Path("out");out.mkdir(exist_ok=True);a=[]
    for R in (490000,500000):
        v=estimate(R);a.append(v)
        print("DIRECTED_UPPER_ONLY_INSIDE_DIAMETER",R,float(F(v["lower"])),float(F(v["upper"])),flush=True)
    (out/"all-direction-upper-only-diameter-prices.json").write_text(json.dumps(a,indent=2))

if __name__=="__main__":main()
