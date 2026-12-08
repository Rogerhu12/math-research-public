"""One globally periodic Cartesian surface and its normal-displacement shape derivatives."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist,squareform
from functools import lru_cache

import anchored
import harm_world
import mass

TAU=2*np.pi
MASTER=(81,73)
LABELS=[(k,0,j) for k in range(1,6) for j in range(2)]
LABELS += [(k,l,j) for l in (1,2,3) for k in range(-4,5) for j in range(2)]
LABELS += [(k,4,j) for k in range(-2,3) for j in range(2)]
GRID=mass.grid(*MASTER)
u,v=np.moveaxis(GRID,-1,0)
BASIS=np.stack([.035*(np.sin if j else np.cos)(k*u+l*v)/(1+.14*(k*k+l*l))
                for k,l,j in LABELS],axis=-1)
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def weights(n,positions,der):
    freq=np.fft.fftfreq(n,1/n)
    val=np.exp(1j*positions[:,None]*freq)*(1j*freq[None,:])**der
    return np.fft.fft(val,axis=1).real/n


@lru_cache(maxsize=48)
def tables(n,m,offset):
    return ([weights(MASTER[0],TAU*(np.arange(n)+offset)/n,i) for i in range(3)],
            [weights(MASTER[1],TAU*(np.arange(m)+offset)/m,i) for i in range(3)])


def rectangular(x,tab,i,j):
    a,b=tab
    return np.einsum('pi,ijc,qj->pqc',a[i],x,b[j],optimize=True)


def point_values(X,points,orders):
    a=[weights(MASTER[0],points[:,0],i) for i in range(3)]
    b=[weights(MASTER[1],points[:,1],i) for i in range(3)]
    return np.stack([np.einsum('pi,ijc,pj->pc',a[i],X,b[j],optimize=True) for i,j in orders],axis=1)


class Seed:
    def __init__(self,section):
        x,_,_,_,_=section.raw(*np.moveaxis(GRID,-1,0));self.X=x
        a=tables(*MASTER,0.);du=rectangular(x,a,1,0);dv=rectangular(x,a,0,1)
        N=np.cross(dv,du);self.N=N/np.linalg.norm(N,axis=-1)[...,None]

    def query(self,c):return self.X+self.N*(BASIS@c)[...,None]
    def coeff(self,x):return np.einsum('ij,ijk->k',(x*self.N).sum(-1),BASIS,optimize=True)


class Surface:
    def __init__(self,seed,c,area,period_shape=(35,41),area_shape=(83,89)):
        self.seed=seed;self.c=c;self.raw=seed.query(c);self.area=area
        a=tables(*area_shape,.17)
        W=np.stack([rectangular(self.raw,a,1,0),rectangular(self.raw,a,0,1)],-2)
        self.rho=np.linalg.norm(np.cross(W[...,0,:],W[...,1,:]),axis=-1)
        self.unscaled_area=TAU**2*self.rho.mean()
        self.scale=np.sqrt(area/self.unscaled_area);self.X=self.scale*self.raw
        inv=np.linalg.inv(W@W.swapaxes(-1,-2));load=self.rho[...,None,None]*(inv@W)/self.rho.sum()
        self.dlogscale=-.5*self.pull(load,a)
        self.pt=tables(*period_shape,0.)
        tang=TAU*np.stack([rectangular(self.X,self.pt,1,0),rectangular(self.X,self.pt,0,1)],-2)
        self.P=harm_world.Periods(tang)

    def pull(self,v,tab):
        a,b=tab
        L=np.einsum('pi,pqc,qj->ijc',a[1],v[...,0,:],b[0],optimize=True)
        L+=np.einsum('pi,pqc,qj->ijc',a[0],v[...,1,:],b[1],optimize=True)
        return self.seed.coeff(L)

    def tangent_load(self,load):
        return TAU*self.scale*self.pull(load,self.pt)+np.sum(load*self.P.T)*self.dlogscale

    def periods(self):
        P=self.P;hh=P.H;root=np.sqrt(np.linalg.det(hh))
        pp=np.array([np.log(hh[0,0]/root),hh[0,1]/root])
        hg=np.linalg.inv(hh)
        coeff=[np.array([[1/hh[0,0],0],[0,0]])-.5*hg,
               np.array([[0,.5/root],[.5/root,0]])-.5*pp[1]*hg]
        dp=[]
        for q in coeff:
            A=P.D@q@P.D.swapaxes(-1,-2)
            s=.5*np.sum(A*P.C,axis=(-1,-2))[...,None,None]*P.inverse
            s-=P.density[...,None,None]*(P.inverse@A@P.inverse)
            dp.append(self.tangent_load(2*(s@P.T)/np.prod(P.shape)))
        return pp,np.array(dp)

    def geom(self,n,m,off,r=None,der=False):
        tab=tables(n,m,off)
        W=np.stack([rectangular(self.X,tab,*o) for o in ORDERS],-2).reshape(-1,6,3)
        x=W[:,0];T=W[:,1:3];nrm=np.cross(T[:,1],T[:,0]);nrm/=np.linalg.norm(nrm,axis=-1)[:,None]
        G=T@T.swapaxes(-1,-2)
        second=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        B=np.einsum('pijd,pd->pij',second,nrm);ch=np.linalg.inv(np.linalg.cholesky(G))
        val,v=np.linalg.eigh(ch@B@ch.swapaxes(-1,-2))
        order=np.argmax(abs(val),axis=1);sel=np.arange(len(x));ev=val[sel,order]
        a=np.einsum('pji,pj->pi',ch,v[sel,:,order])
        hull=ConvexHull(x).vertices;ii,jj=np.unravel_index(np.argmax(squareform(pdist(x[hull]))),(len(hull),len(hull)))
        marks=hull[[ii,jj]];D=np.linalg.norm(x[marks[0]]-x[marks[1]])
        r=D/10 if r is None else r
        tr=cKDTree(x);ball=min(tr.query(x+sg*r*nrm)[0].min()-r for sg in (1,-1))
        ball=min(ball,cKDTree(x-r*nrm).query(x+r*nrm)[0].min()-2*r)
        info=dict(D=float(D),r=float(r),focal=float(r*max(abs(ev))),ball=float(ball),
                  area_check=float(TAU**2*np.mean(np.sqrt(np.linalg.det(G)))-self.area))
        if not der:return info
        most=np.argsort(abs(ev))[-14:];q=mass.grid(n,m,off).reshape(-1,2)
        ids=np.r_[most,marks];uv=q[ids];A=[weights(MASTER[0],uv[:,0],i) for i in range(3)]
        B0=[weights(MASTER[1],uv[:,1],i) for i in range(3)]
        bn=(self.seed.N[...,None]*BASIS[:,:,None,:]).reshape(-1,3*len(LABELS))
        Q=np.stack([((A[i][:,:,None]*B0[j][:,None,:]).reshape(len(uv),-1)@bn).reshape(len(uv),3,-1)
                    for i,j in ORDERS],axis=1)
        # Scale differentiation is accounted for directly in all six jets.
        dW=self.scale*Q+W[ids,:,:,None]*self.dlogscale
        vec=(x[marks[0]]-x[marks[1]])/D
        dD=vec@(dW[-2,0]-dW[-1,0])
        e=a[most];w=W[most];k=ev[most];unit=nrm[most]
        p=np.einsum('pi,pid->pd',e,w[:,1:3])
        curve=np.einsum('pi,pj,pijd->pd',e,e,second[most])
        connection=np.linalg.solve(G[most],np.einsum('pid,pd->pi',w[:,1:3],curve)[...,None])[...,0]
        dT=dW[:len(most),1:3];dB=dW[:len(most),[3,4,4,5]].reshape(-1,2,2,3,len(LABELS))
        dc=np.einsum('pi,pj,pijdk->pdk',e,e,dB)-np.einsum('pi,pidk->pdk',connection,dT)
        dk=np.einsum('pd,pdk->pk',unit,dc)-2*k[:,None]*np.einsum('pd,pi,pidk->pk',p,e,dT)
        return info,(abs(k),np.sign(k)[:,None]*dk,dD)

    def inverse(self,material):
        p=self.P;a=anchored.HarmonicChart.__new__(anchored.HarmonicChart)
        a.P=p;a.n,a.m=p.shape
        grid=np.stack(np.meshgrid(np.arange(a.n)/a.n+1/8,np.arange(a.m)/a.m,indexing='ij'),-1)
        a.potential=p.U-grid;a.anchor=a.potential[0,0]
        x,err=a.invert(material);J=a.values(x)[1];inv=np.linalg.inv(J)
        W=point_values(self.X,TAU*x,ORDERS[:3]);T=TAU*W[:,1:]
        return W[:,0],mass.pack(inv.swapaxes(-1,-2)@(T@T.swapaxes(-1,-2))@inv),err,float(np.linalg.det(J).min())
