"""Resolve both short free collars while keeping the two prescribed open material neighborhoods."""
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse
import r939_register_a_complete_spatial_metric_to_a_fixed_induced_metric_by_positive_sparse_two_dimensional_spline_flows as old

class GradedField(old.Field):
    def __init__(self,previous,knots,angular):
        self.previous=previous;self.na=angular
        q=np.asarray(knots,float)
        if q[0]<=0 or q[-1]>=1 or np.min(np.diff(q))<=0:raise ValueError('Strictly ordered interior end-clamped knots required')
        self.k=np.r_[np.repeat(q[0],3),q,np.repeat(q[-1],3)]
        self.nr=len(self.k)-4;self.rad=BSpline(self.k,np.eye(self.nr),3,extrapolate=False)
        self.size=(self.nr-6)*self.na;self.c=np.zeros((self.size,2))
    def basis(self,x,u):
        X=np.clip(x,self.k[3],self.k[-4]);active=(x>self.k[3])&(x<self.k[-4])
        R=self.rad(X)[:,3:-3]*active[:,None];D=self.rad(X,nu=1)[:,3:-3]*active[:,None]
        ii,jj=np.nonzero((R!=0)|(D!=0))
        t=(u%old.PER)*self.na/old.PER;j=np.floor(t).astype(int)
        Q,du=old.cardinal(t-j);du*=self.na/old.PER
        ids=(jj[:,None]*self.na+(j[ii,None]+np.arange(-1,3))%self.na).ravel();rows=np.repeat(ii,4)
        def make(a,b):return sparse.csr_matrix(((a[ii,jj,None]*b[ii]).ravel(),(rows,ids)),shape=(len(x),self.size))
        return make(R,Q),make(D,Q),make(R,du)
    def norm_bound(self):
        C=np.zeros((self.nr,self.na,2));C[3:-3]=self.c.reshape(self.nr-6,self.na,2)
        denom=self.k[4:self.nr+3]-self.k[1:self.nr]
        dx=np.max(abs(3*np.diff(C,axis=0)/denom[:,None,None]),axis=(0,1))
        du=self.na*np.max(abs(C-np.roll(C,1,axis=1)),axis=(0,1))
        # Each existing and new displacement uses the same (x, u/2pi) lift.
        return self.previous.norm_bound()+float(np.sqrt(dx@dx+du@du))
    def read(self,x,u):
        q,a,J=self.previous.read(x,u)
        B,X,U=self.basis(x,u);v=B@self.c
        dx=X@self.c;du=U@self.c;delta=np.stack((dx,du),axis=1);delta[:,:,1]*=old.PER
        return q+v[:,0],a+old.PER*v[:,1],J+delta
