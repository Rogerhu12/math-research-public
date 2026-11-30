"""Materially matched double-Enneper closed STL frames, with a manifold check."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct

import numpy as np

HERE=Path(__file__).parent
path=HERE/'3f95_strong_double_enneper_seed.py'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='3172b244063f98d8fe83b4f90284147fd6244e3864c710ce7ba48019f5c990af'
spec=importlib.util.spec_from_file_location('double_enneper_seed',path)
seed=importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)


def frames(dest):
    dest.mkdir(parents=True,exist_ok=True)
    u=np.arange(168)*2*np.pi/168
    s=np.r_[np.linspace(0,seed.R,20),np.linspace(seed.R,seed.R+seed.L,62)[1:]]
    rr=len(s)-1
    nu=len(u)
    nring=2*rr-1
    faces=[]
    def index(i,j):
        return 1+i*nu+j%nu
    for j in range(nu):
        faces.append([0,index(0,j),index(0,j+1)])
    for i in range(nring-1):
        for j in range(nu):
            a,b,c,d=index(i,j),index(i+1,j),index(i+1,j+1),index(i,j+1)
            faces.extend([[a,b,c],[a,c,d]])
    pole=nring*nu+1
    for j in range(nu):
        faces.append([index(nring-1,j),pole,index(nring-1,j+1)])
    faces=np.asarray(faces,dtype=np.int32)
    edges=np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
    signed=np.where(edges[:,0]<edges[:,1],1,-1)
    _,inv,count=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
    assert count.min()==count.max()==2
    assert np.all(np.bincount(inv,weights=signed)==0)
    assert pole+1-len(count)+len(faces)==2
    J=lambda ss,aa,lo,h:seed.jets(ss,u,aa,lo,h,keys=((0,0),),cartesian=True)[0]
    low=J(s,seed.LOWER,True,0)
    bottom=low[:1,:1].reshape(1,3)
    initial=None
    receipts=[]
    for name,h in [('initial',0.),('middle',np.pi/6),('terminal',np.pi/3)]:
        high=J(s,seed.UPPER,False,h)
        assert np.max(abs(high[-1]-low[-1]))<1e-14
        verts=np.concatenate([high[0,:1],high[1:].reshape(-1,3),low[-2:0:-1].reshape(-1,3),bottom])
        if initial is None:
            initial=verts.copy()
        held=1+(rr-1)*nu
        assert np.array_equal(verts[held:],initial[held:])
        tris=verts[faces].astype('<f4').astype('float64')
        a,b,c=tris.transpose(1,0,2)
        normals=np.cross(b-a,c-a)
        sizes=np.linalg.norm(normals,axis=-1)
        assert np.min(sizes)>1e-8 and np.sum(np.sum(a*normals,axis=-1))>0
        records=np.zeros(len(faces),dtype=[('n','<f4',3),('v','<f4',(3,3)),('att','<u2')])
        records['n']=normals/sizes[:,None]
        records['v']=tris
        fn=dest/f'double-enneper-{name}.stl'
        head=(f'3f95 analytic double-Enneper closed sphere; {name}; R=0.5 L=1.45').encode()
        with fn.open('wb') as f:
            f.write(head.ljust(80,b' ')+struct.pack('<I',len(faces)))
            f.write(records.tobytes())
        size=fn.stat().st_size
        assert size==84+50*len(faces)<5_000_000
        receipts.append(dict(phase=name,sha256=hashlib.sha256(fn.read_bytes()).hexdigest(),bytes=size))
    assert len({r['sha256'] for r in receipts})==3
    return dict(vertices=pole+1,triangles=len(faces),euler=2,held_vertices=pole+1-held,
                same_faces=True,source_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                frames=receipts)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path)
    print(json.dumps(frames(ap.parse_args().out),sort_keys=True))
