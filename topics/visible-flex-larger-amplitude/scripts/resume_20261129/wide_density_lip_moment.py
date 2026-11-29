"""Wide physical length in the actual moment and curvature-reserve equations."""
import numpy as np
from scipy.optimize import minimize,least_squares
import density_lip_moment as previous
from wide_density_lip_controls import L

Arc=previous.Arc
dot=previous.dot


class Density(previous.Density):
    def __init__(self,T,log_base,speed,w,D,theta,radius):
        self.w=w[:,None];self.axis=np.array([1.,1.,1./np.sin(theta)])
        self.S=T*self.axis;self.log=log_base;self.m0=radius*speed;self.radius=radius
        self.goal=D*self.axis
        sec=1/np.cos(theta)
        self.faces=np.array(((1.,sec,0.),(-1.,sec,0.),(0.,-sec,1.),(0.,-sec,-1.)))
        self.fb=np.array([1.,1.,0.,0.])
        self.margin=L*self.fb[None,:]-self.goal@self.faces.T
        self.I,self.Q=self.raw_moments(self.m0,self.S)
        ratio=(self.I[:,None]*self.fb-self.Q@self.faces.T)/self.margin
        # This smooth reserve multiplier is exactly one whenever every full
        # radius budget leaves a fixed margin. All other cases retain their
        # actual reduced radius and report it. The three moments stay exact.
        d=.001
        x=ratio-1+d/2
        u=np.clip(x/d+.5,0.,1.)
        h=np.where(x<=-d/2,0.,np.where(x>=d/2,x,d*u**4*(2.5-3*u+u*u)))
        hp=u**3*(10+u*(-15+6*u))
        fac=1+h
        self.lam=1/np.prod(fac,axis=1)
        self.dlog=-hp/(fac*self.margin)
        self.m=self.m0*self.lam[None,:]
        I,Q=self.raw_moments(self.m,self.S)
        self.M=L-I
        if np.any(self.M<=0):raise ArithmeticError("positive residual length lost")
        self.mu=(self.goal-Q)/self.M[:,None]
        self.remaining_margin=(self.M[:,None]*self.fb-(self.goal-Q)@self.faces.T)
        if np.min(self.remaining_margin)<=0:raise ArithmeticError("true remaining moment left its tetrahedron")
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
        self.p=self.m+self.M[None,:]*self.P
        self.error=float(np.max(np.linalg.norm((mean-self.mu)*self.M[:,None]/self.axis,axis=1)))
        if self.error>1e-8:raise ArithmeticError("finite entropy moment solver did not reach the physical endpoint")
        self.minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov)))
        self.physical_minimum_singular=float(np.min(np.linalg.eigvalsh(self.cov/self.axis[None,:,None]/self.axis[None,None,:])))

