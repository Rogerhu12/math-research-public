"""Continue the saved physical Cauchy data and join new true negative collars to each complete old field."""
import numpy as np
import r938_restart_the_saved_diagonal_cauchy_fields_and_reconstruct_one_tensor_hermite_negative_shoulder_at_original_material_labels as diagonal


class HyperbolicClock:
    def __init__(self,p,v,k):
        self.p=p;self.v=v;self.k=k
    def data(self,t):
        ch=np.cosh(self.k*t);sh=np.sinh(self.k*t)
        p=self.p*ch+self.v*sh/self.k;v=self.k*self.p*sh+self.v*ch
        return p,v,self.k*self.k*p,self.k


def extend(file,physical_stations,cfl,max_dt):
    tab=diagonal.Collar.__new__(diagonal.Collar)
    ev=diagonal.original.Evolution.__new__(diagonal.original.Evolution)
    with np.load(file) as f:
        tab.L=float(f['L']);tab.u=f['u'];tab.rho=f['rho'];tab.rhot=f['rhot'];tab.source=f['initial_six']
        ev.clock=HyperbolicClock(float(f['p0']),float(f['v0']),float(f['q']))
        ev.state=f['terminal_residual'];ev.body=f['terminal_frame']
        start=float(f['x'][-1])*tab.L
        previous=f['radial_position_velocity_acceleration'][-1]
    if abs(start-.20)>1e-12 or abs(ev.clock.k-.22)>1e-13:
        raise ValueError('The stored constant-curvature donor changed')
    tab.n=len(tab.u);ev.n=tab.n;ev.theta=2*np.pi*np.arange(tab.n)/tab.n;ev.u=tab.u
    ev.rho=tab.rho;ev.rhot=tab.rhot;ev.f=np.fft.rfftfreq(tab.n,1/tab.n);ev.filter=(ev.f<=tab.n//3)
    ev.max_speed=0.;ev.max_cfl=0.;ev.steps=ev.rejections=0
    tab.raw=[];tabs=[];tab.history=(np.asarray(physical_stations)-.30)/tab.L
    if abs(tab.history[0]*tab.L-start)>1e-12 or np.min(np.diff(tab.history))<=0:raise ValueError('Invalid new interval')
    for i,q in enumerate(tab.history):
        if i:ev.advance(tab.history[i-1]*tab.L,q*tab.L,max_dt,cfl)
        p,v,pp,_,_,C,m,n,speed=ev.physical_shapes(q*tab.L,ev.state)
        X,T,e,N=ev.body
        row=np.stack((X,tab.L*T,tab.L**2*n[:,None]*N));tab.raw.append(row)
        l=1/(p*C);tabs.append([float(q),float(p),float(v),float(np.max(abs((l+n)/2)+np.hypot((l-n)/2,m))),
                                float(np.min(C)),float(speed)])
    tab.raw=np.array(tab.raw);tab.prepare()
    return tab,ev,np.array(tabs),float(np.max(abs(tab.raw[0]-previous)))


def smooth(q,a,b):
    h=b-a;y=np.clip((q-a)/h,0.,1.)
    return y**3*(10+y*(-15+6*y)),30*(y*(1-y))**2/h,60*y*(1-y)*(1-2*y)/h**2


class Reference:
    def __init__(self,old,clock,L,s0,end):
        self.old=old;self.clock=clock;self.L=L;self.cut=(s0-.30)/L;self.end=end
        if not self.cut<end<1:raise ValueError('The free transition must lie inside the annulus')
    def components(self,q):
        q=np.asarray(q);p,l,pl,ll=self.old.first(q)
        oldk=self.old.fields(q)[5];dp=p*pl;ddp=dp*ll-oldk*p*l*l
        z,v,az,_=self.clock.data(self.L*q);dz=self.L*v;ddz=self.L**2*az
        w,dw,ddw=smooth(q,self.cut,self.end)
        P=(1-w)*z+w*p;dP=(1-w)*dz+w*dp+dw*(p-z)
        ddP=(1-w)*ddz+w*ddp+2*dw*(dp-dz)+ddw*(p-z)
        lam=(1-w)*self.L+w*l;dlam=w*l*ll+dw*(l-self.L)
        K=-(ddP-dP*dlam/lam)/(P*lam**2)
        if min(np.min(P),np.min(lam))<=0:raise ValueError('Degenerate material metric')
        return P,lam,dP/P,dlam/lam,K
    def first(self,q):return self.components(q)[:4]
    def gauss(self,q):return (self.components(q)[4],)


def capped(q,a,h):
    # The source coordinate advances at unit speed, then has zero slope and curvature.
    # Integrating a quintic derivative window supplies one consistent map through both changes.
    t=np.clip((q-a)/h,0.,1.);w,wp,_=smooth(q,a,a+h)
    f=a+h*(t-t**4*(2.5+t*(-3+t)))
    f=np.where(q<=a,q,f)
    return f,1-w,-wp


def full_position(parent,q,u,donor,tail,s0,end,roll):
    L=tail.L;cut=(s0-.30)/L;near=q<end
    X=parent.copy()
    if not np.any(near):return X
    q0=q[near];u0=u[near];f,fp,fpp=capped(q0,cut,roll/L)
    # Both evaluators use derivatives with respect to the same normalized radius.
    if np.max(f)>tail.history[-1]+1e-12:raise ValueError('The continuation does not cover the cap of the source coordinate')
    use=f<=donor.history[-1];W=np.empty((6,len(f),3))
    if np.any(use):W[:,use]=donor.evaluate(f[use],u0[use])
    if np.any(~use):W[:,~use]=tail.evaluate(f[~use],u0[~use])
    b=W.copy()
    b[0,:,2]+=L*(q0-f)
    b[1]=W[1]*fp[:,None];b[1,:,2]+=L*(1-fp)
    b[3]=W[3]*fp[:,None]**2+W[1]*fpp[:,None];b[3,:,2]-=L*fpp
    b[4]=W[4]*fp[:,None]
    w,dw,ddw=smooth(q0,cut,end);y=parent[:,near];d=y-b
    Z=b+w[None,:,None]*d;Z[1]+=dw[:,None]*d[0];Z[3]+=2*dw[:,None]*d[1]+ddw[:,None]*d[0]
    Z[4]+=dw[:,None]*d[2];X[:,near]=Z
    return X
