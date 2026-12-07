"""Fix a new physical source set and certify its contact with the entire native hard disk."""
import json,subprocess
from pathlib import Path
from fractions import Fraction
from math import isqrt
import numpy as np
from scipy.spatial import ConvexHull
import finer

Q=25*2**18
def sqrtup(n):
    s=isqrt(n)
    return s+int(s*s<n)

def main():
    out=Path("out");out.mkdir(exist_ok=True)
    z=np.load(next(Path("previous").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    nz=np.load(next(Path("new").rglob("complete-post-insertion-actual-cap.npz")))
    reference=z["A"];nh=int(z["nh"]);n=len(nz["A"]);oldn=len(reference)
    if n!=34355 or oldn!=34000 or nh!=22529 or z["Q"]!=Q:raise ArithmeticError("wrong physical cap")
    A=np.rint(nz["A"]*Q).astype(np.int64)
    # The changed centers are defined by these exact integers. All untouched old sites
    # retain the physical meaning of the earlier directed input, including the exact donor nodes.
    original=np.zeros(n,bool);original[:oldn]=np.max(abs(A[:oldn]-reference),axis=1)<135
    if not original[:nh].all():raise ArithmeticError("a prescribed source station moved")
    A[:oldn][original[:oldn]]=reference[original[:oldn]]
    eta=int(z["eta"]);coarsee=int(z["e"]);coarsev=int(z["v"])
    threshold=(436*Q+999)//1000
    hx=z["hx"];q=Fraction(43,40)
    with open("input-sites.txt","w") as f:
        f.write(f"{n} {nh} {Q} {Q//2} {coarsee} {coarsev} {eta} {threshold}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,hx,fmt="%d")
    nf,e,v=finer.makefine(q,eta,352,1024)
    with open("fine-reflected-hard.txt") as f:
        header=list(map(int,f.readline().split()));fi=np.loadtxt(f,dtype=np.int64)
    if header!=[nf,e,v] or len(fi)!=nf:raise ArithmeticError("incomplete exact fine donor")
    exterior=fi[:,[1,0,2]].copy();exterior[:,2]*=-1
    changed=A[~original].copy();changed[:,:2]=abs(changed[:,:2])
    req=Q+sqrtup(e*e+v)+1
    with open("new-exterior-clearance.txt","w") as f:
        f.write(f"{len(exterior)} {len(changed)} {req}\n");np.savetxt(f,exterior,fmt="%d");np.savetxt(f,changed,fmt="%d")
    subprocess.run(["./physical-proof","--clear","new-exterior-clearance.txt",str(out/"exact-exterior-separation.txt")],check=True)
    # All-pairs squared differences between integer centers stay below int64 at these physical scales.
    m=0
    for i in range(n):
        d=A[:i]-A[i]
        if i:m=max(m,int(np.einsum("ij,ij->i",d,d).max()))
    D=(sqrtup(m)+Q+2*coarsee)/Q
    if 10*threshold/Q<=D:raise ArithmeticError(("diameter budget",D))
    np.savez_compressed(out/"true-new-physical-source-integers.npz",A=A,hx=hx,nh=nh,eta=eta,Q=Q,e=coarsee,v=coarsev,
                        originals=original,target=threshold,diameter_integer=sqrtup(m)+Q+2*coarsee,source_diameter_squared=m)
    subprocess.run(["./topology","input-sites.txt",str(out/"exact-alpha-numbers.txt")],check=True)
    subprocess.run(["./new-proof","input-sites.txt","fine-reflected-hard.txt","all-space",
                    str(out/"entire-two-source-cube-proof.txt"),str(out/"remaining-cubes.txt")],check=True)
    stats=list(map(int,(out/"entire-two-source-cube-proof.txt").read_text().splitlines()[0].split()[1:]))
    topo=list(map(int,(out/"exact-alpha-numbers.txt").read_text().split()))
    if len(stats)!=7 or stats[:2]!=[1,1] or stats[5]!=threshold or topo[-3:]!=[1,0,0]:raise ArithmeticError((stats,topo))
    result=dict(source=n,changed=int((~original).sum()),preserved=int(original.sum()),hard=nh,diameter=D,radius=threshold/Q,
                finite_and_native_same_tube=stats[-1]==0,complete_cube=stats,topology=topo,clearance=(out/"exact-exterior-separation.txt").read_text().strip())
    (out/"complete-native-initial-sphere.json").write_text(json.dumps(result,indent=2))
    print("NATIVE_34355_COMPLETE_INITIAL_SPHERE",json.dumps(result),flush=True)
    if stats[-1]:raise ArithmeticError("unresolved complete native cube table")

if __name__=="__main__":main()
