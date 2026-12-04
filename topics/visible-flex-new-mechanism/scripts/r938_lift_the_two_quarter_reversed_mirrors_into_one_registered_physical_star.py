"""One full physical graph carrying the two quarter-related true meridians."""
import numpy as np
from scipy.interpolate import CubicSpline
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Surface,tap
from r938_register_an_entire_star_annulus_and_fix_a_shared_two_jet_radial_metric import Chart,window,W,IW,IW1
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import interpolate


class Lift:
    spec=Surface.spec
    geometry=Surface.geometry
    def __init__(self,ax,z,rhist,join=.04,angular_power=1):
        self.ax=ax;self.z=z;self.base=ax.S;self.rim=ax.r;self.freq=ax.S.freq;self.join=join
        self.old=ax.old;self.assign=1.;self.guard=0.
        # Fixed analytic trigonometric multipliers of the two azimuthal
        # curvatures. They vanish to first order on each mirror and deliver
        # the prescribed second derivative there.
        ph=np.arange(64)*2*np.pi/64
        env=np.cos(2*ph)**(2*angular_power)
        vals=[(1-np.cos(4*ph))*env/32,(np.cos(2*ph)-np.cos(6*ph))*env/64]
        self.ac=np.fft.rfft(vals,axis=1).real/64
        x=np.linspace(0,1,801);_,G,T,N,n,speed=ax.raw(x,z)
        ell=CubicSpline(rhist['x'],rhist['ell'])(x)
        R=np.linalg.norm(G,axis=1);k=1/R;w=G/R[:,None]
        wb=np.stack([-w[:,1],w[:,0]],axis=1);er=np.array([1.,0.])
        bb=self.rim.b(0,2)*(1-x)-x*self.rim.b(np.pi/2,2)
        wuu=-w[:,0,None]*er+bb[:,None]*wb
        Nw=np.sum(w*N,axis=1)
        target=k*k*(ell*G[:,0]**2+np.sum(N*wuu,axis=1)/k)/np.maximum(Nw,.02)
        c=self.base.coeff(x,self.old,0); olduu=2*(c.real@(-self.freq.astype(float)**2))
        a=self.ax.spline(x)@z[:ax.nb];b=self.ax.spline(1-x)@z[:ax.nb]
        self.g=CubicSpline(x,target-olduu+2*(a-b))
        self.gmax=float(np.max(abs(self.g(x))))
        self.min_parametric_Nw=float(min(Nw))
    def arm(self,x,j):
        w,w1,w2=tap(x,self.join); w=1-w;w1=-w1;w2=-w2
        v,v1,v2=tap(1-x,self.join);v=1-v;v2=-v2
        H=w*v;H1=w1*v+w*v1;H2=w2*v+2*w1*v1+w*v2
        g=self.g(x)
        if j==0:return H*g
        if j==1:return H1*g+H*self.g(x,1)
        return H2*g+2*H1*self.g(x,1)+H*self.g(x,2)
    def coeff(self,x,znew,j):
        c=self.base.coeff(x,self.old,j)
        a=self.ax.spline(x,nu=j)@self.z[:self.ax.nb]
        b=(-1)**j*self.ax.spline(1-x,nu=j)@self.z[:self.ax.nb]
        c[:,0]+=(a+b)/2;c[:,2]+=(a-b)/4
        aa=self.arm(x,j);bb=(-1)**j*self.arm(1-x,j)
        c[:,:self.ac.shape[1]]+=self.assign*((aa+bb)[:,None]*self.ac[0]+(aa-bb)[:,None]*self.ac[1])
        if self.guard:
            pi=np.pi
            f=((3. if j==0 else 0.)-4*(2*pi)**j*np.cos(2*pi*x+j*pi/2)+(4*pi)**j*np.cos(4*pi*x+j*pi/2))/8
            c[:,0]+=3*self.guard*f/8;c[:,4]-=self.guard*f/4;c[:,8]+=self.guard*f/16
        return c


def baseangle(c,t,u):
    r=c.r;L=c.L;t,u=np.broadcast_arrays(t,u);y=1-t;h=1-W(t);ht=-W.deriv()(t)
    p0=r.angles(u);p1=r.angles(u+np.pi/2)-np.pi/2
    p=(1-h)*p0+h*p1;pt=ht*(p1-p0)
    pu=(1-h)*(1+r.tau(u,1))+h*(1+r.tau(u+np.pi/2,1))
    for z,sg,ul in [(t,1,u),(y,-1,u+np.pi/2)]:
        w,ww,_,_=window(z,c.d);q=L*r.vp(ul);a=L**2*r.ap(ul)
        inc=z*q+.5*z*z*a
        p+=w*inc;pt+=sg*(ww*inc+w*(q+z*a))
        pu+=w*(z*L*r.vp(ul,1)+.5*z*z*L**2*r.ap(ul,1))
    return p,pt,pu


def basespeed(c,t,p):
    d=c.d;y=1-t;lc=window(t,d);rc=window(y,d)
    vl=c.V(p);vr=c.V(p+np.pi/2);dl=c.V1(p);dr=c.V1(p+np.pi/2)
    i=d*IW(1);j=d*d*IW1(1);den=1-2*i
    mid=(1-i*(vl+vr)-j*(dl+dr))/den
    derivative=(-i*(c.V(p,1)+c.V(p+np.pi/2,1))-j*(c.V1(p,1)+c.V1(p+np.pi/2,1)))/den
    a=lc[2];b=i-rc[2];h=lc[3];k=j-rc[3];c0=t-a-b
    return (mid*c0+vl*a+dl*h+vr*b+dr*k,
            mid*(1-lc[0]-rc[0])+(vl+t*dl)*lc[0]+(vr+y*dr)*rc[0],
            derivative*c0+c.V(p,1)*a+c.V1(p,1)*h+c.V(p+np.pi/2,1)*b+c.V1(p+np.pi/2,1)*k)


class Registered:
    def __init__(self,ax,data):
        r=ax.r;t=data['t'];self.L=data['L']
        self.c=Chart(r,self.L); self.P=CubicSpline(t,data['P'])
        self.polar=CubicSpline(t,data['x'])
        s=t;w=(1-tap(s,.015)[0])*(1-tap(1-s,.015)[0])
        times=[];ratio=[]
        for j in [0,1]:
            angle=j*np.pi/2;target=self.polar(t) if j==0 else 1-self.polar(1-t)
            lo=t*0;hi=lo+1
            for _ in range(46):
                mid=(lo+hi)/2;above=basespeed(self.c,mid,angle)[0]>target
                hi=np.where(above,mid,hi);lo=np.where(above,lo,mid)
            times.append(CubicSpline(t,t+w*((lo+hi)/2-t)))
            horizontal=data['G'][:,0] if j==0 else data['G'][::-1,0]
            factor=data['P']/(horizontal*baseangle(self.c,t,angle)[2])
            ratio.append(CubicSpline(t,1+w*(factor-1)))
        self.time=times;self.ratio=ratio
        high=max(np.max(q(t)) for q in ratio)
        from scipy.special import gammaln
        for k in range(4,257):
            mu=np.exp(gammaln(2*k+1)-2*gammaln(k+1)-2*k*np.log(2))
            if 2*mu*high<.86:break
        else:raise ValueError('two angular masses leave no resolved common density')
        self.mu=mu;self.K=k
        j=np.arange(1,k+1);self.freq=2*j
        self.coscoef=2*np.exp(gammaln(2*k+1)-gammaln(k-j+1)-gammaln(k+j+1)-2*k*np.log(2))
    def coords(self,t,u):
        t=t[:,None];u=u[None,:];a,b=(f(t) for f in self.ratio);da,db=(f(t,1) for f in self.ratio)
        c=(1-self.mu*(a+b))/(1-2*self.mu);dc=-self.mu*(da+db)/(1-2*self.mu)
        w0=np.cos(u)**(2*self.K);w1=np.sin(u)**(2*self.K)
        # Use row vectors throughout; the zero mode is exactly the same.
        I0=self.mu*u+(np.sin(u.T*self.freq)@(self.coscoef/self.freq))[None,:]
        I1=self.mu*u+(np.sin(u.T*self.freq)@(self.coscoef*(-1.)**np.arange(1,self.K+1)/self.freq))[None,:]
        v=c*u+(a-c)*I0+(b-c)*I1
        vt=dc*u+(da-dc)*I0+(db-dc)*I1;vu=c+(a-c)*w0+(b-c)*w1
        p,pt0,pu0=baseangle(self.c,t,v);pt=pt0+pu0*vt;pu=pu0*vu
        l,h=(f(t) for f in self.time);ld,hd=(f(t,1) for f in self.time)
        w=np.sin(p)**2;clock=(1-w)*l+w*h;ct=(1-w)*ld+w*hd;cp=np.sin(2*p)*(h-l)
        z,zc,zp=basespeed(self.c,clock,p)
        return z,p,zc*ct+(zp+zc*cp)*pt,(zp+zc*cp)*pu,pt,pu,zc*ct*pu
    def measure(self,g,x,n,shift):
        u=2*np.pi*(np.arange(n)+shift)/n
        z,p,zx,zu,px,pu,jac=self.coords(x,u)
        A=interpolate(g['A'],z,p);B=interpolate(g['B'],z,p);C=interpolate(g['C'],z,p)
        P=self.P(x)[:,None]
        E=(A*zx*zx+2*B*zx*px+C*px*px)/self.L**2
        F=(A*zx*zu+B*(zx*pu+zu*px)+C*px*pu)/(P*self.L)
        G=(A*zu*zu+2*B*zu*pu+C*pu*pu)/P**2
        value=(abs(E+G-2)+np.sqrt((E-G)**2+4*F**2))/2
        i,j=np.unravel_index(np.argmax(value),value.shape)
        return dict(gram=float(value[i,j]),at=[float(x[i]),float(u[j])],
           min_jac=float(min(jac.ravel())),z_range=[float(z.min()),float(z.max())],
           max_E=float(abs(E-1).max()),max_F=float(abs(F).max()),max_G=float(abs(G-1).max()))
