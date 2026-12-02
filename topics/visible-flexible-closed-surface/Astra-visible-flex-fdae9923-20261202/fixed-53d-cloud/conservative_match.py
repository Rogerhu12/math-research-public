"""Conservative mixed variables for actual central-to-cap matching across elliptic belts."""
import numpy as np
from scipy.interpolate import CubicSpline

import matching


class Conservative(matching.Matched):
    def angular_shape(self,ys,S,side,p):
        f,fs,_,_,_=self.values(side,p)
        B,Z=np.split(ys,2)
        H,_=self.root(1-fs*fs+2*(S@Z))
        return (S@B)/(f*f),H/f

    def root(self,m):
        # Only off-domain Newton trials use the positive C1 extension.
        floor=self.a.floor
        e=np.exp(np.minimum(2*(m-floor)/floor,0.))
        q=np.where(m>=floor,m,floor*(1+e)/2)
        return np.sqrt(q),np.where(m>=floor,1.,e)

    def rhs(self,p,state):
        F=self.four;out=[]
        for side,ys in enumerate(np.split(state,2)):
            f,fs,K,sp,_=self.values(side,p)
            B,Z=np.split(ys,2);atoms=F.S@B;Bu=F.D@B
            root,_=self.root(1-fs*fs+2*(F.S@Z))
            h=root/f
            L=(K+atoms**2/f**4)/h
            out+=[sp*f*(F.ud@(F.P@L)),sp*(F.P@(h/f*Bu+fs*atoms**2/f**3))]
        return np.vstack(out)

    def jac(self,p,state):
        F,n=self.four,self.n
        out=np.zeros((4*n,4*n,len(p)))
        for side,ys in enumerate(np.split(state,2)):
            f,fs,K,sp,_=self.values(side,p)
            B,Z=np.split(ys,2);atoms=F.S@B;Bu=F.D@B
            root,der=self.root(1-fs*fs+2*(F.S@Z))
            h=root/f;hz=der/(f*root)
            L=(K+atoms**2/f**4)/h
            def project(coeff,matrix=F.S):
                return np.einsum("aq,qr,qb->abr",F.P,coeff,matrix,optimize=True)
            def dtheta(v):
                return np.einsum("ab,bcr->acr",F.ud,v,optimize=True)
            i=2*side*n
            out[i:i+n,i:i+n]=sp*f*dtheta(project(2*atoms/(f**4*h)))
            out[i:i+n,i+n:i+2*n]=-sp*f*dtheta(project(L*hz/h))
            out[i+n:i+2*n,i:i+n]=sp*(project(h/f,F.D)+project(2*fs*atoms/f**3))
            out[i+n:i+2*n,i+n:i+2*n]=sp*project(hz/f*Bu)
        return out

    def bc(self,at0,at1):
        lo,hi=np.split(at0,2)
        rows=[lo-hi,self.center(hi,self.a.hol,True)]
        for side,data in enumerate(np.split(at1,2)):
            B,Z=np.split(data,2)
            goal=(1-self.mu)*self.amp*self.trace[side]+self.mu*self.mixed[side]
            rows.append((B+(2*side-1)*self.a.eta*Z)[1:]-goal)
        return np.concatenate(rows)

    def inside(self,sol):
        # Bernstein radial controls enclose each cubic collocation segment. At an
        # angular minimum use the explicit Fourier second derivative budget.
        u=2*np.pi*np.arange(1536)/1536
        S=self.four.matrices(u)[0]
        k2=np.r_[0,self.four.wave**2,self.four.wave**2]
        result=float("inf")
        for side in (0,1):
            mt=self.metric[side]
            fs=CubicSpline(mt.x,mt(mt.x)[:,2])
            crit=fs.derivative().roots(extrapolate=False)
            j=(2*side+1)*self.n
            for i,(l,r) in enumerate(zip(sol.x,sol.x[1:])):
                ab=np.r_[l,crit[(l<crit)&(crit<r)],r]
                w=1-float(np.max(abs(fs(ab))))**2
                z0,z1=sol.y[j:j+self.n,i],sol.y[j:j+self.n,i+1]
                d0,d1=sol.yp[j:j+self.n,i],sol.yp[j:j+self.n,i+1]
                controls=np.stack((z0,z0+(r-l)*d0/3,z1-(r-l)*d1/3,z1))
                v=controls@S.T
                harm=np.min(v,axis=1)-(np.pi/len(u))**2/2*(abs(controls)@k2)
                result=min(result,w+2*float(np.min(harm)))
        return result-2e-10


if __name__=="__main__":matching.main(Conservative)
