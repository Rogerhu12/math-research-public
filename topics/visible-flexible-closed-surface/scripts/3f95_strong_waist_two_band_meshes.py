"""Write registered three actual R422 meshes and verify their decimal vertices."""
from pathlib import Path
import argparse,hashlib,importlib.util,json
import numpy as np

def load(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

model=load('3f95_strong_waist_complete_two_band_parent')
checker=load('3f95_short_waist_mesh_embedding')

def unique(items):
    x=np.array(sorted(items));return x[np.r_[True,np.diff(x)>1e-12]]

def mesh(parent,out,h,index):
    # Keep the actual four old Hölder features at full printed resolution.
    offsets=[-.00315,-.0021,-.00125,-.00065,0,.00065,.00125,.0021,.00315]
    u=unique(list(np.arange(36)*2*np.pi/36)+[(c+z)%(2*np.pi) for c in (0,2*np.pi/3,4*np.pi/3) for z in offsets])
    rings=[];marks=[]
    for j in range(6):
        v=list(np.arange(14)/14)
        if j in (1,4):
            radii=[1.01+w for w in offsets]+[1.02,1.068]
            v.extend((1.12-r)/.12 if j==1 else (r-1)/.12 for r in radii)
        t=unique(v);pos=parent.six(j,t,u,h,True)[0]
        if j in (1,4):
            smooth=parent.six(j,t,u,h,False)[0]
            marks.append(float(np.max(abs(pos[...,2]-smooth[...,2]))))
        rings.append(pos)
    allpts=np.concatenate(rings);nv,nu=allpts.shape[:2]
    idx=np.arange(nv*nu).reshape(nv,nu);au=np.roll(idx,-1,axis=1);av=np.roll(idx,-1,axis=0);xx=np.roll(av,-1,axis=1)
    faces=np.concatenate([np.stack(t,axis=-1).reshape(-1,3) for t in ((idx,au,xx),(idx,xx,av))])
    verts=allpts.reshape(-1,3)
    tri=verts[faces];normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    volume=float(np.sum(normal*tri[:,0])/6)
    if volume<0:tri=tri[:,[0,2,1]];normal=-normal;volume=-volume
    lengths=np.linalg.norm(normal,axis=1);assert min(lengths)>1e-14
    normal/=lengths[:,None]
    path=out/f'rolled-waist-{parent.field_sha[:8]}-{index:03d}.stl'
    fmt=lambda p:' '.join(format(float(x),'.17g') for x in p)
    with path.open('w',encoding='ascii') as f:
        f.write('solid rolled_waist\n')
        for n,pts in zip(normal,tri,strict=True):
            f.write('facet normal '+fmt(n)+'\nouter loop\n')
            for v in pts:f.write('vertex '+fmt(v)+'\n')
            f.write('endloop\nendfacet\n')
        f.write('endsolid rolled_waist\n')
    if path.stat().st_size>=5000000:raise ValueError('mesh size')
    witness=checker.verify(path)
    witness.update(phase_pi_over_3=index/100,volume=volume,marker_heights=marks)
    return witness

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('shoulder',type=Path);p.add_argument('field',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);parent=model.Outer(a.shoulder,a.field)
    records=[]
    for i in (0,50,100):
        row=mesh(parent,a.out,np.pi*i/300,i);print(json.dumps(row),flush=True);records.append(row)
    (a.out/'mesh-check.json').write_text(json.dumps(dict(field=parent.field_sha,archive=parent.field_archive,meshes=records),indent=2)+'\n')
