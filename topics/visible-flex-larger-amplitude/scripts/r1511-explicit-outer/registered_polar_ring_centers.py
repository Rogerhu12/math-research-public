"""Remaining meridian length for registered finite position rings, with exact dyadic centers."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import free_cartesian_polar_disk as w

OUT=Path("polar_center_native");OUT.mkdir(exist_ok=True)
def upnorm(v):
    s=sum(x*x for x in v); scale=10**15
    n=isqrt(s.numerator*scale**2//s.denominator)
    return F(n+1,scale)
def center(v):
    return [sum(map(F.from_float,map(float,v[:,i])))/len(v) for i in range(3)]
def integral(f,a,b):
    return quad(f,a,b,epsabs=2e-13,epsrel=3e-13,limit=80)[0]
def proper(r):
    total=.5*(.75*np.hypot(1.,.6*.75)+np.arcsinh(.6*.75)/.6)
    for k,a,b in [(1,.75,1.25),(2,1.25,w.R2-.25),(3,w.R2-.25,w.R2+.25),(4,w.R2+.25,w.R3)]:
        cuts=(a+(b-a)*np.array([0,.09,.91,1.])) if k in (1,3) else [a,b]
        for i,j in zip(cuts[:-1],cuts[1:]):
            if r<=i:return total
            end=min(r,j)
            total+=integral(lambda x:w.geo(k,x)[-1],i,end)
            if r<=j:return total
    if r<=w.R3+1e-11:return total
    def rad(u):return w.R3+w.TURN*integral(lambda x:w.geo(5,x)[0],0,u)
    u=brentq(lambda x:rad(x)-r,0,1.) if r<rad(1.) else 1.
    return total+u*w.TURN
def lower_s(r):
    # First parabolic arc > .774, both first-drop component slopes >= .297,
    # and through the next cone's far end all slopes >= .16. Everywhere s_r>=1.
    A=F(3,4);B=F(29561,10000);C=F(4364,1000);r=F(r)
    return F(774,1000)+F(1043,1000)*(min(r,B)-A)+F(1012,1000)*max(0,min(r,C)-B)+max(0,r-C)
def review(path,kind,tag,deg,h):
    fs=[]
    for side in (0,1):
        d=np.load(path/f"{tag}_{side}_{deg}_{h:.2f}.npz")
        arr=np.asarray(d["fields"]);rows=np.asarray(d["stations" if kind=="cart" else "rows"])
        assert len(rows)==11*len(arr)
        fs.append([(float(rows[11*i+10,0]),x[0]) for i,x in enumerate(arr)])
    d0=F(49984514,10**7);hh=F(str(h))
    dmin=d0+F(471,100)*hh**3-F(3901,100000)*hh**2*(1-hh)
    nominal=w.POLE0+4.71*h**3-.03901*h*h*(1-h)
    results=[]
    for (r,x),(rb,y) in zip(*fs):
        if abs(r-rb)>5e-8:break
        # Metadata of the saved word define this material radius. Deduct one
        # micro unit before using the universal lower estimate as a conservative cutoff.
        certified_r=F(int((min(r,rb)-1e-6)*10**6),10**6)
        c0,c1=center(x),center(y)
        centerCost=upnorm(c0)+upnorm(c1)
        intrinsic=2*(F(6941,1000)-lower_s(certified_r))
        # Relative 1 ppm in operator norm costs sqrt(1+1e-6) on paths.
        # Meridian-only normalized Gram entry <=1ppm has this same path factor.
        eps=F(2000001,2000000)
        margin=dmin-centerCost-eps*intrinsic
        a=x-x.mean(0);b=y-y.mean(0);cov=a.T@b/len(a)
        rms=max(0.,np.mean(np.sum(a*a+b*b,axis=1))-2*np.linalg.svd(cov,compute_uv=False).sum())
        L=2*(6.840252601374549-proper(min(r,rb)))
        best=float(centerCost)+np.sqrt(max(0,L*L-rms))
        results.append(dict(radius=r,certifiedRadius=float(certified_r),centerLengths=list(map(float,[upnorm(c0),upnorm(c1)])),
            remaining=L,registeredVariance=rms,nominalExcess=nominal-best,strictExcess=str(margin),
            strictDecimal=float(margin),hardCenterChange=max(0.,float(margin))/2))
    positive=[z for z in results if z["strictDecimal"]>0]
    return dict(kind=kind,tag=tag,degree=deg,time=h,available=len(results),
                first=positive[0] if positive else None,maximal=max(results,key=lambda z:z["strictDecimal"]) if results else None)
def main():
    rows=[]
    for kind,path,tags,degs in (("cart",Path("first"),["original-pole-values","new-pole-values"],[20,28]),
                                ("complex",Path("second"),["strong","intermediate","mild"],[24,40])):
        for tag in tags:
            for i,d in enumerate(degs):
                for h in ([0,.5,1.] if i==0 else [0,.25,.5,.75,1.]):
                    r=review(path,kind,tag,d,h);rows.append(r)
                    print("POLAR-CENTERS",json.dumps(r),flush=True)
    (OUT/"centers.json").write_text(json.dumps(rows,indent=2))
if __name__=="__main__":main()
