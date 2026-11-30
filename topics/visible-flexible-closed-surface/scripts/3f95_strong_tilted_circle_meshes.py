"""Three matched closed ball-boundary STL frames for a specified literal tilted-disk chart."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import struct
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def main(field,out):
    seed=load('3f95_strong_tilted_circle_seed')
    mark=seed.Mark(field)
    s=np.r_[np.linspace(0,1,50),np.linspace(1,1+seed.L,26)[1:],np.linspace(1+seed.L,seed.END,6)[1:]]
    u=np.arange(168)*2*np.pi/168
    out.mkdir(parents=True,exist_ok=True)
    nr=len(s)-1;nt=len(u);nrings=2*nr-1;pole=1+nrings*nt
    idx=lambda i,j:1+i*nt+j%nt
    faces=[]
    for j in range(nt):faces.append((0,idx(0,j),idx(0,j+1)))
    for i in range(nrings-1):
        for j in range(nt):
            a,b,c,d=idx(i,j),idx(i+1,j),idx(i+1,j+1),idx(i,j+1)
            faces.extend(((a,b,c),(a,c,d)))
    for j in range(nt):faces.append((idx(nrings-1,j),pole,idx(nrings-1,j+1)))
    faces=np.asarray(faces)
    edges=np.vstack([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
    _,inv,ct=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
    assert np.all(ct==2) and pole+1-len(ct)+len(faces)==2
    assert np.all(np.bincount(inv,weights=np.sign(edges[:,0]-edges[:,1]))==0)
    lower=seed.jets(s,u,lower=True,cartesian=True,keys=[(0,0)])[0]
    fixed=1+(nr-1)*nt
    prior=None;result=[]
    for name,h in [('initial',0.),('middle',np.pi/2),('terminal',np.pi)]:
        upper=mark.evaluate(s,u,phase=h,cartesian=True,keys=[(0,0)])[0]
        assert np.max(abs(lower[-1]-upper[-1]))<5e-14
        V=np.vstack([upper[0,:1],upper[1:].reshape(-1,3),lower[-2:0:-1].reshape(-1,3),lower[0,:1]])
        if prior is None:prior=V.copy()
        assert np.array_equal(prior[fixed:],V[fixed:])
        tris=V[faces].astype('<f4').astype('float64')
        a,b,c=tris.transpose(1,0,2)
        normal=np.cross(b-a,c-a);N=np.linalg.norm(normal,axis=1)
        assert N.min()>1e-8 and np.sum(a*normal)>0
        rec=np.zeros(len(faces),dtype=[('n','<f4',3),('v','<f4',(3,3)),('att','<u2')])
        rec['n']=normal/N[:,None];rec['v']=tris
        path=out/f'tilted-{name}.stl'
        with path.open('wb') as f:
            head=f'3f95 closed tilted circle {name} B={mark.B} {mark.sha[:15]}'.encode()
            f.write(head.ljust(80,b' ')+struct.pack('<I',len(rec)))
            f.write(rec.tobytes())
        b=path.read_bytes()
        assert len(b)==84+50*len(faces)<5000000
        result.append(dict(frame=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    assert len(set(t['sha256'] for t in result))==3
    return dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),amplitude=mark.B,
                chart=mark.sha,vertices=pole+1,triangles=len(faces),fixed_vertices=pole+1-fixed,
                euler=2,common_orientation=True,frames=result)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('field',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();print(json.dumps(main(a.field,a.out),sort_keys=True))
