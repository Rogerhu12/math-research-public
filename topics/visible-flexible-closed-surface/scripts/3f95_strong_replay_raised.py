#!/usr/bin/env python3
"""Independent dense material-window observation of the actual R327 raised bridge."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import sys

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np

ROOT=Path(__file__).resolve().parent


def module(name, filename):
    spec=importlib.util.spec_from_file_location(name,ROOT/filename)
    obj=importlib.util.module_from_spec(spec)
    sys.modules[name]=obj
    spec.loader.exec_module(obj)
    return obj


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def physical_ports(collar, disk, height):
    br=module("raised_formula","3f95_short_curvature_bridge.py")
    mat=module("registered_k617","2ecf-r262-material-curvature-k617-cut.py")
    ends=br.Endpoints.__new__(br.Endpoints)
    with np.load(collar,allow_pickle=False) as z:
        if str(z["materialSHA"])!=digest(ROOT/"2ecf-r262-material-curvature-k617-cut.py"):
            raise ValueError("Different central curve")
        ends.core=br.upper.Collar(mat.NormalCurve(),z["mesh"][-2:].copy(),z["deltaSpectrum"][-2:].copy())
    ends.cs=[ends.core.coefficients([br.upper.L],i)[0] for i in range(3)]
    ends.port=json.loads(disk.read_text())
    co=np.asarray(ends.port["cylindricalRadialPVA"]).copy()
    co[0,2,0]+=height-ends.port["correctedAxisHeight"]
    ends.rm=[(i,3*j) for i in range(3) for j in range(co.shape[-1]) if j or i!=1]
    ends.rc=np.stack([co[:,i,k//3] for i,k in ends.rm],axis=1)
    ends.cache={}
    return br,mat,ends


class Replay:
    def __init__(self,br,ends,angles):
        self.br=br
        self.left=ends.left(angles)
        self.right=ends.right(angles)
        self.desc,self.dc=ends.incoming_modes(80)
        self.incoming=[br.angular(self.desc,angles,j) for j in range(3)]
        self.angles=angles
        self.angular_cache={}

    def jets(self,state,t,orders):
        L,n,m,C=state
        br=self.br
        powers=L**np.arange(3)
        freq=np.asarray(self.desc)[:,1]
        rates=.68*L*freq
        a0,a1,a2=self.dc
        initials=np.stack([a0,L*a1+rates*a0,L*L*a2+2*rates*L*a1+rates*rates*a0])
        desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
        if m not in self.angular_cache:
            self.angular_cache[m]=[br.angular(desc,self.angles,j) for j in range(3)]
        rows=[]
        for a,b in orders:
            leftw=br.upper.polynomials(np.clip(t/.095,0,1),a)[:,:3]*.095**(np.arange(3)-a)
            leftw[t>=.095]=0
            rightw=br.upper.polynomials(t,a)[:,3:]
            field=np.einsum("ti,iuc->tuc",leftw*powers,self.left[:,b],optimize=True)
            field+=np.einsum("ti,iuc->tuc",rightw*(-L)**np.arange(3),self.right[:,b],optimize=True)
            envelope=np.zeros((len(t),len(freq)))
            for j in range(a+1):
                envelope+=math.comb(a,j)*(br.upper.polynomials(t,j)[:,:3]@initials)*(-rates)**(a-j)
            envelope*=np.exp(-t[:,None]*rates)
            envelope-=leftw@(self.dc*powers[:,None])
            field+=np.einsum("ti,uci->tuc",envelope,self.incoming[b],optimize=True)
            field+=np.einsum("ti,uci->tuc",br.radial(t,n,a)@C,self.angular_cache[m][b],optimize=True)
            rows.append(field/L**a)
        return rows


def read_state(path,collar_digest,port_tag):
    with np.load(path, allow_pickle=False) as z:
        if str(z["collarSHA"])!=collar_digest or str(z["portSHA"])!=port_tag:
            raise ValueError("Wrong registered physical state")
        n,m=int(z["spans"]),int(z["modes"])
        return float(z["length"]),n,m,z["x"].copy().reshape(n-1,3*m+2)


def observe(args):
    br,mat,ends=physical_ports(args.collar,args.port,args.height)
    formula=digest(ROOT/"3f95_strong_raised_bridge.py")
    tag=hashlib.sha256(f"{digest(args.port)}/{args.height.hex()}/{formula}".encode()).hexdigest()
    collar_id=digest(args.collar)
    a,b=[read_state(fp,collar_id,tag) for fp in (args.frozen,args.state)]
    if a[0]!=b[0]:
        raise ValueError("Different axial length")
    half=np.pi/3
    local=np.unique(np.r_[np.linspace(mat.PLATEAU,mat.JOINS[1],83),mat.HALF])
    angles=np.unique(np.r_[0.,half,(np.arange(args.angles)+.317)*half/args.angles,
                                half-local])
    angles=angles[angles>=0]
    t=np.unique(np.r_[0.,1.,.095,np.linspace(0,1,a[1]+1),np.linspace(0,1,b[1]+1),
                         (np.arange(args.radial)+.413)/args.radial])
    train=Replay(br,ends,(np.arange(181)+.5)*half/181)
    test=Replay(br,ends,angles)
    names=("relativeGram","absoluteCurvature","negativeSupport","maximumNorm","mixedDistance","negativeHeight")
    maxima=np.full(len(names),-np.inf);pos=[None]*len(names)
    for start in range(0,len(t),16):
        v=t[start:start+16]
        aq,au=train.jets(a,v,[(1,0),(0,1)])
        E0=np.sum(aq**2,axis=-1).mean(axis=1)[:,None]
        G0=np.sum(au**2,axis=-1).mean(axis=1)[:,None]
        X,V,U,A,B,D=test.jets(b,v,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
        E=(V*V).sum(axis=-1);F=(V*U).sum(axis=-1);G=(U*U).sum(axis=-1)
        e=E/E0-1;g=G/G0-1
        gram=abs(e+g)/2+np.hypot((e-g)/2,F/np.sqrt(E0*G0))
        cross=np.cross(V,U);det=(cross**2).sum(axis=-1)
        normal=cross/np.sqrt(det)[...,None]
        ll,mm,nn=[(h*normal).sum(axis=-1) for h in (A,B,D)]
        tr=(G*ll-2*F*mm+E*nn)/det
        curvature=abs(tr)/2+np.sqrt(np.maximum(0,tr**2/4-(ll*nn-mm**2)/det))
        rho=np.linalg.norm(X[:,:,:2],axis=-1)
        values=(gram,curvature,(X*normal).sum(axis=-1),np.linalg.norm(X,axis=-1),
                np.hypot(rho+2.197,abs(X[:,:,2])+.233),-X[:,:,2])
        for i,field in enumerate(values):
            ir,iu=np.unravel_index(field.argmax(),field.shape)
            if field[ir,iu]>maxima[i]:
                maxima[i]=field[ir,iu];pos[i]=[float(v[ir]),float(angles[iu])]
    return dict(stateSHA=digest(args.state),frozenStateSHA=digest(args.frozen),
                effectiveMouthSHA=tag,collarSHA=collar_id,physicalDiskSHA=digest(args.port),
                length=b[0],height=args.height,radialNodes=len(t),materialAngles=len(angles),
                values=dict(zip(names,maxima.tolist())),argmax=dict(zip(names,pos)))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for label in ("collar","port","frozen","state","out"):
        p.add_argument(label,type=Path)
    p.add_argument("--height",type=float,required=True)
    p.add_argument("--angles",type=int,default=641)
    p.add_argument("--radial",type=int,default=321)
    args=p.parse_args()
    report=observe(args)
    with args.out.open("x") as f:
        json.dump(report,f,indent=2); f.write("\n")
    print(json.dumps(report["values"]))
