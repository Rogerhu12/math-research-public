"""Price both weak material directions with two exact barriers and finite ring realizations."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np
from flint import arb

from price import Q,S,route_lower,root_lo


def finite_sections(stations,nplanes,nang,nrad,R,L):
    ids=np.array(sorted({round(i*(len(stations)-1)/(nplanes-1)) for i in range(nplanes)}))
    pick=stations[ids]
    angle=arb.pi()/nang
    co=int(float(angle.cos().mid())*S)-1
    si=int(float(angle.sin().mid())*S)+2
    assert arb(co)/S<angle.cos() and angle.sin()<arb(si)/S
    # Allow another micron for the complete Euclidean coordinate error of any center.
    Rb=R-2
    q=Q-Q**3/3;rq=abs(F(L,S)-Q**2)
    pts=[(-q,rq)]
    h=pick[:,1];hc=h*co//S;hs=(h*si+S-1)//S;dr=(h+2*nrad-1)//(2*nrad)
    for j in range(-1018,1019):
        y=round(q*j*S/1024)
        gap=Rb**2-(abs(y)-pick[:,0])**2
        keep=gap>hs**2+dr**2
        if keep.any():
            cap=np.maximum(h[keep],hc[keep]+root_lo(gap[keep]-hs[keep]**2))
            pts.append((F(y,S),F(int(cap.max()),S)))
    pts.append((q,rq));hull=[]
    for p in pts:
        while len(hull)>1:
            a,b=hull[-2:]
            if (b[0]-a[0])*(p[1]-b[1])<(b[1]-a[1])*(p[0]-b[0]):break
            hull.pop()
        hull.append(p)
    val=F()
    for a,b in zip(hull,hull[1:]):
        t=sum((v-w)**2 for v,w in zip(a,b))
        val+=F(isqrt(t.numerator*10**24//t.denominator),10**12)
    return val,pick,np.array([[float(x),float(y)] for x,y in hull])


def main():
    out=Path("out");out.mkdir(exist_ok=True);records=[]
    t=arb(7)/10;q=arb(23)/20
    chord=2*q*(1+q**4/9-2*q*q*(4*t).cos()/3).sqrt()
    print("ACTUAL_WEAK_CHORD_AT_SEVEN_TENTHS",chord,flush=True)
    assert chord<arb("3.273006")
    files=sorted(Path("obstacle").rglob("free-enneper-obstacle-*.npz"))
    for path in files:
        f=np.load(path);R=int(f["working_radius"]);D=int(f["diameter_limit"]);L=int(f["axis_depth"])
        if L not in (1325000,1350000) or D not in (4740000,4780000):continue
        z=f["stations"].copy()
        h0=int(z[:,1].max())
        z[:,1]=np.minimum(z[:,1],L-R-6)
        lower,H=route_lower(z,R,L);assert (z[:,1]+R+6<=L).all()
        values=[];save=dict(continuum_hull=H,stations=z,working_radius=R,axis_depth=L,diameter_limit=D)
        for n,m,l in [(9,48,5),(17,64,7),(25,80,9),(33,96,10),(49,128,12)]:
            v,pick,hull=finite_sections(z,n,m,l,R,L);key=f"{n}_{m}_{l}"
            values.append([n,m,l,str(v)])
            save["selected_"+key]=pick;save["projected_hull_"+key]=hull
        rec=dict(R=R,D=D,L=L,cover=int(len(z)),hmax_before=h0,hmax=int(z[:,1].max()),both_continuum=str(lower),
                 finite=values,far_upper="3.273006",separation_floor=2*(L-int(z[:,1].max())))
        records.append(rec)
        print("TWO_EXACT_SIGNED_ROUTE_BARRIERS",R,L,D,float(lower),[round(float(F(row[3])),9) for row in values],rec["separation_floor"],flush=True)
        np.savez_compressed(out/f"both-weak-route-obstacles-{R}-{L}-{D}.npz",**save)
    (out/"all-two-sided-continuous-and-discrete-material-barriers.json").write_text(json.dumps(records,indent=2))
    assert any(F(r["finite"][0][-1])>F(327301,100000) for r in records)

if __name__=="__main__":main()
