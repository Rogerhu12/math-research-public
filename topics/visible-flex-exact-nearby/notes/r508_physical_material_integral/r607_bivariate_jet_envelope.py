"""R607 material jet envelopes on the existing P6 patches, seams and explicit quintics."""
import json
from pathlib import Path

import numpy as np
from r508_material_scalar import Ball
from r602_c2_meridian_frames import bernstein, coefficients, derivative, digest, endpoint_jets, field_parts, original_power
from r607_negative_gauss_time import one

SAFE=1.00000004
ORDERS=[(i,j) for i in range(4) for j in range(5-i)]
DEGREES=3*np.arange(355,dtype=float)
N=np.array([DEGREES**i for i in range(5)])

def readfile(path,sha):
    if digest(path)!=sha:
        raise ValueError(f"physical input changed: {path}")
    return np.load(path,allow_pickle=False,mmap_mode="r")

def poly_jets(power,h):
    result=np.zeros((4,5))
    p=power
    for i in range(4):
        net=bernstein(p).mag()
        result[i,:5-i]=np.max(np.einsum("njc,aj->nac",net,N[:5-i],optimize=True),axis=(0,2))*SAFE+1e-130
        p=[x/h for x in derivative(p)]
    return result

def build(data):
    desc=json.loads(one(data,"short-collars.json").read_text())
    target=one(data/"target","selected-first.npy").parent
    sel=json.loads((target/"summary.json").read_text())
    nodes=readfile(one(data/"trial","nodes.npy"),"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff")
    vals=readfile(one(data/"trial","values.npy"),desc["referenceTrace"])
    powers=readfile(one(data,"collar-powers.npy"),desc["files"]["collar-powers.npy"])
    pt,at=[readfile(target/name,sel["files"][name]) for name in ("selected-first.npy","selected-second.npy")]
    parts=field_parts(data/"interiors")
    if [[a,m["end"],m["interiorSha256"]] for a,_,m in parts]!=sel["interiors"] or sel["traceSHA"]!=desc["referenceTrace"]:
        raise ValueError("different P6 reconstruction")
    regular=np.zeros((len(nodes)-1,4,5))
    sleeve=np.zeros((len(nodes)-1,2,4,5))
    for start,folder,m in parts:
        bag=readfile(folder/"interiors.npy",m["interiorSha256"])
        for i in range(start,m["end"]):
            if nodes[i+1]<4.670 or nodes[i]>6.232:
                continue
            hh=Ball(float(nodes[i+1]))-float(nodes[i])
            z=Ball(coefficients(vals,i,bag,start))
            regular[i]=poly_jets(original_power(z),hh)
            pl,pr,al,ar=endpoint_jets(z,hh)
            for k,(p,a) in enumerate(((pl,al),(pr,ar))):
                width=hh/2**int(powers[i,k])
                dp=(Ball(pt[i+k])-p)*width*(1 if k==0 else -1)
                da=(Ball(at[i+k])-a)*width*width
                ca=(0,1,0,-6,8,-3)
                cb=(0,0,.5,-1.5,1.5,-.5)
                sleeve[i,k]=poly_jets([dp*x+da*y for x,y in zip(ca,cb)],width)
    # Include the whole exact subinterval in the sleeve branch. Up to four
    # ulps of overlapping endpoint evaluation are paid for explicitly.
    a,b=nodes[:-1],nodes[1:]
    sl=np.nextafter(a+(b-a)*np.exp2(-powers[:,0].astype(float))+2e-14,np.inf)
    sr=np.nextafter(b-(b-a)*np.exp2(-powers[:,1].astype(float))-2e-14,-np.inf)
    lo=one(data,"explicit-control-jet-rows.npz")
    with readfile(lo,"a3989245b769e7c4d2fa537f6a2fcfb6c28526f39583490d576ff8c647e89ecd") as tube:
        grid=tube["grid"]
        rows=tube["upper"][:,0,:,1]
        ids={tuple(k):v for v,k in enumerate(tube["orders"])}
    low=np.zeros((len(grid)-1,4,5))
    for i,j in ORDERS:
        if i<=2:
            low[:,i,j]=np.min([rows[:,idx]*138.**(j-l) for (k,l),idx in ids.items() if k==i and l<=j],axis=0)
        else:
            # Each acceleration is a cubic in physical time at fixed angle.
            low[:,i,j]=18.000001*rows[:,ids[(2,0)]]/np.diff(grid)*138.**j
    return nodes,regular,sleeve,sl,sr,grid,low*SAFE+1e-130

def main(data):
    fields=build(data)
    np.savez_compressed(data/"actual-r607-bivariate-jets.npz",**dict(zip(
        ("nodes","regular","sleeve","sl","sr","lowGrid","low"),fields)))
    print("R607_BIVARIATE_REAL_JETS",digest(data/"actual-r607-bivariate-jets.npz"),flush=True)

if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
