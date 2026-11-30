"""Verify the global coordinate diffeomorphism and evaluate actual tangents at fixed material nodes."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def module(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

M=module('3f95_short_waist_rolled_equatorial_chart');D=M.D
sha=lambda a:hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()

def bound(chart,coeff):
    knots=list(map(Q,chart.knots))
    upper=Q(0);freq=[0,*map(int,chart.k),*map(int,chart.k)]
    for panel in coeff:
        net=np.pad(panel,((3,3),(0,0),(0,0)))
        for w in range(2):
            rows=[list(map(Q,row)) for row in net[:,:,w]]
            du=max(sum(k*abs(z) for k,z in zip(freq,row)) for row in rows)
            dt=max(5*sum(abs(y-x) for x,y in zip(a,b))/((1-Q(chart.cut))*(knots[i+6]-knots[i+1])) for i,(a,b) in enumerate(zip(rows,rows[1:])))
            upper=max(upper,dt+du)
    assert upper<1
    return upper

def paired_map(chart,j,z,t,u,h):
    r,a=chart.basis(j,t,u,h)
    def evaluate(R,A):
        return np.column_stack([np.sum((R@v)*A,axis=1) for v in z.transpose(2,0,1)])
    return evaluate(r[0],a[0]),evaluate(r[1],a[0]),evaluate(r[0],a[1])

def physical(s,c,j,t,u,h):
    rr,zz,a,b,k=D.X.C.coefs(s.m,j,t)
    # Throughout this chart the native r>=1.44, beyond the compact
    # shoulder-to-wall Hermite displacement.
    raw=s.ref._data(j,t)[0];assert np.all(raw>s.m.outside)
    ur=u-h;co,si=np.cos(u),np.sin(u);ch,sh=np.cos(3*ur),np.sin(3*ur)
    world=lambda r,v,z:np.column_stack((r*co-v*si,r*si+v*co,z))
    V=world(rr[1]+a[1]*ch,b[1]*sh,zz[1]+k[1]*ch)
    U=world((-3*a[0]-b[0])*sh,rr[0]+(a[0]+3*b[0])*ch,-3*k[0]*sh)
    R=s.factors(j,t);rot=np.array([[np.cos(h),np.sin(h),0],[-np.sin(h),np.cos(h),0],[0,0,1.]])
    for dest,d,e in ((V,1,0),(U,0,1)):
        rad=(R[d]@c.reshape(s.nr,-1)).reshape(len(t),s.nu,3)
        dest+=np.einsum('nmc,nm->nc',rad,D.X.A.J.fs(ur,s.ks,e))@rot
    return V,U

def check(grid,s,c,chart,z,h):
    parent=0.;child=0.;inverse_error=0.;native_error=0.;count=0
    for panel,B in enumerate(grid.blocks):
        T,U=np.meshgrid(B.t,B.u,indexing='ij');T=T.ravel();U=U.ravel()
        for off in range(0,len(T),256):
            goal_t,goal_u=T[off:off+256],U[off:off+256]
            t,u=goal_t.copy(),goal_u.copy()
            for _ in range(16):
                disp=paired_map(chart,B.j,z[panel],t,u,h)[0];t,u=goal_t-disp[:,0],goal_u-disp[:,1]
            disp,dt,du=paired_map(chart,B.j,z[panel],t,u,h)
            inverse_error=max(inverse_error,np.max(abs(t+disp[:,0]-goal_t)),np.max(abs(u+disp[:,1]-goal_u)))
            e,g,_,_=M.reference(s.ref,B.j,goal_t)
            def error(v,w):
                return M.peak(np.column_stack((M.dot(v,v)/e-1,np.sqrt(2/(e*g))*M.dot(v,w),M.dot(w,w)/g-1))).max()
            V,U0=physical(s,c,B.j,goal_t,goal_u,h)
            native_error=max(native_error,np.max(abs(M.dot(V,V)-B.e.ravel()[off:off+len(e)])),np.max(abs(M.dot(V,U0)-B.f.ravel()[off:off+len(e)])),np.max(abs(M.dot(U0,U0)-B.g.ravel()[off:off+len(e)])))
            parent=max(parent,error(V,U0))
            V,U0=physical(s,c,B.j,t,u,h)
            a,b=1+dt[:,0],du[:,0];q,d=dt[:,1],1+du[:,1];det=(a*d-b*q)[:,None]
            newv=(d[:,None]*V-q[:,None]*U0)/det
            newu=(a[:,None]*U0-b[:,None]*V)/det
            child=max(child,error(newv,newu));count+=len(e)
    assert inverse_error<3e-13 and native_error<8e-12,(inverse_error,native_error)
    return dict(parent=max(grid.fixed,parent),child=max(grid.fixed,child),fixed=grid.fixed,active_points=count,inverse_residual=inverse_error,paired_tangent_gram_error=native_error)

def main(o):
    with np.load(o.field,allow_pickle=False) as f:
        s=D.Bands(D.module('3f95_strong_waist_complete_rolled_shoulder').Outer(o.seed),int(f['spans']),len(f['ks']));c=f['c'];assert str(f['target'])==D.TARGET
    with np.load(o.chart,allow_pickle=False) as f:
        z=f['map'];assert str(f['field'])==sha(c) and str(f['target'])==D.TARGET
        chart=M.Chart(z.shape[1]+1,(z.shape[2]-1)//2,float(f['cut']))
    lip=bound(chart,z)
    out=[]
    for n,nu,off,h in ((o.rad,o.angles,.587,.271),(o.rad+17,o.angles+27,.422,.914),(o.rad+25,o.angles+32,.679,.503)):
        h*=np.pi/3;grid=M.Mesh(s,c,chart,n,nu,off,h)
        out.append(check(grid,s,c,chart,z,h));print('matched',out[-1],flush=True)
    print(json.dumps(dict(field=sha(c),chart=sha(z),archive=hashlib.sha256(o.chart.read_bytes()).hexdigest(),upper_lipschitz=str(lip),matched=out)))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','chart'):p.add_argument(name,type=Path)
    p.add_argument('--rad',type=int,default=66);p.add_argument('--angles',type=int,default=119)
    main(p.parse_args())
