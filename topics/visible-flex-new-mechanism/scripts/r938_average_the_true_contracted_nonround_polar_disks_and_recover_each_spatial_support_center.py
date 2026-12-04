"""Minkowski-average the actual nested nonround spindle caps on one common Gauss chart."""
import numpy as np
from scipy.special import ellipeinc
import r938_build_the_full_wide_rolling_world_from_a_true_round_cap_with_a_positive_meridian_radius_taper as base

mix=base.mix
J=base.S.Jet

def data(x):
    return x.val() if isinstance(x,J) else x

def sn(x):
    return mix.trig(x,True) if isinstance(x,J) else np.sin(x)

def cs(x):
    return mix.trig(x) if isinstance(x,J) else np.cos(x)

def at(x):
    return mix.atan(x) if isinstance(x,J) else np.arctan(x)

def embed(z,value,first,second):
    return base.compose_scalar(z,value,first,second) if isinstance(z,J) else value

def subset(q,mask):
    return J({k:np.broadcast_to(v,mask.shape)[mask] for k,v in q.c.items()})

def packed(q,columns):
    return J({k:np.repeat(v,columns) for k,v in q.c.items()})

def weighted(q,rows,weights):
    return J({k:np.broadcast_to(v,(rows*len(weights),)).reshape(rows,-1)@weights for k,v in q.c.items()})

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

class NestedCaps:
    def __init__(self,r,H,S,cut,h,width,order):
        self.r=r;self.H=H;self.S=S;self.h=h
        self.a=cut+width/3;self.b=cut+width
        nodes,w=np.polynomial.legendre.leggauss(order);self.nodes=(nodes+1)/2;self.weights=w/2
        self.q_residual=0.;self.min_negative_hessian=np.inf
        self.center_delta=2.0
        if not 0<self.a<self.b<.9 or not .97<h<=1 or not 0<r<S*h:raise ValueError('Outside the positive polar support chart')

    def axial(self,z):
        h=self.h;s=self.S;r=self.r;d=(1-z*z)**.5;b=(1-h*h*z*z)**.5;v=data(z)
        E=embed(z,ellipeinc(np.arcsin(v),h*h),data(b)/data(d),(1-h*h)*v/(data(b)*data(d)**3))
        return s*h*d-r*b,s*E-r*h*z

    def on_rim(self,t,q,which):
        h=self.h;s=self.S;r=self.r
        st,ct=sn(t),cs(t);sq,cq=sn(q),cs(q)
        z=st*sq;d=(1-z*z)**.5;b=(1-h*h*z*z)**.5
        w=at(st*cq*(ct**-1))*(1/h);e0,e2=sn(w),cs(w)
        if which==0:
            A,B=self.axial(z)
            return (A*e0,B,A*e2+self.H-s*h)
        A=s*h*d-r*b;Az=z*(r*h*h*(b**-1)-s*h*(d**-1))
        Bz=s*b*(d**-1)-r*h
        zq=st*cq;wq=(-1/h)*st*ct*sq*(d**-2)
        if which==1:
            return (Az*zq*e0+A*wq*e2,Bz*zq,Az*zq*e2-A*wq*e0)
        Azz=-s*h*(d**-3)+r*h*h*(b**-3)
        Bzz=s*(1-h*h)*z*(b**-1)*(d**-3)
        wqq=(-1/h)*st*ct*(cq*(d**-2)+2*z*zq*sq*(d**-4))
        first=Azz*zq*zq-Az*z-A*wq*wq;second=2*Az*zq*wq+A*wqq
        return (first*e0+second*e2,Bzz*zq*zq-Bz*z,first*e2-second*e0)

    def rim_critical(self,t,n):
        nv=[data(k) for k in n];tv=data(t);phi=np.arctan2(nv[1],nv[0])
        lo=phi-np.pi/3;hi=phi+np.pi/3;q=phi.copy()
        if np.any(dot(nv,self.on_rim(tv,lo,1))<=0) or np.any(dot(nv,self.on_rim(tv,hi,1))>=0):
            raise ArithmeticError('No opposed derivatives at the ends of the designated maximum arc')
        for _ in range(9):
            f=dot(nv,self.on_rim(tv,q,1));df=dot(nv,self.on_rim(tv,q,2))
            if np.any(df>=0):raise ArithmeticError('Lost the negative second derivative on the maximum branch')
            settled=abs(f)<2e-13
            if settled.all():break
            lo=np.where((f>0)&~settled,q,lo);hi=np.where((f<=0)&~settled,q,hi)
            step=q-f/df;q=np.where(settled,q,np.where((step>lo)&(step<hi),step,(lo+hi)/2))
        f=dot(nv,self.on_rim(tv,q,1));df=dot(nv,self.on_rim(tv,q,2))
        self.q_residual=max(self.q_residual,float(max(abs(f))))
        self.min_negative_hessian=min(self.min_negative_hessian,float(min(-df)))
        if max(abs(f))>1e-10 or np.any(df>=0):raise ArithmeticError('Nonstationary support point')
        q=J.scalar(q)
        # The value, then the first jet of the residual vanish. A constant
        # Newton denominator therefore suffices to recover the full second jet.
        for _ in range(2):q=q-dot(n,self.on_rim(t,q,1))*(1/df)
        return self.on_rim(t,q,0)

    def inverse(self,n):
        y=n[1]*(1/self.h);d=(1-y*y)**.5;w=at(n[0]*(n[2]**-1))
        c=d*cs(self.h*w)
        A,B=self.axial(y)
        return c,(A*sn(w),B,A*cs(w)+self.H-self.S*self.h)

    def center(self,n):
        nv=[data(k) for k in n];m=len(nv[0]);a,b=self.a,self.b
        eligible=(nv[2]>.1)&(abs(nv[1])<self.h*np.sin(b)+1e-8)
        ca=np.full(m,-1.);inner_values=None
        if np.any(eligible):
            nj=[subset(k,eligible) for k in n];u,inner_values=self.inverse(nj);ca[eligible]=data(u)
        inner=ca>=np.cos(a);mid=(ca>np.cos(b))&~inner;active=~inner
        ans=[{} for _ in range(3)]
        def assign(idx,vec):
            for dic,z in zip(ans,vec):
                for k,v in z.c.items():dic.setdefault(k,np.zeros(m))[idx]+=v
        if np.any(inner):
            assign(inner,[subset(z,inner[eligible]) for z in inner_values])
        if np.any(active):
            count=int(active.sum());wlen=len(self.nodes)
            lim=np.full(count,b);terms={(0,0):lim}
            if np.any(mid):
                C,I=self.inverse([subset(k,mid) for k in n]);cv=data(C);d=np.sqrt(1-cv*cv)
                end=embed(C,np.arccos(cv),-1/d,-cv/d**3)
                for k,v in end.c.items():terms.setdefault(k,np.zeros(count))[mid[active]]=v
                x=(end-a)*(1/(b-a));tail=1-x**3*(10-15*x+6*x*x)
                assign(mid,[tail*z for z in I])
            dx=J(terms)-a
            t=packed(dx,wlen)*np.tile(self.nodes,count)+a
            nn=[packed(subset(k,active),wlen) for k in n]
            C=self.rim_critical(t,nn);xi=(t-a)*(1/(b-a));density=(30/(b-a))*xi**2*(1-xi)**2
            assign(active,[dx*weighted(density*z,count,self.weights) for z in C])
        return [J(q) for q in ans]

class SpindleHard:
    def __init__(self,model,sphere,frequencies,angles):
        self.model=model;self.sphere=sphere;self.modes=frequencies;self.angles=angles
        if 2*self.modes>=angles:raise ValueError('The one-sided Fourier register needs a resolved full circle')
    def __call__(self,x,u):return self.model.map(self.sphere(x,u))
    def coefficients(self,x):
        u=2*np.pi*np.arange(self.angles)/self.angles
        rows=[]
        for value in np.atleast_1d(x):
            f=self(np.full(len(u),value),u)
            c=2*np.fft.rfft(f[[0,1,3]],axis=1)/len(u);c[:,0]/=2
            rows.append(c[:,:self.modes])
        C=np.stack(rows)
        return tuple(C[:,i] for i in range(3))

class World(base.RoundWorld):
    def __init__(self,old,ends,caps,o):
        super().__init__(old,ends,None,o);self.caps=caps
    def block(self,x,a):
        N,_=self.normal(x,a);n=mix.vals(N)
        curve=self.curve;q,k,gap=curve.peaks(n);A,_=curve.branch(N,q)
        active=(gap<1.15*self.within+5.e-4) if self.within>0 else np.zeros(len(x),bool)
        if active.any():
            other,_=curve.branch(N,np.where(active,k,q));C,_=mix.mix(A,other,N,self.within)
            A=[mix.select(active,c,b) for c,b in zip(C,A)]
        cap=self.caps
        # The round comparison uses the largest truncated disk of the
        # entire nest. An outward bound on the nonround displacement is
        # supplied by the independent all-angle arithmetic before use.
        cn=n[:,2];sph=np.where(cn>=np.cos(cap.b),1.,np.linalg.norm(n[:,:2],axis=1)*np.sin(cap.b)+cn*np.cos(cap.b))
        upper_bound=(cap.H-cap.S)*cn+(cap.S-cap.r)*sph+cap.center_delta
        take=upper_bound+1e-10>=np.sum(n*mix.vals(A),axis=1)-self.width
        center=A
        if np.any(take):
            subn=[subset(v,take) for v in N]
            high=cap.center(subn);blended,_=mix.mix([subset(v,take) for v in A],high,subn,self.width)
            center=[]
            for old,new in zip(A,blended):
                out={}
                for key in old.c.keys()|new.c.keys():
                    v=np.broadcast_to(old.c.get(key,0.),x.shape).copy();v[take]=new.c.get(key,0.)
                    out[key]=v
                center.append(J(out))
        mask=x<.19
        w=J.scalar(np.zeros(len(x)))
        if np.any(mask):
            dw=self.corner.correction([subset(v,mask) for v in N]);full={}
            for key,value in dw.c.items():
                t=np.zeros(len(x));t[mask]=value;full[key]=t
            xx=J({(0,0):x,(1,0):np.ones_like(x)})
            z=(xx-.09)*10;t=mix.select(z.val()<0,0.,mix.select(z.val()>1,1.,z))
            w=J(full)*(1-t**3*(10-15*t+6*t*t))
        f=base.jets.arr([c+(self.r+w)*n for c,n in zip(center,N)])
        normal,lo,hi=base.original.figure.combine(f);Q=np.zeros((len(x),2,2))
        for j,value in enumerate((lo,hi)):
            ok=abs(value)>1e-12;Q[:,j,j]=np.where(ok,1/np.where(ok,value,1)-self.r,np.nan)
        return Q,f[0]-self.r*normal,f
