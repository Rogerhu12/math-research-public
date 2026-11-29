#!/usr/bin/env python3
"""Joint physical Gauss, complete boundary frames/positions, true periods and sewn-field least squares."""
import numpy as np
from scipy.spatial import cKDTree
from r808_balanced_two_caps_and_whole_graph import material
from r808_whole_sphere_geometry_and_meshes import metric_values
from r810_preloaded_central_and_full_sewing import initial_jets
import r813_signed_band_metric_and_material_frames as geo
from r813_c2_sewn_sphere_from_stress import Surface

def block(z,w):
    z=np.asarray(z);return w*np.arcsinh(z.ravel())/np.sqrt(max(1,z.size))

def measured(t,II,g):
    a,b,c=t.a,t.b,t.c;l,m,n=np.moveaxis(II,-1,0)
    mix=(b*c*(l-n)+(c*c-b*b)*m)/np.hypot(b,c)
    out=[]
    for lo,hi in t.band.edges:
        i=int(np.argmin(abs(t.s-lo)));j=int(np.argmin(abs(t.s-hi)))
        for k,(v,dv) in enumerate(geo.weights(t.w)):
            f=np.trapezoid((mix[j]-mix[i])*v,t.w)
            if k==0:f+=geo.lip_flux(g,hi,t.o,t.pre)-geo.lip_flux(g,lo,t.o,t.pre)
            out.append(float(f))
    return np.array(out)

class Solver:
    def __init__(self,band,space,t,g,tube):
        self.band=band;self.space=space;self.t=t;self.g=g;self.tube=tube
        self.base,self.info=band.seed(g);self.guidefield=t.prepare(g)
        self.sub=(slice(None,None,2),slice(None,None,3));self.rf=t.F[self.sub].reshape(-1,6,3)
        xx,zz=material.cap_samples(0,band.o);xx=xx[::4];zz=zz[::4]
        self.caps=np.concatenate([g.field('cap-'+h,xx,zz) for h in ('+','-')])
        self.rcaps=np.concatenate([initial_jets('disk'+h,xx,zz,band.o,band.pre) for h in ('+','-')])
        self.refpos=np.concatenate((self.rf,self.rcaps))[:,0];self.pairs=np.empty((0,2),int)
    def observe(self,y):
        z=self.t.evaluate(y,self.guidefield);sf=Surface(self.g,self.t,z,self.guidefield)
        F=sf.subsample(self.guidefield,self.sub);return z,sf,F
    def update_pairs(self,F):
        if not self.tube:return
        v=np.concatenate((F,self.caps));p=v[:,0];n=np.cross(v[:,1],v[:,2]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-20)[:,None]
        ij=cKDTree(p).query_pairs(.3942,output_type='ndarray')
        if not len(ij):self.pairs=ij;return
        i,j=ij.T;good=np.linalg.norm(self.refpos[j]-self.refpos[i],axis=1)>1e-8;ij=ij[good]
        if not len(ij):self.pairs=ij;return
        i,j=ij.T;d=p[j]-p[i];d2=np.maximum(geo.dot(d,d),1e-24)
        val=2*np.maximum(abs(geo.dot(d,n[i])),abs(geo.dot(d,n[j])))/d2
        self.pairs=ij[np.argsort(-val,kind='stable')[:480]]
    def price(self,y,x,obs=None):
        z,surface,F=self.observe(y) if obs is None else obs;band=self.band
        H=geo.curv_from_stress(band.spatial_stress(y));native=H[...,0]*H[...,2]-H[...,1]**2-band.K
        E=z['cap_gap'];G,k,area,ok,M=metric_values(F,self.rf)
        rr=[block(native,2.),block(z['gauss'],1.2),block(z['angular_position'],2.),block(z['angular_frame'],.7),
            block(E[...,0,:],8),block(E[...,1:3,:],4),block(E[...,3:,:],.65),
            block(z['period_rotation'],2),block(z['period_translation'],2),block(M,3),block(x,.0001)]
        # The eight selected moment values remain free through the eight explicit controls.
        # Penalise only the continuum necessary total-flux intervals at the two real waist sides.
        actual=measured(self.t,z['II'],self.g)[[0,4]]
        rr.append(block(np.maximum(abs(actual-self.info['cap_H'])-.256,0),2))
        if self.tube:
            rr.append(block(np.maximum(k-1/.1971,0),.4))
            if len(self.pairs):
                v=np.concatenate((F,self.caps));p=v[:,0];n=np.cross(v[:,1],v[:,2]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-20)[:,None]
                i,j=self.pairs.T;d=p[j]-p[i];dd=np.maximum(geo.dot(d,d),1e-24)
                for normals in (n[i],n[j]):rr.append(block(np.maximum(2*abs(geo.dot(d,normals))/dd-1/.1971,0),.4))
        return np.concatenate(rr)
    def fit(self,x,rounds,dirs,seed):
        if not self.g.phase:return x*0.,[]
        rng=np.random.default_rng(seed);mu=.0002;h=1e-5;hist=[]
        y=self.base+self.space.lifted(x)
        for it in range(rounds):
            obs=self.observe(y);self.update_pairs(obs[2]);r=self.price(y,x,obs);old=r@r
            Q=np.linalg.qr(rng.normal(size=(self.space.nmode,dirs)),mode='reduced')[0]
            V=np.zeros((self.space.size,dirs+8));V[:self.space.nmode,:dirs]=Q;V[-8:,dirs:]=np.eye(8)
            D=np.stack([self.space.lifted(d) for d in V.T],axis=1)
            J=np.stack([(self.price(y+h*d,x+h*v)-r)/h for d,v in zip(D.T,V.T)],axis=1)
            coef=np.linalg.solve(J.T@J+mu*np.eye(J.shape[1]),-J.T@r)
            coef/=max(1,np.linalg.norm(coef)/5);dy=D@coef;dx=V@coef;accepted=0;cost=old
            for step in (1.,.5,.25,.125,.0625,.03125):
                yy=y+step*dy;xx=x+step*dx;v=self.price(yy,xx);p=v@v
                if np.isfinite(p) and p<cost:
                    x=xx;y=yy;cost=p;accepted=step;break
            hist.append([it,float(old),float(cost),float(accepted),float(mu),len(self.pairs),dirs+8])
            mu=max(1e-8,.6*mu) if accepted else min(10.,4*mu)
        return x,hist
