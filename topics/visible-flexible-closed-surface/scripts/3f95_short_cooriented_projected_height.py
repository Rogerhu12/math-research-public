"""Differentiate the clamped plane reconstruction with respect to every scalar height control."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('height_reconstruction',HERE/'3f95_short_cooriented_darboux_positions.py')
D=importlib.util.module_from_spec(sp);sp.loader.exec_module(D)


class Floating(D.Space):
    """One partition-of-unity lift allows a genuine rigid translation on the entire held side."""
    def __init__(self,n):
        super().__init__(n)
        nx,ny=len(self.xk)-6,len(self.yk)-6
        inside=((self.xk[:nx]<.111)&(self.xk[6:]>-.111))[:,None]&((self.yk[:ny]<.00505)&(self.yk[6:]>.00465))[None,:]
        ok=np.zeros((nx,ny),bool);ok[3:-3,3:-3]=True
        self.held=np.where((inside&ok).ravel())[0]

    def matrices(self,x,y):
        ix=[D.basis(self.xk,x,k) for k in range(3)];iy=[D.basis(self.yk,y,k) for k in range(3)]
        mats=[]
        for a,b in D.KEYS:
            all_b=sparse.kron(ix[a],iy[b],format='csr')
            rigid=sparse.csr_matrix(np.asarray(all_b[:,self.held].sum(axis=1)))
            mats.append(sparse.hstack([all_b[:,self.ids],rigid],format='csr'))
        return mats


class Project:
    def __init__(self,m):
        self.b,self.dx,self.dy=m[:3]
        self.A=sparse.vstack([self.dx,self.dy],format='csr')
        col=np.sqrt(np.asarray(self.A.power(2).sum(axis=0)).ravel())
        self.scale=1/np.maximum(col,col.max()*1e-14)
        self.M=(self.A@sparse.diags(self.scale)).tocsc()
        self.L=splu((self.M.T@self.M+1e-10*sparse.eye(self.M.shape[1],format='csc')).tocsc())

    def solve(self,x,y):
        ans=self.L.solve(np.asarray(self.M.T@np.concatenate((x,y),axis=0)))
        return self.scale*ans if ans.ndim==1 else self.scale[:,None]*ans


def frame(g,z):
    # z has shape (6, number of physical sites, number of perturbations).
    _,zx,zy,zxx,zxy,zyy=z
    e,f,gg=g.e[:,None],g.f[:,None],g.g[:,None]
    av,au=g.lower[0,:,:,None];bv,bu=g.lower[1,:,:,None]
    r=np.sqrt(e-zx*zx);u=(f-zx*zy)/r;v=np.sqrt(gg-zy*zy-u*u)
    rx=(av-zx*zxx)/r;ry=(bv-zx*zxy)/r
    ux=(au+bv-zxx*zy-zx*zxy-rx*u)/r
    vx=(bu-zy*zxy-u*ux)/v
    tx=(ux-ry)/v;ty=(vx+u*tx)/r
    return r,u,v,tx,ty


def plane(J,grid,j,c,derivative=False):
    p=grid.position(j,c);z=p[:,:,2,None];m=grid.m
    r,u,v,tx,ty=[v[:,0] for v in frame(grid.g,z)]
    old=p[1,:,:2];R=D.dot(old,old)
    def ang(q):return (old[:,0]*q[:,1]-old[:,1]*q[:,0])/R
    theta=np.arctan2(old[:,1],old[:,0])+m[0]@J.solve(tx-ang(p[3]),ty-ang(p[4]))
    t=np.column_stack((np.cos(theta),np.sin(theta)));rot=np.column_stack((-t[:,1],t[:,0]))
    dc=J.solve(r[:,None]*t-p[1,:,:2],u[:,None]*t+v[:,None]*rot-p[2,:,:2])
    if not derivative:return dc
    n=grid.n
    coeff=np.empty((2,n,n))
    for i in range(0,n,12):
        k=slice(i,min(i+12,n))
        dz=np.stack([a[:,k].toarray() for a in m])
        dr,du,dv,ax,ay=[np.imag(zv)/1e-20 for zv in frame(grid.g,z+1e-20j*dz)]
        dtheta=m[0]@J.solve(ax,ay)
        for u0 in range(2):
            x=dr*t[:,u0,None]+(r*rot[:,u0])[:,None]*dtheta
            y=du*t[:,u0,None]+dv*rot[:,u0,None]+(u*rot[:,u0]-v*t[:,u0])[:,None]*dtheta
            coeff[u0,:,k]=J.solve(x,y)
    return dc,coeff


def normstep(M,rhs):
    scale=1/np.sqrt(np.maximum(np.diag(M),np.max(np.diag(M))*1e-25))
    return scale*np.linalg.solve(M*scale[:,None]*scale[None,:]+1e-6*np.eye(len(scale)),rhs*scale)


def candidates(grid,j,c,J,return_system=False):
    m=grid.m;g=grid.g;p=grid.position(j,c);_,V,U=p[:3]
    # The plane solve is differentiated about the same old in-plane tangent at
    # every height, so its value and its derivative form one fixed proposal map.
    dc,W=plane(J,grid,j,c,True);n=grid.n
    ca=np.column_stack((W[0],dc[:,0]));cb=np.column_stack((W[1],dc[:,1]))
    cz=np.column_stack((np.eye(n),np.zeros(n)))
    e,f,G=D.dot(V,V),D.dot(V,U),D.dot(U,U);k=g.f/g.e;d=g.g-k*g.f
    de,df,dg=e-g.e,f-g.f,G-g.g
    h=de/g.e;b=(df-k*de)/np.sqrt(g.e*d);z=(dg-2*k*df+k*k*de)/d
    err=(abs(h+z)+np.hypot(h-z,2*b))*.5
    # All physical grid locations participate. Upweight near-extremal locations
    # without suppressing either sign or dropping the mixed Gram component.
    weight=.1+4*(err/max(err.max(),1e-14))**5
    mat=np.zeros((n+1,n+1));rhs=np.zeros(n+1)
    for i in range(0,len(e),384):
        ids=slice(i,i+384);dx=m[1][ids];dy=m[2][ids]
        xr=[dx@q for q in (ca,cb,cz)];yr=[dy@q for q in (ca,cb,cz)]
        def pair(A,B):return sum(A[ids,l,None]*B[l] for l in range(3))
        H=2*pair(V,xr);Q=pair(U,xr)+pair(V,yr);Z=2*pair(U,yr)
        HH=H/g.e[ids,None];QQ=(Q-k[ids,None]*H)/np.sqrt(g.e[ids]*d[ids])[:,None]
        ZZ=(Z-2*k[ids,None]*Q+k[ids,None]**2*H)/d[ids,None]
        for E,res,factor in [(HH,h,1),(QQ,b,2),(ZZ,z,1)]:
            A=E*weight[ids,None];mat+=factor*(A.T@A)
            rhs-=factor*A.T@(res[ids]*weight[ids])
    # Add the true Darboux Jacobian as a regularized second-order residual.
    ma,(a,b,cg,up)=D.darboux(g,p[:,:,2].T);q=np.array([cg,-2*b,a])
    grad=2*g.kdet*up-np.einsum('kn,kin->in',q,g.gamma)
    mah=D.combine(m[1:],list(grad)+list(q))
    Gma=(mah.T@mah).toarray();rma=np.asarray(mah.T@ma).ravel()
    curvature=(m[3].T@m[3]+.5*(m[4].T@m[4])+m[5].T@m[5]).toarray()
    if return_system:
        return mat,rhs,Gma,rma,curvature,dc,W
    out=[]
    for gain,reg in [(0.,2e-5),(2e-5,2e-5),(8e-5,6e-5)]:
        A=mat.copy();rr=rhs.copy();A[:-1,:-1]+=gain**2*Gma+reg**2*curvature;rr[:-1]-=gain**2*rma
        co=normstep(A,rr)
        out.append((gain,reg,co,dc,W))
    return out


def main(n,steps):
    s=D.SEED.build();space=Floating(n);train,hold=[D.Grid(s,space,i) for i in (False,True)]
    J=Project(train.m);times=np.linspace(0.,np.pi,5)
    # The additional last column is exactly one on the entire open gripper
    # rectangle, and its derivatives through order two vanish there.
    hm=space.matrices(np.array([-.107,0.,.107]),np.array([.0047,.00485,.005]))
    ok=max(abs(hm[0][:,-1].toarray()-1).max(),*(abs(m[:,-1].toarray()).max() for m in hm[1:]))
    if ok>1e-7:raise ArithmeticError(('held partition',ok))
    out=[];endpose={}
    def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
    emit('Darboux_reduced_space',height=train.n,held_partition_fixture=ok)
    for t in times:
        j=D.parent(train.x,train.y,t);jh=D.parent(hold.x,hold.y,t)
        c=np.zeros((train.n,3));old=train.view(j,c);h0=hold.view(jh,c)
        for step in range(steps):
            directions=candidates(train,j,c,J);tries=[]
            if t==0. and step==0:
                test=np.sin(np.arange(train.n)*1.73)*.01
                ep=1e-7
                plus=c.copy();minus=c.copy();plus[:,2]+=ep*test;minus[:,2]-=ep*test
                diff=(plane(J,train,j,plus)-plane(J,train,j,minus))/(2*ep)
                expected=np.column_stack([v@test for v in directions[0][4]])
                signal=float(abs(expected).max());err=float(abs(diff-expected).max())
                emit('Darboux_true_plane_Jacobian',signal=signal,error=err)
                if err>max(5e-7,signal*3e-4):raise ArithmeticError(('plane map derivative',err,signal))
            for gain,reg,d,dc,W in directions:
                for a in (1.,.5,.25,.125,.0625,.03125):
                    v=c.copy();v[:,2]+=a*d[:-1]
                    nonlinear=plane(J,train,j,v)
                    v[:,:2]+=nonlinear-dc+a*d[-1]*dc
                    st=train.view(j,v)
                    tries.append((st['gram'],v,st,[gain,reg,a,float(d[-1])]))
            good=[u for u in tries if u[0]<old['gram']-2e-13 and u[2]['K']<9.033 and np.linalg.norm(u[1][-1])<.00032]
            best=min(tries,key=lambda row:row[0])
            emit('Darboux_reduced_proposals',t=t,iteration=step,best=best[2],scaled=best[3],qualified=len(good))
            if not good:break
            _,c,now,settings=min(good,key=lambda row:row[0]);ind=hold.view(jh,c)
            emit('Darboux_reduced_accept',t=t,iteration=step,parent_train=old,actual_train=now,original_holdout=h0,actual_holdout=ind,
                 step_parameters=settings,maximum_height_control=float(abs(c[:,2]).max()),translation=c[-1].tolist(),
                 sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),controls=c.tolist())
            old=now
        out.append(c.copy())
        if t in (0.,np.pi):
            center=D.parent(np.array([0.]),np.array([s.H_CENTER]),t)
            P=center[0,0]+c[-1];U=center[2,0];endpose[t]=[P[1],P[2],np.arctan2(U[2],U[1])]
    yi,zi,ai=endpose[0.];yf,zf,af=endpose[np.pi];a=ai-af
    h=(.70960-yi)*np.sin(a)-2*.228056473465*np.sin(a/2)**2+zi*np.cos(a)-zf
    emit('actual_floating_gripper',ends=list(endpose.values()),held=h)
    peak=[0.,0.];ks=0.
    for t in np.linspace(0,np.pi,17):
        i=min(np.searchsorted(times,t,side='right')-1,len(times)-2);z=(t-times[i])/(times[i+1]-times[i])
        v=z**3*(10-15*z+6*z*z);c=(1-v)*out[i]+v*out[i+1];jh=D.parent(hold.x,hold.y,t)
        a,b=hold.view(jh,np.zeros_like(c)),hold.view(jh,c)
        peak=[max(peak[0],a['gram']),max(peak[1],b['gram'])];ks=max(ks,b['K'])
        emit('actual_floating_time_interpolant',t=t,parent=a,child=b)
    emit('all_observed_floating_positions',peaks=peak,K=ks,held=h)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=7);p.add_argument('--steps',type=int,default=2)
    a=p.parse_args();main(a.n,a.steps)
