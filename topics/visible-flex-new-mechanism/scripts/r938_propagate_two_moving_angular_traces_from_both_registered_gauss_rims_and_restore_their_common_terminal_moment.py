"""Transport the nonconstant angular traces from each hard rim before joining their two physical moments."""
import hashlib
import numpy as np
from r938_build_a_positive_global_gauss_density_in_physical_conformal_distance_with_both_registered_rim_moments import GlobalDensity, Frame, TAU
from r938_transport_the_registered_longitude_along_the_actual_meridian_without_repeating_a_hard_latitude import Transport


def transition(y,left,right):
    x=np.clip((y-left)/(right-left),0.,1.)
    return x**3*(10+x*(-15+6*x)),30*x**2*(1-x)**2/(right-left)


class Waves(Transport):
    def __init__(self,base,settings,order,mix=1.):
        self.base=base;self.F=base.F;self.C=base.C;self.T=base.T;self.g=base.g
        self.a,lo,hi,collar,n=settings
        self.settings=np.array(settings);self.mix=float(mix);self.amplitude=0.;self.order=int(order)
        if not (0<self.a and 0<lo<hi<1 and 0<collar<.5 and int(n)==n and n>0):raise ValueError('Invalid two-ended transport')
        self.k=2*np.arange(1,int(n)+1);self.ik=1j*self.k
        self.lower,self.upper,self.edge=np.array([lo,hi,collar])*self.T
        nang=max(8192,64*int(n));theta=TAU*np.arange(nang)/nang
        # Only the selected even cosine components are replaced. The exact remainder of the parent functions is retained.
        self.A=np.fft.rfft(base.h.f(theta),axis=0)[self.k].real/nang
        data=base.coefficients([0.,self.T])
        self.tend=np.array([co[1] for co in data])
        self.V=np.array([self.A@co[4]/self.ik for co in data]);self.W=np.array([self.A@co[3] for co in data])
        self.E=np.array([self.A@co[5]/self.ik-self.ik*self.a**2*co[0]**2*co[2]*self.W[i] for i,co in enumerate(data)])
        self.breaks=np.unique(np.r_[base.breaks,self.edge,self.T-self.edge,self.lower,self.upper,np.linspace(0,self.T,97)])
        self.q,self.w=np.polynomial.legendre.leggauss(self.order)
        self.prefix=np.vstack((np.zeros(len(self.k)+3),np.cumsum(self.integrals(self.breaks[:-1],self.breaks[1:]),axis=0)))
        f=self.prefix[-1]
        if abs(f[-1])<.003:raise ArithmeticError('Insufficient terminal moment on this free interval')
        self.H=(f[:-3]-self.ik*(f[-3]*self.E[0]+f[-2]*self.E[1]))/f[-1]
        if np.max(abs(self.H.imag))>1e-10:raise ArithmeticError('The two mirror symmetries disagree')
        self.H=self.H.real

    def shape(self,y):
        y=np.asarray(y);z=(y-self.lower)/(self.upper-self.lower);v=np.clip(z,0.,1.)
        blend,bp=transition(y,self.lower,self.upper)
        center=64*v**3*(1-v)**3
        left=np.clip(1-y/self.edge,0.,1.);right=np.clip(1-(self.T-y)/self.edge,0.,1.)
        d0=y*left**4;d1=(y-self.T)*right**4
        a0=left**4-4*y*left**3/self.edge;a1=right**4+4*(y-self.T)*right**3/self.edge
        cp=192*v**2*(1-v)**2*(1-2*v)/(self.upper-self.lower)
        return blend,bp,d0,d1,center,a0,a1,cp

    def traveling(self,t):
        phase=(np.asarray(t)[:,None,None]-self.tend[None,:,None])*(self.a*self.k)
        c=np.cos(phase);s=1j*np.sin(phase)
        return c*self.V+s*self.a*self.W,(c*self.W+s*self.V/self.a).real

    def integrals(self,a,b):
        m=(a+b)/2;h=(b-a)/2;y=(m[:,None]+h[:,None]*self.q).ravel()
        t,ty=self.base.raw_clock(y);_,wd=self.traveling(t);_,bp,d0,d1,dc,*_=self.shape(y)
        integrand=np.column_stack((bp[:,None]*(wd[:,1]-wd[:,0]),ty*d0,ty*d1,ty*dc))
        return h[:,None]*np.einsum('q,iqf->if',self.w,integrand.reshape(len(a),len(self.q),-1))

    def modes(self,y,old):
        y=np.asarray(y);t=np.array([c[1] for c in old]);ty=np.array([c[0]**2*c[2] for c in old])
        V,W=self.traveling(t)
        B,Bp,d0,d1,dc,d0p,d1p,dcp=self.shape(y)
        i=np.clip(np.searchsorted(self.breaks,y,side='right')-1,0,len(self.breaks)-2)
        s=self.prefix[i]+self.integrals(self.breaks[i],y)
        w=(1-B[:,None])*W[:,0]+B[:,None]*W[:,1]
        v=(1-B[:,None])*V[:,0]+B[:,None]*V[:,1]
        vy=ty[:,None]*self.a**2*self.ik*w+Bp[:,None]*(V[:,1]-V[:,0])
        v+=d0[:,None]*self.E[0]+d1[:,None]*self.E[1]+dc[:,None]*(self.H/self.ik)
        vy+=d0p[:,None]*self.E[0]+d1p[:,None]*self.E[1]+dcp[:,None]*(self.H/self.ik)
        w=w-s[:,:-3]+(self.ik*(s[:,-3,None]*self.E[0]+s[:,-2,None]*self.E[1])).real+s[:,-1,None]*self.H
        C=np.array([p[4] for p in old]);D=np.array([p[5] for p in old]);h=np.array([p[3] for p in old])
        delta=v-(C@self.A.T)/self.ik
        rate=vy-(D@self.A.T)/self.ik;dz=w-h@self.A.T
        return self.mix*delta,self.mix*rate,self.mix*dz

    def radial(self,y):return self.base.radial(y)

    def azimuth(self,y,theta):
        old=self.base.coefficients(y);v,vy,z=self.modes(y,old);base=self.base.azimuth(y,theta)
        E=np.exp(self.ik[:,None]*np.asarray(theta)[None,:]);t=np.array([p[1] for p in old])
        rec=lambda m:2*(m@E).real
        du=rec(v);base[:,0]+=rec(z);base[:,1]+=rec(z*self.ik);base[:,2]+=rec(v*self.ik)
        base[:,3]+=rec(vy);base[:,4]+=t[:,None]*du-2*((z/self.ik)@(E-1)).real;base[:,5]+=du
        return base

    def coefficients(self,y):
        y=np.asarray(y);old=self.base.coefficients(y);v,vy,z=self.modes(y,old)
        return [(p,t,K,(co,v[i],vy[i],z[i]),None,None,co[6],co[7],co[8],0.,0.,0.) for i,co in enumerate(old) for p,t,K in [co[:3]]]

    def eval_point(self,co,x,all_fields=True):
        p,t,K,data=co[:4];orig,v,vy,z=data;x=np.asarray(x)
        E=np.exp(x[:,None]*self.ik);h,j,jy=orig[3:6]
        B,Dt,I=self.base.h.data(x);dv=2*(E@v).real;dj=2*(E@(self.ik*v)).real
        J=x+I@j+dv;jj=1+B@j+dj
        if not all_fields:return J,jj
        return (t+B@h+2*(E@z).real,Dt@h+2*(E@(self.ik*z)).real,jj,J,
                I@jy+2*(E@vy).real,orig[8]+t*(I@j+dv)-I@h-2*((E-1)@(z/self.ik)).real)

    def per_angle(self,co,theta,lift):
        z,d,j,J,Jy,phi=self.eval_point(co,np.mod(theta,TAU))
        return z,d,j,J+TAU*lift,Jy,phi

    def inverse(self,co,u):
        u=np.asarray(u)-co[6];turn=np.floor(u/TAU);q=u-turn*TAU
        # Retain the sharp source knots in the monotone bracket. The inversion re-evaluates the same field at every step.
        x=np.unique(np.r_[self.base.h.x,np.linspace(0.,TAU,max(129,4*len(self.k)+1))])
        mass,rate=self.eval_point(co,x,False)
        if np.min(np.diff(mass))<=0 or np.min(rate)<=0 or abs(mass[-1]-TAU)>1e-9:raise ValueError('Nonmonotone or unregistered moving trace')
        i=np.clip(np.searchsorted(mass,q)-1,0,len(x)-2);a=x[i].copy();b=x[i+1].copy()
        th=a+(b-a)*(q-mass[i])/(mass[i+1]-mass[i])
        for _ in range(45):
            J,j=self.eval_point(co,th,False);f=J-q
            if np.max(abs(f),initial=0)<5e-13:break
            a=np.where(f<0,th,a);b=np.where(f>=0,th,b);test=th-f/j
            th=np.where(abs(f)<2e-14,th,np.where((a<test)&(test<b),test,(a+b)/2))
        if np.max(abs(self.eval_point(co,th,False)[0]-q),initial=0)>1e-10:raise ArithmeticError('Unresolved material longitude')
        return th,turn

    def archive(self,path,original):
        G=self.base
        np.savez_compressed(path,original=original,knots=G.knots,base_modes=G.h.modes,base_order=G.order,
            control=G.control,settings=self.settings,order=self.order,mix=self.mix,
            radial_moment=self.prefix[-1],terminal_correction=self.H,angular_projection=self.A)

    @classmethod
    def load(cls,original,path):
        with np.load(path,allow_pickle=False) as v:
            with open(original,'rb') as f:ref=hashlib.file_digest(f,'sha256').hexdigest()
            if ref!=str(v['original']):raise ValueError('Different complete original frame')
            G=GlobalDensity(Frame.load(original),v['knots'],v['base_modes'],int(v['base_order']));G.control=v['control'].copy()
            S=cls(G,v['settings'],int(v['order']),float(v['mix']))
            for arr,key in [(S.prefix[-1],'radial_moment'),(S.H,'terminal_correction'),(S.A,'angular_projection')]:
                if np.max(abs(arr-v[key]))>2e-10:raise ArithmeticError('Moving-trace archive changed')
            return S
