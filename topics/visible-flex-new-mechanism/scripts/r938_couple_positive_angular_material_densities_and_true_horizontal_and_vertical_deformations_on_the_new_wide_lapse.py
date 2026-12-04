"""Deform the actual embedded wide body and change its complete angular material register on the newly admitted lapse."""
import numpy as np
from fractions import Fraction as Q
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import product,function
import r938_change_the_actual_low_wide_principal_bends_by_clamped_quadratic_patches_in_physical_height_and_azimuth as bend
P=bend.P

def bank(knots):
    t=np.r_[[knots[0]]*5,knots,[knots[-1]]*5];n=len(t)-6
    return BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)

class Profile:
    def __init__(self,old,v):
        self.old=old;self.x=old.x
        self.gamma,self.rise,self.lock=[int(v[k][0])/int(v[k][1]) for k in ('gamma','rise','lock')]
    def read(self,x,state):
        a,p=self.old.read(x,state);s=(np.asarray(x)-self.x[0])/(self.x[-1]-self.x[0])
        h=np.clip(np.minimum(s-self.lock,1-self.lock-s)/self.rise,0,1);b=h**3*(10+h*(-15+6*h))
        return a/(1+self.gamma*b)**2,p

class Body:
    def __init__(self,field,options,zlo,zhi):
        self.width=zhi-zlo;self.zlo=zlo;self.B=bank(np.asarray(options['physical_knots']))
        self.n=self.B.c.shape[1]
        t,u=field['t'],field['u'];a,b=t[[0,-1]]
        knots=a+(b-a)*np.asarray(options['label_knots'])
        self.C=bank(knots);self.na=self.C.c.shape[1];self.size=3*self.n+self.na
        m=options['harmonics'];self.k=2*np.arange(1,m+1)
        if 2*self.k[-1]>=len(u) or not np.allclose(np.diff(u),2*np.pi/len(u),rtol=0,atol=2e-14):
            raise ValueError('The measured angular partition aliases the proposed density')
        speed=np.linalg.norm(field['material'][2],axis=2)
        if speed.min()<=0:raise ValueError('Zero material tangent in the training field')
        speed=speed/speed.mean(axis=1,keepdims=True)
        fejer=1-np.arange(1,m+1)/(m+1)
        samples=2*(speed@np.cos(u[:,None]*self.k))/len(u)*fejer
        self.greville=np.array([self.C.t[i+1:i+6].mean() for i in range(3,len(self.C.c)-3)])
        self.modes=np.array([np.interp(self.greville,t,q) for q in samples.T]).T
        self.source_min=float(speed.min())
        knots=self.B.t
        self.dz=5*np.diff(self.B.c,axis=0)/(knots[6:-1]-knots[1:-6])[:,None]
        self.limit=options['physical_limit'];self.label_limit=options['label_limit']
    def bounds(self,c):
        n=self.n
        return dict(horizontal_min=1+min(0.,c[:2*n].min()),vertical_slope_min=1+float(min(0.,(self.dz@c[2*n:3*n]).min())),
                    angular_slope_min=1-min(1.,max(0.,float(c[3*n:].max())))*max(0.,1-self.source_min))
    def physical_columns(self,F):
        z=F[:,:,2].copy();z[0]-=self.zlo;z/=self.width
        C=np.stack([np.nan_to_num(self.B(z[0],nu=i)) for i in range(3)])
        g=function(z[:,:,None],*C);cols=np.zeros((self.size,6,len(z[0]),3))
        for k in (0,1):cols[k*self.n:(k+1)*self.n,:,:,k]=product(F[:,:,k,None],g).transpose(2,0,1)
        cols[2*self.n:3*self.n,:,:,2]=self.width*g.transpose(2,0,1)
        return cols
    def label_columns(self,t,u):
        b=[np.nan_to_num(self.C(t,nu=i)) for i in range(3)]
        arg=u[:,None]*self.k
        v=[(np.sin(arg)/self.k)@self.modes.T,np.cos(arg)@self.modes.T,(-self.k*np.sin(arg))@self.modes.T]
        return np.stack([b[i]*v[j] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]).transpose(2,0,1)

class Site:
    def __init__(self,fit,t,u,F,material=False):
        self.fit=fit;self.ts=t;self.angles=u;self.shape=(len(t),len(u));self.base=F.reshape(6,-1,3)
        self.cols=fit.physical_columns(self.base);self.material=material
        if material:
            T,U=np.meshgrid(t,u,indexing='ij')
            self.u0=U.ravel();self.l=fit.label_columns(T.ravel(),self.u0)
        self.current=None;self._columns=None;self._jac=1.
    def labels(self,c):
        q=np.tensordot(c[3*self.fit.n:],self.l,axes=1);q[0]+=self.u0;q[2]+=1
        return q
    def field(self,c):
        self.current=c.copy();self._columns=None
        F=self.base+np.tensordot(c,self.cols,axes=1)
        if self.material:
            a=self.labels(c);self._jac=float(a[2].min())
            if self._jac<=0:raise ValueError('The true positive angular clock lost orientation')
            v=1/a[2];w=a[1]*v;V=v[:,None]*F[2];B=F[3:]-a[3:,:,None]*V
            F=np.stack((F[0],F[1]-w[:,None]*F[2],V,B[0]-2*w[:,None]*B[1]+w[:,None]**2*B[2],
                        v[:,None]*(B[1]-w[:,None]*B[2]),v[:,None]**2*B[2]))
        return F.reshape((6,)+self.shape+(3,))
    @property
    def basis(self):
        if not self.material:return self.cols.reshape((self.fit.size,6)+self.shape+(3,))
        c=self.current;a=self.labels(c);v=1/a[2];w=a[1]*v
        U=self.base[2]+np.tensordot(c,self.cols[:,2],axes=1)
        if self._columns is None:
            C=self.cols.copy();C[:,1]-=w[None,:,None]*C[:,2];C[:,2]*=v[None,:,None]
            i=3*self.fit.n
            C[i:,1]-=(v[None,:]*(self.l[:,1]-w*self.l[:,2]))[:,:,None]*U
            C[i:,2]-=(v[None,:]**2*self.l[:,2])[:,:,None]*U
            self._columns=C.reshape((self.fit.size,6)+self.shape+(3,))
        # Only the first two tangent rows are used in the material metric derivative.
        return self._columns
    def jacobian(self):return self._jac

def direction(world,material,c,hard,k0,profile,state,stage):
    _,sp=P.old.stats(world,c,hard,k0,True);F,C,rows,balls,r=sp
    _,data=P.old.metric(material,c,profile,state,True)
    e,J=data;e=e.ravel();J=J.reshape(-1,len(c));A=[];b=[];n=len(c);fit=world.fit
    def put(vals,J,k):
        M=np.zeros((len(vals),n+3));M[:,:n]=J;M[:,n+k]=-1;A.append(M);b.append(-np.asarray(vals))
    v,D=zip(*rows);put(v,np.stack(D),0)
    if balls:
        v,D=zip(*balls);put(1+6*np.array(v),6*np.stack(D),1)
    for sign in (-1,1):
        ids=np.argsort(-sign*e)[:max(80,len(e)//12)];put(sign*e[ids],sign*J[ids],2)
    trust=stage['trust']
    T=P.diam.trust_rows(F,C,trust,stage['trust_rows']);T=np.pad(T,((0,0),(0,3)))
    A.extend((T,-T));b.extend((np.ones(len(T)),np.ones(len(T))))
    M=np.zeros((len(fit.dz),n+3));M[:,2*fit.n:3*fit.n]=-fit.dz
    A.append(M);b.append(.79+fit.dz@c[2*fit.n:3*fit.n])
    dr=stage['physical_step'];du=stage['label_step']
    limits=[(max(-dr,-fit.limit-v),min(dr,fit.limit-v)) for v in c[:3*fit.n]]
    limits += [(max(-du,-v),min(du,fit.label_limit-v)) for v in c[3*fit.n:]]
    sol=linprog(np.r_[np.zeros(n),stage['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
             bounds=limits+[(0,None),(1,None),(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    ds=sol.x[:n];jets,factor=P.diam.fit.trust(F,np.tensordot(ds,C,axes=1),trust)
    return ds*factor,dict(epigraph=sol.x[-3:].tolist(),rows=sum(map(len,b)),full_six_trust=jets,scale=float(factor))
