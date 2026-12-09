"""Sparse coefficient rows for the full relative log metric, signed focal pencils and rolling pairs."""
import numpy as np
from scipy import sparse

tr=lambda a:a.swapaxes(-1,-2)
COMPONENTS=np.array([[[.5,0.],[0.,.5]],[[.5,0.],[0.,-.5]],[[0.,.5],[.5,0.]]])


class LocalRows:
    def __init__(self, model):
        self.m=model
        self.X=model.X
        self.nvar=int(model.nvars)
        self.nd=int(model.nd)
        self.space=model.shape[1]
        self.B=[];self.I=[]
        for p in range(len(model.L)):
            union=np.unique(np.concatenate([b.indices[b.indptr[p]:b.indptr[p+1]] for b in model.B[:6]]))
            self.I.append(union)
            self.B.append(np.stack([b[p:p+1,union].toarray()[0] for b in model.B[:6]]))
        self.S=[]
        for p in range(len(model.L)):
            d=model.D[p:p+1];self.S.append((d.indices.copy(),d.data.copy()))
        zero=model.X[:,:,1:3]
        geom=zero@tr(zero);self.ginv=np.linalg.inv(geom)
        self.gwhite=np.linalg.inv(np.linalg.cholesky(geom))
        v=np.cross(zero[:,:,0],zero[:,:,1]);self.n=v/np.linalg.norm(v,axis=-1,keepdims=True)
        b=np.einsum("tpc,tpkc->tpk",self.n,model.X[:,:,3:])
        self.II=b[:,:,[0,1,1,2]].reshape(*b.shape[:2],2,2)
        self.shape=self.gwhite@self.II@tr(self.gwhite)
        self.Q=[[int(k) for k in np.flatnonzero(row)] for row in model.W]
    def row(self,t,sites,shared=None):
        indices=[];values=[]
        for p,loads in sites:
            # loads is the Euclidean covector on [X,X1,X2,X11,X12,X22].
            k=self.I[p];v=(self.B[p].T@loads).ravel()
            for i in self.Q[t]:
                indices.extend((3*(i*self.space+k[:,None])+np.arange(3)[None]).ravel())
                values.extend(self.m.W[t,i]*v)
        if shared is not None:
            p,a=shared;k,v=self.S[p]
            indices.extend((self.nd+3*k[:,None]+np.arange(3)).ravel());values.extend((v[:,None]*a).ravel())
        out=sparse.csr_matrix((values,(np.zeros(len(values),int),indices)),shape=(1,self.nvar))
        out.eliminate_zeros()
        return out
    def log(self,t,p):
        m=self.m;U=m.U[t,p];C=m.C[t,p];T=m.T[t,p]
        out=[]
        for A in COMPONENTS:
            Q=U@(m.kernel[t,p]*(U.T@A@U))@U.T
            loads=np.zeros((6,3));loads[1:3]=2*m.L[p].T@Q@T
            h=-(Q@C+C@Q)/2
            out.append(self.row(t,[(p,loads)],(p,np.array([h[0,0],np.sqrt(2)*h[0,1],h[1,1]]))))
        v=np.einsum("kij,ij->k",COMPONENTS,m.R[t,p])
        return v,sparse.vstack(out,format="csr")
    def focal(self,t,p,sign,r):
        w=self.X[t,p];T=w[1:3];n=self.n[t,p];L=self.gwhite[t,p]
        b=np.eye(2)+sign*r*self.shape[t,p]
        out=[]
        for A in COMPONENTS:
            M=L.T@A@L;weights=np.array([M[0,0],2*M[0,1],M[1,1]])
            normal_load=weights@w[3:]
            a=np.zeros((6,3));a[1:3]=2*M@T-sign*r*(self.ginv[t,p]@T@normal_load)[:,None]*n
            a[3:]=sign*r*weights[:,None]*n
            out.append(self.row(t,[(p,a)]))
        return np.einsum("kij,ij->k",COMPONENTS,b),sparse.vstack(out,format="csr")
    def ball(self,t,p,q,s,r):
        if p==q:raise ValueError("distinct foot points required")
        d=self.X[t,q,0]-self.X[t,p,0];dd=d@d
        if dd<1.e-20:raise ArithmeticError("spatially coincident distinct stations")
        n=self.n[t,p];T=self.X[t,p,1:3]
        v=(2*s*r*n-2*d)/dd
        a=np.zeros((6,3));z=np.zeros_like(a);a[0]=-v;z[0]=v
        a[1:3]=(-2*s*r/dd)*(self.ginv[t,p]@T@d)[:,None]*n
        return float(2*s*r*(n@d)/dd-1),self.row(t,[(p,a),(q,z)])
    def distance(self,t,p,q):
        d=self.X[t,q,0]-self.X[t,p,0];a=np.zeros((6,3));z=np.zeros_like(a)
        length=np.linalg.norm(d)
        if length<=0:raise ArithmeticError("a true marked length must be positive")
        z[0]=d/length;a[0]=-z[0]
        return float(length),self.row(t,[(p,a),(q,z)])


def verify(system,r):
    m=system.m
    rng=np.random.default_rng(330917)
    v=rng.standard_normal(m.nvars);v/=np.max(abs(v));c,h=m.parts(v)
    dw=m.spatial(c);dlog=m.jvp(v)
    worst=0.
    for t,p,q in ((0,0,1),(len(m.W)//2,5,len(m.L)//2),(len(m.W)-1,len(m.L)-1,2)):
        _,J=system.log(t,p)
        expected=np.einsum("kij,ij->k",COMPONENTS,dlog[t,p])
        worst=max(worst,float(np.max(abs(J@v-expected))/(1+abs(expected).max())))
        eps=1.e-6/(1+np.linalg.norm(system.gwhite[t,p]@dw[t,p,1:3]))
        for s in (-1,1):
            _,J=system.focal(t,p,s,r);f,row=system.ball(t,p,q,s,r)
            d0=system.X[t,q,0]-system.X[t,p,0];sq=d0@d0
            def quantities(a):
                w=system.X[t,p]+a*dw[t,p];T=w[1:3];n=np.cross(T[0],T[1]);n/=np.linalg.norm(n)
                b=(w[3:]@n)[[0,1,1,2]].reshape(2,2)
                H=system.gwhite[t,p]@(T@T.T+s*r*b)@system.gwhite[t,p].T
                d=system.X[t,q,0]+a*dw[t,q,0]-w[0]
                # The frozen dd only scales the exact constraint numerator.
                return np.r_[np.einsum("kij,ij->k",COMPONENTS,H),(2*s*r*n@d-d@d)/sq]
            truth=(quantities(eps)-quantities(-eps))/(2*eps)
            predicted=np.r_[J@v,row@v]
            worst=max(worst,float(abs(truth-predicted).max()/(1+abs(predicted).max())))
    if worst>7e-6:raise ArithmeticError(("complete physical continuity rows",worst))
    return worst
