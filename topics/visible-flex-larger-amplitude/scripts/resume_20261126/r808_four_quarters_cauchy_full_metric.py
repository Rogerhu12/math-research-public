#!/usr/bin/env python3
"""Whole axial-angular vector corrections with both material cover edges built into the basis."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve_triangular
from scipy.sparse.linalg import LinearOperator
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from r742_tilted_disk_two_jets import J,unary,cap_s7
from r808_balanced_two_caps_and_whole_graph import material

CHARTS=('center',)+tuple(f'roll{j}{sg}' for sg in '+-' for j in range(4))+('disk+','disk-','normal+','normal-')

def native(ch):
    if ch.startswith('roll'):return 'round'+ch[-1]
    if ch.startswith('disk'):return 'cap-'+ch[-1]
    return ch

def grids(level,order,audit,normal=False):
    ns=(56,88,128)[level]*(2 if audit and not normal else 1)
    nu=(9,13,19)[level]*(2 if audit and not normal else 1)
    Q=material.quarter(order);cuts=np.array(material.SC)
    edges=np.unique(np.concatenate([j*Q+(cuts if j%2==0 else Q-cuts) for j in range(4)]))
    full=np.linspace(0.,4*Q,ns+1); offset=.371 if normal else 0.
    if normal:full=full[:-1]+offset*4*Q/ns
    else:full=np.unique(np.r_[full,edges,np.maximum(0.,edges-1e-6/2),np.minimum(4*Q,edges+1e-6/2)])
    def nodes(a,b,k):return a+(np.arange(k)+offset)*(b-a)/k if normal else np.linspace(a,b,k+1)
    u=nodes(0,material.T,nu)
    if not normal:u=np.unique(np.r_[u,material.MC,material.E*np.array([.1,.5,.9]),material.L0-material.E*np.array([.1,.5,.9]),material.L0+.003])
    if audit:
        # The macroscopically changed cap curves and all originating ramp crossings in material x.
        cs=material.cap_samples(level,order)
    else:cs=None
    for ch in CHARTS:
        if ch=='center':a,b=np.meshgrid(full,nodes(-material.B,material.B,nu),indexing='ij')
        elif ch.startswith('roll'):
            j=int(ch[4]);p=full[(full>=j*Q)&(full<(j+1)*Q if j<3 or normal else full<=(j+1)*Q)]
            if not normal:p=np.unique(np.r_[p,j*Q,(j+1)*Q]);
            a,b=np.meshgrid(p,u,indexing='ij')
        elif ch.startswith('normal'):
            if cs is None:continue
            a,b=np.meshgrid(full,nodes(0,.0008,3 if normal else 6),indexing='ij')
        else:
            if cs is None:continue
            a,b=cs
        yield ch,a.ravel(),b.ravel()

class Basis:
    def __init__(self,order,nfreq,nrad,joint):
        self.P=4*material.quarter(order); self.f=nfreq; self.n=nrad; self.joint=joint
        self.bound=material.B+material.L0; nodes=np.linspace(-self.bound,self.bound,nrad-2)
        self.rb=BSpline(np.r_[[nodes[0]]*3,nodes,[nodes[-1]]*3],np.eye(nrad),3)
        self.size=(1+2*nfreq)*nrad
    def parts(self,ch,s,u):
        count=len(s); sp=native(ch); shape=(count,self.size)
        if sp.startswith(('cap','normal')):return [np.zeros(shape) for i in range(6)]
        sg=1 if sp.endswith('+') else -1
        v=J(u,a=1.) if sp=='center' else sg*(material.B+J(u,a=1.))
        d=self.bound-np.abs(v.v); direction=np.where(v.v>=0,-1.,1.)
        g=cap_s7(J(d,a=direction*v.a)/.020)
        if not self.joint:
            if sp=='center':return [np.zeros(shape) for i in range(6)]
            g=g*cap_s7(J(u,a=1.)/.025)
        uv=np.clip(v.v,-self.bound,self.bound); raw=[self.rb(uv,i) for i in range(3)]
        rr=[g.v[:,None]*raw[0],g.a[:,None]*raw[0]+(g.v*v.a)[:,None]*raw[1],
            g.aa[:,None]*raw[0]+(2*g.a*v.a)[:,None]*raw[1]+(g.v*v.a*v.a)[:,None]*raw[2]]
        k=np.arange(1,self.f+1)*2*np.pi/self.P; p=s[:,None]*k; co,si=np.cos(p),np.sin(p)
        aa=[np.column_stack((np.ones(len(s)),co,si)),np.column_stack((np.zeros(len(s)),-si*k,co*k)),
            np.column_stack((np.zeros(len(s)),-co*k*k,-si*k*k))]
        return [(aa[i][:,:,None]*rr[j][:,None,:]).reshape(shape) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    def prolong(self,word,old):
        if word is None:return np.zeros((self.size,3))
        t=np.linspace(-self.bound,self.bound,4*max(self.n,old.n)+1)
        out=np.zeros((1+2*self.f,self.n,3)); pp=word.reshape(1+2*old.f,old.n,3)
        for dst,src in [(0,0)]+[(1+i,1+i) for i in range(old.f)]+[(1+self.f+i,1+old.f+i) for i in range(old.f)]:
            out[dst]=np.linalg.lstsq(self.rb(t),old.rb(t)@pp[src],rcond=1e-13)[0]
        return out.reshape(-1,3)

class Cost:
    def __init__(self,rows,basis,penalty):
        self.A=[np.concatenate([r[0][i] for r in rows]) for i in range(6)]
        self.F=np.concatenate([r[1] for r in rows]);ref=np.concatenate([r[2] for r in rows]);self.n=basis.size
        self.scale=np.linalg.norm(ref[:,1:3],axis=2);self.shape=penalty
        self.q=self.F[:,0];self.r=ref[:,0];self.lam=.002 if penalty else 1e-5
        self.k=1/.1971;self.weights=np.ones(len(ref));self.pairs=np.empty((0,2),int)
    def field(self,x):return self.F+np.stack([a@x for a in self.A],axis=1)
    def pick(self,x):
        if not self.shape:return
        q=self.field(x)[:,0];pairs=cKDTree(q).query_pairs(.405,output_type='ndarray');
        if not len(pairs):self.pairs=np.empty((0,2),int);return
        # Shape objective selects real close pairs whose original spatial separation indicates
        # distinct neighborhoods. The later exhaustive audit also assesses all short material pairs.
        i,j=pairs.T; d=np.linalg.norm(q[i]-q[j],axis=1); sep=np.linalg.norm(self.r[i]-self.r[j],axis=1)
        pair=pairs[(sep>.45)&(d<.405)]; d=d[(sep>.45)&(d<.405)]; self.pairs=pair[np.argsort(d,kind='stable')[:256]]
    def state(self,x):
        F=self.field(x.reshape(-1,3)); sc=self.scale; p=F[:,1]/sc[:,0,None];q=F[:,2]/sc[:,1,None]
        g=np.column_stack((np.sum(p*p,axis=1)-1,np.sqrt(2)*np.sum(p*q,axis=1),np.sum(q*q,axis=1)-1))
        N=np.cross(p,q); ln=np.linalg.norm(N,axis=1);N=N/np.maximum(ln,1e-15)[:,None]
        scales=np.column_stack((sc[:,0]**2,sc[:,0]*sc[:,1],sc[:,1]**2)); Hess=F[:,3:]/scales[:,:,None]
        sec=np.einsum('nij,nj->ni',Hess,N); w=.018 if self.shape else 0.; active=w*np.sign(sec)*(np.abs(sec)>self.k)
        cost=w*np.maximum(0,np.abs(sec)-self.k);i,j=self.pairs.T; delta=F[i,0]-F[j,0];dist=np.linalg.norm(delta,axis=1)
        where=.3*(dist<.3942); dp=-where[:,None]*delta/np.maximum(dist,1.e-15)[:,None]
        res=np.r_[g.ravel(),cost.ravel(),.3*np.maximum(.3942-dist,0),self.lam*x]
        return res,(p,q,N,ln,Hess,scales,active,i,j,dp)
    def fun(self,x):return self.state(x)[0]
    def jac(self,x):
        val,st=self.state(x);p,q,N,ln,h,scales,act,i,j,dp=st;A=self.A;scale=self.scale;n=len(p); sh=(len(val),len(x))
        def dot(a,b):return np.einsum('ij,ij->i',a,b)
        def mv(dx):
            z=np.asarray(dx).reshape(-1,3);a=A[1]@z/scale[:,0,None];b=A[2]@z/scale[:,1,None]
            u=np.cross(a,q)+np.cross(p,b);dn=(u-dot(u,N)[:,None]*N)/np.maximum(ln,1.e-15)[:,None]
            gram=np.column_stack((2*dot(a,p),np.sqrt(2)*(dot(a,q)+dot(b,p)),2*dot(b,q)))
            cur=np.column_stack([dot(A[3+c]@z,N)/scales[:,c]+dot(h[:,c],dn) for c in range(3)])*act
            pv=A[0]@z;return np.r_[gram.ravel(),cur.ravel(),dot(dp,pv[i]-pv[j]),self.lam*z.ravel()]
        def rmv(dy):
            dy=np.asarray(dy).ravel();g=dy[:3*n].reshape(n,3);c=dy[3*n:6*n].reshape(n,3)*act
            a=2*g[:,0,None]*p+np.sqrt(2)*g[:,1,None]*q;b=2*g[:,2,None]*q+np.sqrt(2)*g[:,1,None]*p
            dn=np.einsum('ni,nij->nj',c,h);dn=(dn-dot(dn,N)[:,None]*N)/np.maximum(ln,1e-15)[:,None]
            a+=np.cross(q,dn);b+=np.cross(dn,p);out=A[1].T@(a/scale[:,0,None])+A[2].T@(b/scale[:,1,None])
            for t in range(3):out+=A[t+3].T@(c[:,t,None]*N/scales[:,t,None]);
            v=np.zeros_like(a);vp=dy[6*n:6*n+len(i),None]*dp;np.add.at(v,i,vp);np.add.at(v,j,-vp)
            return (out+A[0].T@v).ravel()+self.lam*dy[6*n+len(i):]
        return LinearOperator(sh,matvec=mv,rmatvec=rmv,dtype=float)

def solve(sphere,basis,lev,o,guess,penalty,budget,krylov):
    rows=[]
    for c,a,b in grids(lev,o,False):
        if not basis.joint and c=='center':continue
        actual=sphere.field(native(c),a,b); target=reference_field(c,a,b,o)
        rows.append((basis.parts(c,a,b),actual,target))
    obj=Cost(rows,basis,penalty);x=guess.ravel();history=[]
    if not sphere.guide.phase:return x.reshape(-1,3)*0.,[[0,0,0.,0.,0]]
    for step in range(2):
        obj.pick(x.reshape(-1,3));ans=least_squares(obj.fun,x,jac=obj.jac,method='trf',tr_solver='lsmr',tr_options={'maxiter':krylov,'atol':3e-4,'btol':3e-4},max_nfev=budget,xtol=1e-10,ftol=1e-10,gtol=1e-10)
        x=ans.x;history.append([int(ans.status),int(ans.nfev),float(ans.cost),float(ans.optimality),len(obj.pairs)])
    return x.reshape(-1,3),history

def reference_field(c,s,u,o):
    from r808_balanced_two_caps_and_whole_graph import ref,cast
    from r742_tilted_disk_two_jets import gather
    return gather([cast(a,s.shape) for a in ref(native(c),J(s,s=1.),J(u,a=1.),o)],s.size)

def field(sphere,basis,x,c,s,u):
    f=sphere.field(native(c),s,u)
    if c.startswith(('disk','normal')):return f
    return f+np.stack([a@x for a in basis.parts(c,s,u)],axis=1)
