"""Full Cartesian shoulder basis and exact first/second-form derivatives.

This standalone module uses only NumPy and SciPy. The width scales are fixed
basis normalization, not fitted geometric data. Three clamped coefficients
at each boundary enforce a vanishing spatial two-jet for every correction.
"""
import sys
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def dot(x,y):
    return np.sum(x*y,axis=-1)

def congruence(matrix,W):
    return W.swapaxes(-1,-2)@matrix@W

def symmetric_components(a,b,c):
    return np.stack((a,b,b,c),axis=-1).reshape(a.shape+(2,2))

class VectorSplines:
    def __init__(self,modes=9,refine=0):
        cuts = np.array([.0001,.0018,.004,.008,.015,.026,.040,.056,.073,.093,.115,.137,
                         .161,.187,.215,.247,.282,.322,.37,.425,.49,.56,.64,.73,.81,.89,.956,.997])
        for _ in range(refine):
            cuts = np.sort(np.r_[cuts,(cuts[1:]+cuts[:-1])/2])
        self.cuts = cuts
        knots = np.r_[np.repeat(cuts[0],3),cuts,np.repeat(cuts[-1],3)]
        self.spline = BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False)
        self.radials = self.spline.c.shape[1]
        self.modes = modes
        self.size = 3*self.radials*modes
        # A narrow support bounds displacement on the scale of its first derivative.
        widths = knots[7:-3]-knots[3:-7]
        self.scale = np.repeat(np.minimum(1.,widths/.12),modes)

    def tables(self,t,u):
        ok = (t>=self.cuts[0]) & (t<=self.cuts[-1])
        radial=[]
        for d in range(3):
            r=np.zeros((len(t),self.radials)); r[ok]=self.spline(t[ok],d); radial.append(r)
        angular=[]
        for axis in range(3):
            k=2*np.arange(self.modes)+(axis!=0)
            trig=np.sin if axis==1 else np.cos
            angular.append([trig(u[:,None]*k+d*np.pi/2)*k**d for d in range(3)])
        return radial,angular

    def jets(self,t,u,z):
        R,A=self.tables(t,u); coeff=(z.reshape(3,-1)*self.scale).reshape(3,self.radials,self.modes)
        return np.stack([np.stack([R[a]@coeff[k]@A[k][b].T for k in range(3)],axis=-1) for a,b in ORDER])

    def cardinal(self,t,u,i,j):
        R,A=self.tables(t,u)
        return [[sparse.csr_matrix((R[a][i,:,None]*A[k][b][j,None,:]).reshape(len(i),-1)*self.scale)
                 for a,b in ORDER] for k in range(3)]


def fetch(physical,t,u):
    pieces = [physical(t[i:i+6],u) for i in range(0,len(t),6)]
    return np.concatenate([x for x,_ in pieces],axis=1),np.concatenate([w for _,w in pieces])


def local_matrices(X,W):
    T,U=X[1:3]
    grad=np.stack((T,U),axis=-1)
    normal=np.cross(T,U); normal/=np.linalg.norm(normal,axis=-1)[:,None]
    I=grad.swapaxes(-1,-2)@grad
    dual=np.linalg.solve(I,grad.swapaxes(-1,-2))
    gamma=np.stack([(dual@V[...,None])[...,0] for V in X[3:]],axis=1)
    B=symmetric_components(*(dot(normal,V) for V in X[3:]))
    return congruence(I,W),congruence(B,W),normal,gamma


def jacobian(X,W,card):
    I,B,N,gamma=local_matrices(X,W); di=[];db=[];jr=[]
    # Each Cartesian axis supplies one independent scalar. In the constant axis frame
    # delta II_ij = n_axis (delta x_axis,ij - Gamma^k_ij delta x_axis,k).
    for axis,qs in enumerate(card):
        dI=[2*qs[1].multiply(X[1,:,axis,None]),qs[1].multiply(X[2,:,axis,None])+qs[2].multiply(X[1,:,axis,None]),
            2*qs[2].multiply(X[2,:,axis,None])]
        dB=[(qs[k+3]-qs[1].multiply(gamma[:,k,0,None])-qs[2].multiply(gamma[:,k,1,None])).multiply(N[:,axis,None]) for k in range(3)]
        for source,out in ((dI,di),(dB,db)):
            cols=[]
            for i,j in ((0,0),(0,1),(1,1)):
                weights=(W[:,0,i]*W[:,0,j],W[:,0,i]*W[:,1,j]+W[:,1,i]*W[:,0,j],W[:,1,i]*W[:,1,j])
                cols.append(sum((a.multiply(w[:,None]) for a,w in zip(source,weights)),sparse.csr_matrix(source[0].shape)))
            out.append(cols)
        jr.append(qs[0].multiply(2*X[0,:,axis,None]))
    combine=lambda matrices: [sparse.hstack(v,format='csr') for v in zip(*matrices)]
    return I,B,combine(di),combine(db),sparse.hstack(jr,format='csr')



class SurfaceBasis(VectorSplines):
 def __init__(self,modes,refine):
  super().__init__(modes,refine)
  self.cuts=np.r_[0.,self.cuts,1.];knots=np.r_[np.zeros(3),self.cuts,np.ones(3)];self.spline=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3,extrapolate=False);self.radials=self.spline.c.shape[1];self.size=3*self.radials*modes;self.scale=np.repeat(np.minimum(1,(knots[7:-3]-knots[3:-7])/.15),modes)

v=sys.modules[__name__]
