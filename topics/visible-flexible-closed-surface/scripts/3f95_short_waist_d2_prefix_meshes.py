"""Compare the actual finite parents at points and export three checked ASCII STL meshes."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import threading
from types import SimpleNamespace

import numpy as np

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

C=load('3f95_short_waist_d2_prefix_finite_cover')
Parent=load('3f95_short_waist_d2_prefix_closed_run')
G,I,rat=C.G,C.I,C.rat
CHILD='f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d'
BOUND=.11305308661037869

def piece(ts,rows,t):
    i=max(0,min(len(ts)-2,int(np.searchsorted(ts,t,side='right'))-1))
    l,r=ts[i:i+2];p=G.hermite(l,r,rows[i],rows[i+1])
    z=rat((t-l)/(r-l));return G.at(p,z),G.at([(j+1)*a/rat(r-l) for j,a in enumerate(p[1:])],z)

def witness(xs,ys):
    bank=G.Nodes(256,40);target=C.C.S.F.Bound()
    winner=[0.,0,'0',0]
    for j in (3,4,5):
        ts,rows=xs[j-3],ys[j-3]
        for k in range(1,99):
            t=ts[-1]*k/100
            if j==4 and Q(7,120)<t<Q(13,120):continue
            p,v=piece(ts,rows,t)
            er,gr,*_=C.C.metric(target,j,t,t)
            e,g=I(er.l,er.h),I(gr.l,gr.h)
            V=bank.eval(v,0);U=bank.eval(p,1)
            a=G.dot(V,V)/e-1;b=G.dot(V,U)/(e*g).sqrt();d=G.dot(U,U)/g-1
            val=((a+d).square().sqrt()+((a-d).square()+4*b.square()).sqrt())/2
            which=int(np.argmax(val.l))
            if float(val.l[which])>winner[0]:winner=[float(val.l[which]),j,str(t),which]
    return winner

def distinct(x):
    v=np.sort(x);return v[np.r_[True,np.diff(v)>1e-12]]

def meshes(xs,ys,original,output,position_transform=None,solid="R445",name="R445-material-margin"):
    output.mkdir(exist_ok=True)
    bs,bx,by,_=original
    packed=[C.P.packed(row,i==len(by)-1) for i,row in enumerate(by)]
    local=np.array([-.00315,-.0021,-.00125,-.00065,0,.00065,.00125,.0021,.00315])
    u=distinct(np.r_[np.arange(36)*2*np.pi/36,*[(v+local)%(2*np.pi) for v in (0,2*np.pi/3,4*np.pi/3)]])
    phases=[];modes=np.arange(41)
    for ix in range(3):
        th=ix*np.pi/4; patch=[];heights=[]
        for chart in range(6):
            ts=list(np.arange(14)/14)
            if chart in (1,4):ts.extend((1.12-1.01-local)/.12 if chart==1 else (1.01+local-1)/.12)
            opposed=chart<3;j=5-chart if opposed else chart
            angle=u-th+(np.pi if opposed else 0)
            cos=np.cos(angle[:,None]*modes);sin=np.sin(angle[:,None]*modes[1:])
            for t in distinct(ts):
                v=1-Q(float(t)) if opposed else Q(float(t))
                if j==5 and v>=bx[0]:p,_=piece(bx,packed,v)
                else:p,_=piece(xs[j-3],ys[j-3],v)
                c=(p.l+p.h)/2
                xx=cos@c[:41,0];yy=sin@c[41:,1];zz=cos@c[:41,2]
                xyz=np.stack([np.cos(th)*xx-np.sin(th)*yy,np.sin(th)*xx+np.cos(th)*yy,zz],axis=1)
                if opposed:xyz=-xyz
                if position_transform is not None:xyz=position_transform(j,v,opposed,xyz)
                if c.shape[-1]==4:
                    xyz[:,2]+=(-1 if opposed else 1)*(cos@c[:41,3])
                if chart in (1,4):
                    r=1+.12*float(v);total=np.zeros(len(u))
                    sites=[(0,1),(2*np.pi/3,2),(4*np.pi/3,3)] if chart==1 else [(0,4)]
                    for a,rank in sites:
                        q=((r-1.01*np.cos(u-a))**2+(1.01*np.sin(u-a))**2)/.003**2
                        active=(0<q)&(q<1);total[active]+=1e-7*q[active]**(1+rank/12)*(1-q[active])**6
                    heights.append(float(np.max(total)));xyz[:,2]+=total
                patch.append(xyz)
        vertices=np.asarray(patch);nr,nu=vertices.shape[:2];index=np.arange(nr*nu).reshape(nr,nu)
        U=np.roll(index,-1,axis=1);T=np.roll(index,-1,axis=0);D=np.roll(T,-1,axis=1)
        faces=np.vstack([np.stack([index,U,D],axis=-1).reshape(-1,3),np.stack([index,D,T],axis=-1).reshape(-1,3)])
        pts=vertices.reshape(-1,3);tri=pts[faces]
        normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        volume=np.sum(np.einsum('ic,ic->i',tri[:,0],normal))/6
        if volume<0:faces=faces[:,[0,2,1]];tri=pts[faces];normal=-normal;volume=-volume
        area=np.linalg.norm(normal,axis=1)
        if area.min()<=1e-14 or max(heights)<=1e-10:raise ValueError('degenerate mesh')
        path=output/f'{name}-{ix}.stl'
        def line(a):return ' '.join(format(float(x),'.17g') for x in a)
        with path.open('w') as out:
            out.write('solid '+solid+'\n')
            for n,vertices in zip(normal/area[:,None],tri):
                out.write('facet normal '+line(n)+'\nouter loop\n')
                for v in vertices:out.write('vertex '+line(v)+'\n')
                out.write('endloop\nendfacet\n')
            out.write('endsolid '+solid+'\n')
        numbers=[tuple(map(float,l.split()[1:])) for l in path.read_text().splitlines() if l.startswith('vertex ')]
        edges=Counter()
        for a,b,c in zip(numbers[::3],numbers[1::3],numbers[2::3]):edges.update(((a,b),(b,c),(c,a)))
        V=len(set(numbers));E=len(edges)//2;F=len(faces)
        if not (V==len(pts) and V-E+F==0 and all(n==edges[b,a]==1 for (a,b),n in edges.items())
                and path.stat().st_size<5000000):
            raise ValueError('checked mesh topology or file size')
        phases.append(dict(file=path.name,sha256=G.digest(path),bytes=path.stat().st_size,phase_over_pi=str(Q(ix,4)),
                           vertices=V,edges=E,faces=F,euler=V-E+F,volume=volume,marker_height=max(heights)))
    return phases

def science(source,out):
    out.mkdir(exist_ok=True,parents=True);band=out/'band'
    subprocess.run(['node',str(source/'3f95_r262_d2_portable_margin_prefix.cjs'),str(band)],check=True)
    subprocess.run(['node','--max-old-space-size=5500',str(source/'3f95_short_waist_d2_prefix_finite_ancestors.cjs'),
                    str(band),str(out)],check=True)
    results=[]
    for name in ('ancestor-0','ancestor-1','child'):
        patch=out/name;head=json.loads((patch/'identity.json').read_text());field=head['sha256']
        opts=SimpleNamespace(patch=patch,band=band,expected=field,expected_band=Parent.BAND)
        xs,ys,material=C.read(opts)
        point=witness(xs,ys)
        results.append(dict(name=name,field=field,control=head['source_controls'],lower=point))
        print(json.dumps({'stage':'finite-position-point',**results[-1]}),flush=True)
    if field!=CHILD:raise ValueError('wrong final finite field')
    frames=meshes(xs,ys,C.P.packet(band,Parent.BAND),out/'meshes')
    verifier=load('3f95_short_waist_mesh_embedding')
    for frame in frames:
        embedded=verifier.verify(out/'meshes'/frame['file'])
        if embedded['sha256']!=frame['sha256']:raise RuntimeError('mesh changed during integer check')
        frame['exact_embedding']=embedded
        print(json.dumps({'stage':'R445-integer-facet-embedding',**embedded}),flush=True)
    record=dict(field=field,retained=Parent.BAND,whole_upper=BOUND,point_witnesses=results,meshes=frames)
    (out/'mesh-check.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'stage':'three-emitted-and-reparsed-physical-meshes',**record}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    if o.science is not None:
        science(o.science,o.out)
    else:
        job=Parent.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('finite-parent-points-and-three-physical-meshes',
                [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                 '--out',str(job.directory/'outputs')],report=False)
        finally:job.stop.set()
