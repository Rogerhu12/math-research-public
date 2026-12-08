"""Horizontal angular shear of complete embedded spheres, fixing the cylindrical seat and polar cores."""
import numpy as np
from protected_transverse_scales import ProtectedRings,smooth
from mirrored_contact_homotheties import DilationAndHeight


class SectionAngles:
    # Fixed material height windows and two different angular frequencies at each height.
    windows=((1.08,1.85,.70),(1.20,2.45,1.10),(1.50,2.95,1.30),(2.05,3.45,.75))
    orders=(2,4,6)
    def __init__(self,sites):
        self.base=ProtectedRings(sites)
        self.n=self.base.n+len(self.windows)*len(self.orders)
        self.sites=sites;self.slopes=self.base.slopes
    packed=DilationAndHeight.packed
    level=DilationAndHeight.level

    def basis(self,X):
        x,y,z=X.T
        q=x*x+z*z
        active=q>.065**2
        inv=np.divide(1.,q,out=np.zeros_like(q),where=active)
        phi=np.arctan2(z,x)
        dphi=np.column_stack((-z*inv,np.zeros_like(x),x*inv))
        dq=np.column_stack((2*x,np.zeros_like(x),2*z))
        ey=np.array([0.,1.,0.])
        for lo,hi,rad in self.windows:
            r,rq,rqq=smooth(q,.065**2,rad**2)
            h,hy,hyy=smooth(abs(y),lo,hi);hy*=np.sign(y)
            for k in self.orders:
                si=np.sin(k*phi);co=k*np.cos(k*phi)
                f=h*r*si
                df=(h*rq*si)[:,None]*dq+(r*hy*si)[:,None]*ey+(r*h*co)[:,None]*dphi
                yield f,df,(k,si,co,r,rq,rqq,h,hy,hyy,inv,dq,dphi)

    def gradient(self,X,loads):
        old=self.base.gradient(X,loads)
        extra=np.zeros((len(old),self.n-self.base.n))
        for start in range(0,len(X),12000):
            sl=slice(start,start+12000);xx=X[sl];mm=loads[sl]
            jx=np.column_stack((-xx[:,2],np.zeros(len(xx)),xx[:,0]))
            # Retain both skew terms, which cancel for an exactly symmetric load.
            for j,(f,df,_) in enumerate(self.basis(xx)):
                extra[:,j]+=f@(mm[:,:,0,2]-mm[:,:,2,0])+np.einsum('ni,npij,nj->p',df,mm,jx)
        return np.column_stack((old,extra))

    def field(self,X,D,c,S=None):
        extra=c[self.base.n:];old=c[:self.base.n]
        if not np.any(extra):return self.base.field(X,D,old,S)
        n=len(X);a=np.zeros(n);ad=np.zeros((n,2));a2=None if S is None else np.zeros((n,3))
        x,y,z=X.T
        pairs=((0,0,0),(0,1,1),(1,1,2))
        for w,(f,df,pars) in zip(extra,self.basis(X)):
            if not w:continue
            a+=w*f;ad+=w*np.einsum('nij,nj->ni',D,df)
            if S is None:continue
            k,si,co,r,rq,rqq,h,hy,hyy,inv,dq,dphi=pars
            qr=D@dq[:,:,None];qr=qr[:,:,0];ph=(D@dphi[:,:,None])[:,:,0];hh=D[:,:,1]
            for i,j,l in pairs:
                qij=2*(D[:,i,0]*D[:,j,0]+D[:,i,2]*D[:,j,2])
                phij=-(ph[:,i]*qr[:,j]+ph[:,j]*qr[:,i])*inv/2
                # Symmetric Hessian of atan2 equals the symmetric expression above.
                g_i=h*rq*qr[:,i]+r*hy*hh[:,i]
                g_j=h*rq*qr[:,j]+r*hy*hh[:,j]
                gij=h*(rqq*qr[:,i]*qr[:,j]+rq*qij)+r*hyy*hh[:,i]*hh[:,j]+rq*hy*(qr[:,i]*hh[:,j]+qr[:,j]*hh[:,i])
                a2[:,l]+=w*(np.sum(S[:,l]*df,axis=1)+gij*si+co*(g_i*ph[:,j]+g_j*ph[:,i]+r*h*phij)-k*k*si*r*h*ph[:,i]*ph[:,j])
        H=x+1j*z;Hd=D[:,:,0]+1j*D[:,:,2];rot=np.exp(1j*a)
        HH=rot*H
        H1=rot[:,None]*(Hd+1j*H[:,None]*ad)
        xx=X.copy();ee=D.copy();xx[:,0]=HH.real;xx[:,2]=HH.imag;ee[:,:,0]=H1.real;ee[:,:,2]=H1.imag
        ss=None if S is None else S.copy()
        if ss is not None:
            for i,j,l in pairs:
                h2=rot*(S[:,l,0]+1j*S[:,l,2]+1j*(Hd[:,i]*ad[:,j]+Hd[:,j]*ad[:,i]+H*a2[:,l])-H*ad[:,i]*ad[:,j])
                ss[:,l,0]=h2.real;ss[:,l,2]=h2.imag
        return self.base.field(xx,ee,old,ss)

    def minimum_invertibility(self,c):
        extra=c[self.base.n:].reshape(-1,len(self.orders))
        return np.r_[self.base.minimum_invertibility(c[:self.base.n]),1.-np.sum(abs(extra)*self.orders)]
