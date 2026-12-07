"""Construct certified complete inward-center disks and price all weak-axis material paths on a free cap."""
import json
from fractions import Fraction
from pathlib import Path
from math import isqrt
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist

S=1_000_000
Z=100_000_000
Q=Fraction(23,20)
OUT=Path("out")
ctx.prec=110


def rounded(x,n):
    i=int(round(float(x.mid())*n))
    if not abs(x-arb(i)/n)<arb(1)/n:raise ArithmeticError("bad scalar enclosure")
    return i


def root_hi(a):
    a=np.maximum(0,a);v=np.floor(np.sqrt(a)).astype(np.int64)+1
    if not np.all(v*v>=a):raise ArithmeticError("upper root")
    return v


def root_lo(a):
    a=np.maximum(0,a);v=np.maximum(0,np.floor(np.sqrt(a)).astype(np.int64)-1)
    if not np.all(v*v<=a):raise ArithmeticError("lower root")
    return v


def radial_tables(R,npan,nu):
    q=arb(23)/20;r=arb(R)/S
    p=[q*i/npan for i in range(npan+1)]
    rad=np.array([[rounded(t,Z) for t in
        (v-2*r*v/(1+v*v),v+2*r*v/(1+v*v),v**3/3,v*v,r*(1-v*v)/(1+v*v))] for v in p],np.int64)
    phi=[arb.pi()*j/(2*nu) for j in range(nu+1)]
    tri=np.array([[rounded(t,Z) for t in (u.cos(),u.sin(),(3*u).cos(),(3*u).sin(),(2*u).cos())] for u in phi],np.int64)
    # ||d(F+-RN)|| <= (1+p^2+2R/(1+p^2)) |dz| <= 2.76 |dz|.
    # Triangular transport: radial halfstep plus q times half angular step.
    bound=arb("2.76")*(q/(2*npan)+q*arb.pi()/(4*nu))
    cover=int(np.ceil(float(bound.upper())*S))+5
    assert arb(cover-4)/S>bound
    return rad,tri,cover


def produce(rt,tf,sg,ids):
    # sg=+1 produces the exterior centers F+RN. All numerators fit in int64.
    pp=rt[ids];a,b=(0,1) if sg==1 else (1,0)
    rnd=lambda v:(v+(Z*Z//S)//2)//(Z*Z//S)
    x=rnd(pp[:,a,None]*tf[:,0]-pp[:,2,None]*tf[:,2])
    y=rnd(pp[:,b,None]*tf[:,1]+pp[:,2,None]*tf[:,3])
    z=rnd(pp[:,3,None]*tf[:,4]+sg*pp[:,4,None]*Z)
    return x,y,z


def envelopes(rt,tf,cover,L):
    hbin=180;bins=4000000//hbin+1
    lo=np.full(bins,10*S,np.int64);hi=np.full(bins,-1,np.int64)
    for rows in np.array_split(np.arange(len(rt)),1+len(rt)//32):
        for sg in [1,-1]:
            x,y,z=produce(rt,tf,sg,rows)
            ids=(np.abs(y)//hbin).ravel()
            d=x*x+(z+L)**2
            if sg==1:np.minimum.at(lo,ids,root_lo(d).ravel())
            else:np.maximum.at(hi,ids,root_hi(d).ravel())
    bun=np.flatnonzero(lo<10*S)
    aun=np.flatnonzero(hi>=0)
    return (bun*hbin-cover,(bun+1)*hbin+cover,lo[bun]-cover,
            (aun+1)*hbin+cover,hi[aun]+cover)


def choose_envelope(args,R,D):
    blo,bhi,br,ay,ar=args
    rows=[]
    for y in range(0,280001,250):
        dy=np.maximum.reduce([np.zeros(len(blo),np.int64),blo-y,y-bhi])
        use=dy<2*R
        safe=int(np.min(br[use]-root_hi((2*R)**2-dy[use]**2))) if np.any(use) else D
        e=(D-2*R)**2-(ay+y)**2
        if e.min()<0:continue
        near=int(np.min(root_lo(e)-ar))
        h=min(safe,near)-3
        if h>0:rows.append((y,h))
    z=np.array(rows,np.int64)
    if len(z)==0:return z
    d=(z[:,None,0]+z[None,:,0])**2+(z[:,None,1]+z[None,:,1])**2
    if np.max(d)>(D-2*R)**2:raise ArithmeticError("two entire source disks exceed the diameter allowance")
    return z


def route_lower(stations,R,L):
    # Every crossing reaches a spatial point outside the OPEN physical inward balls.
    # The disk section is SOLID: its radial extent reaches to the axis.
    yq=Q-Q**3/3;rho0=abs(Fraction(L,S)-Q*Q)
    # Keep crossing and endpoint coordinates as exact Fractions.
    upper=[(-yq,rho0)]
    for j in range(-510,511):
        y=int(round(float(yq)*j*S/512))
        d=np.abs(np.abs(y)-stations[:,0])
        use=d<R
        if not np.any(use):continue
        h=int(np.max(stations[use,1]+root_lo(R*R-d[use]**2)))
        if h>0:upper.append((Fraction(y,S),Fraction(h,S)))
    upper.append((yq,rho0))
    hull=[]
    for p in upper:
        while len(hull)>=2:
            a,b=hull[-2:]
            if (b[0]-a[0])*(p[1]-b[1])>=(b[1]-a[1])*(p[0]-b[0]):hull.pop()
            else:break
        hull.append(p)
    # Hitting these planes in increasing order is compulsory even for backtracking paths.
    tot=Fraction(0);ref=10**12
    for a,b in zip(hull,hull[1:]):
        v=(b[0]-a[0])**2+(b[1]-a[1])**2
        n=isqrt(v.numerator*ref**2//v.denominator)
        assert Fraction(n,ref)**2<=v
        tot+=Fraction(n,ref)
    return tot, np.array([[float(x),float(y)] for x,y in hull])


def main():
    OUT.mkdir(exist_ok=True)
    # D allowances exceed the previously certified upper hard-ball hull alone,
    # with changing R paid by 4*|R-.49|. The independent diameter is reported below.
    rows=[]
    for R in [490000,500000]:
        rt,tf,e=radial_tables(R,1800,1800)
        for L in [1325000,1340000,1350000,1380000]:
            ext=envelopes(rt,tf,e,L)
            for D in [4740000,4780000,4820000,4850000]:
                z=choose_envelope(ext,R,D)
                if len(z)==0:continue
                B,H=route_lower(z,R,L)
                print("FREE_WHOLE_CAP_CERTIFIED_OBSTACLE",R,L,D,len(z),e,float(B),len(H),flush=True)
                rows.append(dict(R=R,L=L,D=D,count=len(z),cover=e,path=str(B)))
                np.savez_compressed(OUT/f"free-enneper-obstacle-{R}-{L}-{D}.npz",stations=z,hull=H,
                                   working_radius=R,axis_depth=L,diameter_limit=D,scale=S,path_lower=str(B))
        # Full hard-only hull estimate independent of the station sets.
        q=23/20;p=np.linspace(0,q,161)[:,None];u=np.arange(640)*2*np.pi/640
        x=(p+2*(R/S)*p/(1+p*p))*np.cos(u)-p**3*np.cos(3*u)/3
        y=(p-2*(R/S)*p/(1+p*p))*np.sin(u)+p**3*np.sin(3*u)/3
        z=p*p*np.cos(2*u)-(R/S)*(1-p*p)/(1+p*p)
        A=np.stack([x,y,z],-1).reshape(-1,3);v=A[ConvexHull(A).vertices]
        D=max(cdist(b,v).max() for b in np.array_split(v,max(1,len(v)//96)))+2*R/S
        print("SINGLE_UPPER_HARD_NUMERICAL_DIAMETER",R,D,flush=True)
    (OUT/"whole-positive-width-enforcing-obstacle-prices.json").write_text(json.dumps(rows,indent=2))

if __name__=="__main__":main()
