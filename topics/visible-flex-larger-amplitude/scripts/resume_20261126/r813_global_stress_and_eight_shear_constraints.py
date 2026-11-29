#!/usr/bin/env python3
"""Periodic material weak equilibrium, two true cap tractions and eight independent crossing moments."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
import r813_signed_band_metric_and_material_frames as geo
from r808_balanced_two_caps_and_whole_graph import material

def derivatives(F):
    p,q=F[...,1,:],F[...,2,:];ss,sw,ww=F[...,3,:],F[...,4,:],F[...,5,:]
    g=np.stack((geo.dot(p,p),geo.dot(p,q),geo.dot(q,q)),axis=-1)
    ds=np.stack((2*geo.dot(p,ss),geo.dot(q,ss)+geo.dot(p,sw),2*geo.dot(q,sw)),axis=-1)
    dw=np.stack((2*geo.dot(p,sw),geo.dot(q,sw)+geo.dot(p,ww),2*geo.dot(q,ww)),axis=-1)
    return g,(ds,dw)

def strain(k,N,p,q,g,dg,a,b,c):
    x,y=(g[...,0],g[...,1]) if k==0 else (g[...,1],g[...,2])
    h=N[...,None]*dg[k]/2+np.stack((p*x,(q*x+p*y)/2,q*y),axis=-1)
    v=geo.ortho(h,a,b,c);v[...,1]*=np.sqrt(2);return v

class Band:
    def __init__(self,o,ns,nw,pre):
        self.o=o;self.pre=pre;sn,wn,self.edges=geo.axes(o,ns,nw);self.sn=sn;self.wn=wn
        xs,sw,si,st,sh=geo.quad_axis(sn,geo.cap_clock_rays(o,pre));yw,ww,wi,wt,wh=geo.quad_axis(wn,geo.radial_breaks())
        self.x,self.y=xs,yw;self.sw=sw;self.si=si;self.st=st
        S,W=np.meshgrid(xs,yw,indexing='ij');self.S=S;self.W=W
        F=geo.full_jets(S,W,o,pre);a,b,c,U=geo.frame(F);g,dg=derivatives(F);self.I0=geo.second(F)
        self.sd=np.sqrt(sw[:,None]*ww[None,:]*a*c)
        self.sig0=geo.stress(self.I0);self.K=self.I0[...,0]*self.I0[...,2]-self.I0[...,1]**2
        nsv,nwv=len(sn)-1,len(wn);self.nv=nsv*nwv
        cols=np.arange(3*S.size).reshape(S.shape+(3,));rr=[];cc=[];val=[]
        for i in (0,1):
            for j in (0,1):
                p=st if i else 1-st;q=wt if j else 1-wt
                N=p[:,None]*q;Ns=((2*i-1)/sh)[:,None]*q;Nw=p[:,None]*((2*j-1)/wh)
                addr=((si[:,None]+i)%nsv)*nwv+wi[None,:]+j
                for k in (0,1):
                    E=strain(k,N,Ns,Nw,g,dg,a,b,c)*self.sd[...,None]
                    rr.append(np.broadcast_to((2*addr+k)[...,None],E.shape).ravel());cc.append(cols.ravel());val.append(E.ravel())
        B=coo_matrix((np.concatenate(val),(np.concatenate(rr),np.concatenate(cc))),shape=(2*self.nv,cols.size)).tocsr()
        self.B=B;self.solve=splu((B@B.T).tocsc())
        D=[]
        for lo,hi in self.edges:
            inside=((S>=lo)&(S<=hi))
            for weight,weightprime in geo.weights(W):
                G=g[...,2];N=-weight/np.sqrt(G);Ns=.5*weight*dg[0][...,2]/G**1.5
                Nw=-weightprime/np.sqrt(G)+.5*weight*dg[1][...,2]/G**1.5
                D.append((inside[...,None]*self.sd[...,None]*strain(1,N,Ns,Nw,g,dg,a,b,c)).ravel())
        self.D=np.stack(D);self.DP=self.project(self.D.T);H=self.D@self.DP
        self.singular=np.linalg.svd(H,compute_uv=False);self.M=self.DP@np.linalg.inv(H)
        self.zero=geo.guide_at(0.,o,pre);self.tzero=self.loads(self.zero)
    def project(self,h):
        return h-self.B.T@self.solve.solve(self.B@h)
    def project_all(self,h):
        q=self.project(h);return q-self.M@(self.D@q)
    def loads(self,g):
        rhs=np.zeros((self.nv,2));caps=np.zeros(8);H=np.zeros(2);lip=np.zeros(2)
        for sign in (-1,1):
            w=np.full_like(self.x,sign*geo.R)
            z=geo.full_jets(self.x,w,self.o,self.pre,g);ref=geo.full_jets(self.x,w,self.o,self.pre)
            a,b,c,U=geo.frame(ref);l,m,_=np.moveaxis(geo.second(z),-1,0)
            ts=-sign*m*a;tw=sign*(l*c-m*b);density=self.sw*a
            iend=0 if sign<0 else len(self.wn)-1
            for j in (0,1):
                idx=((self.si+j)%(len(self.sn)-1))*len(self.wn)+iend;q=(self.st if j else 1-self.st)*density
                np.add.at(rhs[:,0],idx,q*ts);np.add.at(rhs[:,1],idx,q*tw)
            # Boundary traction of the broken test field enters the true cut-flux right hand side.
            for k,(lo,hi) in enumerate(self.edges):
                use=(self.x>=lo)&(self.x<=hi)
                caps[4*k]+=np.sum((-tw*density/np.hypot(b,c))[use])
            end=geo.full_jets(self.x,np.full_like(self.x,sign*geo.W),self.o,self.pre,g);ae=geo.frame(end)[0];le=geo.second(end)[...,0]
            for k,(lo,hi) in enumerate(self.edges):
                use=(self.x>=lo)&(self.x<=hi);H[k]+=sign*np.sum((self.sw*ae*le)[use])
        for k,(lo,hi) in enumerate(self.edges):
            lip[k]=geo.lip_flux(g,hi,self.o,self.pre)-geo.lip_flux(g,lo,self.o,self.pre)
        return rhs.ravel(),caps,H,lip
    def seed(self,g):
        b,c,H,lip=self.loads(g);b0,c0,H0,l0=self.tzero;deltaH=H-H0
        prescribed=np.stack((deltaH-(lip-l0),deltaH/5,deltaH/5,deltaH/5),axis=1).ravel()
        rhs=b-b0;moment=prescribed+c-c0;plain=self.B.T@self.solve.solve(rhs)
        y=plain+self.M@(moment-self.D@plain)
        return y,{'weak_rhs':rhs,'moment_rhs':moment,'outer_lip_change':lip-l0,'cap_H':H,'delta_H':deltaH,'requested_increment':prescribed,'cap_work_change':c-c0}
    def report(self,y,info):
        return {'max_weak_curvature_balance_increment':float(np.max(abs(self.B@y-info['weak_rhs']))),
            'eight_actual_core_shear_increments':self.D@y-info['cap_work_change'],
            'eight_seed_requests':info['requested_increment'],'cap_H':info['cap_H'],'outer_lip_change':info['outer_lip_change'],
            'moment_gram_singular_values':self.singular,
            'base_quadrature_weak_error':float(np.max(abs(self.B@(self.sig0*self.sd[...,None]).ravel()-self.tzero[0])))}
    def spatial_stress(self,y):
        return self.sig0+y.reshape(self.sig0.shape)/self.sd[...,None]

class Search:
    """Entire periodic vector-valued spectral stress trials projected onto exact discrete natural tractions."""
    def __init__(self,band,f,nw):
        self.band=band;self.f=f;self.nr=nw;x=band.x*(2*np.pi/band.sn[-1])
        a=np.outer(x,np.arange(1,f+1));self.A=np.c_[np.ones(len(x)),np.cos(a),np.sin(a)]
        self.C=np.polynomial.chebyshev.chebvander(band.y/geo.R,nw-1)
        self.nmode=(2*f+1)*nw*3;self.size=self.nmode+8
    def lifted(self,x):
        c=x[:self.nmode].reshape(2*self.f+1,self.nr,3)
        val=.65*np.einsum('ia,abk,jb->ijk',self.A,c,self.C,optimize=True)
        v=self.band.project_all((val*self.band.sd[...,None]).ravel())
        return v+self.band.M@(.09*x[self.nmode:])
    def prolong(self,x,old):
        u=np.zeros(self.size)
        if x is None:return u
        before=x[:old.nmode].reshape(2*old.f+1,old.nr,3);now=u[:self.nmode].reshape(2*self.f+1,self.nr,3)
        i=np.r_[0:old.f+1,self.f+1:self.f+1+old.f];now[i,:old.nr]=before
        u[-8:]=x[-8:];return u
