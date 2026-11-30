"""Export the three actual material frames of a length-normalized closed waist and check every decimal facet."""
import argparse,hashlib,importlib.util,json,math
from pathlib import Path
from collections import Counter
import numpy as np
def module(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
R=module('3f95_short_waist_parallel_metric_refinement')
S=module('3f95_short_waist_sixfold_parallel_refinement')
embedding=module('3f95_short_waist_mesh_embedding')
def main():
    opt=argparse.ArgumentParser();opt.add_argument('packet',type=Path);opt.add_argument('out',type=Path)
    opt.add_argument('--rad',type=int,default=14);opt.add_argument('--nu',type=int,default=36)
    opt.add_argument('--expected',required=True);o=opt.parse_args()
    with np.load(o.packet,allow_pickle=False) as f:
        c=f["c"].copy();n=int(f["spans"])
        assert str(f["target"])=="R395-original-angular-mean-and-original-inner-marks" and R.sha(c)==o.expected
        layout=str(f["basis"])
    if layout=="waist-v-.045-1-clamped-z-b-c" and c.shape==(n-1,3):
        m=R.Outer(n,c)
    elif layout=="waist-v-.045-1-clamped-z-b3-c3-b6-c6" and c.shape==(n-1,5):
        m=S.Outer(n,c)
    else:raise ValueError(("unsupported physical parameter layout",layout,c.shape))
    area=o.out;area.mkdir(exist_ok=True,parents=True)
    # Resolve all four radius .003 material patches in both directions. ASCII preserves their sub-float32 heights.
    us=list(np.arange(o.nu)*2*np.pi/o.nu)
    for center in (0.,2*np.pi/3,4*np.pi/3):
        us.extend((center+x)%(2*np.pi) for x in [-.00315,-.0021,-.00125,-.00065,0,.00065,.00125,.0021,.00315])
    us=np.array(sorted(us));us=us[np.r_[True,np.diff(us)>1e-12]]
    def radial(j):
        t=list(np.arange(o.rad)/o.rad)
        if j in (1,4):
            for x in [-.00315,-.0021,-.00125,-.00065,0,.00065,.00125,.0021,.00315]:
                r=1.01+x;t.append((1.12-r)/.12 if j==1 else (r-1)/.12)
        t=np.array(sorted(t));return t[np.r_[True,np.diff(t)>1e-12]]
    rows=[]
    for phase in [0,.5,1]:
        th=phase*np.pi/3
        rings=[];marker_delta=[]
        for j in range(6):
            tt=radial(j);raw=m.six(j,tt,us,th,True)[0]
            rings.append(raw)
            if j in (1,4):
                marker_delta.append(float(np.max(abs(raw[...,2]-m.six(j,tt,us,th,False)[0][...,2]))))
        grid=np.concatenate(rings);nr,nu=grid.shape[:2];ind=np.arange(nr*nu).reshape(nr,nu)
        ur=np.roll(ind,-1,axis=1);vr=np.roll(ind,-1,axis=0);diag=np.roll(vr,-1,axis=1)
        faces=np.vstack([np.stack([ind,ur,diag],axis=-1).reshape(-1,3),np.stack([ind,diag,vr],axis=-1).reshape(-1,3)])
        v=grid.reshape(-1,3);tris=v[faces];norm=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
        signed=float(np.sum(np.einsum('ic,ic->i',norm,tris[:,0]))/6)
        if signed<0:faces=faces[:,[0,2,1]];tris=v[faces];norm=-norm;signed=-signed
        length=np.linalg.norm(norm,axis=1);assert length.min()>1e-14
        norm/=length[:,None]
        edges=np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]]);directed=Counter(map(tuple,edges.tolist()))
        assert all(count==1 and directed[(b,a)]==1 for (a,b),count in directed.items())
        V=len(v);E=len(directed)//2;F=len(faces);assert V-E+F==0 and len(np.unique(v,axis=0))==V
        out=area/f'R395-waist-t{int(phase*100):03}.stl';fmt=lambda q:' '.join(format(float(x),'.17g') for x in q)
        with out.open('w') as fp:
            fp.write('solid thick_waist\n')
            for nn,tt in zip(norm,tris):
                fp.write('facet normal '+fmt(nn)+'\nouter loop\n')
                for vertex in tt:fp.write('vertex '+fmt(vertex)+'\n')
                fp.write('endloop\nendfacet\n')
            fp.write('endsolid thick_waist\n')
        rows.append(dict(t=phase,file=out.name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),V=V,E=E,F=F,euler=V-E+F,oriented_two_face_edges=True,volume=signed,minimum_double_area=float(length.min()),resolved_marker_heights=marker_delta))
    for row in rows:
        path=area/row["file"]
        if path.stat().st_size>=5_000_000:raise ArithmeticError("mesh exceeds five decimal megabytes")
        row["decimal_embedding"]=embedding.verify(path)
    record=dict(field=R.sha(c),packet=hashlib.sha256(o.packet.read_bytes()).hexdigest(),meshes=rows)
    print(json.dumps(record),flush=True);(area/'mesh-check.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':main()
