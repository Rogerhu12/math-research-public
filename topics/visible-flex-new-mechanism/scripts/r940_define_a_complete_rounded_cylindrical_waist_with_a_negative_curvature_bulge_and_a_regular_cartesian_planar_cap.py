"""A whole closed Cartesian-disk carrier with a rounded convex cap and a genuine negative-curvature strip."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit

from released_waist_shoulders import _AngleFamily
from actual_closed_waist import restored_gamma


def const(x, n):
    a=np.zeros((n,6),dtype=np.result_type(x,float));a[:,0]=x
    return a


def mul(a,b):
    v=a*b[:,:1]+b*a[:,:1]
    v[:,0]=a[:,0]*b[:,0]
    for j,(s,t) in enumerate(((1,1),(1,2),(2,2))):v[:,3+j]+=a[:,s]*b[:,t]+a[:,t]*b[:,s]
    return v


def lift(a,y,d,dd):
    z=a*d[:,None];z[:,0]=y
    for j,(s,t) in enumerate(((1,1),(1,2),(2,2))):z[:,3+j]+=dd*a[:,s]*a[:,t]
    return z


def expj(a):
    y=np.exp(a[:,0]);return lift(a,y,y,y)


def logj(a):
    x=a[:,0];return lift(a,np.log(x),1/x,-1/x**2)


def smooth(u):
    t=np.clip(u,0,1);active=(u>0)&(u<1)
    return t**3*(10-15*t+6*t*t),np.where(active,30*t*t*(1-t)**2,0.),np.where(active,60*t*(1-t)*(1-2*t),0.)


def bump_second(u,left,right):
    t=np.clip((u-left)/(right-left),0.,1.);q=4*t*(1-t);dq=4*(1-2*t)
    return 8*q**7*dq/(right-left),(56*q**6*dq**2-64*q**7)/(right-left)**2


class RoundedReleasedDisk:
    def __init__(self, root, period, cfg):
        self.period=period;self.sigma=2*np.pi/period;self.h=1.08
        self.radius=.9;self.epsilon=.001;self.H=1.36
        self.strip_start=1.09;self.strip_width=.24;self.amplitude=.002
        self.gamma=restored_gamma(root,period,cfg)
        self.theta_family=_AngleFamily(period,*cfg['waist_parameters'])
        self.fillet_length=np.pi*self.radius/2+self.epsilon
        self.fillet_start=self.H-self.h;self.plane_start=self.fillet_start+self.fillet_length
        self.outward_sign=-1.
        def ode(v,unused):
            angle,_,_=self.turn(np.array([v]))
            return np.r_[np.sin(angle),np.cos(angle)]
        self.sections=[]
        yz=np.array([0.,0.])
        for a,b in ((0.,self.epsilon),(self.epsilon,self.fillet_length-self.epsilon),(self.fillet_length-self.epsilon,self.fillet_length)):
            sol=solve_ivp(ode,(a,b),yz,rtol=3e-14,atol=1e-16,method='DOP853',dense_output=True,max_step=min(.01,b-a))
            if not sol.success:raise ArithmeticError(sol.message)
            self.sections.append((a,b,sol.sol));yz=sol.y[:,-1]
        self.depth,self.rise=yz
        self.e0=.0005;self.ed=.008;self.emax=self.e0+self.ed/2.
        self.radial_start=.012;self.radial_end=1.8;self.angle_end=3.8;self.core=.07
        self.center_scale=self.core*np.exp(self.sigma*(self.plane_start+self.emax))

    def turn(self,v):
        e,R,L=self.epsilon,self.radius,self.fillet_length
        k=np.where(v<e,v/(e*R),np.where(v>L-e,(L-v)/(e*R),1/R))
        th=np.where(v<e,v*v/(2*e*R),np.where(v>L-e,np.pi/2-(L-v)**2/(2*e*R),(v-e/2)/R))
        return th,k,np.where(v<e,1/(e*R),np.where(v>L-e,-1/(e*R),0.))

    def waist_complex(self,s):
        g,gs,gss=self.gamma(s)
        curve=g[:,0]+1j*g[:,2];T=gs[:,0]+1j*gs[:,2];N=-1j*T
        n=len(s);Z=np.zeros((n,6),complex);Njet=np.zeros_like(Z)
        Z[:,0],Z[:,1],Z[:,3]=curve,T,gss[:,0]+1j*gss[:,2]
        k=-np.real(Z[:,3]*np.conj(N))
        q=self.period/4;ss=np.mod(s,self.period);quad=(np.floor(ss/q).astype(int)%4)
        u=ss-quad*q;u=np.where(quad%2,q-u,u)
        half=self.theta_family.half
        tau=np.clip((u-half)/.12,1e-9,1-1e-9)
        f=expit(1/(1-tau)-1/tau)
        ks=-(1-1/300)*f*(1-f)*(1/tau**2+1/(1-tau)**2)/.12
        a=np.minimum(u/half,1.);w=1-a**2
        ks+=.08*(10*a*w**4*(1-13*a*a)+26*a*w**5)/half
        tt=u/.48;w=np.maximum(1-tt*tt,0)
        c1=(-14*tt*w**6*(1-17*tt*tt)-34*tt*w**7)/.48
        bp,bpp=bump_second(u,.36,1.12)
        c2=bpp*.2*(2*(u-.36)/.76-1)+2*bp*(.4/.76)
        _,c3=bump_second(u,.16,.63);_,c4=bump_second(u,.75,1.20)
        ks+=(np.stack([c1,c2,c3,c4],axis=1)@self.theta_family.coef)
        ks*=np.where(quad%2,-1.,1.)
        Njet[:,0]=N;Njet[:,1]=k*T;Njet[:,3]=ks*T-k*k*N
        return Z,Njet

    def sv_jet(self,s,v):
        n=len(s);zero=np.zeros(n);z,norm=self.waist_complex(s)
        C=const(0j,n);Y=const(0.,n)
        cyl=v<=self.fillet_start
        if np.any(cyl):
            y=self.h+v[cyl];t=np.clip((y-self.strip_start)/self.strip_width,0,1)
            x=2*t-1;w=1-x*x;active=(y>self.strip_start)&(y<self.strip_start+self.strip_width)
            b=const(self.amplitude*w**3,len(y))
            b[:,2]=np.where(active,-12*self.amplitude*x*w*w/self.strip_width,0.)
            b[:,5]=np.where(active,-24*self.amplitude*w*(1-5*x*x)/self.strip_width**2,0.)
            C[cyl]=z[cyl]+mul(b,norm[cyl]);Y[cyl,0]=y;Y[cyl,2]=1.
        fil=(v>self.fillet_start)&(v<self.plane_start)
        if np.any(fil):
            u=v[fil]-self.fillet_start;th,k,_=self.turn(u)
            xy=np.empty((2,len(u)))
            for a,b,func in self.sections:
                hits=(u>=a)&(u<=b)
                if np.any(hits):xy[:,hits]=func(u[hits])
            d=const(xy[0],len(u));d[:,2]=np.sin(th);d[:,5]=k*np.cos(th)
            C[fil]=z[fil]-mul(d,norm[fil]);Y[fil,0]=self.H+xy[1];Y[fil,2]=np.cos(th);Y[fil,5]=-k*np.sin(th)
        top=v>=self.plane_start
        if np.any(top):
            t=v[top]-self.plane_start;s0=s[top]
            Y[top,0]=self.H+self.rise
            x=(t-self.e0)/self.ed;S,dS,_=smooth(x)
            u=np.clip(x,0.,1.);integ=self.ed*(2.5*u**4-3*u**5+u**6)+np.maximum(t-self.e0-self.ed,0.)
            B=const(integ,len(t));B[:,2]=S;B[:,5]=dS/self.ed
            V=const(t,len(t));V[:,2]=1.
            e=V-B+const(self.depth,len(t))
            a=expj(-self.sigma*B)
            base=z[top]-mul(e,norm[top])
            result=mul(a,base)
            cv=t>self.radial_start
            if np.any(cv):
                h=base[cv];lh=logj(h)
                # Use the circular difference from the material angle, continuous across the periodic branch cut.
                phi=const(self.sigma*s0[cv],np.count_nonzero(cv));phi[:,1]=self.sigma
                ang=lh.imag-phi
                ang[:,0]=np.angle(h[:,0]*np.exp(-1j*phi[:,0]))
                t0=t[cv]
                U,U1,U2=smooth((t0-self.radial_start)/(self.radial_end-self.radial_start))
                m=const(1-U,len(t0));m[:,2]=-U1/(self.radial_end-self.radial_start);m[:,5]=-U2/(self.radial_end-self.radial_start)**2
                V,V1,V2=smooth((t0-self.radial_end)/(self.angle_end-self.radial_end))
                a2=const(1-V,len(t0));a2[:,2]=-V1/(self.angle_end-self.radial_end);a2[:,5]=-V2/(self.angle_end-self.radial_end)**2
                ln=mul(m,lh.real-const(np.log(self.core),len(t0)))+const(np.log(self.core),len(t0))
                result[cv]=mul(a[cv],expj(ln+1j*(phi+mul(a2,ang))))
            C[top]=result
        return np.stack((C.real,Y,C.imag),axis=-1)

    def evaluate(self,p,hemisphere=1):
        n=len(p)
        ans=np.zeros((n,6,3))
        center=abs(p)<=np.exp(-self.sigma*(self.plane_start+self.angle_end))
        ans[center,0,0]=self.center_scale*p[center].real;ans[center,0,2]=self.center_scale*p[center].imag
        ans[center,0,1]=self.H+self.rise;ans[center,1,0]=self.center_scale;ans[center,2,2]=self.center_scale
        actual=~center
        if np.any(actual):
            w=p[actual];s=np.mod(np.angle(w),2*np.pi)/self.sigma;v=-np.log(abs(w))/self.sigma
            S=self.sv_jet(s,v)
            l=1/w;d=np.stack([l,1j*l,-l*l,-1j*l*l,l*l],axis=1)/self.sigma
            ds=d.imag;dv=-d.real
            W=S.copy()
            for j in range(2):W[:,1+j]=S[:,1]*ds[:,j,None]+S[:,2]*dv[:,j,None]
            for j,(k,i) in enumerate(((0,0),(0,1),(1,1))):
                W[:,3+j]=S[:,3]*(ds[:,k]*ds[:,i])[:,None]+S[:,4]*(ds[:,k]*dv[:,i]+dv[:,k]*ds[:,i])[:,None]+S[:,5]*(dv[:,k]*dv[:,i])[:,None]+S[:,1]*ds[:,2+j,None]+S[:,2]*dv[:,2+j,None]
            ans[actual]=W
        ans[:,:,1]*=hemisphere
        return ans
