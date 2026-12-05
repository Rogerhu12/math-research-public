"""Compact target-cylinder shears with exact global monotonicity bounds."""
from fractions import Fraction as Q
import numpy as np
from c9e73f4a_native_cartesian import bump

BANDS=((.0005,.025),(.002,.070),(.009,.150),(.030,.240),(.065,.320),(.120,.430),
       (.18,.55),(.25,.67),(.36,.78),(.49,.90),(.62,.965),(.76,.996))
SCALE=Q(1,4096)

class TargetShears:
    def __init__(self,bands=BANDS,modes=6):
        self.bands=tuple(map(tuple,bands));self.modes=int(modes)
        self.width=len(self.bands)*self.modes
        if self.modes<1 or any(not 0<l<r<1 for l,r in self.bands):raise ValueError('interior target cylinder bands')
    def basis(self,v,th,angular,dv=0,du=0):
        k=2*(np.arange(self.modes)+int(angular))
        trig=(np.sin if angular else np.cos)(th[...,None]*k+du*np.pi/2)*k**du
        rad=np.stack([float(SCALE)*bump(v,l,r,dv) for l,r in self.bands],axis=-1)
        return (rad[...,None]*trig[...,None,:]).reshape((*v.shape,self.width))
    def eval(self,v,th,c,angular,dv=0,du=0):
        return self.basis(v,th,angular,dv,du)@c
    def global_bounds(self,c):
        c=np.asarray(c,float)
        if not np.all(np.isfinite(c)) or c.shape!=(2*self.width,):raise ValueError('finite shear coefficients')
        a,b=c.reshape(2,len(self.bands),self.modes)
        edges=sorted({Q(0),Q(1),*[Q(x) for pair in self.bands for x in pair]})
        aa=[SCALE*Q(7,2)*sum(abs(Q(float(z))) for z in row)/(Q(r)-Q(l)) for row,(l,r) in zip(a,self.bands)]
        bb=[SCALE*sum(2*(k+1)*abs(Q(float(z))) for k,z in enumerate(row)) for row in b]
        def maximal(s):
            return max(sum(s[j] for j,(l,r) in enumerate(self.bands) if Q(l)<e1 and Q(r)>e0) for e0,e1 in zip(edges,edges[1:]))
        return 1-maximal(aa),1-maximal(bb)
    def map(self,v,th,c):
        ca,cb=np.split(c,2)
        a=self.eval(v,th,ca,False);p=1+self.eval(v,th,ca,False,1);q=self.eval(v,th,ca,False,0,1);v1=v+a
        b=self.eval(v1,th,cb,True);t=self.eval(v1,th,cb,True,1);h=1+self.eval(v1,th,cb,True,0,1)
        return v1,th+b,p,q,t,h
    def K(self,v,th,c,A0,R0,profile):
        v1,_,p,q,t,h=self.map(v,th,c);A,R=profile(v1)
        return np.stack((A*p/A0,A*q/R0,R*t*p/A0,R*(h+t*q)/R0),axis=-1).reshape((*v.shape,2,2))
    def differentials(self,v,th,c,A0,R0,profile):
        """Return K and its exact first derivatives at arbitrary actual material stations."""
        ca,cb=np.split(c,2);v1,_,p,q,t,h=self.map(v,th,c);A,R,Av,Rv=profile(v1)
        t2=self.eval(v1,th,cb,True,2);tu=self.eval(v1,th,cb,True,1,1)
        a=self.basis(v,th,False);av=self.basis(v,th,False,1);au=self.basis(v,th,False,0,1)
        bv=self.basis(v1,th,True,1);bu=self.basis(v1,th,True,0,1)
        K=np.stack((A*p/A0,A*q/R0,R*t*p/A0,R*(h+t*q)/R0),axis=-1).reshape(-1,2,2)
        D=np.zeros((len(v),2,2,len(c)));n=self.width
        D[:,0,0,:n]=(Av*p/A0)[:,None]*a+(A/A0)[:,None]*av
        D[:,0,1,:n]=(Av*q/R0)[:,None]*a+(A/R0)[:,None]*au
        D[:,1,0,:n]=((Rv*t+R*t2)*p/A0)[:,None]*a+(R*t/A0)[:,None]*av
        D[:,1,1,:n]=((Rv*(h+t*q)+R*(tu+t2*q))/R0)[:,None]*a+(R*t/R0)[:,None]*au
        D[:,1,0,n:]=(R*p/A0)[:,None]*bv
        D[:,1,1,n:]=(R/R0)[:,None]*(bu+q[:,None]*bv)
        return K,D

def symmetric_error(G,K):
    w=np.linalg.inv(K)
    return w.swapaxes(-1,-2)@G@w-np.eye(2)

def spectral(E):
    return np.linalg.eigvalsh(E)

def eigen_rows(G,K,D):
    n=len(D);w=np.linalg.inv(K);H=w.swapaxes(-1,-2)@G@w;val,vec=np.linalg.eigh(H)
    dual=w@vec
    J=-2*val[:,:,None]*np.einsum('pai,pabk,pbi->pik',vec,D,dual,optimize=True)
    return val-1,J
