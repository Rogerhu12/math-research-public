"""A two-ended spatial annulus from the centered primitive of an evolving unit latitude tangent."""
import math
import numpy as np
from scipy.interpolate import BSpline
import r938_read_a_registered_negative_shoulder_and_positive_spindle_as_one_closed_trial_position as geom


def radial_jets(port, angle):
    """Arclength, center height and tangent angles through two physical meridian derivatives."""
    U, Ut, Utt = port[:,1]
    speed = np.linalg.norm(U,axis=-1)
    if speed.min() < 1.e-9: raise ValueError('Degenerate boundary latitude')
    e = U/speed[:,None]
    speed_t = np.sum(e*Ut,axis=-1)
    speed_tt = (np.sum(Ut*Ut+U*Utt,axis=-1)-speed_t**2)/speed
    horizontal = U[:,0]+1j*U[:,1]
    if np.min(abs(horizontal))/speed.max()<1.e-7: raise ValueError('Boundary tangent chart at its pole')
    log_t = (Ut[:,0]+1j*Ut[:,1])/horizontal
    log_tt = (Utt[:,0]+1j*Utt[:,1])/horizontal-log_t**2
    azimuth = np.unwrap(np.angle(horizontal*np.exp(-1j*(angle+np.pi/2))))
    azimuth -= 2*np.pi*np.rint(azimuth.mean()/(2*np.pi))
    w = U[:,2]/abs(horizontal)
    wt = Ut[:,2]/abs(horizontal)-w*log_t.real
    wtt = Utt[:,2]/abs(horizontal)-2*wt*log_t.real-w*(log_tt.real+log_t.real**2)
    norm = np.sqrt(1+w*w)
    angles = np.stack((np.stack((azimuth,log_t.imag,log_tt.imag)),
                       np.stack((np.arcsinh(w),wt/norm,wtt/norm-w*wt**2/norm**3))))
    radius = np.array((speed.mean(),speed_t.mean(),speed_tt.mean()))
    center = port[:,0,:,2].mean(axis=-1)
    return angles, np.stack((radius,center))


def harmonic_amplitudes(real_field):
    n = real_field.shape[-2]
    if n%4:raise ValueError('A full mirrored angular grid is required')
    C=np.fft.rfft(real_field,axis=-2)/n
    C[...,1:-1,:]*=2
    return C


def interpolate(x,L,left,right,widths):
    """Physical Hermite traces. The slow part is the common linear-in-x interpolation."""
    size=(len(x),)+(1,)*(left.ndim-1);xcol=x.reshape(size);slope=(right[0]-left[0])/L
    out=np.zeros((3,len(x),*left.shape[1:]))
    out[0]=(1-xcol)*left[0]+xcol*right[0];out[1]=slope
    for side,end in (('left',left),('right',right)):
        for k,b,w in ((1,end[1]-slope,widths[0]),(2,end[2],widths[1])):
            for i in range(3):
                out[i]+=geom.polar.hermite_weight(x,side,k,i,L,w).reshape(size)*b
    return out


def primitive(a,h,u,da=None,dh=None):
    """Normalized analytic unit direction evaluated at the defining equispaced labels."""
    sh=1/np.cosh(h[0]);th=np.tanh(h[0])
    plane=1j*sh*np.exp(1j*(u[None,:]+a[0]))
    derivative=-th*h[1]+1j*a[1]
    derivative_t=-(sh*h[1])**2-th*h[2]+1j*a[2]
    hz=(th,sh**2*h[1],sh**2*(h[2]-2*th*h[1]**2))
    hp=(plane,plane*derivative,plane*(derivative**2+derivative_t))
    if da is not None:
        sech2=(sh**2,-2*hz[0]*hz[1],-2*(hz[1]**2+hz[0]*hz[2]))
        logvariation=[1j*da[i]-sum(math.comb(i,j)*hz[j]*dh[i-j] for j in range(i+1)) for i in range(3)]
        hp=[sum(math.comb(i,j)*hp[j]*logvariation[i-j] for j in range(i+1)) for i in range(3)]
        hz=[sum(math.comb(i,j)*sech2[j]*dh[i-j] for j in range(i+1)) for i in range(3)]
    fid=np.stack([np.stack((v.real,v.imag,z),axis=-1) for v,z in zip(hp,hz,strict=True)])
    cf=harmonic_amplitudes(fid);k=np.arange(cf.shape[-2])
    # The defining trigonometric field is explicitly projected to the two spatial reflections.
    # e_x is odd in u and has odd modes, e_y is even with odd modes, e_z is odd with even modes.
    clean=np.zeros_like(cf);clean[...,1::2,0]=1j*cf[...,1::2,0].imag
    clean[...,1::2,1]=cf[...,1::2,1].real;clean[...,2::2,2]=1j*cf[...,2::2,2].imag
    discarded=float(np.max(abs(cf-clean)))
    clean[...,1:,:]/=(1j*k[1:,None])
    return clean,discarded


class Template:
    def __init__(self,middle,L,n,radial,angular,widths,anchor_width,p_ends):
        if n%4 or radial<1 or angular<1:raise ValueError('Invalid resolution of tangent primitive')
        self.middle=middle;self.L=L;self.n=n;self.u=2*np.pi*np.arange(n)/n
        self.widths=widths;self.anchor_width=anchor_width
        _,left,right=middle.traces(self.u)
        self.ends=[radial_jets(z,self.u) for z in (left,right)]
        self.source_radius=np.stack([q[1][0].copy() for q in self.ends])
        self.p_ends=np.array(p_ends)
        if self.p_ends.shape!=(2,3):raise ValueError('Two donor radius jets required')
        self.knots=np.r_[[0.]*4,np.linspace(0,1,radial+4)[1:-1],[1.]*4]
        m=len(self.knots)-4
        self.basis=BSpline(self.knots,np.eye(m)[:,3:-3],3)
        self.nr=m-6;self.angular=angular;self.modes=2*np.arange(1,angular+1)
        self.sines=np.sin(self.u[:,None]*self.modes);self.size=self.nr*(2+2*angular)+1
        self.k=np.arange(n//2+1);self.zero=np.zeros(self.size)
        f,g=self.primary(np.array([0.,1.]),self.zero)
        self.endcf=f.copy();self.initial_spectral_discard=g

    def radial_basis(self,x):
        return np.stack([self.basis(x,nu=i)/self.L**i for i in range(3)])

    def radius(self,x):
        return np.array([sum(self.p_ends[e,j]*geom.polar.hermite_weight(x,side,j,i,self.L,1.)
                                   for e,side in enumerate(('left','right')) for j in range(3)) for i in range(3)])

    def primary(self,x,control,direction=None):
        x=np.atleast_1d(x);q=np.asarray(control[:-1]).reshape(2+2*self.angular,self.nr)
        B=self.radial_basis(x);ends=self.ends
        p=self.radius(x)+B@q[0]
        c=interpolate(x,self.L,ends[0][1][1],ends[1][1][1],self.widths)+B@q[1]
        height=np.asarray(control[-1])
        for i in range(3):
            c[i]+=height*geom.polar.hermite_weight(x,'right',0,i,self.L,1.)
        if p[0].min()<=.04:raise ValueError('Nonpositive trial latitude coefficient')
        angles=[]
        for j in (0,1):
            Y=interpolate(x,self.L,ends[0][0][j],ends[1][0][j],self.widths)
            C=q[2+j*self.angular:2+(j+1)*self.angular]
            Y+=(B@C.T)@self.sines.T
            angles.append(Y)
        J,discard=primitive(*angles,self.u)
        if direction is not None:
            dq=direction[:-1].reshape(q.shape)
            da=[(B@dq[2+j*self.angular:2+(j+1)*self.angular].T)@self.sines.T for j in (0,1)]
            dJ,_=primitive(*angles,self.u,*da)
            dp=B@dq[0];c=B@dq[1]
            for i in range(3):
                c[i]+=direction[-1]*geom.polar.hermite_weight(x,'right',0,i,self.L,1.)
            pos=np.stack([sum(math.comb(i,k)*(dp[k,:,None,None]*J[i-k]+p[k,:,None,None]*dJ[i-k])
                              for k in range(i+1)) for i in range(3)])
        else:
            pos=np.stack([sum(math.comb(i,k)*p[k,:,None,None]*J[i-k] for k in range(i+1)) for i in range(3)])
        pos[:,:,0,2]+=c
        return pos,discard

    def read_cf(self,C,u):
        E=np.exp(1j*np.outer(u,self.k));ret=np.empty((3,3,C.shape[1],len(u),3))
        for j in range(3):
            Q=E*(1j*self.k)**j
            ret[:,j]=np.einsum('uv,stvc->stuc',Q,C,optimize=True).real
        return ret

    def boundary_correction(self,u):
        _,left,right=self.middle.traces(u)
        endpoint=self.read_cf(self.endcf,u)
        return (left-endpoint[:,:,0],right-endpoint[:,:,1])

    def evaluate(self,x,u,control,correction=None):
        C,discard=self.primary(x,control);raw=self.read_cf(C,u)
        data=correction if correction is not None else self.boundary_correction(u)
        out=[]
        for i,j in geom.orders:
            y=raw[i,j].copy()
            for side,defect in zip(('left','right'),data,strict=True):
                for k in range(3):
                    w=geom.polar.hermite_weight(x,side,k,i,self.L,self.anchor_width)
                    y+=w[:,None,None]*defect[k,j]
            out.append(y)
        return np.stack(out),discard

    def variation(self,x,u,control,direction):
        C,_=self.primary(x,control,direction);raw=self.read_cf(C,u)
        return np.stack([raw[i,j] for i,j in geom.orders])
