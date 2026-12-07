"""Refine only the hard-distance part of a saved full-space Enneper compliance table."""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import json
import os
import subprocess
import numpy as np
from flint import arb,ctx
ctx.prec=120
Q=25*2**18

def ceilq(x):
    return -(-x.numerator//x.denominator)

def sqrtup(n):
    s=isqrt(n)
    return s+(s*s<n)

def rounded(x):
    i=round(float(x.mid())*Q)
    if not abs(x*Q-i)<1:raise ArithmeticError("fine hard-node coordinate rounding")
    return i

def makefine(q,eta,nr,nu):
    qa=arb(q.numerator)/q.denominator;out=[]
    cs=[]
    for j in range(nu//4+1):
        u=2*arb.pi()*j/nu
        cs.append((u.cos(),u.sin(),(3*u).cos(),(3*u).sin(),(2*u).cos()))
    for i in range(nr+1):
        p=qa*i/nr;w=1+p*p
        X=p+p/w;Y=p-p/w;T=p**3/3;A=(1-p*p)/(2*w)
        for c,s,c3,s3,c2 in cs:
            out.append([abs(rounded(X*c-T*c3)),abs(rounded(Y*s+T*s3)),rounded(p*p*c2-A)])
    dp=q/nr;du=Fraction(710,113*nu)
    # The fine node error is below 2/Q. The extra eta also covers each old coarse
    # integer hard site, whose analytic station is on the nested fine grid.
    e=2+eta+ceilq((Fraction(51,10)*dp**2+Fraction(15,2)*du**2)*Q/8)
    v=(sqrtup(ceilq(Q**2*Fraction(276,100)**2*(dp*dp+q*q*du*du)/4))+2)**2
    with open("fine-reflected-hard.txt","w") as f:
        f.write(f"{len(out)} {e} {v}\n");np.savetxt(f,np.array(out,dtype=np.int64),fmt="%d")
    return len(out),e,v

def main():
    cfg=json.loads(Path("input.json").read_text());key=cfg["case"]
    out=Path("out");out.mkdir(exist_ok=True)
    archive=Path("original");old=json.loads(next(archive.rglob("full-hard-world-proof.json")).read_text())
    z=np.load(next(archive.rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    if old["pending"][0]!=0 or old["pending"][1]<=0:raise ValueError("expected a completed finite source proof and a partial continuum proof")
    q=Fraction(old["q"]);A=z["A"];hx=z["hx"];eta=int(z["eta"])
    if int(z["Q"])!=Q or len(hx)!=int(z["nh"]):raise ArithmeticError("wrong physical unit")
    previous=next(archive.rglob("unresolved-real-world-cubes.txt"))
    with open("input-sites.txt","w") as f:
        f.write(f"{len(A)} {len(hx)} {Q} {Q//2} {int(z['e'])} {int(z['v'])} {eta} {int(z['threshold'])}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,hx,fmt="%d")
    nf,e,v=makefine(q,eta,352,1024)
    print("FINE_ANALYTIC_HARD_QUADRANT",q,nf,e,v,flush=True)
    # The alpha complex only uses integer source geometry and runs independently.
    subprocess.run(["./physical-topology","input-sites.txt",str(out/"exact-alpha-counts.txt")],check=True)
    subprocess.run(["./fine-proof","input-sites.txt","fine-reflected-hard.txt",str(previous),str(out/"complete-fine-coverage.txt"),str(out/"remaining-refined-cubes.txt")],check=True)
    row=list(map(int,(out/"complete-fine-coverage.txt").read_text().splitlines()[0].split()[1:]))
    if row[0]!=old["pending"][1] or row[2:5]!=[nf,e,v]:raise ArithmeticError("inconsistent fine table")
    res=dict(physical_source=key,q=str(q),finite_cells=old["visits"],fine_coverage=row,exact_finite_topology=list(map(int,(out/"exact-alpha-counts.txt").read_text().split())),
             hard_nodes=old["number_of_exact_hard_nodes"],finite_radius=old["target_radius"],continuous_diameter_upper=old["continuous_diameter_upper"],
             continuous_full_coverage=row[-1]==0,continuous_radius=old["target_radius"] if row[-1]==0 else None)
    (out/"complete-hard-continuum-and-topology.json").write_text(json.dumps(res,indent=2))
    print("WHOLE_ENNEPER_INITIAL_SPHERE",json.dumps(res),flush=True)
if __name__=="__main__":main()
