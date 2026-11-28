#!/usr/bin/env python3
"""Native joint whole-annulus scalar/vector multiple shooting with physical central frame updates."""
from functools import lru_cache
import numpy as np
from scipy.spatial import cKDTree
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r808_four_quarters_cauchy_full_metric import Basis
from r810_preloaded_central_and_full_sewing import Sphere,initial_jets
import r810_whole_quarter_darboux_and_plane_transport as transfer

def jets(fun,c,s,u):
    sh=s.shape;s=s.ravel();u=u.ravel()
    return np.concatenate([fun(c,s[k:k+512],u[k:k+512]) for k in range(0,len(s),512)]).reshape(sh+(6,3))

def dot(a,b):return np.sum(a*b,axis=-1)
def grade(F,metric):
    g,gi,C,gs,gu,det,D=metric;t=F[...,1:3,:];A=t@t.swapaxes(-1,-2);chol=np.linalg.inv(np.linalg.cholesky(g))
    err=chol@(A-g)@chol.swapaxes(-1,-2);return err[...,0,0],err[...,0,1]*np.sqrt(2),err[...,1,1]

def local_rows(data):
    idx=[1,3,5];g=data['field_gap'][:,idx]
    fields=[.13*np.arcsinh(data['scalar'][:,idx]),4*np.minimum(data['q'][:,idx]-.1681,0),
        2*np.minimum(data['Ehat'][:,idx]-.01,0),2*np.minimum(data['c2'][:,idx]-.01,0),
        1.5*g[...,0,:],.45*g[...,1:3,:],.025*g[...,3:,:],
        4*g[:,:,0,0,:],1.5*g[:,:,0,1:3,:],.06*g[:,:,0,3:,:]]
    return np.concatenate([np.arcsinh(v).reshape(len(g),-1)/np.sqrt(np.prod(v.shape[1:])) for v in fields],axis=1)

def block(v,weight):return weight*np.arcsinh(v.ravel())/np.sqrt(max(1,v.size))

class Problem:
    def __init__(self,g,arcs,basis,nt,nu,nheight,tube,prebent):
        self.g=g;self.arcs=arcs;self.basis=basis;self.o=g.order;self.pre=prebent;self.tube=tube;self.nt=nt;self.nh=nheight
        s,u,self.ds=transfer.atlas(nt,nu,self.o);self.s=s;self.u=u;self.ax=u[0,0];self.H=transfer.modes(nheight,self.ax,self.ds)
        self.metric=[];self.bs=[];self.isel=(slice(None),3,slice(None,None,2))
        self.pool_ref=[]
        for suffix in ('+','-'):
            c='round'+suffix;self.metric.append(transfer.gram_data(c,s,u,self.o,prebent))
            # Fitting grids are intentionally distinct from the full-width, reach-derived audit grid.
            raw=self.basis.parts('roll0'+suffix,s.ravel(),u.ravel());self.bs.append([a.reshape(s.shape+(basis.size,)) for a in raw])
            self.pool_ref.append(jets(lambda ch,a,b:initial_jets(ch,a,b,self.o,self.pre),'roll0'+suffix,s,u)[self.isel][...,0,:].reshape(-1,3))
        P=4*material.quarter(self.o);self.cs,self.cy=np.meshgrid((np.arange(2*nt)+.173)*P/(2*nt),np.linspace(-material.B,material.B,max(6,nu)),indexing='ij')
        self.cm=transfer.gram_data('center',self.cs,self.cy,self.o,prebent)
        self.pool_ref.append(jets(lambda c,s,u:initial_jets(c,s,u,self.o,self.pre),'center',self.cs,self.cy)[...,0,:].reshape(-1,3))
        xa,za=material.cap_samples(0,self.o);xa=xa[::5];za=za[::5]
        self.caps=[]
        for suffix in ('+','-'):
            self.caps.append(g.field('cap-'+suffix,xa,za));self.pool_ref.append(initial_jets('disk'+suffix,xa,za,self.o,self.pre)[:,0])
        self.refpoints=np.concatenate(self.pool_ref);self.pairs=np.empty((0,2),int)
        self.nc=2*arcs[0].ctrl.n;self.np=basis.size*3
        self.nall=2*self.nc+self.np+2*nt*nheight
        self.scales=np.r_[np.ones(2*self.nc),np.full(self.np,.075),np.full(2*nt*nheight,max(.0006,.014*min(1.,self.ds/.25)**2))]
        self.cached_word=None;self.cached_base=None
    def split(self,x):
        x=x*self.scales;k=2*self.nc
        return x[:k].reshape(2,self.nc),x[k:k+self.np].reshape(-1,3),x[k+self.np:].reshape(2,self.nt,self.nh)
    def pack(self,words,coef,heights):return np.r_[np.ravel(words),np.ravel(coef),np.ravel(heights)]/self.scales
    def baseline(self,words):
        key=words.tobytes()
        if self.cached_word==key:return self.cached_base
        sphere=Sphere(self.g,self.arcs,words)
        ann=[jets(sphere.field,'round'+sg,self.s,self.u) for sg in ('+','-')]
        center=jets(sphere.field,'center',self.cs,self.cy);pose=[]
        for a,w in zip(self.arcs,words):
            R,d=a.integrate(w);A,b,Q,q=a.targets(self.g);pose.extend((d[-1]-q,(R[-1]-Q).ravel()))
        self.cached_word=key;self.cached_base=(sphere,ann,center,np.concatenate(pose))
        return self.cached_base
    def include(self,F,bs,coef):return F+np.stack([b@coef for b in bs],axis=-2)
    def sample(self,x):
        words,coef,heights=self.split(x);sphere,ann,center,pose=self.baseline(words)
        world=[self.include(f,b,coef) for f,b in zip(ann,self.bs)]
        out=[transfer.recover(f,m,self.H,h,self.ax) for f,m,h in zip(world,self.metric,heights)]
        return world,center,pose,out
    def pool(self,world,center):
        j=np.concatenate([q[self.isel].reshape(-1,6,3) for q in world]+[center.reshape(-1,6,3)]+self.caps)
        return j[:,0],transfer.unit(np.cross(j[:,1],j[:,2]))
    def choose_pairs(self,x):
        if not self.tube:return
        world,c,_,_=self.sample(x);p,n=self.pool(world,c);allpairs=cKDTree(p).query_pairs(.395,output_type='ndarray')
        if not len(allpairs):self.pairs=np.empty((0,2),int);return
        i,j=allpairs.T;sep=np.linalg.norm(self.refpoints[i]-self.refpoints[j],axis=1);subject=sep>2e-7
        ij=allpairs[subject];i,j=ij.T;d=p[j]-p[i];d2=np.maximum(dot(d,d),1e-15)
        cost=2*np.maximum(abs(dot(d,n[i])),abs(dot(d,n[j])))/d2
        self.pairs=ij[np.argsort(-cost,kind='stable')[:640]]
    def objective(self,x,needlocal=False):
        world,center,pose,out=self.sample(x);rr=[];local=[]
        for f,m,z in zip(world,self.metric,out):
            a=local_rows(z);local.append(a);rr.append(a.ravel()/np.sqrt(self.nt))
            rr.extend(block(q,2.5) for q in grade(f,m));rr.append(block(np.minimum(z['normal_axis']-.41,0),2))
            rr.append(block(np.minimum(z['axis_sum']-.01,0),2))
            rr.extend((block(z['overlap'][...,0,:],2),block(z['overlap'][...,1:3,:],1),block(z['overlap'][...,3:,:],.055),
                block(z['period_rotation'],1.4),block(z['period_translation'],1.4)))
            if self.tube:
                n=transfer.unit(np.cross(f[...,1,:],f[...,2,:]));II=np.einsum('...ij,...j->...i',f[...,3:,:],n)
                gg=f[...,1:3,:]@f[...,1:3,:].swapaxes(-1,-2);eig,V=np.linalg.eigh(gg)
                W=(V/np.sqrt(np.maximum(eig,1e-8))[...,None,:])@V.swapaxes(-1,-2)
                II=II[...,[0,1,1,2]].reshape(gg.shape);ks=np.linalg.eigvalsh(W@II@W)
                rr.append(block(np.maximum(abs(ks)-1/.1971,0),.22))
        rr.extend(block(q,2.5) for q in grade(center,self.cm));rr.append(block(pose,4));rr.append(block(x,1e-5))
        if len(self.pairs):
            p,n=self.pool(world,center);i,j=self.pairs.T;d=p[j]-p[i];d2=np.maximum(dot(d,d),1e-15)
            rr.extend((block(np.maximum(2*abs(dot(d,n[i]))/d2-1/.1971,0),.22),block(np.maximum(2*abs(dot(d,n[j]))/d2-1/.1971,0),.22)))
        return (np.concatenate(rr),np.stack(local)) if needlocal else np.concatenate(rr)
    def local_direction(self,x,local,step,mu):
        # Independent heights form a block-diagonal derivative for own transfers. Simultaneous
        # trials return every local coefficient column, including every tile at both axial ends.
        start=2*self.nc+self.np;dirs=[]
        for j in range(self.nh):
            d=np.zeros_like(x);d[start+j::self.nh]=step
            _,v=self.objective(x+d,True);dirs.append((v-local)/step)
        J=np.stack(dirs,axis=-1);JT=J.swapaxes(-1,-2);A=JT@J+mu*np.eye(self.nh)
        rhs=-np.einsum('...ij,...j->...i',JT,local);sol=np.linalg.solve(A,rhs[...,None])[...,0]
        out=np.zeros_like(x);out[start:]=np.clip(sol,-2.,2.).ravel();return out
    def fit(self,x,rounds,ncdir,npdir,seed):
        if not self.g.phase:return x*0.,[]
        rng=np.random.default_rng(seed);history=[];mu=.0001;step=2.e-5
        for it in range(rounds):
            self.choose_pairs(x);r,local=self.objective(x,True);cost=dot(r,r)
            localdir=self.local_direction(x,local,step,mu);directions=[]
            if np.linalg.norm(localdir)>1e-11:directions.append(localdir/np.linalg.norm(localdir))
            for a,b,k in ((0,2*self.nc,ncdir),(2*self.nc,2*self.nc+self.np,npdir),(2*self.nc+self.np,len(x),3)):
                Q=np.linalg.qr(rng.normal(size=(b-a,min(k,b-a))),mode='reduced')[0]
                for v in Q.T:
                    direction=np.zeros_like(x);direction[a:b]=v;directions.append(direction)
            V=np.stack(directions,axis=1);K=np.stack([(self.objective(x+step*v)-r)/step for v in directions],axis=1)
            q=np.linalg.solve(K.T@K+mu*np.eye(K.shape[1]),-K.T@r);dx=V@q;dx/=max(1.,np.linalg.norm(dx)/4.)
            choices=[dx]
            if np.linalg.norm(localdir)>1e-11:choices.append(localdir/max(1.,np.max(abs(localdir))/2.))
            accepted=0.;newcost=cost;best=x
            for j,d in enumerate(choices):
                for alpha in (1.,.5,.25,.125,.0625):
                    tr=x+alpha*d;rr=self.objective(tr);v=dot(rr,rr)
                    if np.isfinite(v) and v<newcost:best=tr;accepted=alpha*(1 if j==0 else -1);newcost=v;break
            history.append([it,float(cost),float(newcost),float(accepted),float(mu),len(directions),len(self.pairs)])
            x=best;mu=max(1e-8,mu*.65) if accepted else min(100.,mu*5.)
        return x,history
