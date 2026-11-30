"""Replay and differentiate the native full BVP with material parameters restricted to the surviving arc."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import splu

from broad_complement_basis import install,reference
import broad_true_tangent as native
from broad_transport import read
from solve import write


def tables(a):
    r,x,y,p,scale,s,poly=read(a.seed);m=r["modes"]
    if a.coordinates=="local":install(reference(r,p,scale))
    d=a.delta;axis=a.axis
    if d:
        def actual(path):
            record,xx,yy,pp,sc,ss,pol=read(path);v=pp.copy();v[axis]+=d/sc[axis-1]
            return record,xx,yy,v,sc,ss,pol
        native.read=actual
    F,J,bc=native.native(a.source,a.seed,r["protection_homotopy"])
    if a.rhs:np.save(a.out,F);return
    A=J();lu=splu(A)
    rhs=np.zeros((len(F),m));rhs[-m:]=np.eye(m)
    dU=lu.solve(rhs)
    if abs(A@dU-rhs).max()>1e-5:raise ValueError("The inverse terminal experiment was not resolved")
    j=np.arange(2,m+1)
    filtered=dU[-m+1:]*scale[:,None]*(4*j*j-1)[:,None]
    svals=np.linalg.svd(filtered,compute_uv=False)
    data={"raw":r["raw_sha256"],"F":float(abs(F).max()),"terminal_to_support_singular":svals.tolist(),
          "terminal_to_meridian":float(np.linalg.norm(dU[-m])),"terminal_gain":float(abs(dU[:-m]).max())}
    if a.coordinates=="local":
        for i in sorted(set((1,m//2,m-1))):
            numbers=[]
            for sign in (-1,1):
                path=a.out/f"rhs-{i}-{sign}.npy"
                subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--out",path,
                                "--coordinates","local","--axis",str(i),"--delta="+repr(sign*1e-8),"--rhs"],check=True)
                numbers.append(np.load(path,allow_pickle=False))
            deriv=(numbers[1]-numbers[0])/(2e-8);analytic=A[:,-m+i].toarray().ravel()/scale[i-1]
            gap=float(abs(deriv-analytic).max()/max(1.,float(abs(analytic).max())))
            data["parameter_"+str(i)]=gap
            if gap>2e-4:raise ValueError("Local material column failed the physical finite difference: "+str(gap))
    np.save(a.out/f"{a.coordinates}-F.npy",F)
    write(a.out/f"{a.coordinates}.json",data)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("source","seed","out"):p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--coordinates",choices=("original","local"));p.add_argument("--rhs",action="store_true")
    p.add_argument("--axis",type=int,default=1);p.add_argument("--delta",type=float,default=0.);a=p.parse_args()
    if a.coordinates:tables(a)
    else:
        a.out.mkdir(parents=True,exist_ok=True)
        for mode in ("original","local"):
            if mode=="original" and (a.out/"original.json").exists() and (a.out/"original-F.npy").exists():
                row=json.loads((a.seed/"summary.json").read_text())
                if json.loads((a.out/"original.json").read_text())["raw"]!=row["raw_sha256"]:
                    raise ValueError("Different physical root in recovered original Jacobian")
                continue
            subprocess.run([sys.executable,"-u",__file__,"--source",a.source,"--seed",a.seed,"--out",a.out,"--coordinates",mode],check=True)
        A,B=[np.load(a.out/(n+"-F.npy"),allow_pickle=False) for n in ("original","local")]
        delta=float(abs(A-B).max())
        if delta>2e-9:raise ValueError("The full field changed at the anchored coordinates: "+str(delta))
        data={n:json.loads((a.out/(n+".json")).read_text()) for n in ("original","local")}
        data["full_original_F_difference"]=delta;write(a.out/"comparison.json",data)
        print(json.dumps({"actual_local_material_coordinates":data}),flush=True)
