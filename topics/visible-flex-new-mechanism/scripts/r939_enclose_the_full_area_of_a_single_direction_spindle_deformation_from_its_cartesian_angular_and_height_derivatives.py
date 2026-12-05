"""Cartesian jets, positive-speed certificates and signed quadrature area pencils for a single physical direction."""
from fractions import Fraction as Q
from itertools import product
import numpy as np
from scipy.interpolate import BSpline


def mul(a,b):
    return (a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
            a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
            a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5])


def chain(value,d,dd,x):
    return (value,d*x[1],d*x[2],d*x[3]+dd*x[1]**2,d*x[4]+dd*x[1]*x[2],d*x[5]+dd*x[2]**2)


def rows(x,i):return [a[:,i,None] for a in x]


class PhysicalBasis:
    def __init__(self,grid,vertical):
        self.grid=np.array(grid);self.vertical=bool(vertical)
        self.radius=(.18,.47)
        self.freq=(0,2,-2,4,-4) if self.vertical else (0,1,-1,3,-3)
        self.knots=np.r_[[grid[0]]*5,grid,[grid[-1]]*5]
        self.radial=len(self.knots)-12;self.n=self.radial*len(self.freq)
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-6)[:,3:-3],5,extrapolate=False)

    def cylindrical(self,X):
        x,y,z=X.T;r=np.hypot(x,y);safe=np.maximum(r,self.radius[0])
        er=np.stack((x/safe,y/safe,np.zeros_like(x)),axis=-1);et=np.stack((-er[:,1],er[:,0],er[:,2]),axis=-1)
        angle=np.arctan2(y,x)
        t=np.clip((r-self.radius[0])/(self.radius[1]-self.radius[0]),0,1)
        chi=t**3*(10+t*(-15+6*t));cp=30*t**2*(1-t)**2/(self.radius[1]-self.radius[0])
        cpp=60*t*(1-t)*(1-2*t)/(self.radius[1]-self.radius[0])**2
        u=np.clip(abs(z),self.grid[0],self.grid[-1]);B=[self.spline(u,j) for j in range(3)]
        for j in range(3):
            B[j][(abs(z)<=self.grid[0])|(abs(z)>=self.grid[-1])]=0
            B[j]*=np.sign(z)[:,None]**(j+int(self.vertical))
        A=[];Ap=[];App=[]
        for n in self.freq:
            v=np.cos(n*angle) if n>=0 else np.sin(-n*angle)
            d=-n*np.sin(n*angle) if n>=0 else -n*np.cos(-n*angle)
            A.append(v);Ap.append(d);App.append(-n*n*v)
        return B,[np.stack(v,axis=1) for v in (A,Ap,App)],(chi[:,None],cp[:,None],cpp[:,None]),er,et,safe

    def value_gradient(self,X):
        B,A,P,er,et,r=self.cylindrical(X)
        def outer(u,v):return (u[:,:,None]*v[:,None,:]).reshape(len(X),self.n)
        val=outer(B[0],A[0]*P[0])
        br=outer(B[0],A[0]*P[1]);bt=outer(B[0],A[1]*P[0])/r[:,None]
        bz=outer(B[1],A[0]*P[0])
        g=np.stack((br*er[:,0,None]+bt*et[:,0,None],br*er[:,1,None]+bt*et[:,1,None],bz),axis=1)
        return val,g

    def jets(self,W):
        X=W[0];B,A,P,er,et,r=self.cylindrical(X)
        R=[np.hypot(X[:,0],X[:,1])[:,None]];phi=[np.arctan2(X[:,1],X[:,0])[:,None]]
        for q in (1,2):
            R.append(np.sum(er*W[q],axis=1)[:,None]);phi.append((np.sum(et*W[q],axis=1)/r)[:,None])
        for q,i,j in ((3,1,1),(4,1,2),(5,2,2)):
            R.append(np.sum(er*W[q],axis=1)[:,None]+r[:,None]*phi[i]*phi[j])
            phi.append((np.sum(et*W[q],axis=1)[:,None]-R[i]*phi[j]-R[j]*phi[i])/r[:,None])
        az=chain(*A,phi);gate=chain(*P,R)
        angular=mul(az,gate);heights=chain(*B,rows(W,2))
        return [a.reshape(len(X),self.n) for a in mul([v[:,:,None] for v in heights],[v[:,None,:] for v in angular])]

    def speed_rows(self):
        # A convex hull of complete radial spline controls bounds every height. The signed Fourier sum is bounded by its coefficient one-norm.
        m=len(self.freq);expand=np.vstack((np.zeros((3,self.radial)),np.eye(self.radial),np.zeros((3,self.radial))))
        if self.vertical:
            rad=5*np.diff(expand,axis=0)/(self.knots[6:-1]-self.knots[1:-6])[:,None]
            weight=np.ones(m)
        else:
            rad=expand[3:-3]
            weight=1.875/(self.radius[1]-self.radius[0])+np.abs(self.freq)/self.radius[0]
        signs=np.array(list(product((-1.,1.),repeat=m)))*weight
        return np.array([np.outer(a,b).ravel() for a in rad for b in signs])

    def exact_speed(self,coeff,e):
        co=[[Q(float(v)) for v in row] for row in coeff.reshape(self.radial,-1)]
        if self.vertical:
            if e[0] or e[1] or abs(e[2])!=1:raise ValueError('Expected exact unit vertical axis')
            k=[Q(float(v)) for v in self.knots];zeros=[Q(0)]*len(self.freq);co=[zeros]*3+co+[zeros]*3
            penalty=max(5*sum(abs(a-b) for a,b in zip(A,B))/(k[i+6]-k[i+1]) for i,(A,B) in enumerate(zip(co,co[1:])))
        else:
            if e[2] or sum(Q(float(v))**2 for v in e)>1:raise ValueError('Expected horizontal axis of length at most one')
            r,R=map(Q,self.radius);w=[Q(15,8)/(R-r)+abs(v)/r for v in self.freq]
            penalty=max(sum(abs(c)*g for c,g in zip(row,w)) for row in co)
        return Q(1)-penalty


def faces(X,F,B,e):
    x=X[F];p=x[:,1]-x[:,0];q=x[:,2]-x[:,0]
    v=np.cross(p,q)/2;d1=B[F[:,1]]-B[F[:,0]];d2=B[F[:,2]]-B[F[:,0]]
    return v,(np.cross(e,q)[:,:,None]*d1[:,None,:]+np.cross(p,e)[:,:,None]*d2[:,None,:])/2


def area_pencils(v,dv,weights):
    a=np.linalg.norm(v,axis=1)
    if a.min()<=0:raise ArithmeticError('Degenerate physical surface element')
    vhat=v/a[:,None];jd=np.einsum('nd,ndk->nk',vhat,dv)
    grad=weights@jd
    def positive(w):
        t=np.sqrt(w/(2*a));arr=(dv*t[:,None,None]).reshape(-1,dv.shape[-1])
        return arr.T@arr
    return float(weights@a),grad,positive(np.maximum(weights,0)),positive(np.maximum(-weights,0))


def scalar_normal(U,X,N,e,c):
    B,g=U.value_gradient(X);grad=g@c
    den=1+grad@e
    if np.min(den)<=0:raise ArithmeticError('A physical line lost orientation')
    d=N-((N@e)/den)[:,None]*grad
    return X+(B@c)[:,None]*e,d/np.linalg.norm(d,axis=1)[:,None]
