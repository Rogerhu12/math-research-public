"""Finite normal, curvature and chord lower supports for one actual frozen material ray or ordered pair."""
import numpy as np


def frame(T,N):
    """Whiten the two tangent rows and agree with the input's actual normal orientation."""
    W=np.linalg.inv(np.linalg.cholesky(T@T.T));P=W@T
    if np.cross(P[0],P[1])@N<0:W[1]*=-1;P=W@T
    return W,P


class LowerQuadratic:
    def __init__(self,fn,n):
        zero=np.zeros((1,n));eye=np.eye(n);ii,jj=np.triu_indices(n,1)
        f0=float(fn(zero)[0]);fp=fn(eye);fm=fn(-eye);self.linear=(fp-fm)/2
        diag=(fp+fm)/2-f0;A=np.diag(diag)
        A[ii,jj]=A[jj,ii]=(fn(eye[ii]+eye[jj])-f0-self.linear[ii]-self.linear[jj]-diag[ii]-diag[jj])/2
        val,U=np.linalg.eigh(A);self.neg=(U*np.maximum(0.,-val))@U.T;self.base=f0

    def read(self,z):
        d=self.neg@z
        return self.base+(self.linear-d)@z,self.linear-2*d


class Ray:
    def __init__(self,T,N,II,v,sign,B,plane=None,chord=None,reach=None,eta=1.):
        """T is a 2x3 frozen orthonormal frame with the chosen outward orientation.
        II is the signed second form in that same frame; v is a unit two-vector.
        Axes in plane, if provided, are columns of a 3x2 orthonormal basis.
        Chord is X_target-X_source; in that case the last input is its actual increment.
        """
        self.T=np.asarray(T);self.N=np.asarray(N);self.v=np.asarray(v);self.sig=sign;self.eta=eta
        self.E=np.eye(3) if plane is None else np.asarray(plane)
        self.rank=self.E.shape[1];self.dim=3*self.rank
        if self.E.shape not in ((3,2),(3,3)) or sign not in (-1,1) or not eta>0:
            raise ValueError('Invalid ambient frame, sign or Young parameter')
        if np.max(abs(self.E.T@self.E-np.eye(self.rank)))>2e-9 or np.max(abs(T@T.T-np.eye(2)))>2e-9 or np.cross(T[0],T[1])@N<1-2e-9:
            raise ValueError('Use oriented unit material tangents and orthonormal ambient components')
        self.ball=chord is not None
        self.C=np.asarray(chord) if self.ball else self.v@self.T
        self.mult=1. if self.ball else B
        self.signed=(2*reach if self.ball else 1.)*sign
        self.bend=float(self.v@II@self.v)
        self.area=LowerQuadratic(lambda z:self.polynomial(z)[0],self.dim)
        self.q=LowerQuadratic(lambda z:self.signed*self.polynomial(z)[1],self.dim)

    def polynomial(self,z):
        u1,u2,V=(np.asarray(z).reshape(-1,3,self.rank)@self.E.T).transpose(1,0,2)
        n1=np.cross(u1,self.T[1])+np.cross(self.T[0],u2);n2=np.cross(u1,u2)
        n=self.N+n1+n2;ell=n@self.N
        if self.ball:Q=n@self.C+np.einsum('ni,ni->n',self.N+n1,V)
        else:Q=self.bend*ell-np.einsum('ni,ni->n',self.N+n1,V)
        return ell,Q

    def read(self,z):
        z=np.asarray(z);u1,u2,v=z.reshape(3,self.rank)
        ell,le=self.area.read(z);Q,g=self.q.read(z)
        if ell<=0:return -np.inf,np.zeros_like(z),float(ell)
        if self.rank==3:
            eta=self.eta;us=u1@u1+u2@u2
            penalty=(v@v)/(2*eta)+eta*us*us/8
            dp=np.r_[eta*us*u1/2,eta*us*u2/2,v/eta]
            Q-=abs(self.signed)*penalty;g-=abs(self.signed)*dp
        ce=self.C@self.E
        grad=np.r_[np.zeros(2*self.rank),ce] if self.ball else np.r_[self.v[0]*ce,self.v[1]*ce,np.zeros(self.rank)]
        constant=self.C@self.C
        m=self.mult*(2*(constant+grad@z)-constant/ell)+Q
        dg=self.mult*(2*grad+(constant/ell**2)*le)+g
        return float(m),dg,float(ell)
