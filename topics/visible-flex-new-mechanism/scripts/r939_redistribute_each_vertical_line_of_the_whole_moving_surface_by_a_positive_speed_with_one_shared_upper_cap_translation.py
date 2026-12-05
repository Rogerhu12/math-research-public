"""Smooth vertical-line redistributions with a common rigid displacement of the full upper cap."""
import numpy as np
from scipy.interpolate import BSpline


def softmax_line(value,centers,width):
    c=np.asarray(centers,dtype=float)
    if width<=0 or len(c)<2:raise ValueError('Horizontal partition parameters are degenerate')
    q=(value[:,None]*c-c*c/2)/width**2
    q-=q.max(axis=1)[:,None];w=np.exp(q);w/=w.sum(axis=1)[:,None]
    mean=w@c;d=(c-mean[:,None])/width**2
    return w,w*d,w*(d*d-(w*d*d).sum(axis=1)[:,None])


class Basis:
    def __init__(self,X,zgrid,xcenters,ycenters,wx,wy):
        if len(zgrid)<3 or np.min(np.diff(zgrid))<=0:raise ValueError('Specify increasing true heights')
        zs=np.r_[[zgrid[0]]*5,zgrid,[zgrid[-1]]*5]
        b=BSpline(zs,np.eye(len(zs)-6),5,extrapolate=False);prim=b.antiderivative()
        z=np.clip(X[:,2],zgrid[0],zgrid[-1])
        J=(prim(z)-prim(zgrid[0]))[:,3:-3]
        m=(prim(zgrid[-1])-prim(zgrid[0]))[3:-3];self.m=m
        B=b(z)[:,3:-3];Bp=b(z,1)[:,3:-3]
        out=(X[:,2]<=zgrid[0])|(X[:,2]>=zgrid[-1]);B[out]=0;Bp[out]=0
        # The last radial coefficient is dependent, removing one exact null vector per fiber.
        m0=m/m.sum();self.u=[];self.w=[]
        for v in (J,B,Bp):
            t=v.sum(axis=1)/m.sum();self.u.append(t)
            self.w.append((v-t[:,None]*m)[:,:-1])
        xx=softmax_line(X[:,0],xcenters,wx);yy=softmax_line(X[:,1],ycenters,wy)
        self.wx,self.wy=xx,yy
        self.shape=(len(m)-1,len(xcenters),len(ycenters));self.size=int(np.prod(self.shape))
        self.ns=len(X)

    def rate_controls(self,C,d):
        C=np.asarray(C).reshape(self.shape)
        C=np.concatenate((C,np.zeros_like(C[:1])),axis=0)
        mu=np.einsum('i,ijk->jk',self.m,C)/self.m.sum()
        return 1+C-mu+d/self.m.sum()

    def _one(self,C,d,i,j,k):
        return (np.einsum('ni,ijk,nj,nk->n',self.w[k],C,self.wx[i],self.wy[j],optimize=True)
                +(d*self.u[k] if i==j==0 else 0))

    def evaluate(self,C,d):
        C=np.asarray(C).reshape(self.shape)
        f=self._one(C,d,0,0,0)
        g=np.column_stack((self._one(C,d,1,0,0),self._one(C,d,0,1,0),self._one(C,d,0,0,1)))
        H=np.empty((self.ns,3,3))
        for a,b,(i,j,k) in ((0,0,(2,0,0)),(0,1,(1,1,0)),(0,2,(1,0,1)),(1,1,(0,2,0)),(1,2,(0,1,1)),(2,2,(0,0,2))):
            H[:,a,b]=H[:,b,a]=self._one(C,d,i,j,k)
        return f,g,H

    def _small(self,x,i,j,k):
        return np.r_[(self.w[k][x,:,None,None]*self.wx[i][x,None,:,None]*self.wy[j][x,None,None,:]).ravel(),
                     self.u[k][x] if i==j==0 else 0.]

    def site(self,x):
        z=self._small(x,0,0,0)
        g=np.stack((self._small(x,1,0,0),self._small(x,0,1,0),self._small(x,0,0,1)),axis=1)
        H=np.empty((len(z),3,3))
        for a,b,(i,j,k) in ((0,0,(2,0,0)),(0,1,(1,1,0)),(0,2,(1,0,1)),(1,1,(0,2,0)),(1,2,(0,1,1)),(2,2,(0,0,2))):
            H[:,a,b]=H[:,b,a]=self._small(x,i,j,k)
        return z,g,H

    def pull_gradient(self,S):
        def adj(s,i,j,k):
            return np.einsum('n,ni,nj,nk->ijk',s,self.w[k],self.wx[i],self.wy[j],optimize=True)
        C=adj(S[:,0],1,0,0)+adj(S[:,1],0,1,0)+adj(S[:,2],0,0,1)
        return np.r_[C.ravel(),S[:,2]@self.u[1]]
