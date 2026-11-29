#!/usr/bin/env python3
"""Joint nonlinear search on both real shoulders with the complete R815 central field held exact analytically."""
import numpy as np
from r808_balanced_two_caps_and_whole_graph import material
from r808_whole_sphere_geometry_and_meshes import metric_values
from r810_preloaded_central_and_full_sewing import initial_jets
import r813_signed_band_metric_and_material_frames as geo
from r813_joint_gauss_tractions_periods_and_tube import Solver as GlobalSolver,block
from r815_separate_two_boundary_stress_spaces import cap_H_lip,center_moments
from r815_real_shoulder_transfers_and_closed_sphere import SideSurface,Entire,side_moments

class PairSpace:
    def __init__(self,spaces):
        self.spaces=spaces;self.nmode=sum(s.nmode for s in spaces);self.size=self.nmode+8
    def split(self,x):
        k=self.spaces[0].nmode
        return (np.r_[x[:k],x[-8:-4]],np.r_[x[k:self.nmode],x[-4:]])
    def combine(self,a,b):
        return np.r_[a[:-4],b[:-4],a[-4:],b[-4:]]
    def lifted(self,x):return np.concatenate([s.lifted(v) for s,v in zip(self.spaces,self.split(x))])
    def prolong(self,x,old):
        seeds=(None,None) if old is None else old.split(x)
        return self.combine(*[s.prolong(v,None if old is None else old.spaces[i]) for i,(s,v) in enumerate(zip(self.spaces,seeds))])

def initial_load(bands,ob):
    H,lip=cap_H_lip(ob,bands[0]);central=center_moments(ob,bands[0].edges,bands[0].o)
    return [b.loads(ob) for b in bands],H,lip,central

def seed(bands,ob,base):
    H,lip=cap_H_lip(ob,bands[0]);central=center_moments(ob,bands[0].edges,bands[0].o)
    dH=H-base[1];m=(dH-(lip-base[2])-(central-base[3]))/2
    increments=np.stack((m,dH/5),axis=1).ravel()
    items=[b.seed(ob,p,increments) for b,p in zip(bands,base[0])]
    return np.concatenate([i[0] for i in items]),[i[1] for i in items],H,lip,central

def cone(II,I0,K):
    l,m,n=np.moveaxis(II,-1,0);p=(l+n)/2;r=np.hypot((l-n)/2,m);M=1/.1971
    pos=K>0;sg=np.sign(I0[...,0]+I0[...,2]);sp=sg*p
    branch=np.where(pos,np.maximum(np.sqrt(np.maximum(K,0)+r*r)-sp,0),0.)
    trace=np.where(pos,np.maximum(sp-(M+K/M)/2,0),np.maximum(abs(p)-(M-abs(K)/M)/2,0))
    radius=np.where(pos,0,np.maximum(r-(M+abs(K)/M)/2,0))
    return branch,trace,radius

class Solver:
    fit=GlobalSolver.fit
    update_pairs=GlobalSolver.update_pairs
    def __init__(self,bands,space,ts,ob,base,tube):
        self.bands=bands;self.space=space;self.ts=ts;self.ob=ob;self.g=ob.g;self.tube=tube
        self.base,self.info,self.H,self.lip,self.central=seed(bands,ob,base);self.nfirst=bands[0].sig0.size
        self.gf=[t.prepare(ob) for t in ts];self.sub=(slice(None,None,3),slice(None,None,3))
        q,u=np.meshgrid(ts[0].s[::3],np.linspace(-material.B,material.B,13),indexing='ij');q=q.ravel();u=u.ravel()
        self.cm=ob.mid.field(q,u);self.cr=initial_jets('center',q,u,ob.o,ob.pre)
        self.rf=np.concatenate([t.F[self.sub].reshape(-1,6,3) for t in ts]+[self.cr])
        xx,zz=material.cap_samples(0,ob.o);xx=xx[::4];zz=zz[::4]
        self.caps=np.concatenate([self.g.field('cap-'+h,xx,zz) for h in ('+','-')])
        self.rcaps=np.concatenate([initial_jets('disk'+h,xx,zz,ob.o,ob.pre) for h in ('+','-')])
        self.refpos=np.concatenate((self.rf,self.rcaps))[:,0];self.pairs=np.empty((0,2),int)
    def divide(self,y):return (y[:self.nfirst],y[self.nfirst:])
    def observe(self,y):
        z=[t.evaluate(v,f) for t,v,f in zip(self.ts,self.divide(y),self.gf)]
        sf=[SideSurface(t,o,f) for t,o,f in zip(self.ts,z,self.gf)]
        F=np.concatenate([x.subsample(f,self.sub) for x,f in zip(sf,self.gf)]+[self.cm])
        return z,sf,F
    def price(self,y,x,obs=None):
        z,sf,F=self.observe(y) if obs is None else obs
        G,k,area,ok,M=metric_values(F,self.rf);rr=[block(M,3),block(x,.0001)]
        moment=self.lip+self.central
        for b,t,o,yy in zip(self.bands,self.ts,z,self.divide(y)):
            II=geo.curv_from_stress(b.spatial_stress(yy));gauss=II[...,0]*II[...,2]-II[...,1]**2-b.K
            br,tr,rad=cone(II,b.I0,b.K);E=o['cap_gap']
            rr.extend((block(gauss,2),block(o['gauss'],1.2),block(br,.8),block(o['angular_position'],2),
                block(o['angular_frame'],.7),block(E[...,0,:],8),block(E[...,1:3,:],4),block(E[...,3:,:],.65),
                block(o['period_rotation'],2),block(o['period_translation'],2)))
            if self.tube:rr.extend((block(tr,.4),block(rad,.4)))
            moment=moment+side_moments(t,o['II'])[[0,2]]
        rr.append(block(np.maximum(abs(moment-self.H)-.256,0),2))
        if self.tube:
            rr.append(block(np.maximum(k-1/.1971,0),.4))
            if len(self.pairs):
                v=np.concatenate((F,self.caps));p=v[:,0];n=np.cross(v[:,1],v[:,2]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-20)[:,None]
                i,j=self.pairs.T;d=p[j]-p[i];dd=np.maximum(geo.dot(d,d),1e-24)
                for ns in (n[i],n[j]):rr.append(block(np.maximum(2*abs(geo.dot(d,ns))/dd-1/.1971,0),.4))
        return np.concatenate(rr)
