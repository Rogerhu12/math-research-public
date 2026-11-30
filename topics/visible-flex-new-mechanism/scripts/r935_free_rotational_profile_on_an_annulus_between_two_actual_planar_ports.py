"""A single static finite-Fourier annulus, its moving tilted disk, and a fixed marked outer cap."""
import hashlib
import json
import numpy as np
from scipy import special
from numpy.polynomial import Polynomial


def signature(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def rotation(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])


def tilt(angle):
    c,s=np.cos(angle),np.sin(angle)
    return np.array([[c,0.,s],[0.,1.,0.],[-s,0.,c]]),np.array([[-s,0.,c],[0.,0.,0.],[-c,0.,-s]])


def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]))


def polynomial(p,x,order=2):
    return np.stack([p.deriv(j)(x) for j in range(order+1)])


def oscillation(t,rate):
    # The smooth flat extension is zero with every derivative at the two ends.
    inside=(t>0.)&(t<1.)
    v=np.where(inside,t*(1.-t),.25)
    w=1/v;dv=1-2*t;wp=-dv/v**2;wpp=2*dv**2/v**3+2/v**2
    k=-.10+1j*rate
    val=np.exp(k*w)
    return np.where(inside,np.stack([np.imag(val),np.imag(k*wp*val),np.imag((k*wpp+(k*wp)**2)*val)]),0.)


def radial(y,cfg):
    e=cfg['open_fraction'];length=1-2*e;t=(y-e)/length;x=np.clip(t,0.,1.);v=(t>0)&(t<1)
    # Quintic radial windows meet the constant pose with C2,1 regularity.
    M=Polynomial([0,0,0,10,-15,6]);a=polynomial(M,x);a[1:]*=v
    width=np.array([1.,1/length,1/length**2])[:,None];a*=width
    b=Polynomial([0,0,0,64,-192,192,-64]);l=Polynomial([-1,2])
    rows=[]
    from numpy.polynomial import Legendre
    for k in range(cfg['radial_polynomials']):
        p=Legendre.basis(k).convert(kind=Polynomial)(l)
        jets=polynomial(b*p,x);jets*=v
        rows.append(jets*width)
    for rate in cfg['flat_frequencies']:
        jets=oscillation(t,rate)*width
        rows.append(jets)
    return a,np.stack(rows,axis=-1)


def design(u,p,cfg):
    bridge,R=radial(u,cfg)
    ang=[(np.ones_like(p),np.zeros_like(p),np.zeros_like(p))]
    for j in range(1,cfg['modes']+1):
        c,s=np.cos(j*p),np.sin(j*p)
        ang.extend(((c,-j*s,-j*j*c),(s,j*c,-j*j*s)))
    A=np.asarray(ang).transpose(1,2,0)
    basis=np.stack([(R[i,:,:,None]*A[j,:,None,:]).reshape(len(u),-1)
                    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
    return bridge,basis


class Rotor:
    def __init__(self,cfg):
        self.cfg=cfg
        self.a,self.b=cfg['radii'];self.gap=self.b-self.a
        self.nr=cfg['radial_polynomials']+len(cfg['flat_frequencies'])
        self.n=self.nr*(2*cfg['modes']+1)
        self.count=4+3*self.n;self.profiles={}
    def seed(self,pose):
        q=np.zeros(self.count);q[:4]=pose
        # The same two compact radial oscillations may participate in the final fixed metric.
        for i,amp in enumerate(self.cfg['seed_flat_amplitudes']):
            q[4+3*((self.cfg['radial_polynomials']+i)*(2*self.cfg['modes']+1))+2]=amp
        return q
    def field(self,kind,x,p,q,columns=False):
        """Return (point, u, p, uu, up, pp) in Cartesian coordinates; columns are complete shape derivatives."""
        x,p=np.broadcast_arrays(x,p);x=x.ravel();p=p.ravel();m=len(x)
        rr=self.a+self.gap*x if kind=='bridge' else x
        dr=self.gap if kind=='bridge' else 1.
        P=np.zeros((m,6,3));c,s=np.cos(p),np.sin(p)
        P[:,0,:2]=np.stack((rr*c,rr*s),axis=1)
        P[:,1,:2]=dr*np.stack((c,s),axis=1)
        P[:,2,:2]=np.stack((-rr*s,rr*c),axis=1)
        P[:,4,:2]=dr*np.stack((-s,c),axis=1);P[:,5]=-P[:,0]
        R,dR=tilt(q[0]);difference=P@(R-np.eye(3)).T;difference[:,0]+=q[1:4]
        if kind=='bridge':
            step,Z=design(x,p,self.cfg)
            w=-step;w[0]+=1
        elif kind=='disk':
            w=np.zeros((3,m));w[0]=1;Z=None
        else:raise ValueError('unknown active patch')
        def gate(V):
            G=w[0,:,None,None]*V
            G[:,1]+=w[1,:,None]*V[:,0];G[:,3]+=2*w[1,:,None]*V[:,1]+w[2,:,None]*V[:,0]
            G[:,4]+=w[1,:,None]*V[:,2];return G
        Y=P+gate(difference)
        if Z is not None:Y+=Z@q[4:].reshape(self.n,3)
        if not columns:return Y
        C=np.zeros((m,6,3,self.count));C[:,:,:,0]=gate(P@dR.T)
        for axis in range(3):
            C[:,0,axis,1+axis]=w[0];C[:,1,axis,1+axis]=w[1];C[:,3,axis,1+axis]=w[2]
            if Z is not None:C[:,:,axis,4+axis::3]=Z
        return Y,C
    def frozen(self,y,q,columns=False):
        key=(y.tobytes(),q.tobytes(),columns)
        if key in self.profiles:return self.profiles[key]
        k=self.cfg['modes'];p=np.arange(2*k+3)*2*np.pi/(2*k+3)
        yy,pp=np.meshgrid(y,p,indexing='ij')
        if columns:
            f,d=self.field('bridge',yy,pp,q,True)
        else:f=self.field('bridge',yy,pp,q)
        T=f[:,1:3];G=(T@T.swapaxes(1,2)).reshape(len(y),len(p),2,2).mean(axis=1)
        if columns:
            A=np.einsum('niv,njvc->nijc',T,d[:,1:3],optimize=True)
            val=(G,(A+A.swapaxes(1,2)).reshape(len(y),len(p),2,2,self.count).mean(axis=1))
        else:val=G
        if len(self.profiles)>24:self.profiles.clear()
        self.profiles[key]=val
        return val


def meridian(u,b,L,ramp):
    """Arclength speed L and bounded continuous curvature, with linear curvature onset."""
    uu=np.minimum(u,1-u);speed=np.pi/(1-ramp)
    t=np.minimum(uu,ramp);k=speed/(2*ramp);h=np.sqrt(2*k/np.pi)
    S,C=special.fresnel(h*t);dx=C/h;dz=S/h;angle=k*t*t
    mid=np.maximum(0.,uu-ramp);end_angle=angle+speed*mid
    dx+=(np.sin(end_angle)-np.sin(angle))/speed
    dz+=(np.cos(angle)-np.cos(end_angle))/speed
    def half_drop():
        s0,_=special.fresnel(h*ramp)
        return s0/h+np.cos(k*ramp*ramp)/speed
    z=-L*np.where(u<=.5,dz,2*half_drop()-dz)
    alpha=np.where(u<=.5,end_angle,np.pi-end_angle)
    ad=speed*np.minimum(1.,uu/ramp)
    return b+L*dx,z,L*np.cos(alpha),-L*np.sin(alpha),-L*np.sin(alpha)*ad,-L*np.cos(alpha)*ad


def stationary(kind,v,p,cfg):
    n=len(v);cp,sp=np.cos(p),np.sin(p);Y=np.zeros((n,6,3));b=cfg['radii'][1];L=cfg['side_arclength'];ramp=cfg['side_ramp']
    if kind=='shell':
        r,z,ru,zu,ruu,zuu=meridian(v,b,L,ramp)
        Y[:,0,2]=z;Y[:,1,2]=zu;Y[:,3,2]=zuu
        Y[:,0,0]=r*cp;Y[:,0,1]=r*sp;Y[:,1,0]=ru*cp;Y[:,1,1]=ru*sp
        Y[:,2,0]=-r*sp;Y[:,2,1]=r*cp;Y[:,3,0]=ruu*cp;Y[:,3,1]=ruu*sp
        Y[:,4,0]=-ru*sp;Y[:,4,1]=ru*cp;Y[:,5,0]=-r*cp;Y[:,5,1]=-r*sp
        return Y
    if kind!='base':raise ValueError('unknown stationary patch')
    # Here the chart coordinates actually are Cartesian v,p, including the bottom disk centre.
    Y[:,0]=np.stack((v,p,np.full(n,meridian(np.array([1.]),b,L,ramp)[1][0])),axis=1)
    Y[:,1,0]=1.;Y[:,2,1]=1.
    for a,bb,rad,h,exponent in cfg['marks']:
        xx=(v-a)/rad;yy=(p-bb)/rad;r2=xx**2+yy**2;on=r2<1.
        # h(1-r^2)^5(1+r^{2+exponent}); exact rank/exponent occurs only at its centre.
        t=np.clip(r2,0.,1.);d=1+exponent/2
        g=1-t;f=g**5*(1+t**d)
        fp=-5*g**4*(1+t**d)+g**5*d*t**(d-1)
        pos=t>0;fpp=20*g**3*(1+t**d)-10*g**4*d*t**(d-1)+g**5*d*(d-1)*np.where(pos,t,1.)**(d-2)
        Y[:,0,2]+=on*h*f
        Y[:,1,2]+=on*h*2*xx*fp/rad;Y[:,2,2]+=on*h*2*yy*fp/rad
        Y[:,3,2]+=on*h*(2*fp+4*xx**2*fpp)/rad**2
        Y[:,4,2]+=on*h*4*xx*yy*fpp/rad**2
        Y[:,5,2]+=on*h*(2*fp+4*yy**2*fpp)/rad**2
    return Y
