"""Two perpendicular tilted height changes sharing one odd law preserve the weak-seat mirrors."""
import numpy as np
from scipy.interpolate import BSpline

SQ=np.sqrt(.5)
ROT=np.array([[1.,0.,0.],[0.,SQ,SQ],[0.,SQ,-SQ]])
AR=ROT@np.diag([1.,.116,4.])@ROT.T


class Speed:
    def __init__(self,lo,hi,segments):
        self.lo,self.hi=lo,hi
        a=np.linspace(lo,hi,segments+1);knots=np.r_[np.repeat(lo,3),a,np.repeat(hi,3)]
        size=len(knots)-4;self.q=BSpline(knots,np.eye(size)[:,3:-3],3,extrapolate=False)
        self.der=self.q.derivative();self.prim=self.q.antiderivative()
        self.n=self.q.c.shape[1]
    def matrices(self,u):
        w=np.clip(abs(u),self.lo,self.hi);sign=np.sign(u)[:,None]
        return sign*(self.prim(w)-self.prim(self.lo)),self.q(w),sign*self.der(w)
    def values(self,u,c):
        a,b,d=self.matrices(u);return u+a@c,1+b@c,d@c


def pack(W):
    X=W[:,0];U,V=W[:,1],W[:,2]
    a=np.linalg.norm(U,axis=1);e1=U/a[:,None]
    h=np.einsum('ni,ni->n',V,e1);v=V-h[:,None]*e1
    b=np.linalg.norm(v,axis=1);e2=v/b[:,None]
    N=-np.cross(e1,e2)
    ii=np.einsum('nki,ni->nk',W[:,3:],N)
    H11=ii[:,0]/a**2
    H12=(ii[:,1]/a-h*H11)/b
    H22=(ii[:,2]-2*h*ii[:,1]/a+h*h*H11)/b**2
    E=np.stack((e1@ROT.T,e2@ROT.T),axis=1)
    return np.column_stack((X@ROT.T,N@ROT.T,E[:,:,1],E[:,:,2],H11,H12,H22))


def changed(W,model,c):
    w=W@ROT.T;z=w.copy()
    for axis in (1,2):
        height,speed,acc=model.values(w[:,0,axis],c);z[:,0,axis]=height
        z[:,1:3,axis]*=speed[:,None]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            z[:,k,axis]=speed*w[:,k,axis]+acc*w[:,i,axis]*w[:,j,axis]
    return z@ROT


def six(P,hu,pu,au,hv,pv,av,d):
    x,u,v,nx,nu,nv,e1,e2,f1,f2,b11,b12,b22=P.T
    U=pu*pu-1;V=pv*pv-1
    g11=1+U*e1**2+V*f1**2;g12=U*e1*e2+V*f1*f2;g22=1+U*e2**2+V*f2**2
    lg=nx*nx+(nu/pu)**2+(nv/pv)**2
    ell=np.sqrt(lg);det=g11*g22-g12*g12
    ku=(nu/pu)*au;kv=(nv/pv)*av
    B11=(b11+ku*e1*e1+kv*f1*f1)/ell
    B12=(b12+ku*e1*e2+kv*f1*f2)/ell
    B22=(b22+ku*e2*e2+kv*f2*f2)/ell
    tr=(B11*g22+B22*g11-2*B12*g12)/det
    k=(B11*B22-B12*B12)/det
    N=np.stack((nx,nu/pu,nv/pv),axis=1)/ell[:,None]
    X=np.stack((x,hu,hv),axis=1);AN=N@AR
    r=d/10
    support=np.sum(AN*(X-r*N),axis=1)-.005
    return np.column_stack((2+r*tr,2-r*tr,1+r*tr+r*r*k,1-r*tr+r*r*k,support,d-2*np.sqrt(np.sum(X*X,axis=1))))


class Active:
    def __init__(self,model,P):
        self.P=P;self.mu=model.matrices(P[:,1]);self.mv=model.matrices(P[:,2])
    def evaluate(self,c,d,derivative=False):
        args=[self.P[:,1]+self.mu[0]@c,1+self.mu[1]@c,self.mu[2]@c,
              self.P[:,2]+self.mv[0]@c,1+self.mv[1]@c,self.mv[2]@c]
        z=six(self.P,*args,d)
        if not derivative:return z
        deriv=np.zeros((len(z),6,len(c)+1))
        for k,B in enumerate(self.mu+self.mv):
            aa=args.copy();aa[k]=args[k]+1.e-23j
            deriv[:,:,:-1]+=(six(self.P,*aa,d).imag/1.e-23)[:,:,None]*B[:,None,:]
        deriv[:,:,-1]=six(self.P,*args,d+1.e-23j).imag/1.e-23
        return z,deriv


def full(model,P,c,d):
    return np.concatenate([Active(model,P[i:i+20000]).evaluate(c,d) for i in range(0,len(P),20000)])


def metric(area,A,du,dv,pu,pv):
    G=area[:,None,None]*np.linalg.inv(A)
    G+=(pu*pu-1)[:,None,None]*du[:,:,None]*du[:,None,:]
    G+=(pv*pv-1)[:,None,None]*dv[:,:,None]*dv[:,None,:]
    ar=np.sqrt(np.linalg.det(G))
    if not np.all(np.isfinite(ar)) or min(ar)<=0:raise ArithmeticError('tilted metric rank loss')
    return ar,ar[:,None,None]*np.linalg.inv(G)


class Replay:
    def __init__(self,level,control,c):
        self.radius=.07;self.pos=0
        self.area,self.A=metric(level['area'],level['A'],level['du'],level['dv'],
                    control.values(level['u'],c)[1],control.values(level['v'],c)[1])
    def tensors(self,kind,x,t):
        j=self.pos;self.pos+=len(x)
        return self.A[j:self.pos],self.area[j:self.pos],[0.,0.,0.]
