"""Register one wide Cartesian annulus by the inward normal rays from both actual rims and a positive arclength density."""
import numpy as np
from scipy.interpolate import BPoly,BSpline
from r938_measure_the_signed_wide_normal_fan_and_fixed_endpoint_lengths_on_a_moving_physical_spindle import Physical,dot,length
import r938_register_one_equal_length_wide_radial_graph_through_both_complete_physical_donor_charts as old

def spectrum(a,keep):
    n=a.shape[-1]
    if keep>=n/2:raise ValueError('The angular cutoff includes Nyquist')
    c=np.fft.rfft(a,axis=-1)[...,:keep+1]/n;c[...,1:]*=2
    return c

def step(x,a,b):
    y=np.clip((x-a)/(b-a),0,1);z=1-y
    return np.stack((y**3*(10+y*(-15+6*y)),30*y**2*z**2/(b-a),60*y*z*(1-2*y)/(b-a)**2))

def blend(A,B,w,wx,wxx):
    D=B-A;v=A+w*D;v[1]+=wx*D[0];v[3]+=2*wx*D[1]+wxx*D[0];v[4]+=wx*D[2]
    return v

def original(world,t,u):
    a,z=world.P.material(u);b,h=world.Q.material(u);L=world.Q.t-world.P.t;v=(t-world.P.t)/L
    def field(f,g):
        c=old.controls(f,g,L)
        return np.stack([fac*np.einsum('ni,in->n',old.M.basis(v,5,i)/L**i,c[:,j]) for i,j,fac in ((0,0,1),(1,0,1),(0,1,1),(2,0,1),(1,1,1),(0,2,2))])
    ph=field(a,b);height=field(z,h);d=world.data(ph[0]);src=old.bivariate(d['Z'],ph);gap=old.bivariate(d['D'],ph)
    x=(height[0]-src[0])/gap[0];xt=(height[1]-src[1]-x*gap[1])/gap[0];xu=(height[2]-src[2]-x*gap[2])/gap[0]
    return np.stack((x,xt,xu,(height[3]-src[3]-x*gap[3]-2*xt*gap[1])/gap[0],
                     (height[4]-src[4]-x*gap[4]-xt*gap[2]-xu*gap[1])/gap[0],(height[5]-src[5]-x*gap[5]-2*xu*gap[2])/gap[0])),ph

class Shoots:
    def __init__(self,world,table_count,n,steps):
        self.world=world;self.table=tab=Physical(world,table_count);self.u=u=2*np.pi*np.arange(n)/n
        self.x=xs=np.unique(np.r_[np.linspace(0,1,steps+1),world.B.knots,world.family.knots,world.end_width,1-world.end_width])
        def acceleration(x,state):
            f=tab.single(x,state[:,0]);T,U=f[1:3];w=state[:,1];D=f[3]+2*w[:,None]*f[4]+w[:,None]**2*f[5]
            E,F,G=dot(T,T),dot(T,U),dot(U,U);det=E*G-F*F
            a,b=dot(T,D),dot(U,D)
            return np.stack((w,(w*(G*a-F*b)-(E*b-F*a))/det),axis=1)
        self.banks=[]
        for side,port in enumerate((world.P,world.Q)):
            p=port.material(u)[0][0,0];f=tab.single(float(side),p);T,U=f[1:3]
            state=np.column_stack((p,-dot(T,U)/dot(U,U)));order=np.arange(len(xs))
            if side:order=order[::-1]
            bank=np.full((len(xs),3,n),np.nan)
            for j,ix in enumerate(order):
                x=xs[ix];a1=acceleration(x,state);bank[ix]=np.stack((state[:,0]-u,state[:,1],a1[:,1]))
                if j+1==len(order):break
                dt=xs[order[j+1]]-x;z=x+dt/2
                a2=acceleration(z,state+dt*a1/2);a3=acceleration(z,state+dt*a2/2);a4=acceleration(x+dt,state+dt*a3)
                trial=state+dt*(a1+2*a2+2*a3+a4)/6
                if not np.isfinite(trial).all() or np.max(abs(trial[:,1]))>14:break
                state=trial
            self.banks.append(bank)

class AnAngle:
    def __init__(self,shoot,a,b,keep):
        X=shoot.x;A,B=shoot.banks;S=step(X,a,b);values=[]
        for i,(v,d,dd) in enumerate(S.T):
            if X[i]<=a:q=A[i]
            elif X[i]>=b:q=B[i]
            else:
                D=B[i]-A[i];q=A[i]+v*D;q=q.copy()
                q[1]+=d*D[0];q[2]+=2*d*D[1]+dd*D[0]
            if not np.isfinite(q).all():raise ValueError('An active side of the two normal fans leaves the height chart')
            values.append(q)
        self.modes=np.arange(keep+1);self.poly=BPoly.from_derivatives(X,spectrum(np.stack(values),keep))
    def read(self,x,u):
        k=self.modes;e=np.exp(1j*u[:,None]*k)
        def val(i,j):return np.sum(self.poly(x,nu=i)*e*(1j*k)**j,axis=-1).real
        return np.stack((u+val(0,0),val(1,0),1+val(0,1),val(2,0),val(1,1),val(0,2)))
    def control_minimum(self,n):
        # This floating-point estimate includes the trigonometric interpolation remainder.
        c=self.poly.c.reshape(-1,len(self.modes));k=self.modes
        delta=2*np.pi/n;v=1+(c*(1j*k))@np.exp(1j*k[:,None]*delta*np.arange(n))
        return float(min(v.real.min(axis=1)-delta**2/8*(abs(c)@(k**3))))

class Clock:
    def __init__(self,shoot,angle,ncontrol,keep):
        w=shoot.world;u=shoot.u;L=w.Q.t-w.P.t;self.modes=k=np.arange(keep+1);self.floor=.002
        br=np.unique(np.r_[0,.006,.018,np.linspace(.038,.962,ncontrol-4),.982,.994,1])
        self.t=np.r_[np.zeros(5),br,np.ones(5)];n=len(self.t)-6
        self.B=BSpline(self.t,np.eye(n),5);self.I=self.B.antiderivative();self.total=self.I(1.)-self.I(0.)
        xx=np.array([np.mean(self.t[i+1:i+6]) for i in range(n)]);density=[]
        for x in xx:
            X=np.full_like(u,x);v=angle.read(X,u);f=shoot.table.field(X,v[0]);density.append(length(f[1]+v[1,:,None]*f[2]))
        raw=np.stack(density)
        for side,port in enumerate((w.P,w.Q)):
            source,_=original(w,np.full_like(u,port.t),u)
            ax=1/(L*source[1]);axx=-source[3]/(L*source[1]**3)
            i,j=(0,1) if not side else (-1,-2)
            dx=(br[1]-br[0]) if not side else (br[-2]-br[-1])
            raw[i]=ax;raw[j]=ax+dx*axx/5
        if min(raw.min(axis=1))<=self.floor:raise ValueError('Nonpositive rim clock controls')
        self.c=spectrum(np.sqrt(raw-self.floor),keep)
        self.fixed=np.array([0,1,n-2,n-1]);self.free=np.arange(2,n-2)
        upper=self.floor+np.sum(abs(self.c[self.fixed]),axis=1)**2
        self.pinned_mass_upper=float(upper@self.total[self.fixed])
        if self.pinned_mass_upper>=1:raise ValueError('The positive end controls may consume the interior mass')
    def coefficients(self,u):
        k=self.modes;e=np.exp(1j*u[:,None]*k)
        q,q1,q2=[(e*(1j*k)**j@self.c.T).real for j in range(3)]
        b=np.stack((self.floor+q*q,2*q*q1,2*(q1*q1+q*q2)))
        M=b[:,:,self.fixed]@self.total[self.fixed];P=b[:,:,self.free]@self.total[self.free]
        a=(1-M[0])/P[0];d=(-M[1]-a*P[1])/P[0];dd=(-M[2]-2*d*P[1]-a*P[2])/P[0]
        z=b[:,:,self.free].copy()
        b[0][:,self.free]=a[:,None]*z[0];b[1][:,self.free]=a[:,None]*z[1]+d[:,None]*z[0]
        b[2][:,self.free]=a[:,None]*z[2]+2*d[:,None]*z[1]+dd[:,None]*z[0]
        return b
    def inverse(self,tau,u):
        b=self.coefficients(u);x=tau.copy();lo=np.zeros_like(x);hi=np.ones_like(x)
        def vd(a,b):return np.einsum('ij,ij->i',a,b)
        for _ in range(18):
            mass=self.I(x)-self.I(0.);y=vd(mass,b[0])-tau
            if np.max(abs(y))<2e-13:break
            lo=np.where(y<0,x,lo);hi=np.where(y>0,x,hi)
            tang=vd(self.B(x),b[0]);step=x-y/tang
            x=np.where((step>=lo)&(step<=hi),step,(lo+hi)/2)
        I=self.I(x)-self.I(0.);B=self.B(x);tx=vd(B,b[0]);tu=vd(I,b[1]);xx=vd(self.B(x,nu=1),b[0]);xu=vd(B,b[1]);uu=vd(I,b[2])
        err=float(max(abs(vd(I,b[0])-tau)))
        if err>1e-10:raise ValueError('The physical arclength clock did not invert')
        a=1/tx;d=-tu/tx
        return np.stack((x,a,d,-xx*a*a/tx,-(xx*a*d+xu*a)/tx,-(xx*d*d+2*xu*d+uu)/tx)),err

def compose(F,X):
    x=X[1];u=X[2]
    return np.stack((F[0],F[1]*x,F[1]*u+F[2],F[3]*x*x+F[1]*X[3],(F[3]*u+F[4])*x+F[1]*X[4],
                     F[3]*u*u+2*F[4]*u+F[5]+F[1]*X[5]))

class Registration:
    def __init__(self,shoot,angles,degree,clock,edge):
        self.world=shoot.world;self.angle=AnAngle(shoot,*angles,degree)
        self.clock=Clock(shoot,self.angle,clock,degree);self.edge=edge
    def map(self,t,u):
        w=self.world;l,r=w.P.t,w.Q.t;L=r-l;tau=np.clip((t-l)/L,0.,1.)
        x,err=self.clock.inverse(tau,u);ph=compose(self.angle.read(x[0],u),x)
        for z in (x,ph):z[1]/=L;z[3]/=L**2;z[4]/=L
        c,d=self.edge;lw=step(tau,c,d);rw=step(1-tau,c,d)
        ww=lw[0]*rw[0];wp=(lw[1]*rw[0]-lw[0]*rw[1])/L;wpp=(lw[2]*rw[0]-2*lw[1]*rw[1]+lw[0]*rw[2])/L**2
        idx=ww<1
        if np.any(idx):
            oldx,oldphi=original(w,t[idx],u[idx])
            for new,p in ((x,oldx),(ph,oldphi)):new[:,idx]=blend(p,new[:,idx],ww[idx],wp[idx],wpp[idx])
        J=x[1]*ph[2]-x[2]*ph[1]
        if np.min(J)<=0:raise ValueError('The actual material chart lost its orientation')
        return x,ph,dict(minimum_chart_jacobian=float(min(J)),maximum_clock_inverse_residual=err)

def pull(f,x,phi):
    b,a=f[1:3];out=[f[0],b*x[1,:,None]+a*phi[1,:,None],b*x[2,:,None]+a*phi[2,:,None]]
    for idx,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        out.append(f[3]*(x[i]*x[j])[:,None]+f[4]*(x[i]*phi[j]+phi[i]*x[j])[:,None]+f[5]*(phi[i]*phi[j])[:,None]+b*x[idx,:,None]+a*phi[idx,:,None])
    return np.stack(out)
