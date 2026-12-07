"""Certify one new free cap against the entire analytic hard surface and both physical barrier sections."""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import json
import subprocess
import numpy as np
from flint import arb
import smaller,price

Q=25*2**18
S=10**6
OUT=Path("out")

def ceilq(x):
    return -(-x.numerator//x.denominator)

def ceilroot(n):
    s=isqrt(n)
    return s+(s*s<n)

def as_arb(a):
    return arb(a.numerator)/a.denominator

def exact_node_data(q,rows,L,selection,A,eta):
    nplane,nangle,nrad=map(int,selection)
    qa=as_arb(q)
    tr=[]
    for j in range(256):
        u=2*arb.pi()*j/256
        tr.append((u.cos(),u.sin(),(3*u).cos(),(3*u).sin(),(2*u).cos()))
    hx=[];idx=0
    def accept(a):
        nonlocal idx
        if idx>=len(A):raise ValueError("missing physical center")
        diff=[Q*t-int(v) for t,v in zip(a,A[idx])]
        if any(not abs(t)<eta/2 for t in diff):raise ValueError(("exact source order or rounding",idx,A[idx],diff))
        idx+=1
    for i in range(89):
        p=qa*i/88;w=1+p*p
        for j in range(256 if i else 1):
            c,s,c3,s3,c2=tr[j]
            x=[p*c-p**3*c3/3,p*s+p**3*s3/3,p*p*c2]
            normal=[-2*p*c/w,2*p*s/w,(1-p*p)/w]
            rec=[price.rounded(t,Q) for t in x]
            if any(not abs(Q*t-int(h))<1 for t,h in zip(x,rec)):raise ArithmeticError(("hard surface sample rounding",i,j,x,rec))
            hx.append(rec);accept([t-n/2 for t,n in zip(x,normal)])
    nh=idx
    ids=np.unique(np.rint(np.linspace(0,len(rows)-1,nplane)).astype(int))
    trig=[((2*arb.pi()*j/nangle).cos(),(2*arb.pi()*j/nangle).sin()) for j in range(nangle)]
    for y,h in rows[ids]:
        for signed in ([int(y),-int(y)] if y else [0]):
            Y=arb(signed)/S;Z=-arb(L)/S
            accept([arb(0),Y,Z])
            for k in range(1,nrad+1):
                rr=arb(k*int(h))/(S*nrad)
                for c,s in trig:accept([rr*c,Y,Z+rr*s])
    return np.asarray(hx,dtype=np.int64),nh,idx

def full_outside_clearance(q,A,idx,rows,L):
    # Distance to J C is exact up to the following conservative integer lower roots.
    raw=A[idx:];free=(raw*S+Q//2)//Q
    if not np.all(2*abs(free*Q-raw*S)<=Q):raise ArithmeticError("micron rounding")
    minref=10**15
    for chunk in np.array_split(free,1+len(free)//128):
        x,y,z=chunk.T
        v=y*y+(z-L)**2
        rr=np.array([isqrt(int(k)) for k in v],np.int64)
        xx=(np.abs(x[:,None])-rows[None,:,0])**2
        dd=np.maximum(0,rr[:,None]-rows[None,:,1])**2+xx
        minref=min(minref,int(dd.min()))
    if minref<(S+2)**2:raise ArithmeticError(("free fill enters the reflected protected disk",minref))
    # Complete outward hard sphere field folded by its two exact coordinate mirrors.
    nr=800;nu=800
    rt,tf,e=smaller.coefficients(q,S//2,nr,nu)
    target=S+e+2
    with open("clearance-input.txt","w") as f:
        f.write(f"{(nr+1)*(nu+1)} {len(raw)} {target}\n")
        for part in np.array_split(np.arange(nr+1),32):
            xyz=price.produce(rt,tf,1,part)
            X=np.stack(xyz,-1).reshape(-1,3);X[:,:2]=abs(X[:,:2])
            np.savetxt(f,X,fmt="%d")
        X=free.copy();X[:,:2]=abs(X[:,:2]);np.savetxt(f,X,fmt="%d")
    subprocess.run(["./physical-proof","--clear","clearance-input.txt",str(OUT/"actual-exterior-clearance.txt")],check=True)
    return minref,e,target

def main():
    cfg=json.loads(Path("input.json").read_text());key=cfg["case"]
    obj=np.load(next(Path("changed").rglob("complete-positive-geometry-sites.npz")))
    ob=np.load(next(Path("original").rglob("actual-signed-physical-obstacle-stations.npz")))
    q=Fraction(43,40) if key=="small1075" else Fraction(11,10)
    assert abs(float(q)-float(obj["q"]))<1e-14
    eta=12
    A=np.rint(obj["A"]*Q).astype(np.int64)
    for x,k in zip(obj["A"].ravel(),A.ravel()):
        n,d=x.as_integer_ratio()
        if 2*abs(n*Q-int(k)*d)>d:raise ArithmeticError("input integer rounding")
    rows,L=ob["stations"],int(ob["L"])
    hx,nh,idx=exact_node_data(q,rows,L,ob["finite_selection"],A,eta)
    window=Fraction(43,100) if key=="small1075" else Fraction(445,1000)
    target=ceilq(window*Q)
    dp=q/88;du=Fraction(2*355,113*256)
    e=eta+ceilq((Fraction(51,10)*dp**2+Fraction(15,2)*du**2)*Q/8)
    radvar=(Fraction(276,100)**2)*(dp**2+(q*du)**2)/4
    v=(ceilroot(ceilq(Q*Q*radvar))+eta)**2
    clearance=full_outside_clearance(q,A,idx,rows,L)
    print("CERTIFIED_ALL_EXACT_HARD_SOURCE_NODES_AND_GUARDS",key,len(A),nh,idx,len(A)-idx,e,v,eta,target,clearance,flush=True)
    with open("input-sites.txt","w") as f:
        f.write(f"{len(A)} {nh} {Q} {Q//2} {e} {v} {eta} {target}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,hx,fmt="%d")
    np.savez_compressed(OUT/"rigorous-physical-site-integers-and-upper-surface-samples.npz",A=A,hx=hx,Q=Q,nh=nh,exact_barrier_stop=idx,eta=eta,e=e,v=v,threshold=target)
    subprocess.run(["./physical-proof","input-sites.txt",str(OUT/"all-global-cube-counts.txt"),str(OUT/"unresolved-real-world-cubes.txt")],check=True)
    row=list(map(int,(OUT/"all-global-cube-counts.txt").read_text().splitlines()[0].split()[1:]))
    nn,nnH,qscale,R,ee,vv,et,thr,fd,cd,vis,level,rem0,rem1,sign=row
    if (nn,nnH,qscale,ee,vv,et,thr)!=(len(A),nh,Q,e,v,eta,target):raise ValueError(row)
    result=dict(q=str(q),number_of_exact_hard_nodes=nh,number_of_barrier_sites=idx-nh,number_of_free_sites=nn-idx,finite_diameter_upper=fd/Q,
                continuous_diameter_upper=cd/Q,target_radius=str(window),visits=vis,level=level,pending=[rem0,rem1],
                external_center_cover_microns=clearance[1],external_center_separation_certificate=list(map(int,(OUT/"actual-exterior-clearance.txt").read_text().split())),
                finite_and_continuum_cube_sign_conflicts=sign,global_geometry_covered=rem1==0 and 10*thr>cd)
    (OUT/"full-hard-world-proof.json").write_text(json.dumps(result,indent=2))
    print("ENTIRE_HARD_PATCH_AND_GLOBAL_ZERO_LEVEL_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":
    OUT.mkdir(exist_ok=True);main()
