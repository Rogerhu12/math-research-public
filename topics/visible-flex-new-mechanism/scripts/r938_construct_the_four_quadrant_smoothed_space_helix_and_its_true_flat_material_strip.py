"""An arclength-labelled exact rectifying developable with one rigid screw sector per quadrant."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from numpy.polynomial.legendre import leggauss
from scipy.special import beta as beta_function

def dot(a,b):return np.sum(a*b,axis=-1)
def mag(a):return np.linalg.norm(a,axis=-1)

class Helix:
    def __init__(self,A,c,seam,ncell=240):
        self.A=float(A);self.c=float(c);self.g=np.sqrt(1-2*c*c);self.mu=np.sqrt(1-c*c)
        self.gamma=np.arccos(-c*c/(1-c*c));self.om=(self.g+c*c*self.gamma)/A
        self.z0=c*(2-self.g*self.gamma)/(2*self.om);self.lq=self.gamma/self.om
        self.seam=seam*self.lq;self.period=4*self.lq
        self.b=np.array([-c,c,self.g]);self.v0=np.array([0.,1.,0.]);self.t0=self.v0-c*self.b
        self.j0=np.cross(self.b,self.v0);self.x0=np.array([A,0.,self.z0])
        self.rot=np.array([np.eye(3),[[0,-1,0],[1,0,0],[0,0,-1]],
                           [[-1,0,0],[0,-1,0],[0,0,1]],[[0,1,0],[-1,0,0],[0,0,-1]]],float)
        self.nodes,self.weights=leggauss(12);self.mass=beta_function(.5,7)
        # Only the short smoothing sections change the constant arclength speed.
        d=self.seam;l=self.lq
        local=np.unique(np.r_[np.linspace(0,d,ncell+1),np.linspace(d,l-d,ncell+1),np.linspace(l-d,l,ncell+1)])
        pts=np.unique(np.concatenate([local[:-1]+j*l for j in range(4)]+[np.array([4*l])]))
        v0=self.frames(pts);speed=v0['speed']
        mid=(pts[:-1]+pts[1:])/2
        widths=np.diff(pts)
        ar=np.r_[0.,np.cumsum(widths/6*(speed[:-1]+4*self.frames(mid)['speed']+speed[1:]))]
        self.arc=PchipInterpolator(pts,ar)
        self.P=ar[-1]/(2*np.pi)
        slope=max(np.max(abs(v0['bp'])),np.max(abs(self.frames(mid)['bp'])))
        self.sleeve=min(.006,.075/(1+slope))
        self.diag=dict(A=A,c=c,Omega=self.om,gamma=self.gamma,baseline_z=self.z0,quarter_length=self.lq,
                       P=self.P,marker_width=1.55,extending_s=self.sleeve,peak_beta_slope=slope,
                       raw_principal=self.om/self.mu,smooth_peak_central=float(np.max(v0['kap']*(1+v0['beta']**2))))
        # Each material label is understood modulo the same original 2pi.
        self.cache={}
        for ss in (0.,self.sleeve,-self.sleeve):
            q=ar+ss*v0['beta'];q[0]=0.;q[-1]=ar[-1]
            if min(np.diff(q))<=0:raise ValueError('The flat material inverse folded on its new collar')
            self.cache[ss]=PchipInterpolator(q,pts)

    def local(self,l):
        x=self.om*l;si=np.sin(x)[...,None];co=np.cos(x)[...,None];rr=l[...,None]
        X=self.x0+rr*self.c*self.b+(si*self.t0+(1-co)*self.j0)/self.om
        V=self.c*self.b+co*self.t0+si*self.j0
        A=self.om*(-si*self.t0+co*self.j0)
        J=-self.om**2*(co*self.t0+si*self.j0)
        return np.stack([X,V,A,J,-self.om**2*A],axis=-2)

    def raw(self,l):
        k=np.floor(l/self.lq).astype(int)
        x=l-k*self.lq
        return np.einsum('...kj,...ij->...ki',self.local(x),self.rot[k%4])

    def frames(self,l):
        l=np.asarray(l,float);shape=l.shape;flat=l.reshape(-1)
        if len(flat)>950:
            seq=[self.frames(v) for v in np.array_split(flat,int(np.ceil(len(flat)/950)))]
            return {k:np.concatenate([q[k] for q in seq]).reshape(shape+seq[0][k].shape[1:]) for k in seq[0]}
        delta=self.seam;nearest=np.rint(flat/self.lq).astype(int);cut=np.clip((flat-nearest*self.lq)/delta,-1,1)
        sums=np.zeros((len(flat),5,3))
        for lo,hi in [(np.full(len(flat),-1.),cut),(cut,np.ones(len(flat)))]:
            half=(hi-lo)/2
            v=(lo+hi)[:,None]/2+half[:,None]*self.nodes
            weight=half[:,None]*self.weights*(1-v*v)**6/self.mass
            q=self.raw(flat[:,None]-delta*v)
            sums+=np.einsum('ij,ijab->iab',weight,q)
        j1=self.local(np.array(0.))[3];j0=self.local(np.array(self.lq))[3]
        jump=np.einsum('nij,j->ni',self.rot[nearest%4],j1)-np.einsum('nij,j->ni',self.rot[(nearest-1)%4],j0)
        sums[:,4]+=jump*((1-cut*cut)**6/(delta*self.mass))[:,None]
        X,V,A,j,k=np.moveaxis(sums,1,0)
        speed=mag(V);T=V/speed[:,None];cross=np.cross(V,A);z=mag(cross);B=cross/z[:,None];N=np.cross(B,T)
        tau=dot(cross,j)/z**2;kap=z/speed**3;beta=tau/kap
        bp=(dot(cross,k)*speed**3/z**3+3*beta*(dot(V,A)/speed**2-dot(cross,np.cross(V,j))/z**2))/speed
        fields=dict(X=X,T=T,B=B,N=N,speed=speed,kap=kap,tau=tau,beta=beta,bp=bp)
        return {key:val.reshape(shape+val.shape[1:]) for key,val in fields.items()}

    def at(self,u,s):
        u=np.asarray(u,float);wanted=self.P*np.mod(u,2*np.pi)
        ell=self.cache[s](wanted)
        for _ in range(2):
            f=self.frames(ell);v=self.arc(ell)+s*f['beta']-wanted
            ell=np.clip(ell-v/(f['speed']*(1+s*f['bp'])),0.,self.period)
        f=self.frames(ell);a=f['beta'];d=1+s*f['bp'];kap=f['kap'];tau=f['tau'];N=f['N'];T=f['T'];B=f['B']
        v=lambda k:k[...,None]
        return (f['X']+s*(B+v(a)*T),B,self.P*T,v(a*tau/d)*N,v(-self.P*tau/d)*N,v(self.P**2*kap/d)*N)

    def mark(self):
        # The true material interval on wholly helical generators, with room on
        # both sides of the smoothing zone and for the finite transverse patch.
        l=self.seam;total=self.lq;u0=float(self.arc(1.35*l)/self.P)
        u1=float(self.arc(total-1.35*l)/self.P)
        self.diag.update(open_material_width=u1-u0,room_after_sweep=u1-u0-1.55,
                         initial_material_phase=u0+.001)
        return self.diag
