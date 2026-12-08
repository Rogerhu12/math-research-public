"""Partition the original low force and reuse verified quadrature for its signed change."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np


def prepare(root,group,piece):
    header,=(root/"parent").rglob(f"packed-{group}.json")
    rows=np.asarray(json.loads(header.read_text()))
    payload=header.with_suffix(".bin")
    if payload.stat().st_size!=len(rows)*25*10*8:
        raise ValueError("original packed load dimensions")
    coeff=np.memmap(payload,"<f8","r",shape=(len(rows),25,10))
    if np.min(coeff[:,:,9])<0:raise ValueError("negative force radius")
    mesh,=(root/"mesh").rglob("signed-q-integrals-low.npz")
    with np.load(mesh,allow_pickle=False) as f:
        grid=f["nodes"]
        if not np.array_equal(f["order"],np.arange(25)):raise ValueError("different harmonic band")
    # The original signed integration validates the complete serialized .npy,
    # while this compact archive stores the same dyadic vector in an .npz.
    nodes_path=root/"mesh"/"nodes.npy"
    np.save(nodes_path,grid,allow_pickle=False)
    if hashlib.sha256(nodes_path.read_bytes()).hexdigest()!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":
        raise ValueError("different serialized physical grid")
    j=np.arange(25);mass=np.where(j,.5,1.)
    denom=None
    for filename,expected in (("geometry/new.ndjson","e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"),
                              ("posterior.ndjson","fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff")):
        data=(root/filename).read_bytes()
        if hashlib.sha256(data).hexdigest()!=expected:raise ValueError("different R596 table")
        spans=np.array([json.loads(t) for t in data.splitlines()])
        raw=np.stack([np.max(spans[(spans[:,0]<b)&(spans[:,1]>a)][:,[4,5]],axis=0)
                      for a,b in zip(grid[:-1],grid[1:])])
        w=(.05*raw+[1e-10,1e-9])*(1-1e-10)
        d=(w[:,1,None]+9*j*j*w[:,0,None])*mass
        denom=d if denom is None else np.minimum(d,denom)
    order=np.argsort(rows[:,0],kind="stable")
    lo=len(order)*piece//4;hi=len(order)*(piece+1)//4;ids=order[lo:hi]
    if not len(ids):raise ValueError("empty original force section")
    dest=root/"old";dest.mkdir(exist_ok=True)
    (dest/"packed-0.json").write_text(json.dumps(rows[ids].tolist()))
    np.ascontiguousarray(coeff[ids],dtype="<f8").tofile(dest/"packed-0.bin")
    depths=[];scores=[]
    for i in ids:
        l,r=rows[i,:2];a=np.searchsorted(grid,l,"right")-1;b=np.searchsorted(grid,r,"left")
        if not 0<=a<b<=4119:raise ValueError("force outside meridian grid")
        price=np.sqrt(np.sum(coeff[i,:,9]**2/np.min(denom[a:b],axis=0)))
        # This is a work-selection criterion. Success is ultimately determined
        # by the newly computed enclosing intervals and their signed moments.
        depth=int(np.clip(np.ceil(np.log2(max(1.,price/2e-15))/7),0,3))
        scores.append(float(price));depths.append(depth)
    (dest/"depths.json").write_text(json.dumps(depths))
    (root/"new").mkdir(exist_ok=True)
    print("R606_LOW_SELECTION",json.dumps(dict(group=group,piece=piece,original=len(ids),
          newSubintervals=sum(2**v for v in depths),unchanged=depths.count(0),
          maxWeightedEnvelope=max(scores))),flush=True)


def change(root,k):
    # Width, normalization and filenames are the only differences from the
    # checked signed-difference integrator on material frequencies 47..354.
    fn=Path(__file__).with_name("r596_refined_force_delta.py")
    raw=fn.read_bytes()
    if hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!="124364472a284064853c83922d35f906341261ba":
        raise ValueError("different signed quadrature code")
    text=raw.decode()
    for old,new,count in (("308","25",5),("np.arange(47,355)","np.arange(25)",2),
                       ("nu=.5*(1+9*j*j)","nu=np.where(j,.5,1.)*(1+9*j*j)",2),
                       ("'force-'+str(k)+'.json'","'packed-0.json'",1),
                       ("delta-physical-high-body.npy","delta-physical-low-body.npy",1),
                       ("signed-q-integrals-high.npz","signed-q-integrals-low.npz",1),
                       ("columns 47..354","columns 0..24",1)):
        if text.count(old)!=count:raise ValueError(("unexpected original convention",old,text.count(old)))
        text=text.replace(old,new)
    namespace={"__name__":"r606_checked_quadrature"}
    exec(compile(text,str(fn),"exec"),namespace)
    if k<0:namespace["join"](root)
    else:namespace["run"](root,k)


if __name__=="__main__":
    folder=Path(sys.argv[2])
    if sys.argv[1]=="prepare":prepare(folder,int(sys.argv[3]),int(sys.argv[4]))
    elif sys.argv[1]=="change":change(folder,int(sys.argv[3]))
    else:raise ValueError("expected prepare or change")
