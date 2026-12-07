"""Select the particular signed base correction. No continuum error is inferred from this solve."""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import numpy as np
from scipy.sparse.linalg import splu

def module(name):
    spec=importlib.util.spec_from_file_location("signed_meridian_"+name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

def main(directory):
    here=Path(__file__).parent
    sysmod=module("2026-12-06-e68bc6c3-R487-low-schur-select-directions")
    head=json.loads((directory/"directional-head.json").read_text())
    signed=json.loads((here/"2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json").read_text())
    final=json.loads((here/"2026-12-07-e68bc6c3-R487-final-radius-cap-source-receipt.json").read_text())
    ports=[signed["parts"]["signedSouthCap"]["moments"],final["northCert"]["moments"]]
    size=len(head["grid"]);mmax=head["m"]
    grid=np.array(head["grid"]);width=np.diff(grid);mid=(grid[1:]+grid[:-1])/2
    shape=(size-1,3,9,2*mmax+1)
    raw=np.memmap(directory/"directional-head.bin",dtype="<f8",mode="r",shape=shape)
    force=(directory/"sampled-body-load.bin").read_bytes()
    if hashlib.sha256(force).hexdigest()!=head["bodyLoadHash"]:raise ValueError("different sampled body")
    load=np.frombuffer(force,dtype="<f8").reshape(size,mmax+1)
    for m in (3,7):
        B,H,_,_,_,_=sysmod.system(head,raw,m)
        g=load[:,:m+1].copy()
        for q,side in zip((0,-1),ports):
            g[q]+=np.array([(int(c["loQ128"])+int(c["hiQ128"]))/2**129 for c in side[:m+1]])
        vector=np.r_[g.ravel(),0.,0.]
        v=splu(B,permc_spec="COLAMD").solve(-vector)
        rows=v[:-2].reshape(size,m+1);jp=np.arange(m+1)*3
        d=np.diff(rows,axis=0)/width[:,None];z=(rows[1:]+rows[:-1])/2
        target=directory/f"particular-base-m{m}.bin";v.astype("<f8").tofile(target)
        inner=(mid>4.67141821484562)&(mid<6.23092033107799)
        def maxima(a):return np.max(np.abs(a),axis=0).tolist()
        print("SELECTED_SIGNED_MERIDIAN "+json.dumps(dict(m=m,identity=head["state"],bodyHash=head["bodyLoadHash"],eta=float(v[-2]/16),auxiliary=float(v[-1]),
         norm=float(np.linalg.norm(H.T@v)),linearResidual=float(np.max(np.abs(B@v+vector))),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
         negativeCoefficient= maxima(z[inner]),negativeTimeDerivative=maxima(d[inner]),negativeRadialAngular=float(np.max(np.abs(d[inner]*jp).sum(axis=1))),
         south=rows[0].tolist(),north=rows[-1].tolist(),angularThetaTheta=float(np.max(np.abs(rows*jp**2).sum(axis=1))),certified=False)),flush=True)
if __name__=="__main__":main(Path(sys.argv[1]))
