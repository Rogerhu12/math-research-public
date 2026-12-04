"""Advance both physical second-form traces across one short negative taper and use their actual flat ruling map."""
import numpy as np
from scipy.signal import resample
TAU=2*np.pi


def dot(a,b):return np.sum(a*b,axis=-1)


class Series:
    def __init__(self,values):
        q=np.asarray(values);n=len(q);self.k=np.arange(n//2+1)
        self.c=np.fft.rfft(q,axis=0)/n
        self.c[1:]*=2
        if n%2==0:self.c[-1]/=2
    def jets(self,u,degree):
        u=np.atleast_1d(u);out=[[] for _ in range(degree+1)]
        for pos in range(0,len(u),160):
            E=np.exp(1j*np.outer(u[pos:pos+160],self.k))
            for k in range(degree+1):out[k].append(np.einsum('um,m...->u...',E*(1j*self.k)**k,self.c).real)
        return [np.concatenate(v) for v in out]


class Taper:
    def __init__(self,clock,native,angles,count,steps):
        self.clock=clock;self.count=count;self.steps=steps;X=np.asarray(native);n=len(angles)
        if count<n or count%4 or np.max(abs(np.asarray(angles)-TAU*np.arange(n)/n))>2e-12:raise ValueError('Original uniform material angle required')
        Z=np.array([resample(q,count,axis=0) for q in X])
        p,v,k=clock.ends[0];T=Z[1].copy();e=Z[2]/p;N=np.cross(e,T);N/=np.linalg.norm(N,axis=1)[:,None]
        H=dot(N,Z[5])/p;V=p*dot(N,Z[4])
        self.initial_ell_min=float(np.min(abs(H/p)));self.initial_gauss_residual=float(np.max(abs(dot(N,Z[3])*(H/p)-(V/p**2)**2-k)))
        Q=np.column_stack((H,V,Z[0],T,e,N));self.initial=Q.copy()
        self.freq=np.fft.rfftfreq(count,1/count);self.freq[-1]=0
        ds=clock.taper/steps
        for i in range(steps):
            s=i*ds;a=self.rhs(s,Q);b=self.rhs(s+ds/2,Q+ds*a/2)
            c=self.rhs(s+ds/2,Q+ds*b/2);d=self.rhs(s+ds,Q+ds*c);Q+=ds*(a+2*b+2*c+d)/6
        self.final=Q;self.uniform=TAU*np.arange(count)/count
        s=clock.taper;p,v,A=(x[0] for x in clock.field([s]));self.p0=p;self.v=v
        self.ell=Q[:,0]/p;self.m=Q[:,1]/p**2;self.beta=self.m/self.ell
        self.base=Series(np.column_stack((Q[:,2:5],Q[:,5:8],Q[:,8:11],Q[:,11:14],self.beta,self.ell)))
        self.bspec=Series(self.beta)
        x,dx=self.base.jets(self.uniform,1);self.rim_development_error=dict(
            Xu=float(np.max(np.linalg.norm(dx[:,:3]-p*x[:,6:9],axis=1))),
            Tu=float(np.max(np.linalg.norm(dx[:,3:6]-v*x[:,6:9]-p*self.m[:,None]*x[:,9:12],axis=1))),
            eu=float(np.max(np.linalg.norm(dx[:,6:9]+v*x[:,3:6]-p*self.ell[:,None]*x[:,9:12],axis=1))),
            Nu=float(np.max(np.linalg.norm(dx[:,9:12]+p*(self.ell[:,None]*x[:,6:9]+self.m[:,None]*x[:,3:6]),axis=1))))

    def derivative(self,x):return np.fft.irfft(np.fft.rfft(x)*1j*self.freq,n=self.count)
    def rhs(self,s,Q):
        p,v,a=(w[0] for w in self.clock.field([s]));K=-a/p
        ell=Q[:,0]/p;m=Q[:,1]/p**2
        if np.min(abs(ell))<1e-4:raise ArithmeticError('Gauss elimination has a zero circumferential curvature')
        n=(K+m*m)/ell;T,e,N=Q[:,5:8],Q[:,8:11],Q[:,11:14]
        return np.column_stack((self.derivative(m)+v*n,p*self.derivative(n),T,n[:,None]*N,m[:,None]*N,-n[:,None]*T-m[:,None]*e))

    def material(self,s,alpha):
        v=self.v;p0=self.p0;p=p0+v*s;a=p0/p;b,db=self.bspec.jets(alpha,1)
        d=(1-a)*(1+a);r=np.sqrt(1+b*b*d);z=d/(r+a)
        gamma=np.arctan2(-b*z,a+z)
        return alpha+gamma/v,1-z*db/(v*r)

    def invert(self,s,u):
        u=np.asarray(u);x=np.r_[self.uniform,TAU];q,j=self.material(s,x)
        if min(j)<=0 or min(np.diff(q))<=0:raise ArithmeticError('The ruled material map has a nonpositive derivative')
        shift=np.floor((u-q[0])/TAU);wanted=u-shift*TAU
        ids=np.clip(np.searchsorted(q,wanted)-1,0,len(x)-2);lo=x[ids].copy();hi=x[ids+1].copy()
        a=lo+(hi-lo)*(wanted-q[ids])/(q[ids+1]-q[ids])
        for _ in range(25):
            q,j=self.material(s,a);e=q-wanted
            if np.max(abs(e))<8e-13:break
            lo=np.where(e<0,a,lo);hi=np.where(e>=0,a,hi);z=a-e/j
            a=np.where(abs(e)<5e-14,a,np.where((lo<z)&(z<hi),z,(hi+lo)/2))
        if np.max(abs(self.material(s,a)[0]-wanted))>8e-11:raise ArithmeticError('The ruled inverse did not close')
        return a+shift*TAU

    def reading(self,s,u):
        alpha=self.invert(s,u);h=self.base.jets(alpha,2);p=self.p0+self.v*s
        # The six outputs differentiate X(alpha,s)=gamma0(alpha)+sigma(T0-beta e0) and the same material coordinate.
        const=lambda a:Jet(a)
        aa=Jet(alpha,da=np.ones_like(alpha));ss=Jet(np.zeros_like(alpha)+s,ds=np.ones_like(alpha))
        X,T,e,N=[[Jet(h[0][:,i],da=h[1][:,i],daa=h[2][:,i]) for i in range(j,j+3)] for j in (0,3,6,9)]
        beta=Jet(h[0][:,12],da=h[1][:,12],daa=h[2][:,12]);P=self.p0+self.v*ss
        ratio=self.p0/P;delta=(1-ratio)*(1+ratio);r=(1+beta*beta*delta).sqrt();bb=delta/(r+ratio)
        sigma=P*bb/self.v
        # cos(gamma)=a+b>0 for the expanding flat shoulder.
        mat=aa+(-beta*bb/(ratio+bb)).atan()/self.v
        warp=[X[i]+sigma*(T[i]-beta*e[i]) for i in range(3)]
        a_s=-mat.ds/mat.da;a_u=1/mat.da
        a_ss=-(mat.dss+2*mat.dsa*a_s+mat.daa*a_s**2)/mat.da
        a_su=-(mat.dsa+mat.daa*a_s)*a_u/mat.da;a_uu=-mat.daa*a_u**2/mat.da
        def deriv(z):
            return [z.val,z.ds+z.da*a_s,z.da*a_u,
                    z.dss+2*z.dsa*a_s+z.daa*a_s**2+z.da*a_ss,
                    (z.dsa+z.daa*a_s)*a_u+z.da*a_su,z.daa*a_u**2+z.da*a_uu]
        jets=np.transpose(np.array([deriv(x) for x in warp]),(1,2,0));N0=h[0][:,9:12]
        C=np.cross(jets[2],jets[1]);area=np.linalg.norm(C,axis=1)
        if np.min(area)<1e-8:raise ArithmeticError('Singular ruled spatial immersion')
        normal=C/area[:,None]
        metric=np.stack((dot(jets[1],jets[1])-1,dot(jets[1],jets[2])/p,dot(jets[2],jets[2])/p**2-1))
        I=np.stack((dot(jets[1],jets[1]),dot(jets[1],jets[2]),dot(jets[2],jets[2])),axis=-1)
        II=np.stack([dot(normal,jets[k]) for k in (3,4,5)],axis=-1)
        det=I[:,0]*I[:,2]-I[:,1]**2;K=(II[:,0]*II[:,2]-II[:,1]**2)/det
        tr=(II[:,0]*I[:,2]+II[:,2]*I[:,0]-2*II[:,1]*I[:,1])/det
        peak=.5*np.abs(tr)+np.sqrt(np.maximum(0,.25*tr**2-K))
        z=dict(flat_distance=float(s),P=float(p),minimum_material_derivative=float(mat.da.min()),
               material_shift=float(np.max(abs(alpha-u))),gauss_ruling_discrepancy=float(np.max(np.linalg.norm(N0-normal,axis=1))),
               maximum_component_metric_error=float(np.max(abs(metric))),maximum_intrinsic_K_error=float(np.max(abs(K))),
               actual_principal_curvature_peak=float(np.max(peak)),radius=float(np.max(np.linalg.norm(jets[0],axis=1))))
        return jets,z


class Jet:
    def __init__(self,val,ds=0.,da=0.,dss=0.,dsa=0.,daa=0.):self.val,self.ds,self.da,self.dss,self.dsa,self.daa=val,ds,da,dss,dsa,daa
    def data(self):return self.val,self.ds,self.da,self.dss,self.dsa,self.daa
    def __add__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        return Jet(*[p+q for p,q in zip(self.data(),b.data())])
    __radd__=__add__
    def __neg__(self):return Jet(*[-v for v in self.data()])
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return b+(-self)
    def __mul__(self,b):
        if not isinstance(b,Jet):b=Jet(b)
        a,s,u,ss,su,uu=self.data();B,S,U,SS,SU,UU=b.data()
        return Jet(a*B,s*B+a*S,u*B+a*U,ss*B+2*s*S+a*SS,su*B+s*U+u*S+a*SU,uu*B+2*u*U+a*UU)
    __rmul__=__mul__
    def chain(self,f,d,dd):
        a,s,u,ss,su,uu=self.data()
        return Jet(f,d*s,d*u,d*ss+dd*s*s,d*su+dd*s*u,d*uu+dd*u*u)
    def reciprocal(self):return self.chain(1/self.val,-1/self.val**2,2/self.val**3)
    def __truediv__(self,b):return self*(b.reciprocal() if isinstance(b,Jet) else 1/b)
    def __rtruediv__(self,b):return b*self.reciprocal()
    def sqrt(self):
        v=np.sqrt(self.val);return self.chain(v,.5/v,-.25/v**3)
    def atan(self):
        a=self.val;k=1/(1+a*a);return self.chain(np.arctan(a),k,-2*a*k*k)
