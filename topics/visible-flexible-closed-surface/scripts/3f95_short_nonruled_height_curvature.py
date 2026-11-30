"""Recover the two planar coordinates of the complete shifted 69d inlay at its own gripper poses."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('signed_height',HERE/'3f95_short_cooriented_darboux_peak_exchange.py')
E=importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
D,H=E.D,E.H
PARENT=HERE/'3f95_strong_unequal_packet_full_shifted_tensor_jets.cjs'
DRIVER="""const fs=require('fs'), f=require(process.argv[1]), q=JSON.parse(fs.readFileSync(process.argv[2]));
const M=f.make(64,160,200).phase(q.phase);
for(const g of q.grids){const file=fs.openSync(g.path,'w');for(const x of g.x){
 const arr=new Float64Array(M.sample(x,g.y).flat(2));fs.writeSync(file,Buffer.from(arr.buffer));}fs.closeSync(file);}
console.log(JSON.stringify({center:M.grip_center_in_static_shell,basis:M.grip_basis}));"""


class Fixed(E.Space):
    def matrices(self,x,y):
        return [m[:,:-1] for m in super().matrices(x,y)]


def read_fields(t,grids):
    with tempfile.TemporaryDirectory(prefix='shifted-physical-') as folder:
        queries=[dict(x=g.x.tolist(),y=g.y.tolist(),path=str(Path(folder)/str(i))) for i,g in enumerate(grids)]
        path=Path(folder)/'queries.json'
        path.write_text(json.dumps(dict(phase=float(t),grids=queries)))
        pose=json.loads(subprocess.check_output(['node','-e',DRIVER,str(PARENT),str(path)]))
        jets=[]
        for q in queries:
            a=np.fromfile(q['path'],dtype='<f8').reshape(len(q['x'])*len(q['y']),6,3)
            jets.append(a.transpose(1,0,2))
    return jets,pose


def sha(c):
    return hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()


def principal_rows(grid,j,c,dc,W,weight,wall=9.018):
    p=grid.position(j,c);_,V,U,A,B,C=p
    N=np.cross(V,U);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    e=D.dot(V,V);f=D.dot(V,U);G=D.dot(U,U);k=f/e;d=G-k*f
    aa=D.dot(A,N);bb=D.dot(B,N);cc=D.dot(C,N)
    h0=aa/e;h1=(bb-k*aa)/np.sqrt(e*d);h2=(cc-2*k*bb+k*k*aa)/d
    cur=(abs(h0+h2)+np.hypot(h0-h2,2*h1))*.5
    nx,ny=len(grid.x),len(grid.y)
    sites=set(np.argsort(cur)[-45:])
    for xx in np.array_split(np.arange(nx),12):
        for yy in np.array_split(np.arange(ny),13):
            ii=(xx[:,None]*ny+yy).ravel();ix=ii[np.argmax(cur[ii])]
            if cur[ix]>8.45:sites.add(ix)
    ids=np.array(sorted(sites));n=grid.n
    zm=(np.column_stack((W[0],dc[:,0])),np.column_stack((W[1],dc[:,1])),np.column_stack((np.eye(n),np.zeros(n))))
    m=[v[ids] for v in grid.m];out=[];off=[]
    for sign in (-1,1):
        theta=.5*np.arctan2(sign*2*h1[ids],sign*(h0[ids]-h2[ids]))
        co,si=np.cos(theta),np.sin(theta)
        v=co/np.sqrt(e[ids])-k[ids]*si/np.sqrt(d[ids]);u=si/np.sqrt(d[ids])
        T=v[:,None]*V[ids]+u[:,None]*U[ids]
        acc=v[:,None]**2*A[ids]+2*(v*u)[:,None]*B[ids]+u[:,None]**2*C[ids]
        normal=N[ids];kap=D.dot(acc,normal);perp=acc-kap[:,None]*normal
        cv=np.cross(U[ids],perp)/area[ids,None]-2*(kap*v)[:,None]*T
        cu=np.cross(perp,V[ids])/area[ids,None]-2*(kap*u)[:,None]*T
        second=m[3].multiply((v*v)[:,None])+m[4].multiply((2*v*u)[:,None])+m[5].multiply((u*u)[:,None])
        data=sum(cv[:,k,None]*(m[1]@zm[k])+cu[:,k,None]*(m[2]@zm[k])+normal[:,k,None]*(second@zm[k]) for k in range(3))
        out.append(weight*sign*data);off.append(weight*(sign*kap-wall))
    return np.concatenate(out),np.concatenate(off)


def directions(a,j,c,P,b,jb):
    M,rhs,ma,rma,curv,dc,W=H.candidates(a,j,c,P,True)
    M[:-1,:-1]+=(3e-5)**2*curv+(2e-5)**2*ma;rhs[:-1]-=(2e-5)**2*rma
    from scipy.linalg import cho_factor,cho_solve
    sc=1/np.sqrt(np.maximum(M.diagonal(),M.diagonal().max()*1e-25))
    factor=cho_factor(M*sc[:,None]*sc[None,:]+1e-6*np.eye(len(sc)),lower=True)
    ordinary=[E.active(g,q,c,dc,W) for g,q in ((a,j),(b,jb))]
    peak=max(v[1].max() for v in ordinary)
    weight=max(4e-5,1.5*peak)
    curvature=[principal_rows(g,q,c,dc,W,weight) for g,q in ((a,j),(b,jb))]
    rows=np.concatenate([z[0] for z in ordinary+curvature]);offset=np.concatenate([z[1] for z in ordinary]+[peak+z[1] for z in curvature])
    inv=cho_solve(factor,(rows*sc).T).T*sc
    metric=rows@inv.T;metric=(metric+metric.T)*.5
    median=np.median(np.maximum(np.diag(metric)[:sum(len(z[1]) for z in ordinary)],1e-24))
    out=[('rms',H.normstep(M,rhs))]
    for gain in (.15,1.,4.):
        cost=gain*peak/median;dual,_,_=E.dual(metric,offset,cost)
        out.append(('normal-curvature-peak-'+str(gain),-cost*(dual@inv)))
    return out,dc


PREVIOUS=[
 '415265ed792cfc8f1d65527d5c5c650ed96e1cec76f392ee528aa97dd4612063',
 'c4c6f1ba849e3ad2d63dc968852f04bdcb8a7180c9a8215e084864549002b1c8',
 '5a5743b404ca8feca61e04b059fb0c9e714d15bfb67ce12ac261055057675062',
 '14ae789474b4c747ad3517a5355b2503d2f41c24f48bedf9829e44d17637c154',
 'ea0474015b636515b3fdc8217c7b3754440f6ef65412b7d11849bbb356086dbd']


def original_chain(path,n):
    if path is None:return [np.zeros((n,3)) for _ in PREVIOUS]
    result={}
    for line in Path(path).read_text().splitlines():
        if '"stage": "genuine_shifted_height_position"' not in line:continue
        val=json.loads(line[line.index('{'):])
        if val['sha'] not in PREVIOUS:continue
        i=PREVIOUS.index(val['sha']);c=np.array(val['controls'],dtype='<f8')
        if c.shape!=(n,3) or c.shape!=(649,3) or sha(c)!=PREVIOUS[i] or val['t']!=np.linspace(0,np.pi,5)[i]:
            raise ArithmeticError('previous complete spatial position')
        result[i]=c
    if set(result)!=set(range(5)):raise ArithmeticError('all five original physical controls required')
    return [result[i] for i in range(5)]


def between(fields,t):
    times=np.linspace(0,np.pi,len(fields))
    j=min(np.searchsorted(times,t,side='right')-1,len(times)-2)
    v=(t-times[j])/(times[j+1]-times[j]);w=v**3*(10-15*v+6*v*v)
    return (1-w)*fields[j]+w*fields[j+1]


def main(args):
    seed=D.SEED.build();space=Fixed(args.n);grids=[D.Grid(seed,space,k) for k in range(3)]
    a,b,h=grids;parents=original_chain(getattr(args,"previous",None),a.n);P=H.Project(a.m);ts=np.linspace(0,np.pi,args.phases);fields=[];poses={}
    def emit(stage,**data):print(json.dumps(dict(stage=stage,**data)),flush=True)
    emit(getattr(args,'parent_name','whole_nonruled_parent'),reference='original 69d 48 material phases',spatial_shape=getattr(args,'parent_parameters',(64,160,200)),
         source_sha=hashlib.sha256(PARENT.read_bytes()).hexdigest(),height_controls=a.n)
    for t in ts:
        js,pose=read_fields(t,grids);j,jb,jh=js;c=np.zeros((a.n,3))
        poses[t]=pose;initial=[g.view(q,c) for g,q in zip(grids,js)]
        emit('unchanged_grip_real_parent',t=t,pose=pose,views=initial,coframe_fixture=D.single_metric_check(j))
        origin=between(parents,t)
        choices=[]
        for gain in (1.,.5,0.):
            v=gain*origin
            trial=[g.view(q,v) for g,q in zip(grids[:2],js)]
            if all(r['K']<9.033 for r in trial):choices.append((max(r['gram'] for r in trial),gain,v,trial))
        if choices:
            _,gain,c,vs=min(choices,key=lambda z:z[0]);views=vs+[h.view(jh,c)]
        else:gain=0.;views=initial
        emit('actual_phase_origin',t=t,origin_sha=sha(origin),selected_fraction=gain,views=views)
        for step in range(args.steps):
            out,dc=directions(a,j,c,P,b,jb);good=[]
            for name,d0 in [('integrated-XY',None),*out]:
                for s in (1.,.5,.25,.125,.0625,.03125):
                    v=c.copy()
                    if d0 is None:v[:,:2]+=s*dc
                    else:
                        v[:,2]+=s*d0[:-1]
                        v[:,:2]+=H.plane(P,a,j,v)-dc+s*d0[-1]*dc
                    actual=[g.view(q,v) for g,q in zip(grids[:2],js)]
                    if all(o['gram']<r['gram']-2e-13 and o['K']<9.033 for o,r in zip(actual,views)):
                        good.append((max(p['gram'] for p in actual),name,s,v,actual))
            if not good:
                emit('no_shifted_update',t=t,step=step,views=views);break
            _,method,s,c,vs=min(good,key=lambda v:v[0]);views=vs+[h.view(jh,c)]
            emit('genuine_shifted_height_position',t=t,step=step,method=method,scale=s,views=views,
                 sha=sha(c),controls=c.tolist())
        fields.append(c-origin)
    records=[]
    for t in np.linspace(0.,np.pi,2*args.phases-1):
        origin=between(parents,t);c=origin+between(fields,t)
        jets,pose=read_fields(t,[h]);base=h.view(jets[0],origin);child=h.view(jets[0],c)
        emit('unfitted_phase_and_spatial_observer',t=t,parent=base,child=child,center=pose['center']);records.append((base,child))
    pi,pf=poses[ts[0]],poses[ts[-1]];dz=pi['center'][2];f=pf['center'][2]
    ai,af=[np.arctan2(p['basis'][1][2],p['basis'][1][1]) for p in (pi,pf)];delta=ai-af
    held=(.70960-pi['center'][1])*np.sin(delta)-2*.228056473465*np.sin(delta/2)**2+dz*np.cos(delta)-f
    emit('physical_nonruled_full_family_observation',parent=max(v[0]['gram'] for v in records),child=max(v[1]['gram'] for v in records),
         K=max(v[1]['K'] for v in records),far_bottom_support=held)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--phases',type=int,default=5);p.add_argument('--steps',type=int,default=3);p.add_argument('--n',type=int,default=7)
    p.add_argument('--previous',type=Path);main(p.parse_args())
