"""Exact material Gram, Hodge, focal, point-pair and signed motion rows in the projected whole-world covector controls."""
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from covector_world import IJ,product,dot,invsqrt,array,structure

class Fourier:
    def __init__(self,m=4):
        self.wave=np.array([(i,j) for i in range(-m,m+1) for j in range(-m,m+1)
            if (i>0 or i==0 and j>0) and i*i+j*j<=m*m])
        self.size=1+2*len(self.wave)
    def jets(self,z):
        w=self.wave*(2j*np.pi);e=np.exp(z@w.T)/(1+np.sum(self.wave**2,axis=1))
        val={}
        for i,j in IJ:
            q=e*(w[:,0]**i*w[:,1]**j)[None,:]/(2 if (i,j) in [(2,0),(0,2)] else 1)
            val[i,j]=np.c_[np.full(len(z),float(i+j==0)),q.real,q.imag]
        return val

def frame(W):
    u={(i,j):(i+1)*W[i+1,j] for i,j in IJ};v={(i,j):(j+1)*W[i,j+1] for i,j in IJ}
    C=product(u,v,np.cross);r=invsqrt(product(C,C,dot));N=product(C,r)
    return [product(product(v,N,np.cross),r),product(product(N,u,np.cross),r),N]

def world_columns(w,z,basis):
    a=w.jets(z);F=array(a);b=basis.jets(z)
    dirs=[]
    for U in frame(a):
        U={i:x[:,None,:] for i,x in U.items()};scalar={i:v[:,:,None] for i,v in b.items()}
        dirs.append(array(product(U,scalar)))
    return F,np.concatenate(dirs,axis=2)

def gram_columns(F,V):
    T=F[:,1:3];d=V[:,1:3]
    u=np.einsum('pai,pbhi->pabh',T,d)
    return u+u.swapaxes(1,2)

def gram_direct(W,basis,z):
    G,B,C=structure(W);F=basis.jets(z);q=F[0,0];n=len(z);h=q.shape[1];dg=np.zeros((n,2,2,3*h))
    for j,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        for k in (0,1):
            val=-2*C[:,j,k,None]*q
            if b==k:val+=F[1-a,a]
            if a==k:val+=F[1-b,b]
            dg[:,a,b,k*h:(k+1)*h]=dg[:,b,a,k*h:(k+1)*h]=val
        dg[:,a,b,2*h:]=dg[:,b,a,2*h:]=-2*B[:,j,None]*q
    return G,dg

def hodge_rows(o,dg):
    n=o.density.size;D=o.D.reshape(n,2,2);iG=o.inverse.reshape(n,2,2);rho=o.density.ravel()
    V=iG@D;dotu=D.swapaxes(1,2)@V;gs=[]
    for k in (0,1):
        v=rho[:,None,None]*(.5*iG*dotu[:,0,k,None,None]-V[:,:,0,None]*V[:,None,:,k])
        gs.append(np.einsum('pab,pabh->h',v,dg)/n)
    gs.append(np.einsum('pab,pabh,p->h',iG,dg,.5*rho/rho.mean())/n)
    return np.array(gs)

def normalized_shape(G):
    ell=np.linalg.slogdet(G)[1]/2
    S=G/np.exp(ell)[...,None,None];ab=np.stack([.5*(S[...,0,0]-S[...,1,1]),S[...,0,1]],-1)
    return ell,S,ab

def retained_pairs(G):
    ell,S,ab=normalized_shape(G);nt,nz=ell.shape;ids=np.arange(nz)
    top=np.zeros(nz);high=np.zeros(nz,int);low=np.zeros(nz,int)
    c=.5*(S[...,0,0]+S[...,1,1])
    for i in range(nt):
        for j in range(i):
            h=2*np.arcsinh(.5*np.sqrt(np.maximum(0,((ab[i]-ab[j])**2).sum(1)-(c[i]-c[j])**2)))
            d=abs(ell[i]-ell[j])+h;ix=d>top;sg=ell[i]>ell[j]
            top[ix]=d[ix];high[ix]=np.where(sg[ix],i,j);low[ix]=np.where(sg[ix],j,i)
    h=top-(ell[high,ids]-ell[low,ids]);M=S[high,ids]-np.exp(h)[:,None,None]*S[low,ids]
    a=M[ids,np.argmax(np.linalg.norm(M,axis=2),axis=1)];v=np.c_[-a[:,1],a[:,0]]
    n=np.linalg.norm(v,axis=1);v/=np.maximum(n[:,None],1e-15);v[n<1e-15]=[1,0]
    return top,high,low,v

def geometric_rows(w,z,basis,cap,endpoint):
    src=w.jets(z,False);F=array(src);X=F[:,0];T=F[:,1:3];H=F[:,[3,4,4,5]].reshape(-1,2,2,3)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];G=T@T.swapaxes(1,2);iG=np.linalg.inv(G)
    B=np.einsum('pd,pabd->pab',N,H);Q=np.linalg.inv(np.linalg.cholesky(G));k,U=np.linalg.eigh(Q@B@Q.swapaxes(1,2))
    nj=np.argmax(abs(k),axis=1);kap=k[np.arange(len(z)),nj];r=cap/10
    ii=np.argpartition(abs(kap),-60)[-60:]
    tree=cKDTree(X);aa=[];bb=[];bv=[]
    for sg in (-1,1):
        _,j=tree.query(X+sg*r*N,k=10);i=np.repeat(np.arange(len(z)),10);j=j.ravel();ok=i!=j
        i,j=i[ok],j[ok];y=X[j]-X[i];val=2*r*abs((N[i]*y).sum(1))/(y*y).sum(1)
        take=np.argpartition(val,-60)[-60:];aa.extend(i[take]);bb.extend(j[take]);bv.extend(val[take])
    a=np.array(aa);b=np.array(bb);bv=np.array(bv);u=np.zeros(0,int);v=u
    if endpoint:
        hull=ConvexHull(X).vertices;x=X[hull];cand=[]
        for ix in np.array_split(np.arange(len(x)),max(1,len(x)//120)):
            d=cdist(x[ix],x,'sqeuclidean');idx=np.argpartition(d.ravel(),-40)[-40:];i,j=np.unravel_index(idx,d.shape)
            cand.extend(zip(d.ravel()[idx],hull[ix[i]],hull[j]))
        cand=sorted(cand,reverse=True)[:40];u=np.array([c[1] for c in cand]);v=np.array([c[2] for c in cand])
    ids=np.unique(np.r_[ii,a,b,u,v]);_,V=world_columns(w,z[ids],basis)
    def at(index):return V[np.searchsorted(ids,index)]
    stat=[];rows=[]
    dN=-np.einsum('pah,pab,pbd->phd',np.einsum('pahd,pd->pah',V[:,1:3],N[ids]),iG[ids],T[ids])
    def dn(index):return dN[np.searchsorted(ids,index)]
    vv=np.einsum('pji,pj->pi',Q[ii],U[ii,:,nj[ii]]);ss=vv[:,:,None]*vv[:,None,:]
    field=at(ii);hp=field[:,[3,4,4,5]].reshape(len(ii),2,2,-1,3)
    dk=np.einsum('pab,pabhd,pd->ph',ss,hp,N[ii])+np.einsum('pab,pabd,phd->ph',ss,H[ii],dn(ii))
    dk-=kap[ii,None]*np.einsum('pab,pabh->ph',ss,gram_columns(F[ii],field))
    stat.extend(r*abs(kap[ii])-.9988);rows.extend(r*np.sign(kap[ii])[:,None]*dk)
    y=X[b]-X[a];d=(y*y).sum(1);h=(y*N[a]).sum(1);dy=at(b)[:,0]-at(a)[:,0]
    dh=np.einsum('phd,pd->ph',dn(a),y)+np.einsum('pd,phd->ph',N[a],dy)
    db=2*r*np.sign(h)[:,None]*dh/d[:,None]-2*bv[:,None]*np.einsum('pd,phd->ph',y,dy)/d[:,None]
    stat.extend(bv-.9988);rows.extend(db)
    if endpoint:
        y=X[v]-X[u];leny=np.linalg.norm(y,axis=1);dy=at(v)[:,0]-at(u)[:,0]
        dd=np.einsum('pd,phd->ph',y,dy)/(cap*leny[:,None])
        if endpoint<0:stat.extend(leny/cap-.99997);rows.extend(dd)
        else:stat.append(1.025-leny[0]/cap);rows.append(-dd[0])
    return np.array(stat),np.array(rows)
