"""Full negative shoulder of the single relieved turning-angle waist, with fixed material labels."""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import expit, roots_legendre


def cutoff(z):
    z = np.asarray(z, dtype=float)
    out = np.zeros_like(z)
    out[z >= 1] = 1
    mid = (z > 0) & (z < 1)
    t = z[mid]
    out[mid] = expit(-1/t + 1/(1-t))
    return out


class Meridian:
    def __init__(self, options):
        self.R = 2.56/pi
        self.end = options['shoulder_length']
        self.rise = options['curvature_rise']
        self.floor, self.plateau = options['curvature_window']
        self.prescribed = []
        p, v = self.R, 0.
        for a,b in zip([0.,self.floor,self.plateau],[self.floor,self.plateau,self.end],strict=True):
            sol = solve_ivp(lambda s,y: [y[1],self.q(s)**2*y[0]], (a,b), [p,v],
                            method='DOP853',rtol=2.5e-14,atol=2e-15,max_step=(b-a)/16,
                            dense_output=True)
            if not sol.success:raise ArithmeticError(sol.message)
            self.prescribed.append((b,sol.sol));p,v=sol.y[:,-1]

    def q(self,s):
        old = np.sqrt(3/16)*s/(self.R**2*np.sqrt(1+(s/self.R)**4/64))
        if s<=self.floor:return old
        if s>=self.plateau:return self.rise
        c=float(cutoff((s-self.floor)/(self.plateau-self.floor)))
        return (1-c)*old+c*self.rise

    def data(self,s):
        if s<=self.floor:
            p=self.R*(1+(s/self.R)**4/64)
            v=(s/self.R)**3/16
        else:
            p,v=next(fun for right,fun in self.prescribed if s<=right+5e-15)(s)
        q=self.q(s)
        return float(p),float(v),float(q*q*p),float(q)


class Waist:
    def __init__(self, options, order):
        self.a,self.b = options['turning_perturbation']
        self.R=2.56/pi
        t,w=roots_legendre(order)
        self.nodes=(t+1)/2;self.weights=w/2
        self.cut=np.array([0.,pi/2-.12,pi/2-.09,pi/2])
        self.mu=sum((right-left)*np.dot(self.weights,self.window(left+(right-left)*self.nodes)[0])
                    for left,right in zip(self.cut[:-1],self.cut[1:],strict=True))*2/pi
        self.rhostar=.36+.64/self.mu
        self.prefix=np.vstack((np.zeros(3),np.cumsum([self.part(l,np.array([r]))[0]
            for l,r in zip(self.cut[:-1],self.cut[1:],strict=True)],axis=0)))
        self.A,self.B=self.prefix[-1,1:]
        if abs(self.prefix[-1,0]-pi/2)>5e-13:raise ValueError('Inlet quarter perimeter')

    def window(self,theta):
        signed=theta%pi-pi/2
        d=abs(signed);z=(d-.09)/.03
        Q=1-cutoff(z)
        Qd=np.zeros_like(z);sel=(z>0)&(z<1)
        t=z[sel];Qd[sel]=-Q[sel]*(1-Q[sel])*(1/t**2+1/(1-t)**2)/.03
        co=np.cos(d);si=np.sin(d)
        f=self.a*co**128+self.b*co**4
        fd=-si*(128*self.a*co**127+4*self.b*co**3)
        return Q+(1-Q)*f,np.sign(signed)*(Qd*(1-f)+(1-Q)*fd)

    def radius(self,theta):
        q,qt=self.window(theta)
        return .36+.64*q/self.mu,.64*qt/self.mu

    def part(self,a,b):
        t=a+(b-a)[:,None]*self.nodes;rw=self.radius(t)[0]*self.weights*(b-a)[:,None]
        return np.stack((rw.sum(1),(rw*np.sin(t)).sum(1),(rw*np.cos(t)).sum(1)),axis=1)

    def quarter(self,t):
        i=np.searchsorted(self.cut[1:-1],t,side='right')
        ans=np.empty((len(t),3))
        for j in np.unique(i):
            sel=i==j;ans[sel]=self.prefix[j]+self.part(self.cut[j],t[sel])
        return ans

    def evaluate(self,theta):
        theta=np.asarray(theta)% (2*pi);q=np.floor(theta/(pi/2)).astype(int)
        a=np.where(q%2,(q+1)*pi/2-theta,theta-q*pi/2)
        b=self.quarter(a);u=q*pi/2+np.where(q%2,pi/2-b[:,0],b[:,0])
        x=self.A-b[:,1];y=b[:,2]
        # The central exact arc also supplies the independent rigid-sector position check.
        rigid=a>=pi/2-.09
        x=np.where(rigid,self.rhostar*np.cos(a),x)
        y=np.where(rigid,self.B+self.rhostar*(np.sin(a)-1),y)
        X=self.R*np.column_stack((np.where((q==0)|(q==3),x,-x),np.where(q<2,y,-y),0*x))
        return u,X


class Evolution:
    """Local material derivative d/du=rho(theta)^(-1)d/dtheta; no moving angle or inversion."""
    def __init__(self,clock,wa,n):
        if n<32 or n%4:raise ValueError("A fourfold-resolved angular grid is required")
        self.clock,self.wa,self.n=clock,wa,n
        self.theta=np.arange(n)*(2*pi/n);self.u,X=wa.evaluate(self.theta)
        self.rho,self.rhot=wa.radius(self.theta)
        self.f=np.fft.rfftfreq(n,1/n)
        self.filter=(self.f<=n//3).astype(float)
        e=np.stack((-np.sin(self.theta),np.cos(self.theta),0*self.theta),axis=-1)
        T=np.zeros_like(e);T[:,2]=1
        self.body=np.stack((X,T,e,np.cross(T,e)))
        self.state=np.zeros((2,n))
        self.max_speed=0.;self.max_cfl=0.;self.steps=self.rejections=0

    def angular(self,V,order=1):
        # V stores a full 2pi-periodic angular dimension in its last slot.
        k=(1j*self.f)**order
        if order%2:k[-1]=0
        return np.fft.irfft(np.fft.rfft(V,axis=-1)*k,n=self.n,axis=-1)

    def physical_shapes(self,t,fields):
        p,v,pp,q=self.clock.data(t)
        c,Y=fields
        den=1-(self.rho*v)**2
        if min(den)<=0:raise ArithmeticError('Circular background denominator')
        cb=self.rho/np.sqrt(den);C=cb+c
        if min(C)<=0:raise ArithmeticError('Diagonal material chart denominator')
        m=Y/(p*p*C)
        n=Y*Y/(p**3*C)-pp*C
        speed=float(np.max((abs(Y)/(p*p)+q*C)/self.rho))
        return p,v,pp,q,cb,C,m,n,speed

    def rhs(self,t,fields,frame):
        p,v,pp,q,cb,C,m,n,speed=self.physical_shapes(t,fields)
        c,Y=fields
        cu,yu=self.angular(fields)/self.rho
        cbu=(self.rhot/self.rho)/(1-(self.rho*v)**2)**1.5
        dc=(Y*(cu+cbu)-C*yu)/p**2+v*pp*c*(C*C+C*cb+cb*cb)-v*C*Y**2/p**3
        dy=-p*pp*C*(cu+cbu)+Y*yu/p**2+(v*pp*C*C-v*Y**2/p**3)*Y
        # Only the two residual fields are projected; the fixed exact waist background
        # and every original turning-label frame are evaluated directly.
        first=np.fft.irfft(np.fft.rfft(np.stack((dc,dy)),axis=-1)*self.filter,n=self.n,axis=-1)
        X,T,e,N=frame
        second=np.stack((T,n[:,None]*N,m[:,None]*N,-n[:,None]*T-m[:,None]*e))
        return first,second,speed

    def advance(self,a,b,max_dt,cfl):
        t=a
        while t<b-2e-16:
            F,B=self.state,self.body
            h=min(max_dt,b-t)
            for trial in range(16):
                k1,l1,s1=self.rhs(t,F,B)
                if h*s1>cfl*2*pi/self.n:
                    h=.90*cfl*2*pi/(self.n*s1);self.rejections+=1;continue
                k2,l2,s2=self.rhs(t+h/2,F+h*k1/2,B+h*l1/2)
                k3,l3,s3=self.rhs(t+h/2,F+h*k2/2,B+h*l2/2)
                k4,l4,s4=self.rhs(t+h,F+h*k3,B+h*l3)
                speed=max(s1,s2,s3,s4);self.max_speed=max(self.max_speed,speed)
                courant=h*speed*self.n/(2*pi)
                if courant>cfl:
                    h*=.90*cfl/courant;self.rejections+=1;continue
                self.state=F+h*(k1+2*k2+2*k3+k4)/6
                self.body=B+h*(l1+2*l2+2*l3+l4)/6
                self.max_cfl=max(self.max_cfl,courant);self.steps+=1
                break
            else:raise ArithmeticError('Cannot resolve stage CFL')
            t+=h

    def quantities(self,t):
        p,v,pp,q,cb,C,m,n,speed=self.physical_shapes(t,self.state)
        X,T,e,N=self.body
        def angle(w,i):return self.angular(w.T,i).T
        r=self.rho[:,None];rt=self.rhot[:,None]
        Xu=angle(X,1)/r;Xtu=angle(T,1)/r
        Xuu=angle(X,2)/r**2-rt*angle(X,1)/r**3
        jets=np.stack((X,T,Xu,n[:,None]*N,Xtu,Xuu))
        model=np.stack((X,T,p*e,n[:,None]*N,v*e+(p*m)[:,None]*N,
                        p*(-v*T+(1/C)[:,None]*N)))
        A=np.stack((T,Xu/p),axis=1)
        gram=np.linalg.eigvalsh(A@A.transpose(0,2,1))
        norm=np.cross(T,Xu);area=np.linalg.norm(norm,axis=1);norm/=area[:,None]
        I=A@A.transpose(0,2,1);B=np.zeros_like(I)
        for (i,j),w in zip(((0,0),(0,1),(1,1)),(jets[3],jets[4]/p,jets[5]/p**2),strict=True):
            B[:,i,j]=B[:,j,i]=np.sum(w*norm,axis=1)
        chol=np.linalg.cholesky(I);ci=np.linalg.inv(chol)
        kep=np.linalg.eigvalsh(ci@B@ci.transpose(0,2,1))
        ix=np.unravel_index(np.argmax(abs(kep)),kep.shape)[0]
        vals=dict(gram=float(abs(gram-1).max()),area=float(np.min(area/p)),k=float(abs(kep).max()),
                  k_site_u=float(self.u[ix]),C_min=float(C.min()),C_max=float(C.max()),
                  given_frame_vs_position_six=np.linalg.norm(jets-model,axis=-1).max(axis=1).tolist(),
                  radius=float(np.linalg.norm(X,axis=1).max()),max_speed=speed)
        return jets,np.stack((1/(p*C),m,n)),vals
