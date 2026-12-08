"""Use the signed temporal refinement and the two actual meridian comparison weights."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np


def sha(path):
    with open(path,"rb") as source:
        return hashlib.file_digest(source,"sha256").hexdigest()


def one(root,name):
    matches=list(root.rglob(name))
    if len(matches)!=1:
        raise ValueError(("missing or duplicate input",name,len(matches)))
    return matches[0]


def run(root):
    path=one(root,"delta-physical-high-body.npy")
    if sha(path)!="a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782":
        raise ValueError("different signed high-frequency correction")
    delta=np.load(path,mmap_mode="r",allow_pickle=False)
    if delta.shape!=(4119,7,308) or not np.isfinite(delta).all():
        raise ValueError("incomplete retained load")
    q2=np.zeros((4119,355));grid=None
    for tag,lo,hi in (("low",0,25),("middle",25,47),("high",47,355)):
        p=one(root,"signed-q-integrals-"+tag+".npz")
        if tag=="high" and sha(p)!="1b9ab1c8900618bf1c0ee4a8307c0dc2ce6cdde5b7cfe541ec7758ab96de2af7":
            raise ValueError("quantity refers to the old signed temporal model")
        with np.load(p,allow_pickle=False) as a:
            if not np.array_equal(a["order"],np.arange(lo,hi)):
                raise ValueError("physical Fourier modes out of order")
            if grid is not None and not np.array_equal(a["nodes"],grid):
                raise ValueError("different element endpoints")
            grid=a["nodes"]
            q2[:,lo:hi]=a["q2"]
    if len(grid)!=4120 or (np.diff(grid)<=0).any() or not np.isfinite(q2).all() or (q2<0).any():
        raise ValueError("invalid radial data")
    path=one(root,"known-taylor-local.npz")
    if sha(path)!="314523224c6b86f698f433886bdd6fc6130f7946cf6e1d6f502d4d19b886cd41":
        raise ValueError("different physical Taylor path")
    with np.load(path,allow_pickle=False) as f:
        sq=f["squared"]
        if not np.array_equal(f["nodes"],grid) or sq.shape!=(4119,3) or (sq<0).any():
            raise ValueError("different Taylor grids")
    report=json.loads(one(root,"matched-source-field-change.json").read_text())
    Bs=report["encodedResidualBudgets"]
    h=np.diff(grid)
    # The cross-term Young and bank radii in both actual weights are >=0.
    # Retaining just these three positive diagonal coefficients lowers both
    # inverse-dual denominators without requiring a new bank evaluation.
    bank=[]
    for file,digest in (("new.ndjson","e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"),
                        ("posterior.ndjson","fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff")):
        p=one(root,file)
        if sha(p)!=digest:raise ValueError("different matched material comparison")
        table=np.array([json.loads(line) for line in p.read_text().splitlines()])
        W=np.stack([np.max(table[(table[:,0]<b)&(table[:,1]>a)][:,[2,4,5]],axis=0)
                    for a,b in zip(grid[:-1],grid[1:])])
        W=(.05*W+np.array([1e-10,1e-10,1e-9]))*(1-1e-10)
        wj=W[:,2,None]+W[:,1,None]*(3*np.arange(355))**2
        m=np.where(np.arange(355),.5,1.)
        denom=wj*m
        measured=np.sqrt(np.sum(q2/denom))*(1+1e-9)
        # Endpoints are shared by neighboring cells. Include the absolute
        # floating-point addition error before squaring their signed sum.
        edge=np.zeros((4120,308));edge[1:]=delta[:,1,:];edge[:-1]+=delta[:,0,:]
        edge=abs(edge)
        edge[1:]+=2e-15*abs(delta[:,1,:])
        edge[:-1]+=2e-15*abs(delta[:,0,:])
        em=np.zeros_like(edge);dw=h[:,None]*denom[:,47:]/56
        em[1:]=dw;em[:-1]+=dw
        correction_sq=np.sum(edge**2/em)
        for k in range(2,7):
            correction_sq+=np.sum(delta[:,k,:]**2*h[:,None]*(2*k-1)/(4*m[47:]*W[:,0,None]))
        correction=np.sqrt(correction_sq)*(1+1e-9)+1e-150
        taylor=np.sqrt(np.sum(sq[:,[1,2,0]]/W))*(1+1e-9)
        tv,pt,ang=np.sqrt(sq).T
        tz=np.sqrt(np.sum((pt+h/11*(1062*ang+tv))**2))*(1+1e-9)
        bank.append(dict(weight=file,measuredSup=measured,retainedCorrection=correction,
                         knownTaylorWeighted=taylor,knownTaylorZeroDerivative=tz))
    sigma=46957/200000000000000
    reserve=(min(1.3e-9-3e-10-1.169165e-11,1.003e-7-9e-8-6.065548e-12)-3e-11)/2
    # 49% of the remaining space after this second reserve was established
    # by the directed R606 shifted-inertia proof.
    zeta=np.array([2.021587e-15,1.276904e-15,2.023105e-15])
    ordinary=np.array(Bs["retainedOrdinary"])+[8.286502e-17,4.169069e-18,8.319772e-17]
    weighted=np.array(Bs["retainedWeighted"])+max(a["measuredSup"]+a["retainedCorrection"] for a in bank)
    # Each radial uncertainty here is measured in the complete material H1 dual.
    # The length/11 projection bound converts it to derivative normalization.
    J=np.sqrt(1+(1+1062**2)*(np.max(h)/11)**2)*(1+1e-10)
    radial=np.array(Bs["zeroInverseEnergy"])+J*zeta/np.sqrt(.0998)
    # The tiny uncertainty of the newly integrated correction enters once.
    ordinary+=3.014e-28
    errs=np.sqrt((34*weighted**2+ordinary**2/reserve+306*radial**2)/sigma)*(1+1e-8)
    def array(v):return np.asarray(v).tolist()
    result=dict(comparisons=bank,referenceResidualAtUnshiftedTrial=errs.tolist(),
                retainedWeighted=array(weighted),retainedOrdinary=array(ordinary),
                zeroInverseEnergy=array(radial),shift=sigma,ordinaryReserveLower=reserve,
                bernstein=["left","middle","right"],temporalCorrectionSHA=sha(one(root,"delta-physical-high-body.npy")),
                scope="Continuous signed reference loads at R596. Prices for the known physical Taylor remainder are reported separately.")
    (root/"refined-source-prices.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    run(p.parse_args().folder)
