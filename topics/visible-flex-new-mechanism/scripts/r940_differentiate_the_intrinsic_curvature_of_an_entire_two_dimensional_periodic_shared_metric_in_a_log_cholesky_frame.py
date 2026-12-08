"""Intrinsic Gaussian curvature and sparse control derivatives of a complete periodic positive target."""
import numpy as np
from scipy.sparse import hstack
import geometry as E

# The third entry in each tuple is the true Leibniz multiplicity.
PRODUCTS=(
    ((0,0,1),),
    ((1,0,1),(0,1,1)),
    ((2,0,1),(0,2,1)),
    ((3,0,1),(1,1,2),(0,3,1)),
    ((4,0,1),(1,2,1),(2,1,1),(0,4,1)),
    ((5,0,1),(2,2,2),(0,5,1)),
)


def frame_jets(basis,controls):
    raw=np.stack([b@controls for b in basis],axis=1)
    out=np.zeros((*raw.shape[:2],2,2))
    out[:,:,1,0]=raw[:,:,1]
    for i,col in enumerate((0,2)):
        z=raw[:,:,col];v=np.exp(z[:,0])
        z1,z2=z[:,1],z[:,2]
        out[:,0,i,i]=v
        out[:,1:3,i,i]=v[:,None]*z[:,1:3]
        out[:,3,i,i]=v*(z[:,3]+z1*z1)
        out[:,4,i,i]=v*(z[:,4]+z1*z2)
        out[:,5,i,i]=v*(z[:,5]+z2*z2)
    return out


def pack(matrix):
    return matrix[..., [0,0,1],[0,1,1]]


def frame_actions(L):
    # The target tensor is linear in each of the three fields after fixing L.
    result=[]
    for e in (np.array([[1,0],[0,0]]),np.array([[0,1],[1,0]]),np.array([[0,0],[0,1]])):
        result.append(np.stack([pack(sum(c*(L[:,i]@e@L[:,j].swapaxes(-1,-2))
                                       for i,j,c in terms)) for terms in PRODUCTS],axis=1))
    return result


def gaussian(p):
    # Use ordinary bilinear algebra here, including for a complex derivative.
    a,b,c=p[:,0].T;D=a*c-b*b
    if np.min(D.real)<=0:raise ArithmeticError('nonpositive target tensor determinant')
    dx,dy=p[:,1],p[:,2]
    q11=np.column_stack([dx[:,0]/2,dx[:,1]-dy[:,0]/2])
    q12=np.column_stack([dy[:,0]/2,dx[:,2]/2])
    q22=np.column_stack([dy[:,1]-dx[:,2]/2,dy[:,2]/2])
    def connection(u,v):
        return (c*u[:,0]*v[:,0]-b*(u[:,0]*v[:,1]+u[:,1]*v[:,0])+a*u[:,1]*v[:,1])/D
    R=p[:,4,1]-(p[:,5,0]+p[:,3,2])/2+connection(q12,q12)-connection(q11,q22)
    return R/D


class TargetCurvature:
    def __init__(self,sites,shape,frame_controls):
        self.sites=np.asarray(sites);self.B=E.Basis(sites,*shape,2).b
        self.actions=frame_actions(frame_jets(self.B,frame_controls))

    def jets(self,C):
        fields=np.array([b@C for b in self.B])
        out=np.zeros((len(self.sites),6,3),dtype=np.result_type(C,float))
        for k,action in enumerate(self.actions):
            for d,terms in enumerate(PRODUCTS):
                for i,j,w in terms:
                    out[:,d]+=w*fields[i,:,k,None]*action[:,j]
        return out

    def evaluate(self,C,jacobian=False):
        p=self.jets(C);K=gaussian(p)
        if not jacobian:return K
        load=np.empty_like(p)
        for d in range(6):
            for h in range(3):
                z=p.astype(complex);z[:,d,h]+=1e-24j
                load[:,d,h]=gaussian(z).imag*1e24
        cols=[]
        for action in self.actions:
            weights=np.zeros((6,len(K)))
            for d,terms in enumerate(PRODUCTS):
                for i,j,w in terms:
                    weights[i]+=w*np.sum(load[:,d]*action[:,j],axis=1)
            cols.append(sum(self.B[i].multiply(v[:,None]) for i,v in enumerate(weights)))
        return K,hstack(cols,format='csr')

    def check(self,C):
        K,J=self.evaluate(C,True)
        V=np.sin(np.arange(C.size)+.39).reshape(C.shape)
        V/=np.max(np.abs(V))
        derivative=J@V.T.ravel()
        errors=[]
        for h in (2e-5,7e-6,2e-6):
            dd=(self.evaluate(C+h*V)-self.evaluate(C-h*V))/(2*h)
            errors.append(float(np.max(abs(dd-derivative))/(1+np.max(abs(derivative)))))
        if min(errors)>3e-6:raise ArithmeticError(('target curvature differential',errors))
        return K,J,errors


def check_conformal_formula(sites):
    x,y=(2*np.pi*sites).T;freq=2*np.pi
    w=.09*np.sin(x)*np.cos(y);wx=.09*freq*np.cos(x)*np.cos(y)
    wy=-.09*freq*np.sin(x)*np.sin(y);wxy=-.09*freq**2*np.cos(x)*np.sin(y)
    e=np.exp(2*w);f=np.array([e,e*2*wx,e*2*wy,e*(4*wx**2-2*freq**2*w),
                              e*(4*wx*wy+2*wxy),e*(4*wy**2-2*freq**2*w)]).T
    p=np.zeros((len(x),6,3));p[:,:,0]=p[:,:,2]=f
    err=float(np.max(abs(gaussian(p)-2*freq**2*w/e)))
    if err>3e-12:raise ArithmeticError(('periodic conformal curvature identity',err))
    return err
