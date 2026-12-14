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


def gate(a):
    p,z,c,n=profiles(a);b=(p+r*c)[:,None];Z=(z+r*n)[:,None]
    xmark=a*cos(hard/a);H=sqrt(max(0,A*A-(a*sin(hard/a))**2)+.03**2)
    plate=max(0,H-second)
    phi=np.linspace(0,pi,257)
    t=np.cos(phi);si=np.sin(phi)
    X=b*t; Y=b*si
    dd=np.hypot(X-xmark,Z)
    g=np.maximum(0,1-plate/np.maximum(1.e-14,dd))
    dist=np.hypot(Y,g*dd)
    dot=(c[:,None]*(Y*si+g*t*(X-xmark))+n[:,None]*g*Z)/np.maximum(dist,1e-14)
    h=np.clip((L1*L1-L1*L2*dot)/(L1*L1+L2*L2-2*L1*L2*dot),0,1)
    radius=np.sqrt(L1*L1*(1-h)**2+2*(1-h)*h*L1*L2*dot+(h*L2)**2)
    mask=abs(dist-L2)<.006
    if not mask.any():return None
    idx=np.unravel_index(np.where(mask,radius,1e3).argmin(),mask.shape)
    return [a,float(radius[idx]),float(dot[idx]),float(dist[idx]),float(z[idx[0]]),float(phi[idx[1]])]


def main():
    allrows=[v for a in np.linspace(a0,1,181) if (v:=gate(a)) is not None]
    print('TRUE_SPINDLE_FILLET',json.dumps(dict(minimum=min(allrows,key=lambda row:row[1]),target=2*r,L=[L1,L2])),flush=True)
    Path('spindle-barrier-fillet.json').write_text(json.dumps(allrows))
if __name__=='__main__':main()
