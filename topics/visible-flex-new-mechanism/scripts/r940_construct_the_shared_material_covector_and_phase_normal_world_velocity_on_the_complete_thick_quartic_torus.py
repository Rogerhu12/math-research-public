"""Full physical two-jets of a shared material covector and independent normal velocity on a time-dependent marked torus."""
from math import factorial
import numpy as np
from actual_glancing import Form
from class_reserve import interp
from harmonic_world import grid
import geometry as E

ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]
IJ=ORD[:6]
def plus(X,Y):return {i:x+Y[i] for i,x in X.items()}
def times(X,s):return {i:x*s for i,x in X.items()}
def dot(x,y):return (x*y).sum(-1,keepdims=True)
def product(X,Y,op=lambda a,b:a*b,order=IJ):
    out={}
    for i,j in order:
        out[i,j]=sum(op(X[a,b],Y[i-a,j-b]) for a in range(i+1) for b in range(j+1))
    return out
def inv(X,order):
    Y={(0,0):1/X[0,0]}
    for i,j in order[1:]:
        Y[i,j]=-sum(X[a,b]*Y[i-a,j-b] for a in range(i+1) for b in range(j+1) if a or b)*Y[0,0]
    return Y
def invsqrt(X):
    x=X[0,0];E0={i:v/x for i,v in X.items()};E0[0,0]=0*x
    V=plus(times(E0,-.5),times(product(E0,E0),.375));V[0,0]+=1
    return {i:a/np.sqrt(x) for i,a in V.items()}
def array(W):
    return np.stack([W[i,j]*factorial(i)*factorial(j) for i,j in IJ],axis=1)

class World:
    def __init__(self,fam,t,pars,ref_H,ref_area,sh=(91,103)):
        self.form=Form(fam,t,pars,ref_H);self.ref_H=self.form.H;self.scale=1.
        z=grid(*sh).reshape(-1,2);W=self.jets(z,False);area=np.linalg.norm(np.cross(W[1,0],W[0,1]),axis=1).mean()
        self.ref_area=area if ref_area is None else ref_area;self.scale=np.sqrt(self.ref_area/area)
    def jets(self,z,third=True):
        order=ORD if third else IJ;f=self.form;z=np.asarray(z).reshape(-1,2)+f.shift
        iu,a=E.axis(z[:,0],81,3 if third else 2);iv,b=E.axis(z[:,1],89,3 if third else 2)
        raw=f.w[iu[:,:,None],iv[:,None,:]]
        X={(i,j):np.einsum('pi,pj,pijk->pk',a[i],b[j],raw)/(factorial(i)*factorial(j)) for i,j in order}
        R=product(X,X,dot,order);D={i:(f.b@f.b)*R[i]-2*np.sum(x*f.b,axis=1,keepdims=True) for i,x in X.items()}
        D[0,0]+=1;N={i:x-R[i]*f.b for i,x in X.items()};return times(product(N,inv(D,order),order=order),self.scale)

def structure(W):
    T=np.stack([W[1,0],W[0,1]],1);C=np.cross(T[:,0],T[:,1]);N=C/np.linalg.norm(C,axis=1)[:,None]
    G=T@T.swapaxes(-1,-2);H=np.stack([2*W[2,0],W[1,1],2*W[0,2]],1)
    II=np.einsum('pi,pqi->pq',N,H)
    gamma=np.linalg.solve(G,np.einsum('pai,pqi->paq',T,H)).swapaxes(1,2)
    return G,II,gamma

class Series:
    def __init__(self,k=4,offset=.219):
        self.offset=offset
        self.wave=np.array([(i,j) for i in range(-k,k+1) for j in range(-k,k+1) if i*i+j*j<=k*k])
    def fit(self,values,shape):
        n,m=shape;v=np.fft.fft2(values.reshape(n,m,-1),axes=(0,1))/(n*m)
        i,j=self.wave.T;z=np.exp(-2j*np.pi*self.offset*(i/n+j/m))
        return v[i%n,j%m]*z[:,None]
    def evaluate(self,coeff,z):
        w=self.wave*2j*np.pi
        basis=np.exp(z@w.T)
        return {(i,j):(basis@((w[:,0]**i*w[:,1]**j/(factorial(i)*factorial(j)))[:,None]*coeff)).real for i,j in IJ}

def vector_jet(W,alpha,f):
    U={(i,j):(i+1)*W[i+1,j] for i,j in IJ};V={(i,j):(j+1)*W[i,j+1] for i,j in IJ}
    C=product(U,V,np.cross);r=invsqrt(product(C,C,dot));N=product(C,r)
    a=product(product(V,N,np.cross),r);b=product(product(N,U,np.cross),r)
    return plus(plus(product(a,{i:v[:,:1] for i,v in alpha.items()}),
                     product(b,{i:v[:,1:] for i,v in alpha.items()})),product(f,N))

def material(shape,offset):
    return np.stack(np.meshgrid(*[(np.arange(n)+offset)/n for n in shape],indexing='ij'),axis=-1).reshape(-1,2)
