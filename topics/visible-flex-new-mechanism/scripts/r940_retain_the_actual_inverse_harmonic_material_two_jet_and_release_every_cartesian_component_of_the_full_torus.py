"""True material second jets and a local periodic spatial displacement with exact ordinary and opposite normal-ball loads."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix

import graph
import fullpull
import solve as original
import active
import mass

TAU=2*np.pi
NU,NV=10,12
NC=NU*NV*3
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def tensor_weights(x,n):
    b=BSpline.basis_element(np.arange(7.),extrapolate=False)
    d=(x[:,None]*n-np.arange(n)[None,:]+n/2)%n-n/2+3
    return [np.nan_to_num(b(d,nu=k))*n**k for k in range(3)]


class Grid:
    def __init__(self,n,m,offset):
        self.shape=(n,m)
        self.y=mass.grid(n,m,offset).reshape(-1,2)/TAU
        a,b=tensor_weights(self.y[:,0],NU),tensor_weights(self.y[:,1],NV)
        self.b=[csr_matrix((a[i][:,:,None]*b[j][:,None,:]).reshape(len(self.y),-1)) for i,j in ORD]
        if abs(np.asarray(self.b[0].sum(1)).ravel()-1).max()>1e-12:raise ArithmeticError('periodic partition')

    def change(self,c):
        z=c.reshape(NU*NV,3)
        return np.stack([e@z for e in self.b],axis=1)


@lru_cache(maxsize=16)
def grid(n,m,off):return Grid(n,m,off)


class Family:
    def __init__(self,src):
        a=np.load(src/'whole-physical-normal-graph-metrics-and-same-harmonic-atlas.npz')
        b=np.load(src/'complete-65-time-normal-graph-actual-marked-tensors.npz')
        self.model=original.Family(src)
        self.init=PchipInterpolator(a['control_time'],a['controls'],axis=0)
        self.late=b['corrections'];self.target=self.model.area
        self.chart={};self.bases={}

    def at(self,t):
        if t not in self.chart:
            v=active.hats(t)@self.late;coef=self.init(t)+v[:-2]
            surf=graph.Surface(self.model.seed(float(t)),coef,self.target,(57,65))
            self.chart[t]=(surf,t*original.SHIFT+v[-2:])
        return self.chart[t]

    def base(self,t,g):
        key=(t,id(g))
        if key not in self.bases:
            surf,shift=self.at(t);Y=[]
            for param in np.array_split(g.y,max(1,(len(g.y)+550)//551)):
                m=fullpull.Material(surf,param+shift)
                T=m.inv.swapaxes(-1,-2)@m.T
                C=TAU**2*m.w[:,[3,4,4,5]].reshape(-1,2,2,3)
                C-=np.einsum('pld,plab->pabd',T,m.H)
                H=np.einsum('pai,pabd,pbj->pijd',m.inv,C,m.inv,optimize=True)
                Y.append(np.stack([m.w[:,0],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]],axis=1))
            self.bases[key]=np.concatenate(Y)
        return self.bases[key]


class State:
    def __init__(self,family,t,c):
        self.family=family;self.t=t;self.c=c
        a=grid(57,73,.217)
        w=family.base(t,a)+a.change(c);T=w[:,1:3];g=T@T.swapaxes(-1,-2)
        d=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=-1);self.actual_area=d.mean()
        self.scale=np.sqrt(family.target/self.actual_area)
        q=d[:,None,None]*(np.linalg.inv(g)@T)/d.sum()
        self.dlogscale=-.5*(a.b[1].T@q[:,0]+a.b[2].T@q[:,1]).ravel()

    def jets(self,g):return self.scale*(self.family.base(self.t,g)+g.change(self.c))

    def load(self,g,ids,L,W):
        raw=np.zeros((NU*NV,3));ids=np.asarray(ids,int)
        for j in range(6):
            if np.any(L[:,j]):raw+=g.b[j][ids].T@L[:,j]
        return self.scale*raw.ravel()+np.sum(L*W[ids])*self.dlogscale

    def metric(self,g):
        W=self.jets(g);return W,mass.pack(W[:,1:3]@W[:,1:3].swapaxes(-1,-2))

    def metric_row(self,g,idx,packed,W):
        q=np.array([[packed[0],.5*packed[1]],[.5*packed[1],packed[2]]])
        L=np.zeros((1,6,3));L[0,1:3]=2*q@W[idx,1:3]
        return self.load(g,[idx],L,W)

    def geometry(self,gr,r=None,rows=False):
        W=self.jets(gr);X=W[:,0];T=W[:,1:3];G=T@T.swapaxes(-1,-2)
        norm=np.cross(T[:,1],T[:,0]);jac=np.linalg.norm(norm,axis=1);N=norm/jac[:,None]
        S=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pijd,pd->pij',S,N)
        I=np.linalg.inv(np.linalg.cholesky(G));k,v=np.linalg.eigh(I@B@I.swapaxes(-1,-2));ii=np.arange(len(X))
        m=np.argmax(abs(k),axis=1);e=np.einsum('pji,pj->pi',I,v[ii,:,m]);k=k[ii,m]
        H=ConvexHull(X).vertices;ds=squareform(pdist(X[H]));i,j=H[np.array(np.unravel_index(np.argmax(ds),ds.shape))]
        D=np.linalg.norm(X[i]-X[j]);r=D/10 if r is None else r
        dtree=cKDTree(X);test=[]
        for kind,cen,tr in ((-1,X-r*N,dtree),(1,X+r*N,dtree),(2,X+r*N,cKDTree(X-r*N))):
            d,idx=tr.query(cen,k=7);a=np.repeat(ii,7);b=idx.ravel();mask=a!=b;a=a[mask];b=b[mask]
            z=X[a]-X[b];n=N[a]+N[b] if kind==2 else kind*N[a];d2=np.sum(z*z,axis=1)
            w=z+r*n;n2=4 if kind==2 else 1
            score=(np.sum(w*w,axis=1)-n2*r*r)/np.maximum(d2,1e-15)
            low=np.argsort(score)[:7]
            gap=d.min()-(2 if kind==2 else 1)*r
            test.append((float(gap),[(kind,int(a[l]),int(b[l]),float(score[l])) for l in low]))
        info=dict(D=float(D),focal=float(r*np.max(abs(k))),ball=min(gap for gap,_ in test),
                  distinct=float(min(v for gap,Q in test for kind,a,b,v in Q)),
                  area_error=float(jac.mean()-self.family.target),min_material_jac=float(jac.min()))
        if not rows:return info
        q=(X[i]-X[j])/D;force=np.zeros((2,6,3));force[:,0]=[q,-q]
        dD=self.load(gr,[i,j],force,W);fc=[];bc=[]
        for a in np.argsort(abs(k))[-16:]:
            E=e[a];curve=np.einsum('i,j,ijd->d',E,E,S[a]);Gm=np.linalg.inv(G[a])
            conn=Gm@(T[a]@curve);p=E@T[a];L=np.zeros((1,6,3))
            for j in range(2):L[0,j+1]=-conn[j]*N[a]-2*k[a]*E[j]*p
            L[0,3:]=np.array([E[0]**2,2*E[0]*E[1],E[1]**2])[:,None]*N[a]
            fc.append((abs(k[a]),np.sign(k[a])*self.load(gr,[a],L,W)))
        for gap,cc in test:
            for kind,a,b,score in cc:
                z=X[a]-X[b];d2=z@z;n=N[a]+N[b] if kind==2 else kind*N[a];w=z+r*n
                force=2*(w-score*z)/d2;L=np.zeros((2,6,3));L[:,0]=[force,-force]
                for j,(p,sg) in enumerate(((a,1 if kind==2 else kind),(b,1 if kind==2 else 0))):
                    coef=-2*r*sg*np.linalg.solve(G[p],T[p]@w)/d2
                    L[j,1:3]=coef[:,None]*N[p]
                dr=2*(w@n-(4 if kind==2 else 1)*r)/d2
                bc.append((score,self.load(gr,[a,b],L,W),dr))
        return info,(dD,fc,bc)
