"""Disjoint true ambient scalar patches with exact ambient jets and a uniform global line-derivative bound."""
import numpy as np



def gauges(e,u,v):
    def peak(d):return 10*(d/(d+8))**(d/2)*(8/(d+8))**4
    ne,nu,nv=(np.linalg.norm(a) for a in (e,u,v));du,dv=abs(e@u),abs(e@v)
    # Keep the longitudinal terms even for frames imported as rounded numbers.
    return np.array((ne*peak(1),ne*nu*peak(2)+du,ne*nv*peak(2)+dv,
            ne*nu*nu*peak(3)/2+nu*du,ne*nu*nv*peak(3)+nu*dv+nv*du,
            ne*nv*nv*peak(3)/2+nv*dv))


def tangent_frame(n,v):
    n=np.asarray(n);n=n/np.linalg.norm(n)
    p=v-(v@n)*n
    if np.linalg.norm(p)<1e-9:
        t=np.eye(3)[np.argmin(abs(n))];p=t-(t@n)*n
    p=p/np.linalg.norm(p);q=np.cross(n,p)
    return n,p,q


def disjoint(centers,radii,lo,hi):
    D=centers[:,None,:]-centers[None,:,:]
    gaps=np.linalg.norm(D,axis=2)-radii[:,None]-radii[None,:]
    np.fill_diagonal(gaps,np.inf)
    if np.min(radii)<=0 or np.min(centers[:,2]-radii-lo)<=0 or np.min(hi-centers[:,2]-radii)<=0 or gaps.min()<=0:
        raise ValueError('The compact spatial repair regions are not strictly disjoint from each other and both collars')
    return float(gaps.min())


def local(s,R,i,j):
    q=1-(s*s).sum(axis=1);q=np.maximum(0,q)
    chi=q**5;dc=-10*q[:,None]**4*s
    Hc=80*q[:,None,None]**3*s[:,:,None]*s[:,None,:]-10*q[:,None,None]**4*np.eye(3)
    a=s@i;b=s@j;zero=np.zeros(len(s));one=zero+1
    B=np.stack((one,a,b,.5*a*a,a*b,.5*b*b),axis=1)
    G=np.stack((zero[:,None]*i,one[:,None]*i,one[:,None]*j,a[:,None]*i,b[:,None]*i+a[:,None]*j,b[:,None]*j),axis=1)
    H=np.zeros((6,3,3));H[3]=np.outer(i,i);H[4]=np.outer(i,j)+np.outer(j,i);H[5]=np.outer(j,j)
    return (R*chi[:,None]*B,
            dc[:,None,:]*B[:,:,None]+chi[:,None,None]*G,
            (Hc[:,None]*B[:,:,None,None]+dc[:,None,:,None]*G[:,:,None,:]+dc[:,None,None,:]*G[:,:,:,None]+chi[:,None,None,None]*H)/R)


class Patches:
    def __init__(self,F,definition):
        self.F=F;self.centers,self.radii,self.axes,self.first,self.second=definition
        self.size=6*len(self.centers);self.ns=len(F['X'])
        self.index=np.full(self.ns,-1,dtype=int);self.sub=np.full(self.ns,-1,dtype=int);self.data=[]
        for k,(c,r,n,i,j) in enumerate(zip(*definition)):
            s=(F['X']-c)/r;ids=np.flatnonzero((s*s).sum(axis=1)<1.)
            if np.any(self.index[ids]>=0):raise ValueError('Overlapping centers at the retained surface')
            self.index[ids]=k;self.sub[ids]=np.arange(len(ids));self.data.append((ids,*local(s[ids],r,i,j)))

    def read(self,coeff):
        c=np.asarray(coeff).reshape(-1,6);F=self.F
        f=np.zeros(self.ns);g=np.zeros((self.ns,3));H=np.zeros((self.ns,3,3));e=np.zeros((self.ns,3))
        for k,(ids,vals,gr,hh) in enumerate(self.data):
            f[ids]=vals@c[k];g[ids]=np.einsum('nmc,m->nc',gr,c[k]);H[ids]=np.einsum('nmcd,m->ncd',hh,c[k]);e[ids]=self.axes[k]
        rate=1+np.einsum('ni,ni->n',e,g);ne=np.einsum('ni,ni->n',F['N'],e)
        n=rate[:,None]*F['N']-ne[:,None]*g;a=np.linalg.norm(n,axis=1);N=n/a[:,None]
        T=F['T'];Z=T+np.einsum('nij,nj->ni',T,g)[:,:,None]*e[:,None,:]
        h=np.einsum('nim,nmk,njk->nij',T,H,T)
        D=rate[:,None,None]*F['II']-ne[:,None,None]*h;G=Z@Z.transpose(0,2,1);b=D/a[:,None,None]
        invL=np.linalg.inv(np.linalg.cholesky(G));K,V=np.linalg.eigh(invL@b@invL.transpose(0,2,1))
        Y=dict(X=F['X']+f[:,None]*e,T=Z,frame=Z,G=G,I=G,N=N,n=n,D=D,area_factor=a,II=b,K=K,
               V=invL.transpose(0,2,1)@V,inv=np.linalg.inv(G),rate=rate)
        if 'acc' in F:Y['acc']=F['acc']+(h+np.einsum('nijk,nk->nij',F['acc'],g))[:,:,:,None]*e[:,None,None,:]
        return Y

    def site(self,i):
        k=self.index[i]
        if k<0:return -1,None,None,None,None
        _,f,g,H=self.data[k];jj=self.sub[i]
        return k,self.axes[k],f[jj],g[jj],H[jj]

    def area_gradient(self,Y,weights):
        a=np.zeros((len(self.data),6))
        for k,(idx,_,gr,__) in enumerate(self.data):
            U=self.F['N'][idx];N=Y['N'][idx];e=self.axes[k]
            q=(U*N).sum(axis=1)[:,None]*e-(U@e)[:,None]*N
            a[k]=np.einsum('n,ni,nmi->m',weights[idx],q,gr)
        return a.ravel()

    def stress(self,Y,S):
        # S is the complete cotangent against dY in its two material directions.
        a=np.zeros((len(self.data),6))
        for k,(idx,_,gr,__) in enumerate(self.data):
            d=S[idx]@self.axes[k]
            q=np.einsum('ni,nij->nj',d,self.F['T'][idx])
            a[k]=np.einsum('ni,nmi->m',q,gr)
        return a.ravel()
