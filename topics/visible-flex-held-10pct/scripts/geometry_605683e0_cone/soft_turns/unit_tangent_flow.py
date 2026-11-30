"""Implicit physical material-angle ODE for whole, closed, exactly unit-speed tangent rings."""
import numpy as np
from scipy.linalg import lu_factor,lu_solve

import broad_protected as broad
from exact_protected_inlet import parameter_jets
from unit_tangent_rings import TangentRing,correction,phase,primitive


class UnitTangentFlow:
    def __init__(self,obj,N,modes=None):
        self.obj=obj;self.f=obj.flow(0.);self.m=obj.M if modes is None else int(modes)
        self.ring=TangentRing(self.m,N);self.key=None;self.stored=None

    def core(self,p,derivative=False):
        obj=self.obj;v=np.asarray(p,float).tobytes()
        if self.key!=v:
            obj.initial(p);u=self.ring.u;T=obj._core.evaluate(u)["Ft"].real
            if np.max(abs(np.linalg.norm(T,axis=1)-1.))>4e-10 or abs(T[:,2]).max()>1e-12:
                raise ValueError("The inlet has to be the original planar material unit tangent")
            self.stored=[np.asarray(phase(T,u),float),None,T];self.key=v
        if derivative and self.stored[1] is None:
            obj.initial(p);T=self.stored[2];_,dT,_=parameter_jets(obj._core,self.ring.u)
            self.stored[1]=np.asarray((T[:,0]*dT[:,:,1]-T[:,1]*dT[:,:,0]).real*np.r_[obj.support_amplitude,obj.pscale][:,None],float)
        return self.stored[:2]

    def eval(self,r,rp,chi,chip,core,cp,y,differentiate=False,edge_modes=0):
        q=self.ring;m=self.m;r,rp,chi,chip=map(float,(r,rp,chi,chip));zero=np.zeros_like(q.sine)
        v,d=q.ring(r,rp,chi,chip,core,y,None)
        P=None
        if edge_modes:
            P=2*np.cos(2*np.arange(1,edge_modes+1)[:,None]*q.u)/q.n
            H=-r*(P@d["B"][:,2]);slope=-(P@d["U"][:,2])/rp
        if not differentiate:return v,None,(H,slope,None,None) if edge_modes else None
        # Columns combine 2M state coefficients followed by M normalized true core parameters.
        dg=np.r_[q.sine,zero,chi*cp];dh=np.r_[zero,q.sine,np.zeros_like(cp)]
        dc=np.r_[zero,zero,cp]
        T=d["T"];Tg=d["Tg"];Th=d["Th"];C=d["C"]
        Tgg=-T.copy();Tgg[:,2]=0.
        gh=np.sin(d["h"]);b=q.u+d["g"]
        Tgh=np.c_[gh*np.cos(b),gh*np.sin(b),np.zeros(q.n)]
        dT=dg[:,:,None]*Tg+dh[:,:,None]*Th
        gs=chip*core+v[:m]@q.sine;hs=v[m:2*m]@q.sine
        dgs=(dg[:,:,None]*Tgg+dh[:,:,None]*Tgh)*gs[:,None]
        dhs=(dg[:,:,None]*Tgh-dh[:,:,None]*T)*hs[:,None]
        dW=rp*primitive(dT)+r*primitive(dgs+dhs+chip*dc[:,:,None]*Tg)
        W=d["U"]
        dE=2*q.pc@np.einsum("uC,juC->uj",W,dW)
        dF=q.ps@(np.einsum("uC,juC->uj",T,dW)+np.einsum("uC,juC->uj",W,dT))
        dz=lu_solve(lu_factor(d["J"]),-np.r_[dE,dF])
        if edge_modes:
            dH=-r*P@primitive(dT)[:,:,2].T
            allW=dW+np.einsum("kj,kuC->juC",dz,C,optimize=True)
            dSlope=-(P@allW[:,:,2].T)/rp
        return v,dz,(H,slope,dH,dSlope) if edge_modes else None

    def apply(self,s,Y,p,derivative=False):
        core,cp=self.core(p,derivative);s=np.asarray(s,float)
        rad,ap,_=self.f.profile(s);ch,dp=correction(s,self.f)
        z=np.empty((2*self.m+1,len(s)))
        J=np.empty((2*self.m+1,2*self.m+self.obj.M,len(s))) if derivative else None
        for i in range(len(s)):
            ans,j,_=self.eval(rad[i],ap[i],ch[i],dp[i],core,cp,Y[:,i],derivative)
            z[:,i]=ans
            if derivative:J[:,:,i]=j
        return z,J

    def boundary(self,y,p,edge_modes,derivative=False):
        c,cp=self.core(p,derivative);s=self.f.end
        rad,ap,_=self.f.profile([s]);chi,chip=correction(s,self.f)
        return self.eval(rad[0],ap[0],chi,chip,c,cp,y,derivative,edge_modes)[2]


def system(obj,N,modes=None,anchor=None):
    ops=UnitTangentFlow(obj,N,modes);m=ops.m;L=obj.M;edge_modes=max(32,2*m)
    if L<m or (L!=m and anchor is None):raise ValueError("Extra physical core coordinates require their own finite chart")
    if anchor is not None:
        Aref,Pref=anchor
        if Aref.shape!=(L-m,L) or Pref.shape!=(L,):raise ValueError("Malformed physical core chart")
    cap=broad.DISK.solver(edge_modes,max(16,m),input_modes=edge_modes);last=[None,None]
    def disk(H,der):
        key=H.tobytes()
        if key!=last[0] or (der and "slope_jacobian" not in last[1]):
            try:r=cap(H,jacobian=der)
            except (RuntimeError,np.linalg.LinAlgError) as e:raise FloatingPointError("True regular disk failed: "+str(e)) from e
            if min(r["minimum_A"],r["min_horizontal_discriminant"])<=0 or r["projected_residual"]>3.1e-13:
                raise FloatingPointError("True regular disk returned outside its original domain")
            last[:]=[key,r]
        return last[1]
    def fun(x,Y,p):
        s,ds=obj.chart(x,p[0]);return ds*ops.apply(s,Y,p)[0][:-1]
    def jac(x,Y,p):
        s,ds=obj.chart(x,p[0]);v,J=ops.apply(s,Y,p,True);return ds*J[:-1,:2*m],ds*J[:-1,2*m:]
    def bc(ya,yb,p):
        H,S,_,_=ops.boundary(yb,p,edge_modes);r=disk(H,False)
        native=np.r_[ya,(S[:m]-r["slope"][:m])/(np.sqrt(1+broad.DISK.slope**2)*obj.bcweights[:m])]
        return native if anchor is None else np.r_[native,Aref@(p-Pref)]
    def bc_jac(ya,yb,p):
        H,S,Hj,Sj=ops.boundary(yb,p,edge_modes,True);r=disk(H,True)
        K=(Sj[:m]-np.asarray(r["slope_jacobian"])[:m]@Hj)/(np.sqrt(1+broad.DISK.slope**2)*obj.bcweights[:m,None])
        A=np.zeros((3*m,2*m));A[:2*m]=np.eye(2*m)
        B=np.zeros_like(A);B[2*m:]=K[:,:2*m]
        P=np.zeros((3*m,L));P[2*m:]=K[:,2*m:]
        if anchor is not None:
            A=np.vstack((A,np.zeros((L-m,2*m))));B=np.vstack((B,np.zeros((L-m,2*m))));P=np.vstack((P,Aref))
        return A,B,P
    return ops,cap,disk,fun,jac,bc,bc_jac
