"""Periodic Cartesian tensor splines on the complete R937 core with both material end two-jets clamped."""
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse as sp
from r885_complete_named_scientific_operands import aid,raw,sha
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate


class Basis:
    def __init__(self,breaks,count):
        self.breaks=np.asarray(breaks,float);self.count=int(count)
        if (self.breaks.ndim!=1 or self.breaks.size<5 or self.breaks[0]!=0 or self.breaks[-1]!=1 or
            np.any(np.diff(self.breaks)<=0) or not np.isfinite(self.breaks).all() or self.count<4):
            raise ValueError('invalid radial or angular spline partition')
        knots=np.r_[[0.]*3,self.breaks,[1.]*3];n=len(knots)-4
        # The first and last three control values vanish. Every retained basis has zero end two-jets.
        self.radial=BSpline(knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.radial_count=n-6;self.size=self.radial_count*self.count
        self.name=[list(map(float,self.breaks)),self.count]

    def factors(self,y,p):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        if not np.isfinite(y).all() or not np.isfinite(p).all() or np.any((y<0.)|(y>1.)):
            raise ValueError('spline coordinates are outside the core')
        y=y.ravel();u=np.remainder(p.ravel(),2*np.pi)*self.count/(2*np.pi)
        j=np.floor(u).astype(int);z=u-j;v=1-z;k=self.count/(2*np.pi)
        ang=[np.stack((v**3,4-6*z*z+3*z**3,1+3*z+3*z*z-3*z**3,z**3),1)/6,
             k*np.stack((-v*v/2,-2*z+1.5*z*z,.5+z-1.5*z*z,z*z/2),1),
             k*k*np.stack((v,-2+3*z,1-3*z,z),1)]
        inds=(j[:,None]+np.arange(-1,3)[None,:])%self.count
        rad=[self.radial(y,nu=k) for k in range(3)]
        return rad,ang,inds

    def matrices(self,y,p):
        R,A,idx=self.factors(y,p)
        out=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            rows,rb=np.nonzero(R[i]);data=R[i][rows,rb,None]*A[j][rows]
            cols=rb[:,None]*self.count+idx[rows]
            M=sp.coo_matrix((data.ravel(),(np.repeat(rows,4),cols.ravel())),shape=(len(idx),self.size)).tocsr()
            M.eliminate_zeros();out.append(M)
        return out

    def value(self,y,p,co):
        shape=np.broadcast_shapes(np.shape(y),np.shape(p))
        mats=self.matrices(y,p)
        return np.stack([m@co for m in mats],axis=1).reshape(*shape,6,3)


class Surface:
    def __init__(self,parent,basis,coeff):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis
        self.coeff=np.asarray(coeff,float)
        if self.coeff.shape!=(basis.size,3) or not np.isfinite(self.coeff).all():
            raise ValueError('missing Cartesian spline coefficient')
        self._tag=['R935 actual periodic clamped spline displacement',parent.tag(),basis.name,aid(self.coeff)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        # Product bases are nonnegative. Their total is at most one after endpoint deletion.
        return self.parent.added_displacement()+float(np.max(np.linalg.norm(self.coeff,axis=1)))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            z=self.parent.orbit(y,p,beta)['six']+rotate(self.basis.value(y,p+beta,self.coeff),beta)
            if not np.isfinite(z).all():raise ArithmeticError('nonfinite complete spline surface')
            return dict(six=z)
        return self.book.unit('R935 whole periodic spline surface and all six jets',[self._tag,aid(y),aid(p),beta],read)


def scaled(a,h):
    return a.multiply(np.asarray(h)[:,None]).tocsr()


def component_columns(terms,values):
    return sp.hstack([sum((scaled(mat,h[:,axis]) for mat,h in zip(terms,values,strict=True)),
                          sp.csr_matrix(terms[0].shape)) for axis in range(3)],format='csr')


class Differential:
    def __init__(self,grid,six,basis):
        self.grid=grid;self.six=six;self.basis=basis;self.h=basis.matrices(grid.y,grid.p)
        _,du,dp,duu,dup,dpp=self.h
        B=grid.B
        l=np.linalg.inv(grid.L);a=scaled(du,l[:,0,0])+scaled(dp,l[:,0,1])
        b=scaled(du,l[:,1,0])+scaled(dp,l[:,1,1])
        self.units=(a,b)
        self.jac=sp.vstack((component_columns((a,),(2*B[:,0],)),
                            component_columns((a,b),(np.sqrt(2.)*B[:,1],np.sqrt(2.)*B[:,0])),
                            component_columns((b,),(2*B[:,1],))),format='csr')
        T=six[:,1:3];H=six[:,3:];g=T@T.swapaxes(1,2);self.lg=np.linalg.inv(np.linalg.cholesky(g))
        gamma=np.linalg.solve(g,T@H.swapaxes(1,2)).swapaxes(1,2)
        self.n=np.cross(T[:,0],T[:,1]);self.n/=np.linalg.norm(self.n,axis=1)[:,None]
        I=np.sum(H*self.n[:,None,:],axis=2);ii=I[:,[0,1,1,2]].reshape(-1,2,2)
        k=self.lg@ii@self.lg.swapaxes(1,2)
        self.curv,self.axes=np.linalg.eigh((k+k.swapaxes(1,2))/2)
        self.cov=[h-scaled(du,gamma[:,k,0])-scaled(dp,gamma[:,k,1]) for k,h in enumerate((duu,dup,dpp))]
    def gram(self,d):
        P=np.stack([a@d for a in self.units],axis=1)
        Z=self.grid.B+P;C=Z@Z.swapaxes(1,2)
        return C
    @staticmethod
    def rows(C):
        return np.concatenate((C[:,0,0]-1.,np.sqrt(2.)*C[:,0,1],C[:,1,1]-1.))
    def curv_row(self,k):
        v=np.einsum('ni,nij->nj',self.axes[:,:,k],self.lg)
        a,b=v.T;K=self.curv[:,k];T=self.six[:,1:3]
        Dv=scaled(self.h[1],a)+scaled(self.h[2],b)
        Cv=scaled(self.cov[0],a*a)+scaled(self.cov[1],2*a*b)+scaled(self.cov[2],b*b)
        Tv=a[:,None]*T[:,0]+b[:,None]*T[:,1]
        return component_columns((Cv,Dv),(self.n,-2*K[:,None]*Tv))
    def physical_bending(self):
        a,b=self.lg[:,0,:].T;c,d=self.lg[:,1,:].T
        mats=(scaled(self.cov[0],a*a)+scaled(self.cov[1],2*a*b)+scaled(self.cov[2],b*b),
              scaled(self.cov[0],np.sqrt(2.)*a*c)+scaled(self.cov[1],np.sqrt(2.)*(a*d+b*c))+scaled(self.cov[2],np.sqrt(2.)*b*d),
              scaled(self.cov[0],c*c)+scaled(self.cov[1],2*c*d)+scaled(self.cov[2],d*d))
        return sp.vstack(mats,format='csr')
