"""Screen the actual intersecting parallel surfaces underlying the two-body fillet."""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import sin,cos,sqrt,pi
from pathlib import Path

nodes,weights=leggauss(32)
vcut=1.03
a0=.66
hard=1.70
r=.202
first=.408
second=.225
L1=first+r;L2=second+r
A=sin(hard)


def line(a,x):
    t=x[:,None]*(1+nodes)/2
    return x/2*(np.sqrt(1-a*a*np.sin(t)**2)@weights)


def profiles(a):
    w=np.linspace(0,vcut,93)
    C=np.sqrt(1-a*a*np.sin(w)**2);S=a*np.sin(w)
    z=line(a,w);p=a*np.cos(w)
    d=p[-1]/C[-1];center=z[-1]-d*S[-1]
    b=np.linspace(np.arcsin(S[-1]),pi/2,51)[1:]
    return (np.r_[p,d*np.cos(b)],np.r_[z,center+d*np.sin(b)],
            np.r_[C,np.cos(b)],np.r_[S,np.sin(b)])


def disk_route(h,y,R):
    d=np.hypot(h,y)
    if d<=R: return 0
    return 2*(sqrt(d*d-R*R)+R*(pi-np.arctan2(y,h)-np.arccos(R/d)))

def one(a,cut,core,extra,target,assigned=False):
    global vcut
    vcut=cut
    P,z,c,n=profiles(a)
    R=extra;b=(P+r*c)[:,None];Z=(z+r*n)[:,None]
    x0=a*cos(hard/a);y0=a*sin(hard/a)
    if y0<=R: return None
    h0=0.;h1=2.
    for _ in range(40):
        h=(h0+h1)/2
        if disk_route(h,y0,R)<target:h0=h
        else:h1=h
    h=h1
    phi=np.linspace(0,pi,511);t=np.cos(phi);si=np.sin(phi)
    X=b*t;Y=b*si;dd=np.hypot(X-x0,Z);g=np.maximum(0,1-h/np.maximum(1.e-14,dd))
    dst=np.hypot(Y,g*dd)
    dot=(c[:,None]*(Y*si+g*t*(X-x0))+n[:,None]*g*Z)/np.maximum(dst,1e-14)
    L1=r+core;L2=r+R
    arg=np.clip((L1*L1-L1*L2*dot)/(L1*L1+L2*L2-2*L1*L2*dot+1e-15),0,1)
    radius=np.sqrt(L1**2*(1-arg)**2+2*(1-arg)*arg*L1*L2*dot+(arg*L2)**2)
    mask=abs(dst-L2)<.004;err=1. if not mask.any() else float(radius[mask].min())-2*r
    # Include the complete rounded retained disk, of outer half latitude cut-.025
    vv=np.linspace(0,cut-.025,171);s=1.383+.323*np.exp(-(vv/.185)**4);cc=np.sqrt(1-a*a*np.sin(vv)**2);zz=line(a,vv)+r*a*np.sin(vv);bb=a*np.cos(vv)+r*cc
    gap1=np.hypot(bb*np.sin(s/a),np.maximum(0,np.hypot(bb*np.cos(s/a)-x0,zz)-h)).min()-L2
    gap2=np.maximum(0,np.hypot(bb-x0,zz)-h).min()-L2
    return float(min(err,gap1,gap2)),[float(err),float(gap1),float(gap2),h,x0,y0]

def main():
    for a in [.66,.70,.75,.80,.85,.90,.95,1.]:
        for vt in [.76,.86,.96,1.03]:
            tip=a*cos(vt)/sqrt(1-a*a*sin(vt)**2)
            best={}
            for target in [2.2,2.22,2.25,2.3]:
                rows=[]
                for R in np.linspace(.205,.345,20):
                    el=one(a,vt,tip-.001,float(R),target)
                    if el:rows.append((el[0],float(R),el[1]))
                best[str(target)]=max(rows) if rows else None
            print('INTRINSIC_PAIR',json.dumps(dict(a=a,cut=vt,results=best)),flush=True)
if __name__=='__main__':main()
