"""A Cartesian displacement W(z,beta) with a smooth radial cutoff and a global injectivity budget."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline


def product(A,B):
    return np.einsum('ni,nj->nij',A,B)


def cross_normal(T,previous,original):
    sign=np.sign(np.einsum('ni,ni->n',np.cross(original[:,0],original[:,1]),previous))
    n=np.cross(T[:,0],T[:,1])
    return sign[:,None]*n/np.linalg.norm(n,axis=1)[:,None]


def physical_curvature(T,A,N):
    I=T@T.transpose(0,2,1)
    L=np.linalg.inv(np.linalg.cholesky(I))
    II=-np.einsum('nijk,nk->nij',A,N)
    k,v=np.linalg.eigh(L@II@L.transpose(0,2,1))
    return I,k,L.transpose(0,2,1)@v


class Ambient:
    def __init__(self,lo,hi,relative_knots,angular,radial_cutoff=(.12,.32)):
        if hi<=lo or not 0<radial_cutoff[0]<radial_cutoff[1] or angular<6:
            raise ValueError('Invalid physical support or radial extension')
        t=np.r_[np.repeat(lo,6),lo+(hi-lo)*np.asarray(relative_knots),np.repeat(hi,6)]
        self.knots=t
        self.nr=len(t)-6
        self.rad=BSpline(t,np.eye(self.nr),5,extrapolate=False)
        self.lo,self.hi,self.na=lo,hi,int(angular)
        self.ra,self.rb=radial_cutoff
        self.size=(self.nr-6)*self.na
        self.shape=(self.size,3)

    def bound(self,c):
        """Pointwise Euclidean operator norm bound for the full Cartesian ambient displacement derivative."""
        C=np.zeros((self.nr,self.na,3))
        C[3:-3]=np.asarray(c).reshape(self.nr-6,self.na,3)
        D=5*np.diff(C,axis=0)/(self.knots[6:-1]-self.knots[1:-6])[:,None,None]
        A=(self.na/(2*np.pi))*(np.roll(C,-1,axis=1)-C)
        m=lambda v: float(np.linalg.norm(v,axis=-1).max())
        terms=(m(D),m(A)/self.ra,1.875*m(C)/(self.rb-self.ra))
        return float(np.linalg.norm(terms)),terms

    def make(self,F,second=True):
        return Field(self,F,second)

    def matrices(self,X,T,A,second):
        z=X[:,2]
        r=np.linalg.norm(X[:,:2],axis=1)
        safe=np.maximum(r,self.ra)
        er=X[:,:2]/safe[:,None]
        et=np.c_[-er[:,1],er[:,0]]
        dr=np.einsum('ni,nji->nj',er,T[:,:,:2])
        da=np.einsum('ni,nji->nj',et,T[:,:,:2])/safe[:,None]
        dz=T[:,:,2]
        if second:
            drr=np.einsum('ni,njki->njk',er,A[:,:,:,:2])+safe[:,None,None]*product(da,da)
            daa=(np.einsum('ni,njki->njk',et,A[:,:,:,:2])-product(dr,da)-product(da,dr))/safe[:,None,None]
        t=np.clip((r-self.ra)/(self.rb-self.ra),0.,1.)
        cut=t**3*(10+t*(-15+6*t))
        cut1=30*t**2*(1-t)**2/(self.rb-self.ra)
        cut2=60*t*(1-t)*(1-2*t)/(self.rb-self.ra)**2
        q=(np.arctan2(X[:,1],X[:,0])%(2*np.pi))*self.na/(2*np.pi)
        j=np.floor(q).astype(int)
        f=q-j
        angular=[np.column_stack(((1-f)**3,4-6*f**2+3*f**3,1+3*f+3*f**2-3*f**3,f**3))/6,
                 np.column_stack((-3*(1-f)**2,-12*f+9*f**2,3+6*f-9*f**2,3*f**2))*self.na/(12*np.pi)]
        if second:
            angular.append(np.column_stack((1-f,3*f-2,1-3*f,f))*(self.na/(2*np.pi))**2)
        live=(z>self.lo)&(z<self.hi)&(r>self.ra)
        radial=[self.rad(np.clip(z,self.lo,self.hi),nu=k)[:,3:-3]*live[:,None] for k in range(3 if second else 2)]
        support=np.logical_or.reduce([v!=0 for v in radial])
        ii,jj=np.nonzero(support)
        indices=(jj[:,None]*self.na+(j[ii,None]+np.arange(-1,3))%self.na).ravel()
        rows=np.repeat(ii,4)
        def entry(a,b):
            return radial[a][ii,jj,None]*angular[b][ii]
        def assemble(v):
            return sparse.csr_matrix((v.ravel(),(rows,indices)),shape=(len(X),self.size))
        b=entry(0,0);bz=entry(1,0);ba=entry(0,1)
        S=[assemble(cut[ii,None]*b)]
        for k in range(2):
            S.append(assemble(cut[ii,None]*(dz[ii,k,None]*bz+da[ii,k,None]*ba)+
                              (cut1*dr[:,k])[ii,None]*b))
        if second:
            bzz,bza,baa=entry(2,0),entry(1,1),entry(0,2)
            for k,l in ((0,0),(0,1),(1,1)):
                hess=((dz[:,k]*dz[:,l])[ii,None]*bzz+(dz[:,k]*da[:,l]+da[:,k]*dz[:,l])[ii,None]*bza+
                      (da[:,k]*da[:,l])[ii,None]*baa+A[ii,k,l,2,None]*bz+daa[ii,k,l,None]*ba)
                mixed=((dr[:,k]*dz[:,l]+dr[:,l]*dz[:,k])[ii,None]*bz+
                       (dr[:,k]*da[:,l]+dr[:,l]*da[:,k])[ii,None]*ba)
                cutoff_hess=cut2*dr[:,k]*dr[:,l]+cut1*drr[:,k,l]
                S.append(assemble(cut[ii,None]*hess+cut1[ii,None]*mixed+cutoff_hess[ii,None]*b))
        return S


class Field:
    def __init__(self,space,F,second):
        self.F=F
        self.space=space
        self.B=space.matrices(F['X'],F['T'],F.get('acc'),second)
        self.second=second

    def first(self,c):
        B=self.B;F=self.F
        return F['X']+B[0]@c,F['T']+np.stack((B[1]@c,B[2]@c),axis=1)

    def read(self,c):
        X,T=self.first(c);F=self.F;B=self.B
        if not self.second:
            return dict(X=X,T=T,I=T@T.transpose(0,2,1))
        A=F['acc']+np.stack((B[3]@c,B[4]@c,B[4]@c,B[5]@c),axis=1).reshape(-1,2,2,3)
        N=cross_normal(T,F['N'],F['T'])
        I,K,V=physical_curvature(T,A,N)
        return dict(X=X,T=T,acc=A,N=N,I=I,K=K,rays=V)

    def pull(self,S):
        return np.asarray(self.B[1].T@S[:,0]+self.B[2].T@S[:,1])

    def single(self,k,j):
        return self.B[k].getrow(j).toarray().ravel()

    def bend_row(self,W,j,k):
        T,A,N,I=W['T'][j],W['acc'][j],W['N'][j],W['I'][j]
        v=W['rays'][j,:,k];curvature=W['K'][j,k]
        tv=v@T
        av=np.einsum('i,j,ijk->k',v,v,A)
        rotation=np.linalg.solve(I,T@av)
        b0,b1=(self.single(l,j) for l in (1,2))
        bv=v[0]*b0+v[1]*b1
        bvv=v[0]**2*self.single(3,j)+2*v[0]*v[1]*self.single(4,j)+v[1]**2*self.single(5,j)
        return ((rotation[0]*b0+rotation[1]*b1-bvv)[:,None]*N-
                2*curvature*bv[:,None]*tv)

    def normal_row(self,W,j,vector):
        a=np.linalg.solve(W['I'][j],W['T'][j]@vector)
        return -(a[0]*self.single(1,j)+a[1]*self.single(2,j))[:,None]*W['N'][j]
