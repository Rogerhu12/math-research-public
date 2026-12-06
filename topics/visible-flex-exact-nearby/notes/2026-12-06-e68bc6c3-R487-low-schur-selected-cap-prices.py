"""Directed prices for the actual cap and Riesz tests of four frozen Ritz frames."""
import json
import math
import sys
from pathlib import Path
import numpy as np

def point(a):
    z=np.asarray(a,dtype=float)
    return (z,z)

def bounds(a,b):
    return (np.nextafter(a,-np.inf),np.nextafter(b,np.inf))

def add(a,b):
    return bounds(a[0]+b[0],a[1]+b[1])

def sub(a,b):
    return bounds(a[0]-b[1],a[1]-b[0])

def mul(a,b):
    v=np.broadcast_arrays(a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return bounds(np.minimum.reduce(v),np.maximum.reduce(v))

def div(a,b):
    if np.any(b[0]<=0):raise ValueError("positive denominator required")
    return mul(a,bounds(1/b[1],1/b[0]))

def sqrt(a):
    if np.any(a[1]<0):raise ValueError("invalid norm square")
    return bounds(np.sqrt(np.maximum(a[0],0.)),np.sqrt(np.maximum(a[1],0.)))

def total(a):
    # Python fsum's possible extended-precision double rounding costs one further ulp.
    lo=math.fsum(np.ravel(a[0]));hi=math.fsum(np.ravel(a[1]))
    return bounds(np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf))

def abstop(a):
    return np.maximum(np.abs(a[0]),np.abs(a[1]))

def centered_upper(x):
    return float(np.nextafter(x,np.inf))

def material_gram(x,y,grid):
    e=x.shape[1]
    omega=1+9*np.arange(e)**2
    w=np.where(np.arange(e),.5,1.)
    h=sub(point(grid[1:,None]),point(grid[:-1,None]))
    def head(z):return point(z[:-1])
    def tail(z):return point(z[1:])
    v0=mul(head(x),head(y));v1=mul(tail(x),tail(y))
    vs=add(mul(point(2.),add(v0,v1)),add(mul(head(x),tail(y)),mul(tail(x),head(y))))
    val=div(mul(mul(h,point(omega*w)),vs),point(6.))
    dr=div(mul(point(w),mul(sub(tail(x),head(x)),sub(tail(y),head(y)))),h)
    return total(add(val,dr))

def cap_norm(v,weight):
    e=len(v)
    v=point(v);q=np.where(np.arange(e),.5,1)
    return sqrt(total(mul(point(q),mul(weight,mul(v,v)))))

def one_pair(raw,grid,m,side):
    e=m+1; x=raw[:-2,:2].reshape(grid.size,e,2)
    a=raw[-2:,:2]
    omega=sqrt(point(1+9*np.arange(e)**2))
    out=np.empty((2,2,2))
    for j in range(2):
        for k in range(2):
            out[j,k]=add(material_gram(x[:,:,j],x[:,:,k],grid),total(mul(point(a[:,j]),point(a[:,k]))))
    gramoff=max(abs(out[0,1,0]),abs(out[0,1,1]))
    gramfee=max((max(abs(out[i,i,0]-1),abs(out[i,i,1]-1))+gramoff for i in range(2)))
    edges=[];head=[]
    for j in range(2):
        cap=[]
        for k,at in enumerate([0,-1]):
            norm=cap_norm(x[at,:,j],omega)[1]
            mean=abs(x[at,0,j]);v=x[at,:,j].copy();v[0]=0
            nonmean=cap_norm(v,omega)[1]
            cap.append({"fullHhalf":float(norm),"mean":float(mean),"nonmeanHhalf":float(nonmean)})
        # True E minus the positive diagonal cap principal, before nominal finite-cap correction.
        capDual=sqrt(add(mul(point(.000948545**2*(1+1e-14)),point(cap[0]["fullHhalf"]**2*(1+1e-14))),
                         mul(point(.000083153**2*(1+1e-14)),point(cap[1]["fullHhalf"]**2*(1+1e-14)))))[1]
        traceFactor=1.000008
        edge=capDual*traceFactor
        if side=="right":
            edge+=.000011165*abs(a[0,j])/16.
        edges.append({"caps":cap,"trueRawActionMinusPrincipalUpper":centered_upper(edge*(1+2e-14)+1e-25)})

    return {"directedGram":out.tolist(),"gramOpDeviationFromIdentityUpper":centered_upper(gramfee*(1+2e-14)+1e-24),"individual":edges}

def main():
    dest=Path(sys.argv[1]);h=json.loads((dest/'directional-head.json').read_text());grid=np.array(h["grid"])
    if not 11.96968<grid[-1]<11.970:raise ValueError("wrong material trace length")
    for m in (3,7):
        v=np.load(dest/("selected-m%d.npz"%m))
        d={key:one_pair(v[key],grid,m,key) for key in ("right","left")}
        print("DIRECTED_SELECTED_CAPS "+json.dumps({"m":m,**d},separators=(",",":")),flush=True)
if __name__=="__main__":
    main()
