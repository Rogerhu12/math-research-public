"""Broad transverse scale functions with a protected axis, exact pole, and material waist."""
import numpy as np
from composed_orbit_flows import ComposedWorld


def smooth(x,lo,hi):
    w=hi-lo;t=np.clip((x-lo)/w,0.,1.)
    return t**3*(10+t*(6*t-15)),30*t*t*(1-t)**2/w,60*t*(1-t)*(1-2*t)/(w*w)


class ProtectedRings(ComposedWorld):
    # Each triple sets an upper radius for turning on the transverse field
    # and the two absolute heights at which the independent vertical step starts/ends.
    profiles=((.72,1.08,1.92),(1.45,1.08,2.40),(2.35,1.08,3.24),
              (.80,1.25,2.75),(1.65,1.45,3.40),(2.70,1.30,3.60),
              (.90,1.82,3.16),(1.95,1.92,3.60),(.72,2.30,3.68))
    def __init__(self,sites):
        super().__init__(sites)
        self.previous=self.n;self.n+=2*len(self.profiles)

    def basis(self,X):
        q=X[:,0]**2+X[:,2]**2;y=X[:,1];sgn=np.sign(y)
        for radius,lo,hi in self.profiles:
            f,fr,frr=smooth(q,.065**2,radius**2);g,gy,gyy=smooth(abs(y),lo,hi)
            yield f*g,fr*g,f*gy*sgn,frr*g,fr*gy*sgn,f*gyy

    def gradient(self,X,loads):
        ret=super().gradient(X,loads)
        for start in range(0,len(X),16000):
            stop=start+16000;x=X[start:stop];m=loads[start:stop]
            for j,(f,fr,fy,*_) in enumerate(self.basis(x)):
                df=np.column_stack((2*x[:,0]*fr,fy,2*x[:,2]*fr))
                for k,ax in enumerate((0,2)):
                    ret[:,self.previous+2*j+k]+=f@m[:,:,ax,ax]+np.einsum('ni,npi,n->p',df,m[:,:,:,ax],x[:,ax])
        return ret

    def field(self,X,D,c,S=None):
        weight=c[self.previous:].reshape(-1,2)
        if not np.any(weight):return super().field(X,D,c,S)
        # psi, psi_q, psi_y, psi_qq, psi_qy, psi_yy for each of the two horizontal axes
        f=np.zeros((6,len(X),2))
        for v,w in zip(self.basis(X),weight):
            if np.any(w):
                for i in range(6):f[i]+=v[i][:,None]*w
        ids=[0,2];hor=X[:,ids];eh=D[:,:,ids];dr=2*np.einsum('ndk,nk->nd',eh,hor)
        dy=D[:,:,1];first=dr[:,:,None]*f[1,:,None,:]+dy[:,:,None]*f[2,:,None,:]
        E=np.exp(f[0]);xx=X.copy();ee=D.copy();xx[:,ids]=hor*E
        ee[:,:,ids]=(eh+hor[:,None,:]*first)*E[:,None,:]
        ss=None
        if S is not None:
            ss=S.copy()
            for a,b,j in ((0,0,0),(0,1,1),(1,1,2)):
                sh=S[:,j,:][:,ids];sy=S[:,j,1]
                qr=2*np.sum(sh*hor+eh[:,a]*eh[:,b],axis=1)
                second=qr[:,None]*f[1]+sy[:,None]*f[2]
                second+=(dr[:,a]*dr[:,b])[:,None]*f[3]
                second+=(dr[:,a]*dy[:,b]+dy[:,a]*dr[:,b])[:,None]*f[4]
                second+=(dy[:,a]*dy[:,b])[:,None]*f[5]
                ass=(sh+eh[:,a]*first[:,b]+eh[:,b]*first[:,a]+hor*(second+first[:,a]*first[:,b]))*E
                for k,ax in enumerate(ids):ss[:,j,ax]=ass[:,k]
        return super().field(xx,ee,c,ss)

    def minimum_invertibility(self,c):
        old=super().minimum_invertibility(c)
        # At fixed y the paired horizontal map has determinant exp(f_x+f_z) times
        # 1+2*x^2*dq(f_x)+2*z^2*dq(f_z). Bounded exponents give properness.
        w=c[self.previous:].reshape(-1,2)
        lim=np.array([3.75*r*r/(r*r-.065**2) for r,_,_ in self.profiles])
        neg=np.max(np.maximum(-w,0.),axis=1)
        return np.r_[old,1.-lim@neg]
