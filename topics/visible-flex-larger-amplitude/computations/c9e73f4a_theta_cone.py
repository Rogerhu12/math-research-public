"""Convex angular-phase feasibility for a fixed radial coordinate and reference metric."""
import numpy as np
from scipy.optimize import linprog


class AngularCone:
    def __init__(self,r,b0,c0,B,C,shape,weight=None,H=None,h0=None,min_h=.01):
        self.shape=tuple(shape);self.r=np.asarray(r).ravel();self.b0=np.asarray(b0).ravel();self.c0=np.asarray(c0).ravel()
        self.B=np.asarray(B,dtype=float).reshape(len(self.r),-1);self.C=np.asarray(C,dtype=float).reshape(self.B.shape)
        if self.r.size!=np.prod(shape) or np.min(self.r)<=0 or self.r.shape!=self.b0.shape or self.r.shape!=self.c0.shape:
            raise ValueError('invalid station arrays')
        if len(shape)!=2:raise ValueError('row selection requires a rectangular station index')
        self.H=None if H is None else np.asarray(H,dtype=float).reshape(self.B.shape)
        self.h0=np.ones_like(self.r) if h0 is None else np.broadcast_to(np.asarray(h0),self.shape).ravel()
        self.min_h=float(min_h)
        if self.min_h<=0:raise ValueError('inverse radius must stay positive')
        self.fixed_floor=float(np.max(abs(1/self.r**2-1)))
        self.weight=np.ones(self.B.shape[1]) if weight is None else np.asarray(weight)
    def unscaled(self,x):
        h=self.h0 if self.H is None else self.h0+self.H@x
        return self.b0+self.B@x,self.c0+self.C@x,h
    def matrices(self,x):
        b,c,h=self.unscaled(x);b=b/h;c=c/h;r=self.r
        E=(1+(b/c)**2)/r**2-1;F=-b/(r*c*c);G=1/c**2-1
        op=.5*(abs(E+G)+np.hypot(E-G,2*F))
        return b,c,op
    def maximum(self,x):
        _,c,op=self.matrices(x);h=self.unscaled(x)[2];return float(op.max()) if min(c)>0 and min(h)>=self.min_h else np.inf
    def feasible(self,eps,warm,waves=36):
        r=self.r;l=1/np.sqrt(1+eps);up=1/np.sqrt(1-eps)
        if np.any((r<=l)|(r>=up)):return None,'radial row'
        d=np.sqrt(up*up-r*r);h=np.sqrt(r*r-l*l);n=len(warm)
        # Minimize the frequency-weighted amplitude to avoid uncontrolled unmeasured oscillations.
        A=[np.c_[np.diag(self.weight),-np.ones(n)],np.c_[-np.diag(self.weight),-np.ones(n)]];rhs=[np.zeros(n),np.zeros(n)]
        x=warm.copy()
        for wave in range(waves):
            b,c,rad=self.unscaled(x);vu=np.hypot(b/d,c/up);vl=np.hypot(l*b/h,l*rad)
            errs=[vu-rad,vl-c]
            if self.H is not None:errs.append(self.min_h-rad)
            if max(float(max(ee)) for ee in errs)<3.e-10:return x,'solved'
            for lower,err in enumerate(errs):
                active=np.flatnonzero(err>2.e-10)
                if not len(active):continue
                ix=active[np.argsort(-err[active])[:100]]
                per=err.reshape(self.shape).argmax(1)+np.arange(self.shape[0])*self.shape[1]
                ix=np.unique(np.r_[ix,per[err[per]>2.e-10]])
                if lower==2:
                    a=-self.H[ix];target=self.h0[ix]-self.min_h
                elif lower:
                    u=(l*b[ix]/h[ix])/vl[ix];v=l*rad[ix]/vl[ix]
                    a=(u*l/h[ix])[:,None]*self.B[ix]-self.C[ix]
                    if self.H is not None:a+=(v*l)[:,None]*self.H[ix]
                    target=self.c0[ix]-v*l*self.h0[ix]-u*l*self.b0[ix]/h[ix]
                else:
                    u=(b[ix]/d[ix])/vu[ix];v=(c[ix]/up)/vu[ix]
                    a=(u/d[ix])[:,None]*self.B[ix]+(v/up)[:,None]*self.C[ix]
                    if self.H is not None:a-=self.H[ix]
                    target=self.h0[ix]-u*self.b0[ix]/d[ix]-v*self.c0[ix]/up
                A.append(np.c_[a,np.zeros(len(ix))]);rhs.append(target)
            res=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),
                        bounds=[(None,None)]*n+[(0,None)],method='highs',
                        options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
            if not res.success:return None,res.message
            x=res.x[:-1]
        return None,'cut budget'
    def solve(self,n=12):
        x=np.zeros(self.B.shape[1]);hi=self.maximum(x);lo=self.fixed_floor;history=[]
        for _ in range(n):
            e=(lo+hi)/2;z,reason=self.feasible(e,x)
            if z is not None and self.maximum(z)<=e+2.e-8:x=z;hi=min(hi,self.maximum(z))
            else:lo=e
            history.append(dict(trial=e,feasible=z is not None,reason=reason,incumbent=hi))
        return x,history
