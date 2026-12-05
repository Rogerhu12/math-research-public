"""Finite transverse expansion and monotone vertical motion on the actual complete marked surface."""
import numpy as np
import r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly as translate


class Displacement:
    """At zero each scalar basis column moves in one fixed Euclidean direction."""
    def columns(self,F,order=1):
        value,grad,h=self.linear(F['X'],order)
        return (value,grad,h),np.einsum('nkd,nmd->nkm',F['T'],grad)

    def stress(self,F,S):
        out=np.zeros(self.size)
        for i in range(0,len(F['X']),350):
            sl=slice(i,i+350);_,d=self.columns({k:F[k][sl] for k in ('X','T')},1)
            out+=np.einsum('nk,nkm->m',S[sl]@self.e,d)
        return out

    def bend(self,F,ids,V,K):
        X,T,N=(F[k][ids] for k in ('X','T','N'))
        _,g,H=self.linear(X,2);v=np.einsum('ni,nid->nd',V,T)
        ng=np.einsum('nd,nmd->nm',N,g);h=np.einsum('nd,nmde,ne->nm',v,H,v)
        return (N@self.e)[:,None]*(K[:,None]*ng-h)-2*(K*(v@self.e))[:,None]*np.einsum('nd,nmd->nm',v,g)

    def eval(self,F,c):
        out={}
        for j in range(0,len(F['X']),350):
            sl=slice(j,j+350);X,T,N,II=[F[k][sl] for k in ('X','T','N','II')]
            value,g,H=self.finite(X,c)
            dt=np.einsum('nkd,nd->nk',T,g);dd=np.einsum('nid,nde,nje->nij',T,H,T)
            rate=1+g@self.e
            if np.min(rate)<=0:raise ArithmeticError('Invalid finite physical derivative')
            raw=rate[:,None]*N-(N@self.e)[:,None]*g
            length=np.linalg.norm(raw,axis=1);y=T+dt[:,:,None]*self.e
            form=(rate[:,None,None]*II-(N@self.e)[:,None,None]*dd)/length[:,None,None]
            G=y@y.transpose(0,2,1);L=np.linalg.inv(np.linalg.cholesky(G))
            Y=dict(X=X+value[:,None]*self.e,T=y,N=raw/length[:,None],II=form,G=G,K=np.linalg.eigvalsh(L@form@L.transpose(0,2,1)))
            if 'acc' in F:
                ac=F['acc'][sl];Y['acc']=ac+(dd+np.einsum('nijd,nd->nij',ac,g))[:,:,:,None]*self.e
            for k,v in Y.items():out.setdefault(k,[]).append(v)
        return {k:np.concatenate(v,axis=0) for k,v in out.items()}


class Horizontal(Displacement):
    """Fixed transverse coordinates; stretch one horizontal coordinate or translate it."""
    def __init__(self,theta,cap,op,stretch):
        self.base=translate.Shear(theta,cap,op);self.e=self.base.e;self.n=self.base.n;self.stretch=stretch
        self.size=self.base.size-int(bool(stretch))
    def scalar(self,X,order):
        b=self.base.table(X,order)
        if self.stretch:b=[v[:,:-1] for v in b]
        z=np.array([0.,0.,1.]);v=b[0];g=b[1][:,:,None]*z+b[2][:,:,None]*self.n
        if order<2:return v,g,None
        H=(b[3][:,:,None,None]*np.outer(z,z)+b[4][:,:,None,None]*(np.outer(z,self.n)+np.outer(self.n,z))+b[5][:,:,None,None]*np.outer(self.n,self.n))
        return v,g,H
    def linear(self,X,order):
        val,g,H=self.scalar(X,order)
        if not self.stretch:return val,g,H
        x=X@self.e
        if H is not None:H=x[:,None,None,None]*H+self.e[None,None,:,None]*g[:,:,None,:]+g[:,:,:,None]*self.e
        return x[:,None]*val,x[:,None,None]*g+val[:,:,None]*self.e,H
    def finite(self,X,c):
        v,g,H=self.scalar(X,2)
        f=v@c;grad=np.einsum('nmd,m->nd',g,c);hes=np.einsum('nmde,m->nde',H,c)
        if not self.stretch:return f,grad,hes
        p=X@self.e;ef=np.exp(f);A=np.expm1(f);df=ef[:,None]*grad
        return p*A,p[:,None]*df+A[:,None]*self.e,((p*ef)[:,None,None]*(hes+grad[:,:,None]*grad[:,None,:])+df[:,:,None]*self.e+self.e[None,:,None]*df[:,None,:])


class Vertical(Displacement):
    """The endpoint jets of the exact vertical flow agree with the identity."""
    def __init__(self,cap,op,interval):
        low=op['lower'];high=translate.safe_ceiling(cap,op['smoothing'])
        self.lo=low+interval[0]*(high-low);self.hi=low+interval[1]*(high-low)
        self.e=np.array([0.,0.,1.]);self.n=np.array([1.,0.,0.])
        self.freq=np.asarray(op['vertical_frequencies']);self.size=1+2*len(self.freq)
    def plane(self,X):
        l=X[:,:2]@self.freq.T;f=np.column_stack((np.ones(len(X)),np.cos(l),np.sin(l)))
        k=np.vstack((np.zeros(2),self.freq,self.freq))
        first=np.column_stack((np.zeros(len(X)),-np.sin(l),np.cos(l)))
        g=np.zeros((len(X),self.size,3));g[:,:,:2]=first[:,:,None]*k
        H=np.zeros((len(X),self.size,3,3));H[:,:,:2,:2]=-f[:,:,None,None]*(k[:,:,None]*k[:,None,:])
        return f,g,H
    @staticmethod
    def k(y):return (1-y)**-2-y**-2
    @staticmethod
    def kp(y):return 2*((1-y)**-3+y**-3)
    @staticmethod
    def kpp(y):return 6*((1-y)**-4-y**-4)
    @staticmethod
    def kppp(y):return 24*((1-y)**-5+y**-5)
    def linear(self,X,order):
        v,g,H=self.plane(X);L=self.hi-self.lo;y=(X[:,2]-self.lo)/L;active=(y>0)&(y<1)
        # Write the first three derivatives of eta=1/k' as ordinary rational
        # functions of y. The endpoint factors give zero value and two jets.
        h=np.clip(y,0,1);a=h**3*(1-h)**3;d=2*((1-h)**3+h**3)
        a1=3*h**2*(1-h)**2*(1-2*h);a2=6*h*(1-h)*(1-2*h)**2-6*h**2*(1-h)**2
        d1=6*(h**2-(1-h)**2);d2=np.full(len(h),12.)
        u=a/d;u1=(a1-u*d1)/d;u2=(a2-u*d2-2*u1*d1)/d
        b=L*u[:,None]*v;grad=L*u[:,None,None]*g;grad[:,:,2]=u1[:,None]*v
        if order<2:return b,grad,None
        H*=L*u[:,None,None,None]
        H[:,:,:,2]+=u1[:,None,None]*g;H[:,:,2,:]+=u1[:,None,None]*g
        H[:,:,2,2]=u2[:,None]*v/L
        return b,grad,H
    def finite(self,X,c):
        f,g,H=self.plane(X);a=f@c;ag=np.einsum('nmd,m->nd',g,c);ah=np.einsum('nmij,m->nij',H,c)
        L=self.hi-self.lo;y=(X[:,2]-self.lo)/L;idx=np.flatnonzero((y>0)&(y<1))
        dz=np.zeros(len(X));d=np.zeros_like(X);h=np.zeros((len(X),3,3))
        if not len(idx):return dz,d,h
        u=y[idx];b=a[idx];v=u.copy();lo=np.zeros(len(u));hi=lo+1
        for j in range(32):
            # Factoring k(v)-k(u) avoids subtracting two nearly equal large pole values.
            divided=(2-u-v)/((1-v)*(1-u))**2+(u+v)/(u*v)**2
            gap=(v-u)*divided-b
            stay=abs(gap)<=2e-14*(1+abs(b))
            new=v-gap/self.kp(v)
            lo=np.where(gap<0,v,lo);hi=np.where(gap>0,v,hi)
            v=np.where(stay,v,np.where((new>=lo)&(new<=hi),new,.5*(lo+hi)))
        # Use a factored position difference and divided differences of eta=1/k'.
        # This keeps both vertical derivatives meaningful below one coordinate ulp.
        delt=b/((2-u-v)/((1-v)*(1-u))**2+(u+v)/(u*v)**2)
        def eta(y):
            a=y**3*(1-y)**3;d=2*((1-y)**3+y**3)
            a1=3*y**2*(1-y)**2*(1-2*y);a2=6*y*(1-y)*(1-2*y)**2-6*y**2*(1-y)**2
            d1=6*(y**2-(1-y)**2);f=a/d
            g=(a1-f*d1)/d
            return f,g,(a2-12*f-2*g*d1)/d
        fu,gu,_=eta(u);fv,gv,_=eta(v)
        ratio=fv/fu;change=ratio-1.;gdiff=gv-gu
        close=abs(delt)<1e-4*np.minimum(u,1-u)
        if close.any():
            df=np.zeros_like(u[close]);dg=df.copy()
            for x,w in zip([.5-np.sqrt(15)/10,.5,.5+np.sqrt(15)/10],[5/18,4/9,5/18]):
                _,dd,ddd=eta(u[close]+x*delt[close]);df+=w*dd;dg+=w*ddd
            change[close]=delt[close]*df/fu[close];gdiff[close]=delt[close]*dg
            ratio[close]=1+change[close]
        dz[idx]=L*delt;d[idx]=L*fv[:,None]*ag[idx];d[idx,2]=change
        h[idx]=L*fv[:,None,None]*(ah[idx]+gv[:,None,None]*ag[idx,:,None]*ag[idx,None,:])
        mixed=(gv*ratio)[:,None]*ag[idx]
        h[idx,:,2]=mixed;h[idx,2,:]=mixed;h[idx,2,2]=ratio*gdiff/(L*fu)
        return dz,d,h
