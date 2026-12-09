"""Local integrated compact-waist basis with three exact zero entrance derivatives."""
from math import comb
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline

class PositiveIntegralBasis:
    """N columns, comprising one unrestricted initial value and N-1 local controls of V''/y²."""
    def __init__(self,N,degree=5,breaks=None):
        if not 1<=degree<=5 or N-1<degree+1:raise ValueError("degree and coefficient count")
        if breaks is None:breaks=np.linspace(0.,1.,N-degree)
        self.breaks=np.asarray(breaks,dtype=float);self.degree=degree;self.N=N
        if self.breaks.shape!=(N-degree,) or self.breaks[0]!=0 or self.breaks[-1]!=1 or np.any(np.diff(self.breaks)<=0):raise ValueError("simple increasing cell boundaries from zero to one")
        self.knots=np.r_[np.zeros(degree),self.breaks,np.ones(degree)]
        nodes,weights=leggauss(5);self.node=(nodes+1)*.5;self.weight=weights*.5
        left=self.breaks[:-1];right=self.breaks[1:]
        i1,i2=self._partial(left,right)
        self.prefix_v=np.zeros((len(self.breaks),N-1));self.prefix_d=np.zeros_like(self.prefix_v)
        for i in range(len(left)):
            h=right[i]-left[i]
            self.prefix_v[i+1]=self.prefix_v[i]+h*self.prefix_d[i]+i2[i]
            self.prefix_d[i+1]=self.prefix_d[i]+i1[i]

    def _partial(self,left,right):
        h=right-left;t=left[:,None]+h[:,None]*self.node[None,:]
        b=BSpline.design_matrix(t.ravel(),self.knots,self.degree).toarray().reshape(len(left),5,self.N-1)
        common=h[:,None]*self.weight[None,:]*t*t
        first=np.einsum("ij,ijk->ik",common,b)
        second=np.einsum("ij,ijk->ik",common*h[:,None]*(1-self.node)[None,:],b)
        return first,second

    def basis(self,y):
        y=np.atleast_1d(np.asarray(y,dtype=float))
        if y.ndim!=1 or np.any(~np.isfinite(y)) or np.any((y<0)|(y>1)):raise ValueError("material y outside [0,1]")
        idx=np.minimum(np.searchsorted(self.breaks,y,side='right')-1,len(self.breaks)-2)
        x=self.breaks[idx];h=y-x;one,two=self._partial(x,y)
        v=self.prefix_v[idx]+h[:,None]*self.prefix_d[idx]+two
        dy=self.prefix_d[idx]+one
        d2=y[:,None]**2*BSpline.design_matrix(y,self.knots,self.degree).toarray()
        return np.c_[np.ones(len(y)),v],np.c_[np.zeros(len(y)),dy],np.c_[np.zeros(len(y)),d2]

    def radial_values(self,y,parameters):
        data=np.asarray(parameters)
        if data.ndim!=2 or data.shape[1]!=self.N:raise ValueError("expected one row per angular mode")
        return tuple(data@mat.T for mat in self.basis(y))

def self_check():
    # Polynomial blossom at the degree inner knots gives exact B-spline coefficients of y^q.
    errors=np.zeros((6,3));min_weight=np.inf
    for N in (19,73,288):
        t=(1-np.cos(np.pi*np.arange(N-5)/(N-6)))/2
        box=PositiveIntegralBasis(N,5,t)
        y=np.unique(np.r_[t,np.geomspace(1e-16,.99,71),np.linspace(0,1,301)])
        b=box.basis(y);min_weight=min(min_weight,*[v.min() for v in b])
        mats=[np.ones(N-1)]+[np.zeros(N-1) for _ in range(5)]
        for j in range(1,6):
            a=box.knots[j:j+N-1]
            for m in range(j,0,-1):mats[m]+=mats[m-1]*a
        for m in range(6):
            par=np.r_[0.,mats[m]/comb(5,m)];truth=(y**(m+4)/((m+3)*(m+4)),y**(m+3)/(m+3),y**(m+2))
            for i in range(3):errors[m,i]=max(errors[m,i],np.max(abs(b[i]@par-truth[i])))
    if min_weight<-1.e-15 or errors.max()>3.e-14:raise ArithmeticError((min_weight,errors))
    return dict(smallest_weight=float(min_weight),all_monomial_derivative_order_errors=errors.tolist())

if __name__=='__main__':
    import json
    print("POSITIVE WAIST BASIS REPRODUCTION",json.dumps(self_check(),separators=(',',':')),flush=True)