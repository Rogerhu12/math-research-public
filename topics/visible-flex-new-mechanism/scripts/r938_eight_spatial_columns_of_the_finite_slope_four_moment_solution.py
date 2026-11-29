"""Eight differentiable density/slope controls, with four exact displacement and length constraints."""
import numpy as np
from scipy.optimize import brentq
from r938_two_active_fields_and_the_exact_meridian_moment_jacobian import Immersion


class SlopeMeridian:
    def __init__(self,base,q):
        self.base=base;self.q=np.asarray(q,float)
        if base.blend!=1. or self.q.shape!=(8,):raise ValueError('different complete meridian')
        self.hor=np.r_[base.horizontal,0.];self.up=np.array([0.,0.,1.])
        self.side=np.array([-self.hor[1],self.hor[0],0.])
        a,b=base.alpha,base.beta
        self.edges=np.unique(np.r_[base.edges,a+.05*(b-a),a+.10*(b-a),a+.90*(b-a),a+.95*(b-a)])
        h=np.diff(self.edges)/2
        th=((self.edges[1:]+self.edges[:-1])[:,None]/2+h[:,None]*base.nodes).ravel()
        w=(h[:,None]*base.weights).ravel()
        e=np.column_stack((np.ones_like(th),np.cos(th),np.sin(th)))
        F,_,_=Immersion.basis(self,th)
        window=base.mask(th)
        C=base.r+window*(base.rho0(th)-base.r)
        target=np.array([base.L0,1.,base.m])
        def system(eta):
            B=(1-window)*np.exp(e@eta+F@self.q[:4])
            return (w*(C+B))@e-target,(e.T*(w*B))@e,B
        eta=np.r_[base.logscale,base.eta]
        for _ in range(40):
            res,G,B=system(eta)
            if max(abs(res))<2.e-13:break
            step=np.linalg.solve(G,-res)
            for j in range(24):
                trial=eta+step*2.**-j
                if np.linalg.norm(system(trial)[0])<np.linalg.norm(res):eta=trial;break
            else:raise ArithmeticError('stalled nonlinear three-moment density')
        res,G,B=system(eta)
        if np.max(abs(res))>1.e-11 or not np.isfinite(eta).all():raise ArithmeticError('three-point mass mismatch')
        self.eta=eta;self.eta_q=np.linalg.solve(G,-(e.T*(w*B))@F)
        R=C+B
        Rq=np.column_stack((B[:,None]*(F+e@self.eta_q),np.zeros_like(F)))
        u,bump,_=self.shape(th)
        mass=(w*R)@bump
        self.c=float((w*R)@(bump*u)/mass)
        self.cq=(w*bump*(u-self.c))@Rq/mass
        sigma=bump*(u-self.c);dsigma=-bump[:,None]*self.cq
        E=np.column_stack((np.ones_like(th),e[:,1:],sigma))
        E_q=np.zeros((len(th),4,8));E_q[:,3,:]=dsigma
        G0,der0=self.matrix(w,B,Rq,E,E_q)
        inv=np.linalg.inv(G0)
        lam=1./np.trace(inv)
        if not lam>0:raise ArithmeticError('positive four-moment direction lost')
        lq=lam**2*np.einsum('ij,jkq,ki->q',inv,der0,inv,optimize=True)
        ang=(base.angle-np.pi/2)/.055;gate=max(0.,1.-ang*ang)**4
        pattern=gate*np.array([1.,ang,2*ang**2-1,4*ang**3-3*ang])*(5/64)
        raw=float(pattern@self.q[4:]);aq=np.r_[np.zeros(4),pattern]
        if abs(raw)>1/80+1.e-15:raise ValueError('transverse slope exceeded its real coordinate bound')
        fac=1+raw*raw/(10*lam)
        self.amp=raw/np.sqrt(fac)
        self.aq=(aq+raw**3*lq/(20*lam**2))/fac**1.5
        self.lower=lam
        slope=self.amp*sigma/50
        sq=(self.aq*sigma[:,None]+self.amp*dsigma)/50
        norm=np.hypot(1.,slope);dn=slope[:,None]*sq/norm[:,None]
        E[:,0]=norm;E_q[:,0,:]=dn
        G,der=self.matrix(w,B,Rq,E,E_q)
        cost=slope*slope/(norm+1.)
        rhs=np.zeros(4);rhs[0]=(w*R)@cost
        self.h=np.linalg.solve(G,rhs)
        right=np.zeros((4,8));right[0]=(w*cost)@Rq+(w*R)@dn
        self.hq=np.linalg.solve(G,right-np.einsum('ijk,j->ik',der,self.h))
        self.reserve=1-2.5*float(np.linalg.norm(self.h))
        if not np.isfinite(self.reserve) or self.reserve<=0:raise ArithmeticError('finite density positivity failed')
        self.prefix=[np.zeros(36)]
        for left,right in zip(self.edges,self.edges[1:]):self.prefix.append(self.prefix[-1]+self.integral(left,right))
        self.prefix=np.asarray(self.prefix)
        tail=self.prefix[-1]
        self.debit=max(float(np.max(abs(tail[:4]-np.r_[target,0.]))),float(np.max(abs(tail[4:]))))
        if not np.isfinite(self.debit) or self.debit>2.e-9:raise ArithmeticError('four finite moments or their derivatives missed')

    @staticmethod
    def matrix(w,B,Bq,E,D):
        G=(E.T*(w*B))@E
        d=np.einsum('i,ia,ib,ic->abc',w,E,E,Bq,optimize=True)
        one=np.einsum('i,iac,ib->abc',w*B,D,E,optimize=True)
        return G,d+one+one.swapaxes(0,1)

    def shape(self,t):
        b=self.base;scale=2.5/(b.beta-b.alpha)
        u=scale*(t-b.alpha)-1.25;z=np.maximum(0.,1-u*u)
        return u,z**4,-8*scale*u*z**3

    def read(self,t):
        b=self.base;t=np.atleast_1d(t);co=np.cos(t);si=np.sin(t)
        e=np.column_stack((np.ones_like(t),co,si))
        F,_,_=Immersion.basis(self,t)
        mask=b.mask(t);B=(1-mask)*np.exp(e@self.eta+F@self.q[:4])
        C=b.r+mask*(b.rho0(t)-b.r)
        Bq=np.column_stack((B[:,None]*(F+e@self.eta_q),np.zeros_like(F)))
        u,w,dw=self.shape(t)
        sig=w*(u-self.c);sigq=-w[:,None]*self.cq
        sigt=dw*(u-self.c)+w*2.5/(b.beta-b.alpha)
        slope=self.amp*sig/50;st=self.amp*sigt/50
        sq=(self.aq*sig[:,None]+self.amp*sigq)/50
        norm=np.hypot(1.,slope);nq=slope[:,None]*sq/norm[:,None]
        E=np.column_stack((norm,co,si,sig))
        adjust=E@self.h
        rho=C+B*(1-adjust)
        rq=Bq*(1-adjust[:,None])-B[:,None]*(self.h[0]*nq+self.h[3]*sigq+E@self.hq)
        tangent=np.column_stack((norm,co,si,slope))
        deriv=tangent[:,:,None]*rq[:,None,:]
        deriv[:,0,:]+=rho[:,None]*nq;deriv[:,3,:]+=rho[:,None]*sq
        allval=np.column_stack((rho[:,None]*tangent,deriv.reshape(len(t),32)))
        return allval,(co,si,slope,st,sq,rho,norm)

    def integral(self,a,b):
        if a==b:return np.zeros(36)
        th=(a+b)/2+(b-a)/2*self.base.nodes
        return (b-a)/2*self.base.weights@self.read(th)[0]

    def sample(self,s):
        b=self.base;H=b.H;g=(s-b.s0)/H
        i=int(np.searchsorted(self.prefix[:,0],g,side='right')-1)
        a,r=self.edges[i:i+2];old=self.prefix[i]
        theta=brentq(lambda th:old[0]+self.integral(a,th)[0]-g,a,r,xtol=2.e-14)
        val=old+self.integral(a,theta);moment=val[:4];der=val[4:].reshape(4,8)
        co,si,t,tp,tq,rho,h=[x[0] for x in self.read(theta)[1]]
        T0=co*self.hor+si*self.up;n=-si*self.hor+co*self.up
        T=(T0+t*self.side)/h
        v=(self.side-t*T0)/h**3
        Ttheta=n/h+tp*v
        dt=-der[0]/(rho*h)
        P=b.p0+H*(moment[1]*self.hor+moment[2]*self.up+moment[3]*self.side)
        dP=H*(np.outer(self.hor,der[1])+np.outer(self.up,der[2])+np.outer(self.side,der[3])+np.outer(T,rho*h*dt))
        dT=np.outer(v,tq)+np.outer(Ttheta,dt)
        return P,T,dP,dT,float(np.linalg.norm(Ttheta)/(H*rho*h))
