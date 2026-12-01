"""Independent signed second-form check of both far elliptic boundaries in true material charts."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
p=importlib.util.spec_from_file_location('radial_family',Path(__file__).with_name('3f95_strong_waist_rich_projective_graph_family.py'))
R=importlib.util.module_from_spec(p)
p.loader.exec_module(R)

def scan(f,j,knots,angles,phases,eps):
    u=2*np.pi*(np.arange(angles)+.367)/angles
    minimum=np.inf
    count=bad=0
    worst=None
    for x in np.array_split(knots,max(1,int(np.ceil(len(knots)/12)))):
        g,_,K=f.original.geometry(j,x,u)
        inv=np.linalg.inv(np.linalg.cholesky(g))
        positive=K>eps
        if not positive.any():continue
        for h in np.linspace(0,np.pi/3,phases):
            y=f.six(j,x,u,h)
            n=np.cross(y[1],y[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
            a,b,d=[R.dot(n,y[i]) for i in (3,4,5)]
            Q=np.stack((np.stack((a,b),-1),np.stack((b,d),-1)),-2)
            eig=np.linalg.eigvalsh(inv@Q@np.swapaxes(inv,-1,-2))
            low=np.where(positive,eig[...,0],np.inf)
            i,k=np.unravel_index(low.argmin(),low.shape)
            if low[i,k]<minimum:
                minimum=float(low[i,k])
                worst=[float(x[i]),float(u[k]),float(h),float(K[i,k])]
            count+=int(positive.sum());bad+=int((low<=0).sum())
    return dict(chart=j,tested=count,failed=bad,min_signed=minimum,worst=worst)

def fd(f):
    errors=np.zeros(5)
    for j in (0,5):
        for v in (.12,.815343,.83,.855,.88):
            x=(1-v if j==0 else v);u=.213;h=.373;k=2e-6
            def y(t,a):return f.six(j,np.array([t]),np.array([a]),h)[:,0,0]
            y0=y(x,u);dx=(y(x+k,u)-y(x-k,u))/(2*k);du=(y(x,u+k)-y(x,u-k))/(2*k)
            discrepancies=[dx[0]-y0[1],du[0]-y0[2],dx[1]-y0[3],(du[1]+dx[2])/2-y0[4],du[2]-y0[5]]
            errors=np.maximum(errors,np.linalg.norm(discrepancies,axis=-1))
    return errors.tolist()

def main():
    a=argparse.ArgumentParser()
    for name in ('position','reference','overlay','height','ray'):a.add_argument(name,type=Path)
    a.add_argument('--far',nargs=3,type=int,default=[281,97,7]);a.add_argument('--full',nargs=3,type=int)
    a.add_argument('--gram',nargs=3,type=int)
    o=a.parse_args()
    f=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    print(json.dumps(dict(physical=f.physical,fd=fd(f))),flush=True)
    nr,nu,nh=o.far
    v=np.unique(np.r_[np.linspace(.73,.87,nr+1),.815344,.8155,.81525,.81528,.81548,.815516,.815518,.815519])
    for j,x in ((0,1-v),(5,v)):
        print(json.dumps(scan(f,j,x,nu,nh,0.)),flush=True)
    if o.full:
        sp=importlib.util.spec_from_file_location('full_signs',Path(__file__).with_name('3f95_strong_waist_rich_complete_cauchy_second_form.py'))
        M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
        print(json.dumps(dict(six_charts=M.observe(f,*o.full))),flush=True)
    if o.gram:print(json.dumps(dict(complete=R.C.observe(f,*o.gram))),flush=True)

if __name__=='__main__':main()
