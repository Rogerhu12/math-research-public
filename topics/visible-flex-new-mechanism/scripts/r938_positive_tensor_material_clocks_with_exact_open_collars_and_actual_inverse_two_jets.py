"""Positive tensor-spline material clocks, exact open collars, and all actual inverse two-jets.
The clocks change coordinates only. They cannot cure an intrinsic obstruction of a fixed image.
"""
import numpy as np
from math import factorial
from scipy.interpolate import BSpline,PPoly
from numpy.polynomial import Polynomial
from r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies import Jet2

TAU=2*np.pi
CB=np.array([[1,-3,3,-1],[4,0,-6,3],[1,3,3,-3],[0,0,0,1]],float)/6
CI=CB/np.arange(1,5)
CD=CB[:,1:]*np.arange(1,4)
CDD=CB[:,2:]*np.array([2,6])

def jet(v,q=0.,u=0.,qq=0.,qu=0.,uu=0.):
    v,q,u,qq,qu,uu=np.broadcast_arrays(v,q,u,qq,qu,uu)
    return Jet2(v,np.stack((q,u),axis=-1),np.stack((qq,qu,qu,uu),axis=-1).reshape(v.shape+(2,2)))

def gate(q,window):
    a,b,c,d=window;q=np.asarray(q)
    def rise(lo,hi):
        t=np.clip((q-lo)/(hi-lo),0,1);inside=(q>lo)&(q<hi)
        value=t**4*(35+t*(-84+t*(70-20*t)))
        first=np.where(inside,140*t**3*(1-t)**3/(hi-lo),0.)
        second=np.where(inside,420*t**2*(1-t)**2*(1-2*t)/(hi-lo)**2,0.)
        return jet(value,first,0.,second)
    return rise(a,b)*(1-rise(c,d))

def knots_for(n,degree=3):
    if n<degree+1:raise ValueError('Insufficient positive radial spline coefficients')
    return np.r_[np.zeros(degree+1),np.linspace(0,1,n-degree+1)[1:-1],np.ones(degree+1)]

def greville(knots,degree=3):
    return np.array([np.mean(knots[i+1:i+degree+1]) for i in range(len(knots)-degree-1)])

def positive_coefficients(q,values,count):
    knots=knots_for(count);nodes=greville(knots)
    D=np.column_stack([np.interp(nodes,q,values[:,j]) for j in range(values.shape[1])])
    if not np.isfinite(D).all() or D.min()<=0:raise ValueError('Density must be genuinely positive')
    return knots,D

class TensorDensity:
    def __init__(self,knots,coefficients,offset):
        self.knots=np.asarray(knots);self.D=np.asarray(coefficients);self.offset=float(offset)
        self.nr,self.nu=self.D.shape;self.h=TAU/self.nu
        self.sp=BSpline(self.knots,np.eye(self.nr),3,extrapolate=False)
        if len(self.knots)!=self.nr+4 or self.D.min()<=0:raise ValueError('Invalid positive tensor density')
        self.prefix=np.zeros((self.nr,self.nu+1))
        for j in range(4):
            self.prefix[:,1:]+=self.h*CI[j].sum()*np.cumsum(np.roll(self.D,1-j,axis=1),axis=1)
        self.origin=self._circle(np.array([0.]))[3][0]
        self.bounds=dict(minimum_coefficient=float(self.D.min()),maximum_coefficient=float(self.D.max()),
            normalized_density_lower=float(self.D.min()/self.D.max()))
    def _circle(self,u):
        u=np.asarray(u);x=(u-self.offset)/self.h;k=np.floor(x).astype(int);t=x-k;idx=k%self.nu
        selected=self.D[:,(idx[:,None]+np.arange(-1,3))%self.nu]
        powers=t[:,None]**np.arange(4)
        weights=powers@CB.T;dweights=(powers[:,:3]@CD.T)/self.h
        ddweights=(powers[:,:2]@CDD.T)/self.h**2
        rows=[np.einsum('ink,nk->ni',selected,w) for w in (weights,dweights,ddweights)]
        integral_weights=(t[:,None]*powers)@CI.T
        integral=self.prefix[:,idx].T+(k//self.nu)[:,None]*self.prefix[:,-1]
        integral+=self.h*np.einsum('ink,nk->ni',selected,integral_weights)
        return (*rows,integral)
    def parts(self,q,u):
        q=np.asarray(q);a,au,auu,C=self._circle(u);C=C-self.origin
        B=[self.sp(q,nu=d) for d in range(3)]
        rho=np.sum(B[0]*a,axis=1);rq=np.sum(B[1]*a,axis=1);ru=np.sum(B[0]*au,axis=1)
        cumulative=jet(np.sum(B[0]*C,axis=1),np.sum(B[1]*C,axis=1),rho,
            np.sum(B[2]*C,axis=1),rq,ru)
        mean=jet(B[0]@self.D.mean(axis=1),B[1]@self.D.mean(axis=1),0.,B[2]@self.D.mean(axis=1))
        density=jet(rho,rq,ru,np.sum(B[2]*a,axis=1),np.sum(B[1]*au,axis=1),np.sum(B[0]*auu,axis=1))
        return cumulative,mean,density
    def weighted_integrals(self,window):
        # Each integrand is a cubic B-spline times one degree-seven gate, integrated exactly by polynomial arithmetic.
        a,b,c,d=window;breaks=np.unique(np.r_[self.knots,window]);pieces=[]
        for lo,hi in zip(breaks[:-1],breaks[1:]):
            mid=(lo+hi)/2
            if mid<=a or mid>=d:f=Polynomial([0.])
            elif mid<b:
                t=Polynomial([(lo-a)/(b-a),1/(b-a)])
                f=35*t**4-84*t**5+70*t**6-20*t**7
            elif mid<=c:f=Polynomial([1.])
            else:
                t=Polynomial([(lo-c)/(d-c),1/(d-c)])
                f=1-(35*t**4-84*t**5+70*t**6-20*t**7)
            # Read at the left endpoint from this cell's polynomial; cubic splines have only a third-derivative jump.
            probe=np.nextafter(lo,hi)
            bcoef=np.stack([self.sp(probe,nu=j)/factorial(j) for j in range(4)])
            # Translate that polynomial from probe back to lo to avoid assigning the wrong knot-side cubic.
            delta=lo-probe
            translated=np.zeros_like(bcoef)
            for j in range(4):
                for k in range(j,4):
                    from math import comb
                    translated[j]+=comb(k,j)*delta**(k-j)*bcoef[k]
            prod=np.zeros((11,self.nr))
            for j,v in enumerate(f.coef):
                prod[j:j+4]+=v*translated
            pieces.append(prod[::-1])
        pp=PPoly(np.stack(pieces,axis=1),breaks,extrapolate=False).antiderivative()
        origin=pp(0.)
        return pp,origin,pp(1.)-origin

class PositiveClock:
    def __init__(self,kind,density,window,amplitude=1.):
        self.kind=kind;self.density=density;self.window=tuple(window);self.amplitude=float(amplitude)
        if kind not in ('angular','radial') or not(0<=amplitude<=1) or not np.all(np.diff(window)>0):
            raise ValueError('Invalid clock definition')
        if kind=='radial':
            self.integral,self.integral_origin,self.total=density.weighted_integrals(window)
            self.total_gate=float(self.total.sum())
        self.global_derivative_lower=(1-amplitude)+amplitude*density.bounds['normalized_density_lower']
    def forward(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));w=gate(q,self.window)
        if self.kind=='angular':
            A,mean,_=self.density.parts(q,u)
            result=(1-self.amplitude*w)*jet(u,0.,1.)+self.amplitude*w*A/mean
        else:
            a,au,auu,_=self.density._circle(u)
            B=[self.density.sp(q,nu=d) for d in range(2)]
            F=self.integral(q)-self.integral_origin;f=w.v;fp=w.g[:,0]
            raw=np.sum(B[0]*a,axis=1);rawq=np.sum(B[1]*a,axis=1);rawu=np.sum(B[0]*au,axis=1)
            accum=jet(np.sum(F*a,axis=1),f*raw,np.sum(F*au,axis=1),fp*raw+f*rawq,f*rawu,np.sum(F*auu,axis=1))
            total=jet(a@self.total,0.,au@self.total,0.,0.,auu@self.total)
            count=jet(F.sum(axis=1),f,0.,fp)
            result=jet(q,1.,0.)+self.amplitude*(self.total_gate*accum/total-count)
        hard=(q<=self.window[0])|(q>=self.window[3])
        ident=jet(u,0.,1.) if self.kind=='angular' else jet(q,1.,0.)
        result.v=np.where(hard,ident.v,result.v);result.g=np.where(hard[:,None],ident.g,result.g)
        result.h=np.where(hard[:,None,None],ident.h,result.h)
        return result
    def inverse(self,q,u):
        q,u=np.broadcast_arrays(np.asarray(q),np.asarray(u));q=q.ravel();u=(u.ravel()%TAU)
        target=u if self.kind=='angular' else q
        source=target.copy();lo=np.zeros_like(source);hi=np.full_like(source,TAU if self.kind=='angular' else 1.)
        which=1 if self.kind=='angular' else 0
        for unused in range(84):
            f=self.forward(q,source) if self.kind=='angular' else self.forward(source,u)
            error=f.v-target;der=f.g[:,which]
            if der.min()<=0:raise ArithmeticError('A positive clock has lost its actual derivative')
            if abs(error).max()<3e-13:break
            hi=np.where(error>0,source,hi);lo=np.where(error<0,source,lo)
            candidate=source-error/der;width=hi-lo
            # A valid Newton step can oscillate arbitrarily close to the two old endpoints.
            # Require central progress, and use only bisection after twenty attempts.
            inside=(candidate>lo+.1*width)&(candidate<hi-.1*width)&(unused<20)
            source=np.where(abs(error)<1e-14,source,np.where(inside,candidate,(hi+lo)/2))
        f=self.forward(q,source) if self.kind=='angular' else self.forward(source,u)
        if abs(f.v-target).max()>2e-11:
            k=int(np.argmax(abs(f.v-target)))
            raise ArithmeticError('Positive clock inverse has not converged: '+repr(dict(kind=self.kind,error=float(f.v[k]-target[k]),source=float(source[k]),target=float(target[k]),derivative=float(f.g[k,which]),bracket=[float(lo[k]),float(hi[k])])) )
        M=np.zeros((6,len(q),2))
        if self.kind=='angular':
            fq,fu=f.g.T;fqq=f.h[:,0,0];fqu=f.h[:,0,1];fuu=f.h[:,1,1]
            sq=-fq/fu;su=1/fu
            M[0,:,0]=q;M[0,:,1]=source;M[1,:,0]=1;M[1,:,1]=sq;M[2,:,1]=su
            M[3,:,1]=-(fqq+2*fqu*sq+fuu*sq*sq)/fu
            M[4,:,1]=-(fqu+fuu*sq)*su/fu;M[5,:,1]=-fuu*su*su/fu
        else:
            fq,fu=f.g.T;fqq=f.h[:,0,0];fqu=f.h[:,0,1];fuu=f.h[:,1,1]
            sq=1/fq;su=-fu/fq
            M[0,:,0]=source;M[0,:,1]=u;M[1,:,0]=sq;M[2,:,0]=su;M[2,:,1]=1
            M[3,:,0]=-fqq*sq*sq/fq
            M[4,:,0]=-(fqq*su+fqu)*sq/fq;M[5,:,0]=-(fqq*su*su+2*fqu*su+fuu)/fq
        return M
    def definition(self):
        return dict(kind=self.kind,knots=self.density.knots,coefficients=self.density.D,offset=self.density.offset,
            window=np.array(self.window),amplitude=self.amplitude,global_derivative_lower=self.global_derivative_lower)

def pullback(W,M):
    q1,u1=M[1].T;q2,u2=M[2].T
    return np.stack((W[0],W[1]*q1[:,None]+W[2]*u1[:,None],W[1]*q2[:,None]+W[2]*u2[:,None],
        W[3]*q1[:,None]**2+2*W[4]*(q1*u1)[:,None]+W[5]*u1[:,None]**2+W[1]*M[3,:,0,None]+W[2]*M[3,:,1,None],
        W[3]*(q1*q2)[:,None]+W[4]*(q1*u2+u1*q2)[:,None]+W[5]*(u1*u2)[:,None]+W[1]*M[4,:,0,None]+W[2]*M[4,:,1,None],
        W[3]*q2[:,None]**2+2*W[4]*(q2*u2)[:,None]+W[5]*u2[:,None]**2+W[1]*M[5,:,0,None]+W[2]*M[5,:,1,None]))

class ClockedCurve:
    def __init__(self,base,clock):self.base=base;self.clock=clock
    def evaluate(self,q,u):
        M=self.clock.inverse(q,u)
        return pullback(self.base.evaluate(M[0,:,0],M[0,:,1]),M)

class StadiumCurve:
    def __init__(self,seed):self.seed=seed
    def evaluate(self,q,u):return self.seed.evaluate(q,u)[0]
