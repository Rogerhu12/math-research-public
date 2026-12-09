"""Price both direct terminal arms of the actual material trials on every exterior group."""
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from r634_critical_cap_residuals import ceil, d, root, upper


A=d(".00048")
DZ=d("3.391")
HEAD=[45000,64000,68500,75000,2**19,2**28,2**34,2**48]
SOURCE=("5c6615d51718d27871fb7ebbd093d95793c9642f3af4e8a71b9939157db708d9",
        "7cbae3d8e1dd4bfddcca7c3d3b837c0f3a186e4e964f5abcf4770a154a2c2983")

def exp_low(x,k):
    add=v=F(1)
    for i in range(1,k+1):
        add=add*x/i
        v+=add
    return v,add

def exp_upper(x):
    assert 0<=x<1
    s,term=exp_low(x,16)
    return upper(s+term*x/17/(1-x/18))

def sixth(x):
    # A proposed dyadic number is accepted only upon direct rational substitution.
    z=F.from_float(float(x)**(1/6))*d("1.0000000001")
    assert z**6>=x
    return upper(z)

def lift(Y,Yx,kt):
    length=d(".005999")
    if Yx>0:
        length=min(length,F.from_float(float(6*Y**2/(kt*Yx**2))**(1/3)))
    return root((1/length+length/3)*Y**2+kt*length**2*Yx**2/12)

def price(h,p,e):
    MU,kt=((398,25),(1034,60))[e]
    ones=[(F(1) if n==0 else root(F(2)))*exp_upper(A*DZ*n) for n in range(129)]
    y=sum(q*abs(F(v)) for q,v in zip(ones,h))
    yp=sum(3*DZ*n*q*abs(F(v)) for n,(q,v) in enumerate(zip(ones,h)))
    pm=sum(q*abs(F(v)) for q,v in zip(ones,p))
    yh=lift(y,yp,kt)
    out={}
    for J in HEAD:
        l=min(d(".005999"),F.from_float((6/(kt*(3*J)**2))**(1/3)))
        assert l>0 and A*J>F(7,6)
        k=root(1/l+l/3+kt*(3*J)**2*l*l/12)
        # |m^-1|<3 on |Im Z|<=.00079; the real physical label derivative is 3*d/dZ.
        dm=F(30000)
        assert dm>=9/(d(".00079")-A)
        high=3*k+dm*l*root(F(kt,12))
        fac=root(F(2))*sixth(1+J)/(d(".44")*exp_low(A*J,70)[0])
        cap=upper(fac*MU*yh*high)
        flux=upper(fac*3*DZ*pm)
        # A 1e-30 floor is purely a decimal display convention.
        out[str(J)]=[str(F(ceil(x*10**30),10**30)) for x in (cap,flux,cap+flux)]
    return out

def run(incidents,path):
    out={}
    for e,side in enumerate(("south","north")):
        files=list(incidents.rglob(side+"-cap-physical-data.npz"))
        assert len(files)==1
        a=files[0]
        assert hashlib.file_digest(a.open("rb"),"sha256").hexdigest()==SOURCE[e]
        with np.load(a,allow_pickle=False) as f:
            x=f["opposite"]
            assert x.shape==(129,5,2)
            # The southern incidence is tested at the actual northern cap and conversely.
            out[side]=[price(x[:,j,0],x[:,j,1],1-e) for j in range(5)]
    path.write_text(json.dumps(out,sort_keys=True)+"\n")
    print("R634_COMPLETE_DIRECT_TERMINAL_ARMS",
          json.dumps({s:[e["45000"] for e in v] for s,v in out.items()}),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("incidents",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.incidents,a.out)
