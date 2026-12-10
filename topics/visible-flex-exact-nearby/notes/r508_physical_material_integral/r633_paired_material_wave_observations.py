"""Original two P6 waves and the compact angular coefficient on their true material cells."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r633_compact_signed_stresses import BASE, END, Pulse

D = np.longdouble
UP = D("1.000004")
EPS = D("1e-85")
MODES = 3 * np.arange(355)
MASS = np.r_[1, np.full(354, .5)].astype(D)
DEGREES = 1 + 2 * np.arange(7)
DIRECTIONS = np.array([(1,0),(0,1),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2)],dtype=D)
NODE = "83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff"
TRACE = "7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad"
KERNEL = "8b2038e5ddb1c13e0555be97cb52c16e16544af8ec045f9d269ea80472beecb3"

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()

def only(root,name):
    file,=root.rglob(name)
    return file

def norm(a,axis):
    return np.sqrt(np.sum(a*a,axis=axis))

def legendre(raw,h):
    # The two original node columns are physical cosine amplitudes.
    a=raw*np.sqrt(MASS)[None,:,None]
    v=np.zeros_like(a)
    p=np.zeros_like(a)
    v[0]=(a[0]+a[1])/2
    v[1]=(a[1]-a[0])/2
    p[0]=(a[1]-a[0])/h
    for k in range(2,7):
        u=a[k]/(2*k-1)
        v[k]+=u
        v[k-2]-=u
        p[k-1]=2*a[k]/h
    return p,v,np.sum(abs(a),axis=0)

def original_waves(folder):
    node,trace=(only(folder/"trace",n+".npy") for n in ("nodes","values"))
    if digest(node)!=NODE or digest(trace)!=TRACE:raise ValueError("different retained traces")
    nodes=np.load(node)
    values=np.load(trace,mmap_mode="r")
    part=sorted((json.loads(p.read_text())["first"],p) for p in (folder/"interior").rglob("summary.json")
                if p.with_name("interiors.npy").is_file())
    if len(part)!=8 or len(nodes)!=4120 or np.any(np.diff(nodes)<=0):
        raise ValueError("incomplete original wave partition")
    local=np.empty((4119,8,3),dtype=float)
    gram=np.empty((4119,3,2,2),dtype=float)
    compact=np.zeros((END-BASE,7,355,2),dtype=D)
    absolute=np.zeros((END-BASE,2),dtype=D)
    keys=[]; end=0
    for lo,summary in part:
        field=summary.with_name("interiors.npy")
        record=json.loads(summary.read_text())
        key=digest(field)
        if lo!=end or key!=record["interiorSha256"]:raise ValueError("inconsistent original interiors")
        keys.append(key); end=record["end"]
        interiors=np.load(field,mmap_mode="r")
        if len(interiors)!=end-lo:raise ValueError("inconsistent interior extent")
        for i in range(lo,end):
            h=D(nodes[i+1])-D(nodes[i])
            raw=np.concatenate((values[i:i+2],interiors[i-lo]))[:,:,[1,3]].astype(D)
            p,v,absolute_raw=legendre(raw,h)
            w=np.sqrt(h/DEGREES)[:,None,None]
            if BASE<=i<END:
                compact[i-BASE]=v*MODES[None,:,None]
                absolute[i-BASE]=np.sqrt(h)*norm(MODES[:,None]*absolute_raw,0)
            slots=(p,v*MODES[None,:,None],v)
            scales=(2*absolute_raw/h,absolute_raw*MODES[:,None],absolute_raw)
            for j,(slot,scale) in enumerate(zip(slots,scales)):
                x=(w*slot).reshape(-1,2)
                gram[i,j]=x.T@x
                # Absolute pre-cancellation scale pays conversion, angular mass
                # and signed additions even when a particular combined row is tiny.
                guard=D("2e-12")*np.sqrt(h)*(norm(scale,0)@abs(DIRECTIONS).T)
                y=x@DIRECTIONS.T
                local[i,:,j]=(norm(y,0)+guard)*UP+EPS
    if end!=4119 or not np.all(np.isfinite(local)):raise ValueError("incomplete wave norms")
    return nodes,local,gram,compact,absolute,keys

def compact_moments(profile_path,nodes,local,v,absolute):
    if digest(profile_path)!=KERNEL:raise ValueError("different compact kernel")
    pulse=Pulse()
    # sinc basis at positive frequencies: gradient sign is common to both factors.
    j=np.arange(1,355)
    dif=abs(j[:,None]-j[None,:]); add=j[:,None]+j[None,:]
    accum=np.zeros((END-BASE,7,354,2),dtype=D)
    peak=np.zeros(END-BASE,dtype=D); rad=peak.copy()
    with np.load(profile_path) as pr:
        edges=pr["edges"]
        if len(edges)!=944 or np.any(np.diff(edges)<=0):raise ValueError("incomplete 943 panels")
        for i,(lo,hi) in enumerate(zip(edges[:-1],edges[1:])):
            e=np.searchsorted(nodes,lo,side="right")-1
            if not BASE<=e<END or hi>nodes[e+1]:raise ValueError("panel crosses a trial cell")
            k=e-BASE
            L,R=map(D,nodes[e:e+2]);h=R-L
            if h<D(".0004") or abs(L)>7:raise ValueError("unpriced coordinate roundoff")
            m=pulse.moments(D(lo),D(hi),L,R)[0]
            a=np.pad(pr["coefficient"][i,0],(0,709-pr["coefficient"].shape[2]))
            M=a[dif]-a[add]
            x=v[k,:,1:,:].transpose(1,0,2).reshape(354,14).astype(float)
            y=(M@x).reshape(354,7,2).transpose(1,0,2).astype(D)
            accum[k]+=(m@y.reshape(7,-1)).reshape(7,354,2)
            rad[k]=max(rad[k],D(pr["radius"][i,0]))
            peak[k]=max(peak[k],D(pr["l1"][i,0]))
    prices=np.empty((END-BASE,8))
    for k,e in enumerate(range(BASE,END)):
        h=D(nodes[e+1])-D(nodes[e])
        moment=accum[k].reshape(7*354,2)@DIRECTIONS.T
        weighted=(moment.reshape(7,354,8)*np.sqrt(DEGREES/h)[:,None,None]).reshape(-1,8)
        # Orthogonal projection onto time P6 acts contractively. A coefficient
        # error in sup costs its size times only the actual combined angle norm.
        q=local[e,:,1].astype(D)
        guard=peak[k]*(D("2e-6")*q+D("5e-7")*(absolute[k]@abs(DIRECTIONS).T))
        prices[k]=(norm(weighted,0)+rad[k]*q+guard)*UP+EPS
    return prices,rad,peak

def run(root,profile,out):
    if np.finfo(D).nmant<63:raise ValueError("extended precision required")
    nodes,local,gram,v,absolute,keys=original_waves(root)
    costs,radius,peak=compact_moments(profile,nodes,local,v,absolute)
    out.mkdir(parents=True,exist_ok=True)
    target=out/"paired-wave-material-observations.npz"
    np.savez_compressed(target,nodes=nodes,directions=DIRECTIONS.astype(int),cellNorm=local,
                         gramCenter=gram,compactProjection=costs,profileRadius=np.asarray(radius,dtype=float),
                         profilePeak=np.asarray(peak,dtype=float))
    rec=dict(npz=digest(target),nodes=NODE,trace=TRACE,interiors=keys,kernel=KERNEL,
             directions=DIRECTIONS.astype(int).tolist(),cells=[BASE,END],
             rawAngular=local[BASE:END,:,1].tolist(),compactAngular=costs.tolist())
    (out/"paired-wave-material-observations.json").write_text(json.dumps(rec,sort_keys=True)+"\n")
    print("PAIRED_WAVE_GRAM",json.dumps(rec,sort_keys=True),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for a in ("root","profile","out"):p.add_argument(a,type=Path)
    run(**vars(p.parse_args()))
