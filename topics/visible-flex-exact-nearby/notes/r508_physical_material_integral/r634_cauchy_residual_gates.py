"""Exact-integer bounds for the displacement residual on all retained optical orders."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np


DEN = 2**44
ENDPOINTS = [0,75000,2**19,2**28,2**34,2**41,2**48]
MASK = "58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b"


def cdiv(d):
    """An entrywise upper multiple of 2^-44 for a positive integer reciprocal."""
    return (DEN-1)//d+1


def rows(target,source):
    # Reflection symmetry lets us inspect only nonnegative target orders.
    positive=source[source>0]
    res=np.empty(len(target),np.int64)
    for a in range(0,len(target),64):
        j=target[a:a+64,None]
        d=abs(j-source)
        dsum=np.where(d==0,0,cdiv(np.maximum(d,1))).sum(axis=1,dtype=np.int64)
        # Add all negative source frequencies; d>0 because positive excludes zero.
        res[a:a+len(j)]=dsum+cdiv(j+positive).sum(axis=1,dtype=np.int64)
    return int(np.max(res))


def maxrow(a,b,i,j):
    # For two distinct magnitude bands every pair has one strict sign after folding.
    # 1/(n-m)+1/(n+m) increases with m<n and decreases with m for m>n.
    # Consequently evaluate only the relevant actual extremal row. Evaluate the
    # original exact rationals at this maximizer before rounding upward.
    if i<j:return rows(a[-1:],b)
    if i>j:return rows(a[:1],b)
    return rows(a,b)


def upper_sqrt(n):
    a=math.isqrt(n)
    return a+(a*a<n)


def main(path,destination):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=MASK:
        raise ValueError("different weighted-exterior trace coordinates")
    h=np.loadtxt(path,dtype=np.int64)
    if len(h)!=61385 or h[0]!=0 or np.any(np.diff(h)<=0) or h[-1]!=29985342918350:
        raise ValueError("invalid ambient frequency list")
    gr=[h[(h>=a)&(h<b)] for a,b in zip(ENDPOINTS,ENDPOINTS[1:])]
    assert sum(map(len,gr))==len(h)
    # A crude, explicit independent int64 overflow guard for every row sum.
    if 2*len(h)*DEN>=2**63:raise ValueError("row sum could overflow int64")
    piupper=(314160*DEN+99999)//100000
    r=[[None if i==j==0 else maxrow(x,y,i,j)
        for j,y in enumerate(gr)] for i,x in enumerate(gr)]
    z=[[piupper if r[i][j] is None else min(piupper,upper_sqrt(r[i][j]*r[j][i]))
        for j in range(len(gr))] for i in range(len(gr))]
    dmin=[]
    hsq=[]
    sqpi=(328989*DEN+99999)//100000
    for i,a in enumerate(gr):
        dd=[];ss=[]
        for j,b in enumerate(gr):
            if i<j:d=int(b[0]-a[-1])
            elif i>j:d=int(a[0]-b[-1])
            else:
                gaps=np.diff(a).tolist()
                if a[0]>0:gaps.append(2*int(a[0]))
                d=min(gaps)
            dd.append(d)
            if r[i][j] is None:v=sqpi
            else:
                mass=upper_sqrt(r[i][j]*r[j][i])
                v=min(sqpi,(mass+d-1)//d)
            ss.append(v)
        dmin.append(dd);hsq.append(ss)
    result={"minimumOffDiagonalSpacing":dmin,"quadraticHilbertUpperDirected":hsq,"sourceSHA256":MASK,"denominator":DEN,"magnitudes":list(map(len,gr)),
        "intervals":ENDPOINTS,"absoluteRowsDirected":r,"hilbertUpperDirected":z,
        "min":[int(x[0]) for x in gr],"max":[int(x[-1]) for x in gr],
        "scope":"Full signed ambient frequencies; equal nodes omitted; dense first diagonal uses pi."}
    destination.write_text(json.dumps(result,indent=2)+"\n")
    print("R634_HILBERT_RESIDUAL",json.dumps({"counts":result["magnitudes"],
        "normUpper":[[t/DEN for t in x] for x in z]}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("retained",type=Path);p.add_argument("report",type=Path)
    a=p.parse_args();main(a.retained,a.report)
