"""Finite covariant curvature constraints for a physical world displacement.

The old material tangents are whitened at each price site. For ||dV||<=a,
the new unit normal has tangential part of norm at most a. The old
covariant second derivative removes the whole tangent connection from
both old and new jets. All eight sign matrices below bound both possible
curvature signs of the finite position update.
"""
import numpy as np
from scipy.optimize import linprog
from geometry import Basis
from joint_true_area_material_torus import area_and_gradient
from world_covector_harmonic_torus import covectors
from all_released_actual_normalized_physical_worlds import union_modes,physical_section
from release_initial_efficiency import extreme_pairs
from direct_positive_harmonic_torus import SH

def pack(M):return M[...,[0,0,1],[0,1,1]]
def eigdirections(v):
    a=v[:,0];b=v[:,1];c=v[:,2]
    low=.5*(a+c)-np.hypot(.5*(a-c),b)
    phi=.5*np.arctan2(2*b,a-c)
    return low,np.stack([-np.sin(phi),np.cos(phi)],axis=1)
def ray(v):return np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],axis=1)

class Reserve:
    def __init__(self,stage,B,U,s,r):
        self.a=.063;self.r=1.00125*r;self.N=stage.N
        W=stage.W;T=W[:,1:3]
        V=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));E=V@T
        dW=s*np.stack([B.jets(u) for u in U]);self.dt=V@dW[:,:,1:3]
        t=np.einsum('nai,wnbi->wnab',E,self.dt)
        self.g=pack(t+t.swapaxes(-1,-2))
        p,q=V[:,[0,0,1]],V[:,[0,1,1]]
        A=np.stack([p[:,:,0]*q[:,:,0],p[:,:,0]*q[:,:,1]+p[:,:,1]*q[:,:,0],p[:,:,1]*q[:,:,1]],axis=2)
        hh=A@W[:,3:]
        gamma=hh@E.swapaxes(1,2)
        adj=A@dW[:,:,3:]-gamma@self.dt
        self.k=(hh@self.N[:,:,None])[:,:,0]
        self.kn=(adj@self.N[...,None])[...,0]
        self.xy=adj@E.swapaxes(1,2)
        self.b=np.zeros_like(self.k);self.b[:,0]=self.b[:,2]=.997
    def cuts(self,w,sl):
        dw=np.tensordot(w,self.dt,axes=1)
        u,s,vt=np.linalg.svd(dw,full_matrices=False)
        out=[];top=np.argsort(-s[:,0])[:6]
        for i in top:
            if s[i,0]<=self.a+2e-6:break
            out.append((u[i,:,0]@self.dt[:,i]@vt[i,0],0.,self.a))
        g=self.b+.997*np.tensordot(w,self.g,axes=1)
        k=self.k+np.tensordot(w,self.kn,axes=1)
        xy=np.tensordot(w,self.xy,axes=1)
        mx=0.
        for sg in (-1,1):
            for u0,v0 in [(-1,-1),(-1,1),(1,-1),(1,1)]:
                z=g-self.r*(sg*k+self.a*(u0*xy[:,:,0]+v0*xy[:,:,1]))
                lo,v=eigdirections(z);idx=np.argsort(lo)[:4];mx=max(mx,float(-lo.min()))
                for i in idx:
                    if lo[i]>=-sl-2e-6:break
                    vv=np.array([v[i,0]**2,2*v[i,0]*v[i,1],v[i,1]**2])
                    # self.b is the .997 I term of the lower tangent matrix.
                    raw=self.r*(sg*self.kn[:,i]+self.a*(u0*self.xy[:,i,:,0]+v0*self.xy[:,i,:,1]))-.997*self.g[:,i]
                    right=.997-self.r*sg*(self.k[i]@vv)
                    out.append((raw@vv,-1.,right))
        return out,float(s[:,0].max()),mx

def design(P,t,f,q,H,kt,mc,BA,Aref,r,fun,do_fd):
    st,B,s=physical_section(P,t,f,q,H,kt,mc,BA,Aref,r,fun)
    R,y,typ,g,loc=covectors(st,B,21);A,da=area_and_gradient(P,BA,True)
    z=R.reshape(len(R),-1);rhs=s*(z-(.5*z@P.reshape(-1))[:,None]*da.reshape(1,-1))
    U=union_modes(rhs,typ,P);nu=len(U)
    loggrad=U.reshape(nu,-1)@da.ravel()
    U=U-.5*loggrad[:,None,None,None]*P
    flat=U.reshape(nu,-1);J=rhs@flat.T;zone=Reserve(st,B,U,s,r)
    rows=[];vec=[]
    def append(row,em,eg,b):
        rows.append(np.r_[row,-row,em,eg]);vec.append(b)
    for j,k,v in zip(J,typ,y):
        if k==0:append(j,-1.,0.,-v)
        else:append(j,0.,-1.,.995-v)
    if t==0.:
        X=P.reshape(-1,3);F=U.reshape(nu,-1,3);i,j,D=extreme_pairs(X,80)
        for a,b in zip(i,j):
            line=X[a]-X[b];d=line/np.linalg.norm(line)
            append((F[:,a]-F[:,b])@d,0.,0.,D-line@d+.00008)
    rows.append(np.r_[np.ones(2*nu),0.,0.]);vec.append(.145)
    ans=None
    for it in range(12):
        res=linprog(np.r_[np.full(2*nu,.09),1.,32.],A_ub=np.array(rows),b_ub=np.array(vec),
                    bounds=[(0,.028)]*(2*nu)+[(0,None),(0,None)],method='highs-ipm')
        if not res.success:raise ArithmeticError('covariant corrective exchange '+res.message)
        w=res.x[:nu]-res.x[nu:2*nu];sl=res.x[-1]
        cuts,norm,slack=zone.cuts(w,sl)
        merit=res.x[-2]+32*max(sl,slack)+20*max(0.,norm-zone.a)
        if ans is None or merit<ans[0]:ans=(merit,w.copy(),res.x[-2:].copy(),norm,slack,len(cuts),it)
        if not cuts:break
        for cc,gx,y0 in cuts:append(cc,0.,gx,y0)
    _,w,ep,norm,slack,ncut,num=ans;d=np.tensordot(w,U,axes=1)
    # Numerical log-area tangent identity at this same raw section.
    area_error=abs(np.dot(da.ravel(),d.ravel()))
    if area_error>3e-10:raise ArithmeticError('a finite raw direction retained an area scale')
    return d,st.price,ep,area_error,nu,[norm,slack,ncut,num]
