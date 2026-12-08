"""Evolve a complete nonconstant physical waist into a quartic area-law shoulder in its curvature-mass coordinate."""
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline, CubicHermiteSpline, BPoly


def periodic_integral(f):
    """Periodic primitive of the zero-mean part, fixed to zero at angle zero."""
    n=len(f)
    scale=np.zeros(n//2+1,complex)
    scale[1:]=1/(1j*np.arange(1,len(scale)))
    v=np.fft.irfft(np.fft.rfft(f)*scale,n=n)
    return v-v[0]


def derivative(f):
    n=len(f)
    return np.fft.irfft(np.fft.rfft(f,axis=0)*(1j*np.arange(n//2+1)).reshape((-1,)+(1,)*(f.ndim-1)),n=n,axis=0)


class QuarticShoulder:
    """The mathematical field is the Cauchy development; these arrays approximate its two-jets."""
    def __init__(self,gamma,R,height,normal_grid,world_grid,number_steps,zmax,lam=.12):
        self.R=R
        self.wavelength=2*np.pi*R
        self.height=height
        self.lam=lam
        n=normal_grid
        self.xi=2*np.pi*np.arange(n)/n
        self.u=2*np.pi*np.arange(world_grid)/world_grid
        self.s=R*self.u
        self.gamma=gamma
        sx=np.linspace(0,self.wavelength,16*n+1)
        _,tx,_=gamma(sx)
        phi=np.unwrap(np.arctan2(tx[:,2],tx[:,0]))
        turn=(phi-phi[0])*np.sign(phi[-1]-phi[0])
        if np.min(np.diff(turn))<=0 or abs(turn[-1]-2*np.pi)>2e-7:
            raise ArithmeticError(('initial tangent-angle degree',np.diff(turn).min(),turn[-1]))
        turn[-1]=2*np.pi
        inv=PchipInterpolator(turn,sx)
        width=2*np.pi/n
        edge=self.xi+width/2
        right=inv(edge)
        left=np.r_[right[-1]-self.wavelength,right[:-1]]
        p=(right-left)/width
        if p.min()<=0:raise ArithmeticError('initial angular finite-volume masses are not positive')
        d=np.zeros_like(p)
        lper=2*np.pi
        x0=0.
        G,T,acc=gamma(self.s)
        N=acc/np.linalg.norm(acc,axis=1)[:,None]
        V=np.zeros_like(N);V[:,1]=1.
        Y=np.stack((G+height*V,T,V,N))
        state=(p,d,lper,x0,Y)
        self.z=np.linspace(0.,zmax,number_steps+1)
        # Store world rows only at the requested evaluations, independent of the RK angular grid.
        self.rows=[]
        self.saved_z=[]
        self.period_defect=0.
        self.mass_min=1e6
        self.mass_max=0.
        self.orthogonality=0.
        self.first_frame_error=0.
        self.normal_frame_error=0.
        stride=max(1,number_steps//160)
        def plus(X,K,h):
            return tuple(a+h*b for a,b in zip(X,K))
        for it,z in enumerate(self.z):
            if it%stride==0 or it==number_steps:
                self.cache(z,state,G,T)
            if it==number_steps:break
            dz=self.z[it+1]-z
            a=self.rhs(z,state)
            b=self.rhs(z+dz/2,plus(state,a,dz/2))
            c=self.rhs(z+dz/2,plus(state,b,dz/2))
            e=self.rhs(z+dz,plus(state,c,dz))
            state=tuple(X+dz*(A+2*B+2*C+E)/6 for X,A,B,C,E in zip(state,a,b,c,e))
        self.rows=np.asarray(self.rows);self.saved_z=np.asarray(self.saved_z)
        # At fixed physical arclength we have six actual raw (u,z) traces.
        # Hermite interpolation by complete angular derivatives is applied only for quadrature.
        self.interp=[BPoly.from_derivatives(self.saved_z,[z[[0,2,5]] for z in self.rows]),
                     CubicHermiteSpline(self.saved_z,self.rows[:,1],self.rows[:,4],axis=0),
                     CubicSpline(self.saved_z,self.rows[:,3],axis=0)]
        self.initial=(G,T,acc)

    def radial(self,z):
        t=self.lam**2/6
        J=np.sqrt(1+t*z**4)
        Jz=2*t*z**3/J
        return J,Jz,self.lam*z

    def data(self,z,state):
        p,d,L,origin,Y=state
        n=len(p)
        J,Jz,curv=self.radial(z)
        mu=p.mean()
        angle=np.r_[self.xi,2*np.pi]
        # Exact positive trapezoid cell increments preserve the orientation of the mass primitive.
        inc=(p+np.roll(p,-1))*L/(2*n*J)
        ar=np.r_[0.,np.cumsum(inc[:-1])]
        natural=L*mu/J
        self.period_defect=max(self.period_defect,abs(natural-self.wavelength))
        # Register both endpoints of the discretized mass period to the true physical waist.
        ar=np.r_[ar,natural]*(self.wavelength/natural)
        if np.diff(ar).min()<=0:
            raise ArithmeticError(('mass coordinate folded',z,np.diff(ar).min()))
        query=np.mod(self.s-origin,self.wavelength)
        angle_at=PchipInterpolator(ar,angle)(query)
        xp=np.r_[self.xi[-2:]-2*np.pi,self.xi,self.xi[:2]+2*np.pi]
        rr=p+d;ss=p-d
        r_at=PchipInterpolator(xp,np.r_[rr[-2:],rr,rr[:2]])(angle_at)
        s_at=PchipInterpolator(xp,np.r_[ss[-2:],ss,ss[:2]])(angle_at)
        ps=(r_at+s_at)/2
        ds=(r_at-s_at)/2
        k=1/ps
        if z==0:k=np.linalg.norm(self.gamma(self.s)[2],axis=1)
        mixed=curv*ds/ps
        normal=curv**2*(ds**2-ps**2)/ps
        return J,Jz,curv,k,mixed,normal

    def upwind(self,f,vel):
        step=2*np.pi/len(f)
        d0=(f-np.roll(f,1))/step;d1=np.roll(d0,-1)
        same=d0*d1>0
        sigma=np.where(same,np.sign(d0)*np.minimum.reduce((2*abs(d0),2*abs(d1),abs(d0+d1)/2)),0.)
        left=d0+(sigma-np.roll(sigma,1))/2
        right=d1-(np.roll(sigma,-1)-sigma)/2
        return np.where(vel>=0,left,right)

    def rhs(self,z,state):
        p,d,L,origin,Y=state
        X,T,V,N=Y
        J,Jz,curv,k,mixed,normal=self.data(z,state)
        product=p*p-d*d
        b=Jz/J*curv**2
        v=-b*periodic_integral(product)
        c=2*np.pi*curv/(L*J)
        ar=-(v+c)*self.upwind(p+d,v+c)
        ass=-(v-c)*self.upwind(p-d,v-c)
        f=(ar+ass)/2+(Jz/J)*p*(1+curv**2*product)
        g=(ar-ass)/2+(Jz/J)*d*(-1+curv**2*product)
        if z>0:g-=d/z
        mt=mixed[:,None];nt=normal[:,None]
        vel=np.stack([V,mt*N,nt*N,-mt*T-nt*V])/J
        return f,g,-b*L*product.mean(),-curv*d[0]/J**2,vel

    def cache(self,z,state,G,T0):
        p,d,L,origin,Y=state;X,T,V,N=Y
        J,Jz,curv,k,m,n=self.data(z,state)
        r=self.R
        Rr=p+d;Ss=p-d
        self.mass_min=min(self.mass_min,float(min(Rr.min(),Ss.min())))
        self.mass_max=max(self.mass_max,float(max(Rr.max(),Ss.max())))
        frame=np.stack((T,V,N),axis=1)
        self.orthogonality=max(self.orthogonality,float(abs(frame@frame.transpose(0,2,1)-np.eye(3)).max()))
        ux=r*J*T
        uz=V/J
        uxx=r*r*(-J*Jz*J*V+J*J*k[:,None]*N)
        uxz=r*(Jz*T+m[:,None]*N)
        uzz=n[:,None]*N/J**2-Jz*V/J**2
        self.first_frame_error=max(self.first_frame_error,float(np.linalg.norm(derivative(X-G)-r*(J*T-T0),axis=1).max()))
        self.normal_frame_error=max(self.normal_frame_error,float(np.linalg.norm(derivative(V)-r*(Jz*J*T+J*m[:,None]*N),axis=1).max()))
        self.rows.append(np.stack((X,ux,uz,uxx,uxz,uzz)));self.saved_z.append(z)

    def array(self,z):
        P,U,UU=self.interp
        return np.stack((P(z),U(z),P(z,1),UU(z),U(z,1),P(z,2)))

    def audit(self):
        return dict(mass_angular_samples=len(self.xi),world_angles=len(self.u),steps=len(self.z)-1,
                    mass_min=self.mass_min,mass_max=self.mass_max,period_defect=self.period_defect,
                    frame_orthogonality=self.orthogonality,world_Xu_error=self.first_frame_error,
                    world_Vu_error=self.normal_frame_error)
