"""R873 exact central mass/vector reserve and uniquely tilted full positive residual density."""
import numpy as np
from scipy.optimize import minimize,least_squares
import density_lip_moment as base
import mixed_type_lip_waypoints as shape


dot=base.dot


class Density(base.Density):
    def __init__(self,T,log_base,speed,w,D,theta,radius,theta_ref,central_length,curve):
        self.w=w[:,None];self.log=log_base
        self.axis=np.array([1.,1.,1/np.sin(theta_ref)])
        self.S=np.broadcast_to(T*self.axis,log_base.shape+(3,))
        self.goal=D*self.axis;self.radius=radius
        self.m0=np.broadcast_to(radius*speed,log_base.shape)
        self.exact_reserved_length=curve.full_mass
        self.exact_reserved_moment=curve.full_vector
        mass=central_length-self.exact_reserved_length
        self.M=mass
        self.mu=(self.goal-self.exact_reserved_moment*self.axis)/mass[:,None]
        if np.min(mass)<=0:raise ArithmeticError("actual five-arc curvature reservation exhausts the central length")
        self.remaining_margin=self.M*shape.hull_margin(curve.vertices*self.axis,self.mu)
        if np.min(self.remaining_margin)<=0:
            raise ArithmeticError("actual residual vector is outside the complete six-waypoint scaled hull: %g"%np.min(self.remaining_margin))
        self.lam=np.ones(len(D));self.m=self.m0
        c=np.zeros_like(D)
        for _ in range(70):
            P,mean,cov,cost=self.stats(c)
            err=mean-self.mu
            done=np.linalg.norm(err,axis=1)<2e-12
            if np.all(done):break
            step=np.linalg.solve(cov+np.eye(3)*1e-13,err[...,None])[...,0]
            amp=np.where(done,0.,1.)
            assertive=dot(err,step)
            chosen=c.copy()
            for j in range(20):
                trial=c-amp[:,None]*step
                pn,mn,_,value=self.stats(trial,False)
                improve=(value<=cost-.0001*amp*assertive)|(np.linalg.norm(mn-self.mu,axis=1)<.75*np.linalg.norm(err,axis=1))
                take=(amp>0)&improve
                chosen[take]=trial[take]
                amp[take]=0.;amp[~take]*=.5
                if not np.any(amp>0):break
            c=chosen
        # Convex global recovery on exactly the failed physical moment,
        # including all original directions and their quadrature masses.
        _,test,_,_=self.stats(c,False)
        bad=np.flatnonzero(np.linalg.norm((test-self.mu)*self.M[:,None]/self.axis,axis=1)>2e-11)
        self.recovered_angles=len(bad)
        for k in bad:
            S=self.S[:,k];log=self.log[:,k];want=self.mu[k];w=self.w[:,0]
            def packet(x):
                a=log+S@x;top=np.max(a);v=w*np.exp(a-top);total=v.sum();prob=v/total
                mean=prob@S;u=S-mean
                return top+np.log(total)-x@want,mean-want,u.T@(prob[:,None]*u)
            starts=[c[k].copy(),np.zeros(3)]
            best=starts[0];score=np.linalg.norm(packet(best)[1])
            for seed in starts:
                result=minimize(lambda x:packet(x)[0],seed,jac=lambda x:packet(x)[1],
                     hess=lambda x:packet(x)[2],method="trust-exact",options={"gtol":8e-13,"maxiter":320})
                for init in (result.x,seed):
                    fine=least_squares(lambda x:packet(x)[1],init,jac=lambda x:packet(x)[2],
                           xtol=2e-14,ftol=2e-14,gtol=2e-14,max_nfev=420,x_scale="jac")
                    error=np.linalg.norm(packet(fine.x)[1])
                    if np.isfinite(error) and error<score:best=fine.x;score=error
                    if score<8e-12:break
                if score<8e-12:break
            c[k]=best
        self.c=c;self.P,mean,self.cov,_=self.stats(c)
        self.C=self.S-self.mu[None,:,:]
        self.residual_density=mass[None,:]*self.P
        self.p=self.m0+self.residual_density
        if np.any(~np.isfinite(self.p)) or np.any(self.p<=0):
            raise ArithmeticError("positive physical five-arc density is not representable at a genuine arclength node")
        self.error=float(np.max(np.linalg.norm((mean-self.mu)*mass[:,None]/self.axis,axis=1)))
        if self.error>1e-8:raise ArithmeticError("finite fixed-trace covariance solve did not reach the real endpoint")
        self.minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov)))
        self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov/self.axis[None,:,None]/self.axis[None,None,:])))

    def forward(self,dT,dlog,dspeed):
        # T, physical radius and phase-specific incident endpoints are fixed when
        # differentiating the fitted word. A free constant column would cancel.
        prob=self.w*self.P
        v=np.einsum("nq,nqi->qi",prob*dlog,self.C,optimize=True)
        dc=-np.linalg.solve(self.cov,v[...,None])[...,0]
        return self.residual_density*(dlog-np.sum(prob*dlog,axis=0)+np.einsum("nqi,qi->nq",self.C,dc,optimize=True))

    def transpose(self,force):
        centered=self.P*(force-self.w*np.sum(self.P*force,axis=0))
        v=np.einsum("nq,nqi->qi",centered,self.C,optimize=True)
        dual=np.linalg.solve(self.cov,v[...,None])[...,0]
        log=self.M[None,:]*(centered-self.w*self.P*np.einsum("nqi,qi->nq",self.C,dual,optimize=True))
        return np.zeros_like(self.S),log,np.zeros_like(log)

    def parameter_column(self,Ttheta,dm,dv):
        dS=Ttheta*self.axis
        q=self.w*self.P
        prof=np.einsum("nqi,qi->nq",dS,self.c,optimize=True)
        target=(-dv*self.axis-dm[:,None]*self.mu)/self.M[:,None]
        rhs=target-np.sum(q[...,None]*(dS+self.C*prof[...,None]),axis=0)
        dc=np.linalg.solve(self.cov,rhs[...,None])[...,0]
        score=prof+np.einsum("nqi,qi->nq",self.S,dc,optimize=True)
        return dm[None,:]*self.P+self.residual_density*(score-np.sum(q*score,axis=0))
