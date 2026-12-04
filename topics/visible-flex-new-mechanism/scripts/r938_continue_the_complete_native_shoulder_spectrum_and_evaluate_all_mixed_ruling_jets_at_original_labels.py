"""Continue a saved full turning-angle spectrum over the short taper and differentiate its own ruled map."""
import numpy as np
from math import factorial
from r938_develop_the_physical_short_negative_taper_and_continue_its_actual_normal_rulings_across_a_flat_metric import Taper,TAU,dot


def mul(A,B):
    out=np.zeros_like(A+B)
    for i,j in np.ndindex(3,3):
        for k in range(i+1):
            for l in range(j+1):out[i,j]+=A[k,l]*B[i-k,j-l]
    return out


def jet(values):
    a=np.asarray(values)
    out=np.zeros((3,3)+a.shape,dtype=np.result_type(a,float));out[0,0]=a
    return out


def power(A,p):
    a=A[0,0];B=A/a;B[0,0]-=1.;c=1.;Q=jet(1.+0*a);out=Q.copy()
    for i in range(1,5):
        c*= (p-i+1)/i;Q=mul(Q,B);out+=c*Q
    return out*a**p


def log(A):
    a=A[0,0];B=A/a;B[0,0]-=1.;Q=jet(1.+0*a);out=jet(np.log(a))
    for i in range(1,5):
        Q=mul(Q,B);out+=(-1)**(i-1)/i*Q
    return out


def compose(arr,d):
    out=jet(arr[0]);q=jet(np.ones_like(arr[0]))
    for k in range(1,5):
        q=mul(q,d);out+=q*arr[k]/factorial(k)
    return out


class Traces:
    def __init__(self,state,rho):
        p=self.p=state.shape[0]
        self.k=np.arange(p//2+1);beta=state[:,0];vals=np.column_stack((state,rho))
        self.c=np.fft.rfft(vals,axis=0)/p
        self.c[1:-1]*=2
        # U0=theta+periodic correction. Normalize the original period exactly in the finite function.
        self.c[0,-1]=0.;self.c[1:,-1]/=1j*self.k[1:]
        self.c[0,-1]=-np.sum(self.c[1:,-1]).real
        self.beta=beta
    def jets(self,th,order,cols=None):
        u=np.atleast_1d(th);c=self.c if cols is None else self.c[:,cols]
        out=np.empty((order+1,len(u),c.shape[1]))
        for i in range(0,len(u),96):
            t=u[i:i+96];E=np.exp(1j*np.outer(t,self.k))
            for j in range(order+1):
                coeff=((1j*self.k)**j)[:,None]*c
                out[j,i:i+len(t)]=(E@coeff).real
        idx=-1 if cols is None else (cols.index(self.c.shape[1]-1) if self.c.shape[1]-1 in cols else None)
        if idx is not None:
            out[0,:,idx]+=u
            if order:out[1,:,idx]+=1
        return out
    def sample_offset(self):
        c=self.c[:,-1].copy();c[1:-1]/=2
        return np.fft.irfft(c,n=self.p)*self.p


class NativeRuling(Taper):
    def __init__(self,C,coef,rho,rho_theta,n,steps):
        if len(rho)%(n) or n%4 or coef.shape[1]!=len(rho)//2+1:raise ValueError('The paid native angular grid is not nested')
        self.clock=C;self.count=n;self.steps=steps;slice0=slice(None,None,len(rho)//n)
        self.rho=rho[slice0];self.freq=np.arange(n//2+1,dtype=float);self.freq[-1]=0
        k=np.arange(coef.shape[1]);source=[]
        for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            y=np.fft.irfft(coef[i]*(1j*k[:,None])**j,n=len(rho),axis=0)*len(rho)
            if j==1:y/=rho[:,None]
            if j==2:
                d=np.fft.irfft(coef[i]*(1j*k[:,None]),n=len(rho),axis=0)*len(rho)
                y=y/rho[:,None]**2-d*rho_theta[:,None]/rho[:,None]**3
            source.append(y[slice0])
        X,T,U,A,M,D=source;p,v,K=C.ends[0];e=U/p
        N=np.cross(e,T);N/=np.linalg.norm(N,axis=1)[:,None]
        H=dot(N,D)/p;V=p*dot(N,M)
        self.entry=dict(gauss=float(max(abs(dot(N,A)*H/p-(V/p**2)**2-K))),
                         gram=float(max(np.max(abs(dot(e,e)-1)),np.max(abs(dot(T,T)-1)),np.max(abs(dot(e,T))))))
        Q=np.column_stack((H,V,X,T,e,N));ds=C.taper/steps
        for i in range(steps):
            s=i*ds;a=self.rhs(s,Q);b=self.rhs(s+ds/2,Q+ds*a/2);c=self.rhs(s+ds/2,Q+ds*b/2);d=self.rhs(s+ds,Q+ds*c)
            Q+=ds*(a+2*b+2*c+d)/6
        self.Q=Q;self.p0,self.v,_=C.field([C.taper])[:,0]
        self.ell=Q[:,0]/self.p0;self.m=Q[:,1]/self.p0**2
        self.prepare(Q,self.rho)
        x,T,e,N=(Q[:,i:i+3] for i in (2,5,8,11));m=self.m[:,None];l=self.ell[:,None];p=self.p0;v=self.v
        self.angular_error=[float(np.max(np.linalg.norm(z,axis=1))) for z in
                            [self.du(x)-p*e,self.du(T)-v*e-p*m*N,self.du(e)+v*T-p*l*N,self.du(N)+p*(m*T+l*e)]]

    @classmethod
    def restore(cls,d):
        self=cls.__new__(cls);self.p0=float(d['p0']);self.v=float(d['v']);self.Q=d['state'];self.rho=d['rho']
        self.count=len(self.rho);self.ell=self.Q[:,0]/self.p0;self.m=self.Q[:,1]/self.p0**2
        self.prepare(self.Q,self.rho);return self
    def prepare(self,Q,rho):
        self.theta=np.arange(len(rho))*TAU/len(rho)
        self.tr=Traces(np.column_stack((self.m/self.ell,Q[:,2:11])),rho)
        self.ugrid=self.theta+self.tr.sample_offset();self.ugrid[0]=0.
    def derivative(self,x):
        return np.fft.irfft(np.fft.rfft(x)*1j*self.freq,n=self.count)/self.rho
    def du(self,x):return np.column_stack([self.derivative(q) for q in x.T])
    def base_map(self,s,theta):
        c=self.tr.jets(theta,1,[0,10]);b,u=c[0].T;db,du=c[1].T
        v=self.v;a=self.p0/(self.p0+v*s);d=(1-a)*(1+a);r=np.sqrt(1+b*b*d);z=d/(r+a)
        return u+np.arctan2(-b*z,a+z)/v,du-z*db/(v*r)
    def inverse(self,s,u):
        v=self.v;b=self.tr.beta;a=self.p0/(self.p0+v*s);d=(1-a)*(1+a);z=d/(np.sqrt(1+d*b*b)+a)
        m=self.ugrid+np.arctan2(-b*z,a+z)/v
        if min(np.diff(np.r_[m,m[0]+TAU]))<=0:raise ValueError('A material ruling folds at this cut')
        target=(u-m[0])%TAU+m[0];theta=np.interp(target,np.r_[m,m[0]+TAU],np.r_[self.theta,TAU])
        for i in range(7):
            val,jac=self.base_map(s,theta);err=val-target
            if min(jac)<=0:raise ValueError('Nonpositive local ruling derivative')
            if np.max(abs(err))<2e-13:break
            theta-=err/jac
        val,jac=self.base_map(s,theta)
        if np.max(abs(val-target))>3e-11:raise ValueError('The registered ruling root failed')
        return theta,jac
    def rectangle(self,s,u):
        th,jac=self.inverse(s,u);D=self.tr.jets(th,4);dx=jet(0.*u)
        S=jet(0.*u+s);S[1,0]=1;P=jet(0.*u+self.p0)+self.v*S;ratio=self.p0*power(P,-1)
        one=jet(np.ones_like(u));delta=mul(one-ratio,one+ratio)
        def material(dx):
            b=compose(D[:,:,0],dx);r=power(one+mul(mul(b,b),delta),.5);bb=mul(delta,power(r+ratio,-1))
            g=log(ratio+bb-1j*mul(b,bb)).imag
            return compose(D[:,:,10],dx)+g/self.v,b,bb
        for i in range(4):
            q,_,_=material(dx);q[0,0]=0;q[0,1]-=1
            dx-=q/jac
        q,b,bb=material(dx)
        q[0,0]=0;q[0,1]-=1;res=float(np.max(abs(q)))
        sigma=mul(P,bb)/self.v
        world=[]
        for k in range(3):
            X,T,e=[compose(D[:,:,off+k],dx) for off in (1,4,7)]
            world.append(X+mul(sigma,T-mul(b,e)))
        fac=np.array([1,1,2])
        return np.stack(world,axis=-1)*fac[:,None,None,None]*fac[None,:,None,None],res
