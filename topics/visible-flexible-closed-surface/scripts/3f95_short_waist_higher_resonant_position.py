"""A fivefold or sixfold thick waist with a new resonant shooting root and actual Cartesian motion."""
import argparse
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree


def module(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m


L=module('3f95_short_waist_low_band_positions')
N=L.N
H=module('3f95_short_waist_held_positions')
J=N.A.J


class Model:
    def __init__(self,n):
        self.n=n;self.K=n*n-1;self.width=.045;self.flat=.12;self.rf=1.12;self.ri=1.02
        self.eps={5:.00009,6:.0000155}[n]
        self.h=1.25*H.F(1.,self.width)[0]
        # Original interval() reads the equation's n^2-1 from its module, prior to integration.
        H.K=self.K
        lo,hi=((-0.261,-.258) if n==5 else (-.234,-.231))
        b=brentq(lambda x:H.interval(x,1,self.rf,self.width),lo,hi,xtol=1e-14)
        self.bs=[b,.2]
        self.sol=H.interval(b,1,self.rf,self.width,True);self.pout=self.rf**4
        self.sheet=BPoly.from_derivatives([self.ri,self.rf],[[0,0,0],[self.pout*self.rf/n,n*self.pout,n*self.K*.8*self.pout/self.rf]])

    def profile(self,j,t):
        t=np.asarray(t,float);n=self.n;K=self.K
        if j in (1,4):
            r=self.rf-self.flat*t if j==1 else 1+self.flat*t
            zz=0*t+self.h;rt=0*t+(-self.flat if j==1 else self.flat)
            rtt=zt=ztt=B=Bt=Btt=0*t
            C,Ct,Ctt=[np.where(r>=self.ri,self.sheet(r,i)*rt**i,0.) for i in range(3)]
        else:
            v=t if j in (2,5) else 1-t
            orient=1 if j in (2,5) else -1
            outer=j in (5,0)
            r,rv,rtt,f,fp,fpp=H.terms(v,self.bs[int(not outer)],1 if outer else -1,self.rf if outer else 1.,self.width)
            rt=orient*rv;zz=self.h-1.25*f;zt=-1.25*orient*fp;ztt=-1.25*fpp
            B=Bt=Btt=C=Ct=Ctt=v*0
            if outer:
                p,q=self.pout*self.sol.sol(v)
                ratio=np.divide(f,fp,out=np.zeros_like(v),where=abs(fp)>0)
                af=np.divide(f*fpp,fp**2,out=np.full_like(v,.8),where=abs(fp)>0)
                pv=K*(af*rv-ratio*rtt)*q/r
                B=-1.25*f*q;Bt=-1.25*orient*fp*p;Btt=-1.25*(fpp*p+fp*pv)
                C=(r*p+K*rv*ratio*q)/n;Ct=n*orient*rv*p;Ctt=n*(rtt*p+rv*pv)
        if j>=3:zz,zt,ztt,C,Ct,Ctt=[-aa for aa in (zz,zt,ztt,C,Ct,Ctt)]
        return r,rt,rtt,zz,zt,ztt,B,Bt,Btt,C,Ct,Ctt

    def jets(self,j,t,u):
        r,rt,rtt,z,zt,ztt,B,Bt,Btt,C,Ct,Ctt=self.profile(j,t)
        n=self.n;K=self.K;ep=self.eps;co=np.cos(n*u);si=np.sin(n*u)
        er=np.stack([np.cos(u),np.sin(u),0*u],axis=1);et=np.stack([-np.sin(u),np.cos(u),0*u],axis=1)
        ez=np.array([0.,0.,1.])
        def xyz(a,b,c):
            return a[...,None]*er+b[...,None]*et+c[...,None]*ez
        def base(k):
            rr=[r,rt,rtt][k][:,None];bb=ep*[B,Bt,Btt][k][:,None];cc=ep*[C,Ct,Ctt][k][:,None];zz=[z,zt,ztt][k][:,None]
            return xyz(rr-n*bb*co,bb*si,zz+cc*co)
        def ang(k):
            rr=[r,rt][k][:,None];bb=ep*[B,Bt][k][:,None];cc=ep*[C,Ct][k][:,None]
            return xyz(K*bb*si,rr,-n*cc*si)
        return (base(0),base(1),ang(0),base(2),ang(1),
                xyz(n*K*ep*B[:,None]*co-r[:,None],K*ep*B[:,None]*si,-n*n*ep*C[:,None]*co))

    def static(self,j,t,u):
        # The original four different stationary pointwise Holder orders.
        p=self.jets(j,t,u)[0]
        if j in (1,4):
            for where,a,k in [(1,0.,1),(1,2*np.pi/3,2),(1,4*np.pi/3,3),(4,0.,4)]:
                if where!=j:continue
                rr=((p[:,:,0]-1.01*np.cos(a))**2+(p[:,:,1]-1.01*np.sin(a))**2)/.003**2
                p[:,:,2]+=1e-7*rr**(1+k/12)*np.maximum(0,1-rr)**6
        return p


class Space(N.A.Space):
    def factors(self,j,t):
        if j in (2,3):return [csr_matrix((len(t),self.nr)) for _ in range(3)]
        ac=self.arc;w=self.m.flat
        if j==5:x=ac.length(j,t)-ac.edges[5]+self.core
        if j==0:x=ac.length(j,t)+self.L/2
        if j==4:x=w*t-(self.m.ri-1)
        if j==1:x=self.L-self.core+w*t
        _,rv,ra,_,zv,za,*_=self.m.profile(j,t)
        sp=np.hypot(rv,zv);spp=(rv*ra+zv*za)/sp;active=(x>=0)&(x<=self.L)
        t0=np.clip(x/self.L,0,1)
        r=self.bs(t0);s=self.bs(t0,1)/self.L;a=self.bs(t0,2)/self.L**2
        return [csr_matrix(np.where(active[:,None],k,0.)) for k in (r,sp[:,None]*s,sp[:,None]**2*a+spp[:,None]*s)]


class Grid(N.A.Grid):
    def __init__(self,S,ns,nu,off):
        self.S=S;self.B=[];self.init=[];self.labels=[];self.block=[];self.u=2*np.pi*(np.arange(nu)+off)/nu
        ub=[csr_matrix(J.fs(self.u,S.ks,i)) for i in range(3)]
        for j in (5,0,1,4):
            if j in (1,4):
                frac=S.core/S.m.flat;nj=max(6,ns//4);x=(np.arange(nj)+off)*frac/nj;t=x if j==1 else 1-x
            else:t=(np.arange(ns)+off)/ns
            self.init.append(S.m.jets(j,t,self.u))
            rr=S.factors(j,t)
            self.B.append([(rr[a],ub[b]) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
            l,v=np.meshgrid(t,self.u,indexing='ij')
            self.labels.extend(zip(np.full(l.size,j),l.ravel(),v.ravel()))
            self.block.append((j,t))
        self.init=[np.concatenate([q.reshape(-1,3) for q in group]) for group in zip(*self.init,strict=True)]
        self.B=[N.A.tensor.Maps(group) for group in zip(*self.B,strict=True)]
        self.l=np.ones(len(self.labels));self.m=np.ones(len(self.labels));self.b=np.zeros(len(self.labels))

    def compare(self,c):
        p=self.init[0]+self.B[0]@c;m=self.S.m
        h=np.pi/m.n;rot=np.array([[np.cos(h),np.sin(h),0.],[-np.sin(h),np.cos(h),0.],[0.,0.,1.]])
        u=2*np.pi*np.arange(127)/127
        static=[m.static(j,np.arange(31)/30,u).reshape(-1,3) for j in (2,3)]
        near=(m.ri-1)/m.flat;tt=np.linspace(0,near,15)
        static.extend([m.static(4,tt,u).reshape(-1,3),m.static(1,1-tt,u).reshape(-1,3)])
        q=np.concatenate([p@rot,*static]);x=np.concatenate([p,*static])
        # One fixed actual point and all sampled endpoint charts. This is only an observer.
        z=self.S.bs(.5)@c.reshape(self.S.nr,-1);cor=J.fs(np.array([0.]),self.S.ks,0)@z.reshape(self.S.nu,3)
        witness=m.jets(5,np.array([1.]),np.array([0.]))[0].reshape(3)+cor.reshape(3)
        diameter=2*float(np.max(np.linalg.norm(x,axis=1)))
        V,U=[v+a@c for v,a in zip(self.init[1:3],self.B[1:3])]
        n=np.cross(U,V);n/=np.linalg.norm(n,axis=1)[:,None]
        rho=np.linalg.norm(p[:,:2],axis=1)
        w=p.copy();w[:,:2]*=(1-.8625/rho)[:,None]
        rr=.1005*diameter
        cross=p[:,0]*n[:,1]-p[:,1]*n[:,0]
        return dict(held_sample=float(cKDTree(q).query(witness)[0]),D_sample=diameter,
                    W=float(np.min(np.sum(n*w,axis=1))),offset=float(np.max(.8625*cross**2/(rho-rr)**3)),r_trial=rr)


class Basis(L.Directions):
    def __init__(self,S):
        self.S=S;n=S.m.n;self.desc=[(0,'z')]
        for k in S.ks:
            if k%n==0:self.desc.append((k,'z'))
            if k%n==1:self.desc.append((k,'+'))
            if k%n==n-1:self.desc.append((k,'-'))
        self.n=len(self.desc);self.constraint=np.zeros(self.n*S.nr)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('out',type=Path);p.add_argument('--warm',type=Path);p.add_argument('--reference',type=Path)
    for k,default in [('order',5),('spans',32),('degree',36),('rad',49),('angles',140),('steps',14)]:p.add_argument('--'+k,type=int,default=default)
    o=p.parse_args();m=Model(o.order);s=N.Eq.space(SimpleNamespace(Space=Space,J=J),m,o.spans,np.arange(1,o.degree+1),3)
    B=Basis(s);c=N.Eq.load(o.warm,s) if o.warm else np.zeros((s.nr*s.nu,3))
    ref=N.Eq.load(o.reference,s) if o.reference else None
    gs=[Grid(s,o.rad+i,o.angles+j,q) for i,j,q in ((0,0,.23),(8,12,.79),(14,24,.018),(5,18,0.))]
    if o.angles<=2*o.degree:raise ValueError('invalid angular mean')
    def observe(y):
        for g in gs:N.D.install(g,y if ref is None else ref)
        return [g.evaluate(y,True) for g in gs]
    initial=[z[0] for z in observe(c)];hist=[];parent=L.sha(c)
    o.out.mkdir(parents=True,exist_ok=True)
    def save():
        np.savez(o.out/'field.npz',c=c,spans=s.spans,ks=s.ks,eps=m.eps,roots=m.bs,equator_multiplicity=3,order=m.n)
        (o.out/'actual.json').write_text(json.dumps(dict(order=m.n,reference=L.sha(np.load(o.reference)['c']) if ref is not None else 'dynamic-angular-mean',
           parent=parent,selected=L.sha(c),initial=initial,final=[z[0] for z in observe(c)],images=gs[1].compare(c),history=hist),default=float))
    save()
    for i in range(o.steps):
        ob=observe(c);old=[z[0]['peak'] for z in ob];winner=None
        for wt in (8.,75.,0.):
            g=gs[i%3];H,grad,_=B.linear(g,c,ref,wt)
            for mu in (8e-7,3e-5,.0007,.012,1e-8):
                dx=L.direction(B,H,grad,mu)
                for a in (1.,.64,.34,.16,.075,.033,.014,.006):
                    y=c+a*dx
                    vv=[q[0] for q in observe(y)];mx=max(z['peak'] for z in vv)
                    if winner is not None and mx>=winner[0]:continue
                    if max(q['K'] for q in vv)>2.69 or not all(q['peak']<z for q,z in zip(vv,old)):continue
                    im=gs[1].compare(y)
                    if im['held_sample']<=.0508*im['D_sample'] or im['r_trial']>=.385 or im['W']<=im['r_trial']+.001 or im['offset']>=1.95:continue
                    if max(q['K'] for q in vv)*im['r_trial']>=.995:continue
                    winner=(mx,y,dict(rows=vv,step=a,damp=mu,weight=wt,images=im))
            if winner is not None:break
        if winner is None:print('no common position move',i,old,flush=True);break
        _,c,row=winner;hist.append(row);save();print('accepted physical waist',m.n,i+1,L.sha(c),winner[0],row['images'],flush=True)


if __name__=='__main__':main()
