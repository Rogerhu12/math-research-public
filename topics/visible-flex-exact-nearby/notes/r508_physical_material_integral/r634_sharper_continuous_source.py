"""Reprice only the dominant original rows with globally valid endpoint floors and narrower angular cells."""
import argparse, json
from pathlib import Path
import numpy as np
from r508_material_scalar import Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows
from r634_continuous_source import bound,sha,pos

def run(root,out):
    q=root/"q-model/common-signed-q-density.npz"; receipt=root/"ci0/continuous-material-summary.json"
    if sha(q)!="d9b1daec519e9e53e74c58c1dcaa00877b0011a2469a04145b73ec7393895bf1":raise ValueError("different first model")
    s=json.loads(receipt.read_text());f0=root/"core/r607-wave-clock.json";jf=root/"core/actual-r607-bivariate-jets.npz"
    if sha(f0)!="c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599" or sha(jf)!="d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59":raise ValueError("original metric")
    with np.load(q) as z:r=z["rows"]
    g=sorted(json.loads(f0.read_text()),key=lambda m:m["l"])
    mi=np.searchsorted([x["r"] for x in g],r[:,0],"right")
    old=np.zeros((len(r),7));seen=np.zeros(len(r),bool);focus=[]
    for name,identity in sorted(s["parts"].items()):
        p=root/"ci0"/name
        if sha(p)!=identity:raise ValueError("different earlier price")
        with np.load(p) as z:
            ids=z["indices"];a=z["costs"]
            if np.any(seen[ids]) or len(np.unique(ids))!=len(ids):raise ValueError("row overlap")
            old[ids]=a;seen[ids]=True
            dt=r[ids,1]-r[ids,0]
            if name in ("central-physical-source-001.npz","central-physical-source-003.npz"):
                weights=dt[:,None]*a[:,:2]
                hot=(weights[:,0]>2e-8)|(weights[:,1]>2e-7)
                focus.extend(mi[ids[hot]])
    if np.sum(seen)!=13556:raise ValueError("lost central row")
    with np.load(jf) as f:
        node,reg,short,sl,sr,lg,low=[f[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    z=Scalar(root/"core/meta.json",root/"core/jets.bin");ang=Angular(z,256)
    state=old.copy();extra=np.zeros(len(r),bool)
    for k in sorted(set(focus)):
        ids=np.flatnonzero((mi==k)&seen);m=g[k];A=r[ids,0];B=r[ids,1]
        n=np.searchsorted(node,A,"right")-1;j=np.searchsorted(lg,A,"right")-1
        if np.any(B>node[n+1]) or np.any(B>lg[j+1]) or max(B)>m["r"]:raise ValueError("misaligned subrow")
        e=reg[n]+low[j]+(A<sl[n])[:,None,None]*short[n,0]+(B>sr[n])[:,None,None]*short[n,1]
        V=field_rows(ang,m["i"],min(A),max(B))
        new=bound(V,e*1.000001+1e-130,m,with_endpoint=True)
        state[ids]=np.minimum(old[ids],new);extra[ids]=True
    tot=pos(np.sum((r[:,1]-r[:,0])[:,None]*state,axis=0)*(1+1e-8))
    out.mkdir(exist_ok=True,parents=True);p=out/"sharper-lambda-rows.npz"
    np.savez_compressed(p,indices=np.flatnonzero(seen),values=state[seen],refined=extra[seen])
    obj=dict(original=sha(receipt),model=sha(q),data=sha(p),cells=len(set(focus)),refined=int(extra.sum()),
        material=tot.tolist(),planeArms=pos(tot[:2]/.73697).tolist(),precision=256)
    (out/"sharper-lambda-prices.json").write_text(json.dumps(obj,indent=2)+"\n")
    print("R634_SHARPER_LAMBDA",json.dumps(obj))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
