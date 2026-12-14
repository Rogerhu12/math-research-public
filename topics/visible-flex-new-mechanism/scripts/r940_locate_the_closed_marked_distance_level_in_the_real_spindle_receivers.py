"""Locate the actual distance-calibrating receiver on refined complete physical triangle meshes."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
from pygeodesic import geodesic
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import Receiver,global_axis,norm,unit,dot

rho=.204
phi=1.735

class ShortReceiver:
    def __init__(self,a,sigma):
        self.base=Receiver(a,0)
        q=self.plane=(-sigma)*(a-rho)*np.cos(phi/a)-2*(1+sigma)
        self.empty=q<=-(a-rho)+1e-11
        if self.empty:return
        be=np.linspace(0,np.pi/2,2501)
        rad,z=self.base.profile(be,-rho)
        self.rho_z=PchipInterpolator(z,rad)
        self.maxz=z[-1]
        self.beta_z=PchipInterpolator(z,be)
        psi=np.arange(3000)*2*np.pi/3000
        c=np.cos(psi);s=np.sin(psi);lo=np.zeros(len(psi));hi=np.full(len(psi),2.)
        for _ in range(36):
            v=(lo+hi)/2;y=v*c;zz=np.abs(v*s)
            inside=(zz<=self.maxz)&(np.hypot(q,y)<=self.rho_z(np.clip(zz,0,self.maxz)))
            lo=np.where(inside,v,lo);hi=np.where(inside,hi,v)
        v=(lo+hi)/2;y=v*c;z=v*s;beta=np.copysign(self.beta_z(np.abs(z)),z)
        C=np.stack([q+0*v,y,z],axis=-1)
        _,n=self.base.side(beta,np.arctan2(y,q),-rho)
        t=np.linspace(0,1,89)[None,:,None];nx=np.array([-1.,0.,0.])
        nn=unit((1-t)*n[:,None,:]+t*nx)
        self.x=(C[:,None,:]+rho*nn).reshape(-1,3)
        self.n=nn.reshape(-1,3);self.nn=cKDTree(unit(self.x))
    
    def world(self,u):
        x,n=self.base.outer(u,0.)
        if self.empty:return x
        keep=x[:,0]-rho*n[:,0]>=self.plane-1e-12
        if keep.all():return x
        uv=u[~keep];scale=(self.plane-rho)/uv[:,0]
        vv=scale[:,None]*uv;zz=np.abs(vv[:,2]);q=self.plane
        flat=(scale>=0)&(zz<=self.maxz)&(np.hypot(q,vv[:,1])<=self.rho_z(np.clip(zz,0,self.maxz)))
        if (~flat).any():
            uu=uv[~flat]
            ds,k=self.nn.query(uu,k=10)
            w=1/(ds**4+1e-24);w/=w.sum(1)[:,None]
            rr=((dot(self.n[k],self.x[k])/(self.n[k]*uu[:,None,:]).sum(-1))*w).sum(1)
            vv[~flat]=rr[:,None]*uu
        x[~keep]=vv;return x

def mesh(a,sigma,ns,nv):
    pos=np.unique(np.r_[np.linspace(0,np.pi,ns//2+1),1.70])
    ss=np.r_[-pos[::-1],pos[1:-1]]
    v=np.linspace(0,np.pi/2,nv+1)
    ns=len(ss)
    s,lat=np.meshgrid(ss,v[:-1],indexing='xy')
    obj=Receiver(a,max(sigma,0.))
    uu=global_axis(obj,s.ravel(),lat.ravel())
    uu=np.r_[uu,[[0.,0.,1.]]]
    if sigma>=0:
        X,_,_=obj.surface(uu)
    else:X=ShortReceiver(a,sigma).world(uu)
    faces=[]
    for j in range(nv-1):
        for i in range(ns):
            h=(i+1)%ns;p=j*ns+i;q=j*ns+h;r=p+ns;s=q+ns
            if ss[i]>=0:faces.extend([[p,q,s],[p,s,r]])
            else:faces.extend([[p,q,r],[q,s,r]])
    for i in range(ns):faces.append([(nv-1)*ns+i,(nv-1)*ns+(i+1)%ns,nv*ns])
    F=np.asarray(faces,dtype=np.int32)
    ip=np.argmin(abs(ss-1.70));im=np.argmin(abs(ss+1.70))
    geo=geodesic.PyGeodesicAlgorithmExact(X,F)
    length,path=geo.geodesicDistance(int(ip),int(im))
    cross=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]])
    ar=norm(cross).sum()
    vol=np.abs(dot(cross,X[F[:,0]]).sum())/3
    return dict(sigma=float(sigma),distance=float(length),area=float(ar),volume=float(vol),
        mark_chord=float(norm(X[ip]-X[im])),vertices=int(len(X)),
        crossing=path[np.argmin(abs(path[:,1]))].tolist())

def main():
    pose=int(os.environ.get('POSE','4'));a=1-.085*pose
    ns=int(os.environ.get('NS','108'));nv=ns//4
    rows=[]
    for sig in [-1,-.95,-.88,-.75,-.5,0.,.2,.4,.6,.8,1.]:
        row=mesh(a,sig,ns,nv);rows.append(row)
        print('SPINDLE_TRUE_DISTANCE_SCAN',pose,json.dumps(row),flush=True)
    choices=[(p,q) for p,q in zip(rows,rows[1:]) if (p['distance']-2.228)*(q['distance']-2.228)<=0]
    tuned=[]
    for p,q in choices:
        for k in range(9):
            m=(p['sigma']+q['sigma'])/2
            h=mesh(a,m,ns,nv)
            if (h['distance']-2.228)*(p['distance']-2.228)<=0:q=h
            else:p=h
        sig=(p['sigma']+q['sigma'])/2
        z=mesh(a,sig,2*ns,2*nv);tuned.append(z)
        print('SPINDLE_REFINED_DISTANCE',pose,json.dumps(z),flush=True)
    Path('whole-distance-level.json').write_text(json.dumps(dict(pose=pose,a=a,scan=rows,tuned=tuned),indent=2))

if __name__=='__main__':main()
