"""Export the actual closed Fourier/Hermite surface at three phases with its four marked disks."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

spec=importlib.util.spec_from_file_location("native",Path(__file__).with_name("3f95_short_waist_native_closed_complement.py"))
N=importlib.util.module_from_spec(spec);spec.loader.exec_module(N)

def ordered(v):
    z=np.sort(v);return z[np.r_[True,np.diff(z)>1e-12]]

def export(o):
    if N.F.digest(o.archive)!=o.expected or N.F.digest(o.front)!=N.OPENING:raise ValueError("field")
    mesh=N.Native(o.parent,o.archive,o.front);o.out.mkdir(parents=True,exist_ok=True)
    stages=[];nu=36;nr=14
    witness=np.array([-.00315,-.0021,-.00125,-.00065,0,.00065,.00125,.0021,.00315])
    u=ordered(np.r_[np.arange(nu)*2*np.pi/nu,*[(c+witness)%(2*np.pi) for c in (0,2*np.pi/3,4*np.pi/3)]])
    for ix in (0,1,2):
        t=ix*np.pi/6;rows=[];bump=[]
        for j in range(6):
            param=list(np.arange(nr)/nr)
            if j in (1,4):
                local=((1.12-(1.01+witness))/.12 if j==1 else (1.01+witness-1)/.12)
                param.extend(local)
            x=ordered(param)
            vertices=mesh.six(j,x,u,t)[:,:,0,:]
            if j in (1,4):
                ref=mesh.body.ref
                B=ref._jets(j,x,u,0,None,True)-ref._jets(j,x,u,0,None,False)
                bump.append(float(np.max(np.abs(B[:,:,0,2]))))
            rows.append(vertices)
        V=np.concatenate(rows);nx,ny=V.shape[:2];index=np.arange(nx*ny).reshape(nx,ny)
        U=np.roll(index,-1,axis=1);T=np.roll(index,-1,axis=0);D=np.roll(T,-1,axis=1)
        faces=np.vstack([np.stack([index,U,D],axis=-1).reshape(-1,3),np.stack([index,D,T],axis=-1).reshape(-1,3)])
        pts=V.reshape(-1,3);tri=pts[faces]
        norm=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);volume=np.sum(np.einsum("ij,ij->i",tri[:,0],norm))/6
        if volume<0:
            faces=faces[:,[0,2,1]];tri=pts[faces];norm=-norm;volume=-volume
        area=np.linalg.norm(norm,axis=1)
        if area.min()<=1e-14 or min(bump)<=0:raise ValueError("collapsed triangle or unresolved marker")
        normals=norm/area[:,None];path=o.out/f"closed-waist-{ix}.stl"
        def line(v):return " ".join(format(a,".17g") for a in v)
        with path.open("w") as out:
            out.write("solid closed_waist\n")
            for n,tr in zip(normals,tri):
                out.write("facet normal "+line(n)+"\nouter loop\n")
                for p in tr:out.write("vertex "+line(p)+"\n")
                out.write("endloop\nendfacet\n")
            out.write("endsolid closed_waist\n")
        # Parse the emitted decimal geometry. Shared endpoints must coincide as literal numbers.
        actual=[]
        with path.open() as f:
            for row in f:
                if row.startswith("vertex "):actual.append(tuple(map(float,row.split()[1:])))
        edges=Counter()
        vertices=set(actual);nt=len(actual)//3
        for j in range(nt):
            a,b,c=actual[3*j:3*j+3];edges.update(((a,b),(b,c),(c,a)))
        if len(vertices)!=len(pts) or any(n!=1 or edges[b,a]!=1 for (a,b),n in edges.items()):
            raise ValueError("closed oriented two-face mesh")
        euler=len(vertices)-len(edges)//2+nt
        if euler!=0 or path.stat().st_size>=5000000:raise ValueError("mesh")
        stages.append(dict(file=path.name,phase_over_pi=str(Q(ix,6)),bytes=path.stat().st_size,sha256=N.F.digest(path),
                           vertices=len(vertices),edges=len(edges)//2,faces=nt,euler=euler,volume=volume,marker_heights=bump))
    report=dict(archive=o.expected,front=N.OPENING,source=N.F.digest(Path(__file__)),phases=stages)
    (o.out/"mesh-check.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("parent","archive","front","out"):p.add_argument(key,type=Path)
    p.add_argument("--expected",required=True)
    export(p.parse_args())
