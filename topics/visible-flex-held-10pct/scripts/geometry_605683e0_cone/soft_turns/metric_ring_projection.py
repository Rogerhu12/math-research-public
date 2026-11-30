"""Project the metric equations themselves on a material ring and solve for all Cartesian velocities."""
import numpy as np


class RingProjection:
    def __init__(self,flow,m,N):
        self.N=N;self.m=m
        psi=2*np.pi*np.arange(N)/N;freq=2*np.arange(1,m+1)
        self.pc=np.r_[np.ones((1,N))/N,2*np.cos(freq[:,None]*psi)/N]
        self.ps=2*np.sin(freq[:,None]*psi)/N
        B,B1,_=flow.basis(N)
        def rr(a):
            a=np.asarray(a)
            if a.dtype.kind=="c" and np.max(abs(a.imag))>1e-14:raise ValueError("Nonreal Cartesian correction basis")
            return np.asarray(a.real,float)
        self.B=rr(B);self.B1=rr(B1)
        vertical=np.zeros((1,N,3));vertical[:,:,2]=1.
        self.dB=np.concatenate((self.B,vertical),axis=0)
        self.dB1=np.concatenate((self.B1,np.zeros((1,N,3))),axis=0)

    def solve(self,geo,frame,a,ap,initial,stab=0.):
        P,S,B,B1=self.pc,self.ps,self.dB,self.dB1
        v=geo["v"];rho=geo["rho"];d=frame["d"]
        speed=a*rho;theta_derivative=geo["vp"]+v*geo["rhop"]/rho
        err_G=(d*d).sum(axis=1)/speed**2-1.
        ref=geo["s1"]-v[:,None]*d
        target=(1.+err_G)*(ap/a+theta_derivative)-stab*err_G*.5
        C=d/speed[:,None]
        JF=S@np.einsum("pA,kpA->pk",C,B,optimize=False)
        JG=P@np.einsum("pA,kpA->pk",d/speed[:,None]**2,B1,optimize=False)
        F0=S@np.einsum("pA,pA->p",ref,C)
        G0=P@(np.einsum("pA,pA->p",d,geo["sp"])/speed**2-target)
        def laws(co):
            U=ref+np.einsum("k,kpA->pA",co,B)
            E=np.einsum("pA,pA->p",U,U)-1.
            F=np.einsum("pA,pA->p",U,C)
            dW=geo["sp"]+np.einsum("k,kpA->pA",co,B1)
            G=np.einsum("pA,pA->p",d,dW)/speed**2-target
            return U,np.stack((E,F,G),axis=1)
        def evaluate(co):
            U,e=laws(co)
            return U,np.r_[P@e[:,0],F0+JF@co,G0+JG@co]
        z=np.array(initial,float);original=laws(z)[1];rejections=0
        for iteration in range(10):
            U,res=evaluate(z);norm=float(np.max(abs(res)))
            if norm<7e-13:break
            JE=2*P@np.einsum("pA,kpA->pk",U,B,optimize=False)
            J=np.r_[JE,JF,JG]
            dz=np.linalg.solve(J,-res);accepted=False
            for j in range(10):
                v0=z+2.**(-j)*dz;_,e=evaluate(v0)
                if np.max(abs(e))<(1-.05*2.**(-j))*norm:
                    z=v0;accepted=True;rejections+=j;break
            if not accepted:raise FloatingPointError("No solved positive square-speed branch for ring metric equations")
        else:raise FloatingPointError("Metric ring equations exceeded the fixed Newton budget")
        U,res=evaluate(z);JE=2*P@np.einsum("pA,kpA->pk",U,B,optimize=False);J=np.r_[JE,JF,JG]
        if np.min(np.einsum("pA,pA->p",U,frame["Vnormal"]))<=0:
            raise FloatingPointError("The continuous Frenet orientation changed on this physical ring")
        return z,dict(original=original,new=laws(z)[1],projected=float(abs(res).max()),
                      raw_projected=float(max(abs(P@original[:,0]).max(),abs(S@original[:,1]).max(),abs(P@original[:,2]).max())),
                      iterations=iteration,rejections=rejections,correction=float(abs(z-initial).max()),
                      jacobian=J,condition=float(np.linalg.cond(J)))
