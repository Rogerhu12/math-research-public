"""Outward material energies and non-scalar first-order costs of frozen trials."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,EPS


def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def positive(b):
    return np.maximum(0.,b.c+b.r)*(1+8*EPS)+1e-200


def meridian_forms(field,h):
    u=[Ball(b) for b in field];c=[Ball(0.) for _ in u]
    c[0]=(u[0]+u[1])*.5;c[1]=(u[1]-u[0])*.5
    for k in range(2,7):
        v=u[k]/(2*k-1)
        c[k]=c[k]+v;c[k-2]=c[k-2]-v
    j2=(3*np.arange(355))**2;w=np.where(j2,.5,1.)[:,None]
    v=sum((a*a/(2*k+1) for k,a in enumerate(c)),Ball(0.))
    d=(u[1]-u[0])*(u[1]-u[0])
    for k in range(2,7):d=d+4*u[k]*u[k]/(2*k-1)
    return [positive(a) for a in ((d*Ball(w)).sum(axis=0)/h,(v*Ball(w*j2[:,None])).sum(axis=0)*h,
                                    (v*Ball(w)).sum(axis=0)*h)]


def table(path):
    a=np.array([json.loads(s) for s in path.read_text().splitlines()])
    def take(l,r):
        active=a[(a[:,0]<r)&(a[:,1]>l)]
        if not len(active):raise ValueError("missing closed material box")
        return np.max(active[:,2:],axis=0)
    return take


def run(args):
    nfile=args.trace/"nodes.npy";vfile=args.trace/"values.npy";ifile=args.inside/"interiors.npy"
    t=json.loads((args.inside/"summary.json").read_text())
    if digest(nfile)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(vfile)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad" or digest(ifile)!=args.interior_sha or args.interior_sha!=t["interiorSha256"]:
        raise ValueError("wrong fixed trial")
    if digest(args.old)!="eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0":
        raise ValueError("different complete base")
    complete,rem=table(args.old),table(args.new)
    n=np.load(nfile);u=np.load(vfile,mmap_mode="r");b=np.load(ifile,mmap_mode="r")
    first,end=t["first"],t["end"]
    acc=np.zeros((8,8))
    for i in range(first,end):
        l,r=n[i:i+2];field=np.concatenate((u[i:i+2],b[i-first]))
        dt,da,val=meridian_forms(field,Ball(r)-l);cross=np.sqrt(dt*da)*(1+10*EPS)+1e-184
        d,s,g,p=rem(l,r);old=complete(l,r)
        terms=np.array([dt,da,val,d*dt,2*s*cross,g*da,(old[3]+p)*val,
                        old[0]*dt+2*old[1]*cross+old[2]*da+old[3]*val])
        acc=(acc+terms)*(1+18*EPS)+1e-180
    caps=np.zeros(8)
    for side,fee in ((0,9e-5),(-1,1.7e-5)):
        if side==0 and first!=0 or side==-1 and end!=len(n)-1:continue
        j2=(3*np.arange(355))**2
        w=np.where(j2,.5,1.)*np.sqrt(1+j2)
        caps+=positive((Ball(u[side])*Ball(u[side])*Ball(w[:,None],w[:,None]*8*EPS)).sum(axis=0))*fee
    data=dict(first=first,end=end,interiorSha256=args.interior_sha,
              fields="meridian derivative, angular derivative, value, remainder radial/mixed/angular/potential, original whole form",
              upper=acc.tolist(),caps=(caps*(1+12*EPS)+1e-180).tolist())
    args.output.write_text(json.dumps(data)+"\n")
    print(json.dumps({"first":first,"end":end,"high1":acc[:,1].tolist(),"cap1":data["caps"][1]}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("trace","inside","old","new","output"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--interior-sha",required=True)
    run(p.parse_args())
