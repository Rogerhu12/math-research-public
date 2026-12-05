"""True height-dependent horizontal maps of an embedded annulus and its polar caps."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree

J=np.array([[0.,-1.],[1.,0.]])
E=np.array([[[1.,0.],[0.,0.]],[[0.,0.],[0.,1.]],[[0.,1.],[1.,0.]]])

def apply(M,x):
    return np.einsum('nij,n...j->n...i',M,x)

def rot(th):
    c=np.cos(th);s=np.sin(th)
    return np.stack((c,-s,s,c),axis=1).reshape(-1,2,2)

class Height:
    def __init__(self,lo,hi,knots):
        self.lo=lo;self.hi=hi
        grid=np.r_[np.full(6,lo),lo+(hi-lo)*np.asarray(knots),np.full(6,hi)]
        self.knots=grid;self.b=BSpline(grid,np.eye(len(grid)-6),5)
        self.n=len(grid)-12
    def table(self,z):
        inside=(z>self.lo)&(z<self.hi);x=np.clip(z,self.lo,self.hi)
        basis=np.stack([self.b(x,nu=j)[:,3:-3]*inside[:,None] for j in range(3)])
        d=self.hi-self.lo;t=(x-self.lo)/d
        yaw=np.stack((t**3*(10+t*(-15+6*t)),30*t**2*(1-t)**2/d,60*t*(1-t)*(1-2*t)/d**2))
        return basis,yaw
    def certificate(self,c):
        num=len(self.knots)-6;full=np.zeros((num,5));full[3:-3]=c
        deriv=5*np.diff(full[:,4])/(self.knots[6:num+5]-self.knots[1:num])
        return float(1+min(0,deriv.min())),float(min(np.linalg.eigvalsh(np.eye(2)+np.einsum('ni,ijk->njk',full[:,1:4],E)).ravel()))
    @staticmethod
    def field(tab,c,phase):
        base,yaw=tab;s=np.einsum('knb,bj->knj',base,c)
        theta,v,vp=(s[:,:,0]+phase*yaw)
        B=np.einsum('kni,ijh->knjh',s[:,:,1:4],E);B[0]+=np.eye(2)
        JB=np.einsum('ij,knjh->knih',J,B)
        v=v[:,None,None];vp=vp[:,None,None]
        return rot(theta),B[0],B[1]+v*JB[0],B[2]+2*v*JB[1]+vp*JB[0]-v*v*B[0],s[:,:,4]

def move(F,tab,c,phase):
    O,B,C,D,h=Height.field(tab,c,phase)
    X=F['X'];T=F['T'];A=F['acc'];a=T[:,:,2];aa=A[:,:,:,2];Xh=X[:,:2];Th=T[:,:,:2]
    BY=apply(B,Xh);CY=apply(C,Xh);Ct=apply(C,Th)
    tangent=apply(B,Th)+a[:,:,None]*CY[:,None,:]
    acc=(apply(B,A[:,:,:,:2])+a[:,:,None,None]*Ct[:,None,:,:]+a[:,None,:,None]*Ct[:,:,None,:]
          +aa[:,:,:,None]*CY[:,None,None,:]+(a[:,:,None]*a[:,None,:])[:,:,:,None]*apply(D,Xh)[:,None,None,:])
    Y=np.concatenate((apply(O,BY),(X[:,2]+h[0])[:,None]),axis=1)
    P=np.concatenate((apply(O,tangent),((1+h[1])[:,None]*a)[:,:,None]),axis=2)
    H=np.concatenate((apply(O,acc),((1+h[1])[:,None,None]*aa+h[2,:,None,None]*a[:,:,None]*a[:,None,:])[:,:,:,None]),axis=3)
    G=P@P.transpose(0,2,1);N=np.cross(P[:,0],P[:,1])
    orientation=np.sign(np.einsum('ni,ni->n',np.cross(T[:,0],T[:,1]),F['N']))
    N*=orientation[:,None]/np.linalg.norm(N,axis=1)[:,None]
    II=-np.einsum('nijk,nk->nij',H,N);L=np.linalg.inv(np.linalg.cholesky(G))
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    return dict(X=Y,T=P,acc=H,I=G,N=N,K=K)

def cloud(X,N,hard,r):
    # The actual relative cap yaw breaks the old two separate vertical mirrors.
    # Horizontal half-turn and the reflection in the waist remain exact.
    V=np.vstack((X,hard[0]));n=np.vstack((N,hard[1]));reflection=np.array([1.,1.,-1.])
    V=np.vstack((V,V*reflection));n=np.vstack((n,n*reflection));tree=cKDTree(V)
    pairs=[]
    for sign in (-1.,1.):
        d,i=tree.query(V+sign*r*n,k=16,workers=1)
        mask=np.linalg.norm(V[i]-V[:,None,:],axis=2)>.021
        dd=np.where(mask,d,np.inf);a,b=np.unravel_index(np.argmin(dd),dd.shape)
        pairs.append(dict(depth=float(r-dd[a,b]),source=int(a),target=int(i[a,b]),chord=float(np.linalg.norm(V[a]-V[i[a,b]]))))
    return dict(D=2*np.linalg.norm(V,axis=1).max(),ordered=pairs,points=len(V))

def hard_transform(X,N,height,c,phase):
    O,B,C,_,h=height.field(height.table(X[:,2]),c,phase)
    M=O@B;Y=np.c_[apply(M,X[:,:2]),X[:,2]+h[0]]
    normal=np.linalg.solve(M.transpose(0,2,1),N[:,:2,None])[:,:,0]
    slope=apply(O,apply(C,X[:,:2]));nz=(N[:,2]-np.sum(slope*normal,axis=1))/(1+h[1])
    NN=np.c_[normal,nz];NN/=np.linalg.norm(NN,axis=1)[:,None]
    return Y,NN
