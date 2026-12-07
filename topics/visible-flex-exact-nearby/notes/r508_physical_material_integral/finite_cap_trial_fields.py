"""Generate dyadic, continuous Bernstein trial fields for the positive caps."""
import argparse
import hashlib
import json
from math import comb
from pathlib import Path
import numpy as np
from scipy.special import roots_jacobi
from finite_cap_response_design import PolynomialWave,CapForm,lagrange

def bernstein(x,d):
    return np.stack([comb(d,j)*x**j*(1-x)**(d-j) for j in range(d+1)],axis=-1)

def generate(data,clock,form_source,side,path,nodes,lm,orders,height=None):
    field=PolynomialWave(data,data/'metric6.json',nodes,0.)
    form=CapForm(field,clock,0);new=np.load(form_source);grid=new['grid'];old=new['knots']
    kept=new['orders'].tolist();ids=[kept.index(j) for j in orders]
    raw=new['values'][:,:,:,ids].copy()
    # Unnormalized cos(j y) are the prescribed exact trace data.
    if height is not None:
        raw[:,:,1:]*=np.sqrt(2.)
        hs=np.load(height);idx=[list(hs['orders']).index(k) for k in orders]
        near=hs['raw'][idx,0,0,:raw.shape[2]].T
    else:
        raw[:,:,0]/=np.sqrt(2.)
        near=np.zeros((raw.shape[2],len(orders)))
        for k,o in enumerate(orders):near[o,k]=1.
    grid2=np.unique(np.r_[grid[grid<1.25],.55,1.25]);U=[];F=[]
    j=np.arange(raw.shape[2]);co=np.cos(np.outer(field.y,j));si=-np.sin(np.outer(field.y,j))*j*field.jac[:,None]
    orient=2*side-1; root=field.ends[side]
    def cut(t):
        if t<=.55:return 1.,0.
        if t>=1.25:return 0.,0.
        s=(t-.55)/(.7);return 1-s**3*(10-15*s+6*s*s),-30*s*s*(1-s)**2/.7
    def at(i,t):
        d=grid[i+1]-grid[i];row,drow=lagrange(old,np.array([(t-grid[i])/d]))
        mult,dm=cut(t);snapshot=raw[i].reshape(4,-1)
        r=(row@snapshot).reshape(raw.shape[2:]);dr=(drow@snapshot/d).reshape(r.shape)
        return mult*r,mult*dr+dm*r
    def flux(i,t):
        a,ad=at(i,t);T=root+orient*t
        (v,va,vaa),(p,pa,_),_=field.field(T);w,u,_,_=form.metric(T)
        C=vaa+u*p-w*w;M=pa-u*va
        L=-C[:,None]*(co@ad)+orient*M[:,None]*(si@a)
        z=(2/nodes*np.fft.rfft(L,axis=0).real)[:lm+1];z[0]*=.5
        return z
    hu=np.linspace(0,1,9);lu=np.r_[0.,(1+roots_jacobi(4,1,1)[0])/2,1.]
    UB=bernstein(hu,8);FB=bernstein(lu,5)
    leftFlux=None
    for gi,(lo,hi) in enumerate(zip(grid2[:-1],grid2[1:])):
        i=grid.searchsorted((lo+hi)/2)-1;d=hi-lo
        h=np.stack([at(i,lo+d*x)[0] for x in hu]);f=np.stack([flux(i,lo+d*x) for x in lu])
        u=np.linalg.solve(UB,h.reshape(9,-1)).reshape(h.shape)
        u[0]=U[-1][-1] if U else 0
        if not U:u[0]=near
        u[-1]=h[-1] if hi<1.25 else 0
        if leftFlux is not None:f[0]=leftFlux
        if gi==len(grid2)-2:f[-1]=0.
        else:
            ni=grid.searchsorted((grid2[gi+1]+grid2[gi+2])/2)-1
            f[-1]=(f[-1]+flux(ni,hi))/2
        L=np.linalg.solve(FB,f.reshape(6,-1)).reshape(f.shape);L[0]=f[0];L[-1]=f[-1]
        leftFlux=L[-1].copy();U.append(u);F.append(L)
    U=np.stack(U);F=np.stack(F)
    np.savez(path, grid=grid2, u=U, flux=F, orders=orders,side=side,boundary=near)
    return dict(side=side,modes=[int(U.shape[2]-1),lm],orders=orders,cells=len(grid2)-1,turnRelative=True,
                coeffDigest=hashlib.sha256(U.astype('<f8').tobytes()+F.astype('<f8').tobytes()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('design',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',type=int,required=True)
    p.add_argument('--orders',nargs='+',type=int,default=[10,13]);p.add_argument('--angles',type=int,default=768)
    p.add_argument('--lm',type=int,default=144);p.add_argument('--height',type=Path)
    a=p.parse_args();print(json.dumps(generate(a.data,a.clock,a.design,a.side,a.out,a.angles,a.lm,a.orders,a.height)))
