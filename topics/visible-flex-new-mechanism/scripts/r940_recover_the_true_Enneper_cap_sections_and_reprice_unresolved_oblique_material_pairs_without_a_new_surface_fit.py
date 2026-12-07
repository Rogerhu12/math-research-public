"""Apply the three actual whole-cap transverse foliations to every still-unresolved angular rectangle."""
from pathlib import Path
from flint import arb
import json,subprocess
import numpy as np
from prepare_oblique import integer_point,Q
def main():
    out=Path("out");out.mkdir(exist_ok=True)
    cfg=json.loads(Path("input.json").read_text())
    data=np.load(next(Path("fine").rglob("full-physical-depth-nine-cap-cones.npz")))
    if int(data["depth"])!=9:raise ValueError("wrong physical voxel scale")
    cubes=data["cube_indices"][np.any(data["cone"].reshape(-1,6,5)[:,:,0]>0,axis=1)]
    with open("cells.txt","w") as f:
        f.write(str(len(cubes))+"\n");np.savetxt(f,cubes,fmt="%d")
    n=4096;X=np.array([integer_point(88,arb(128)*(2*i+1)/n,False)[0] for i in range(n)])
    with open("marks.txt","w") as f:
        f.write(str(n)+"\n");np.savetxt(f,X,fmt="%d")
    bases=[];allpairs=[]
    for t in ("3-5","31-50"):
        d=np.load(next(Path("angular").rglob("continuous-residual-angle-rectangles-"+t+"-4096.npz")))
        i,j=d["i"],d["j"];u=d["upper_center_chord"];cost=int(d["endpoint_cover_cost"]);s=int(d["scale"])
        wanted=((u+cost)*Q+s-1)//s
        half=next(Path("half").rglob("half-plane-and-axial-"+t+".npz"),None)
        keep=np.ones(len(i),bool)
        if half is not None:keep=np.load(half)["proof_type"][d["original_i"],d["original_j"]]==0
        bases.append((t,i,j,wanted,keep));allpairs.extend((int(a),int(b),int(l)) for a,b,l in zip(i[keep],j[keep],wanted[keep]))
    charges={}
    for a,b,l in allpairs:charges[a,b]=max(l,charges.get((a,b),0))
    with open("pairs.txt","w") as f:
        f.write(str(len(charges))+"\n")
        for (a,b),l in charges.items():f.write(f"{a} {b} {l}\n")
    subprocess.run(["./sections","marks.txt","cells.txt","pairs.txt","witnesses.txt"],check=True)
    w=np.loadtxt("witnesses.txt",dtype=np.int64,ndmin=2)
    lookup={(int(a),int(b)):row for row,(a,b) in enumerate(w[:,:2])}
    np.savez_compressed(out/"every-oblique-Enneper-section-witness.npz",witness=w,cubes=cubes,Q=Q,angles=n)
    results=[]
    for t,i,j,wanted,keep in bases:
        a=i[keep];b=j[keep];l=wanted[keep]
        rows=[lookup[int(p),int(q)] for p,q in zip(a,b)];lb=w[rows,3];ok=lb>=l
        result=dict(interval=t,from_angular=len(i),remaining_after_independent_half_plane=len(a),newly_priced_by_section=int(ok.sum()),
                    remains=int((~ok).sum()),strongest_excess=float(np.max(lb-l)/Q))
        print("ACTUAL_CLOSING_CAP_SECTIONS_AND_ALL_OBLIQUE_ENNEPER_ROUTES",json.dumps(result),flush=True);results.append(result)
        np.savez_compressed(out/f"section-residual-{t}.npz",i=a[~ok],j=b[~ok],rho_projection_lower=lb[~ok],target=l[~ok],Q=Q,n=n)
    (out/"whole-section-rim-ledger.json").write_text(json.dumps(results,indent=2))
if __name__=="__main__":main()
