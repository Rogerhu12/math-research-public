"""Localize physical curvature, remote ball and endpoint diameter contacts using exact spline jets at off-grid sites."""
from dataclasses import dataclass
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from normal_density import Samples
from harmonic_world import grid


@dataclass
class PhysicalState:
    phase:object
    control:np.ndarray
    L:np.ndarray
    scale:float
    r:float

    @classmethod
    def make(cls,phase,control,r):
        o,_,L,_,_=phase.linear(control)
        return cls(phase,control,L,np.sqrt(phase.ref.A/o.density.mean()),r)

    def jets(self,z):
        raw=Samples(self.phase.c,np.asarray(z).reshape(-1,2),self.phase.n,self.phase.b).field(self.control)
        return self.scale*(raw@self.L.T)

    def shape(self,z):
        W=self.jets(z);T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        H=np.einsum('ai,abci->abc',N,W[:,[3,4,4,5]].reshape(-1,2,2,3))
        Q=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        k=np.linalg.eigvalsh(Q@H@Q.swapaxes(1,2))
        return W[:,0],N,k

    def focal(self,z):return self.r*np.abs(self.shape(z)[2]).max(1)

    def ball(self,v):
        X,N,_=self.shape(v[:,:2]);Y=self.jets(v[:,2:])[:,0];ch=Y-X;d=np.sum(ch*ch,axis=1)
        val=2*self.r*np.abs((N*ch).sum(1))/np.maximum(1.e-28,d)
        return np.where(d>(self.r*.05)**2,val,-1.)

    def diameter(self,v):
        X=self.jets(v[:,:2])[:,0];Y=self.jets(v[:,2:])[:,0]
        return np.linalg.norm(Y-X,axis=1)


def distinct_candidates(coord,score,count=14,sep=.017):
    out=[];ids=[]
    for i in np.argsort(-score):
        if out:
            a=np.abs((coord[i]-np.array(out)+.5)%1.-.5)
            if np.min(np.linalg.norm(a,axis=1))<sep:continue
        out.append(coord[i]);ids.append(i)
        if len(out)>=count:break
    return coord[ids],score[ids]


def refine(seeds,fun,spacing,iterations=12):
    # A coordinate pattern search retains the largest actual value from every tested physical position.
    p=np.asarray(seeds).copy();v=fun(p);d=p.shape[1];axes=np.r_[np.eye(d),-np.eye(d)]
    for _ in range(iterations):
        trial=(p[:,None]+axes[None]*spacing)%1
        values=fun(trial.reshape(-1,d)).reshape(len(p),len(axes))
        idx=values.argmax(1);take=values[np.arange(len(p)),idx]>v
        v[take]=values[np.arange(len(p)),idx][take];p[take]=trial[np.arange(len(p)),idx][take]
        spacing=spacing*(.78 if np.any(take) else .53)
    return p,v


def contacts(st,shape=(101,109),endpoint=False):
    z=grid(*shape,.283).reshape(-1,2)
    X,N,k=st.shape(z);sp=.65/min(shape);f=st.r*np.abs(k).max(1)
    fc,_=distinct_candidates(z,f,18);fc,fv=refine(fc,st.focal,sp)
    tree=cKDTree(X);ball_candidates=[];ball_values=[];li=np.arange(len(z));cut=(st.r*.05)**2
    for sign in (1.,-1.):
        run=np.maximum((sign*k).max(1),.12);work=li
        for _ in range(12):
            if len(work)==0:break
            _,ii=tree.query(X[work]+sign*N[work]/run[work,None],k=12)
            src=np.repeat(work,ii.shape[1]);jj=ii.ravel();diff=X[jj]-X[src];d2=np.sum(diff*diff,axis=1)
            good=d2>cut;vv=2*sign*np.sum(diff[good]*N[src[good]],axis=1)/d2[good]
            s=src[good];q=jj[good]
            if len(vv):
                keep=np.argsort(-vv)[:min(200,len(vv))]
                ball_candidates.append(np.c_[z[s[keep]],z[q[keep]]]);ball_values.append(vv[keep]*st.r)
            ratio=np.where(d2>1e-25,2*sign*np.sum(diff*N[src],axis=1)/np.maximum(d2,1e-25),-1).reshape(ii.shape)
            best=ratio.max(1);take=best>run[work]+1e-10;run[work]=np.maximum(best,run[work]);work=work[take]
    if ball_candidates:
        bc,_=distinct_candidates(np.vstack(ball_candidates),np.concatenate(ball_values),24)
        bc,bv=refine(bc,st.ball,sp)
    else:bc=np.empty((0,4));bv=np.array([])
    dc=np.empty((0,4));dv=np.array([])
    if endpoint:
        hull=ConvexHull(X).vertices;x=X[hull];li=[];ra=[]
        for a in np.array_split(np.arange(len(x)),max(1,len(x)//150)):
            d=cdist(x[a],x,'sqeuclidean');q=np.argsort(d.ravel())[-32:];i,j=np.unravel_index(q,d.shape)
            li.append(np.c_[z[hull[a[i]]],z[hull[j]]]);ra.append(np.sqrt(d[i,j]))
        dc,_=distinct_candidates(np.vstack(li),np.concatenate(ra),12)
        dc,dv=refine(dc,st.diameter,sp)
    return dict(focal_sites=fc,focal=fv,ball_pairs=bc,ball=bv,diameter_pairs=dc,diameter=dv)
