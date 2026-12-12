"""Evaluate the unique near-identity positive diagonal calibration of all three marked mirror arcs."""
import argparse,hashlib,json,os,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
import minimax as M
def rules(order,nangle):
    xr=[brentq(lambda x:M.meridian_radius(x)[0]-r,M.S.X,M.END) for r in M.S.yk[1:-1]]
    nodes=np.unique(np.r_[M.S.xk,xr,M.END]);g,w=leggauss(order)
    x=(nodes[:-1,None]+np.diff(nodes)[:,None]*(1+g)/2).ravel()
    wx=(np.diff(nodes)[:,None]*w/2).ravel()
    q=np.pi/2*(np.arange(nangle)+.5)/nangle
    return x,wx,q,np.full(nangle,np.pi/(2*nangle))
def tangents(surface,law):
    x,wx,q,wq=law
    waist=M.row_grid(surface,np.array([0.]),q)[0,:,2]
    side=M.row_grid(surface,x,np.array([0.,np.pi/2]))[:,:,1]
    rows=[(waist,wq),(side[:,0],wx),(side[:,1],wx)]
    for (v,_),axis in zip(rows,[2,1,0]):assert abs(v[:,axis]).max()<2e-12
    return rows
def measure(old,current,s):
    f=np.exp(2*s);e=np.expm1(2*s);res=[];J=[];length=[]
    for (u,w0),(v,w) in zip(old,current):
        assert np.array_equal(w,w0)
        a=np.linalg.norm(u,axis=1);vv=v*v;b=np.sqrt(vv@f)
        l0=w@a;lt=w@b
        # Stable evaluation of the log length ratio on nearly isometric physical surfaces.
        delta=np.sum((v-u)*(v+u),axis=1)+vv@e
        res.append(np.log1p(w@(delta/(a+b))/l0))
        J.append((w/b)@(vv*f[None])/lt);length.append([float(l0),float(lt)])
    return np.array(res),np.array(J),length
def coefficients(old,current):
    s=np.zeros(3);history=[]
    for i in range(5):
        r,J,l=measure(old,current,s);history.append(float(np.max(abs(r))));s-=np.linalg.solve(J,r)
    r,J,l=measure(old,current,s)
    return s,dict(log_error=float(abs(r).max()),jacobian=J.tolist(),arclengths=l,
        inverse_infty=float(np.linalg.norm(np.linalg.inv(J),np.inf)),history=history)
def compute(t):
    """Return the three physical coordinate multipliers at an arbitrary movie time."""
    assert 0.<=t<=1.
    L,curve,_,_=M.V.geometry();law=rules(10,1024)
    a=tangents(M.FullSurface(L,curve,0.),law);b=tangents(M.FullSurface(L,curve,t),law)
    return np.exp(coefficients(a,b)[0])
def meshes(k,sc,path):
    import io
    tag='fine-sphere-t-%02d-of-04.ply'%k
    arc=next(path.rglob('r2138-five-fine-material-meshes.zip'));raw=arc.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='194210528ca864f41bfd60aad4abf14589bc435fb5a18c8915766fb2ad343e41'
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        name=next(f for f in z.namelist() if f.endswith(tag));v=z.read(name)
    start=v.index(b'end_header\n')+11;head=v[:start].decode();assert 'format binary_little_endian 1.0' in head
    assert 'element vertex 18306' in head and 'element face 36608' in head
    assert all(('property double '+k in head or 'property float64 '+k in head) for k in ('x','y','z'))
    pts=np.frombuffer(v,dtype='<f8',offset=start,count=18306*3).reshape(-1,3)
    out=Path('calibrated-mirror-t-%02d-of-04.ply'%k);out.write_bytes(v[:start]+np.asarray(pts*sc,dtype='<f8').tobytes()+v[start+18306*24:])
    assert out.stat().st_size==len(v)<5_000_000
    return dict(name=out.name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),bytes=len(v))
def main():
    pa=argparse.ArgumentParser();pa.add_argument('--time',type=float);opt=pa.parse_args()
    if opt.time is not None:print(json.dumps(dict(time=opt.time,scale=compute(opt.time).tolist())));return
    part=int(os.environ['SECTION']);root=Path(os.environ['RUNNER_TEMP']);lo,hi=[0.,.25,.75,1.][part:part+2]
    clock=np.unique(np.r_[(lo+hi)/2+(hi-lo)*np.cos(np.arange(33)*np.pi/32)/2,
               [t for t in (.015225383132953851,5/256,.2730435313490123,.5,.7566990905482439) if lo<=t<=hi],lo,hi])
    L,curve,_,_=M.V.geometry();init=M.FullSurface(L,curve,0.);laws=[rules(n,q) for n,q in ((3,192),(5,384),(8,768),(11,1201))]
    old=[tangents(init,z) for z in laws];rows=[];ply=[]
    for t in clock:
        cur=M.FullSurface(L,curve,float(t));raw=[tangents(cur,z) for z in laws];levels=[]
        for i in range(3):
            s,report=coefficients(old[i],raw[i]);r,J,l=measure(old[-1],raw[-1],s)
            levels.append(dict(log_scales=s.tolist(),independent_log_error=float(abs(r).max()),**report))
        best=np.exp(s);rows.append(dict(t=float(t),levels=levels))
        k=round(4*t)
        if abs(4*t-k)<1e-14 and (part==0 or t>lo+1e-14):ply.append(meshes(k,best,root/'source-mesh'))
    f=Path('calibrated-mirrors-%d.json'%part)
    f.write_text(json.dumps(dict(clocks=clock.tolist(),rows=rows,meshes=ply),separators=(',',':'))+'\n')
    log=max(max(abs(v) for v in r['levels'][-1]['log_scales']) for r in rows)
    print('MIRROR_CALIBRATION',part,len(rows),log,max(r['levels'][-1]['independent_log_error'] for r in rows),
        max(r['levels'][-1]['inverse_infty'] for r in rows),ply,hashlib.sha256(f.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()