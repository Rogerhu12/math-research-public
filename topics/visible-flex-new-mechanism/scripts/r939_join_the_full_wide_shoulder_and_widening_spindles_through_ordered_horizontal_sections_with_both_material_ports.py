"""Wide native shoulder, analytic spindle and physical horizontal sections.

The horizontal support identities, spindle section and stopped clock are from
r939_recover_native_negative_shoulders_and_complete_spherical_spindles_on_true_horizontal_normal_angle_sections
(blob f2934a2469a476ed8b31abb217f4e20e87a900aa). The paired wide donor, sphere cutoff,
all material jets and physical-bearing inversion belong to this family.
"""
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import ellipeinc
import r939_build_direct_wide_waist_to_open_spindle_annuli_with_a_true_narrow_initial_width_and_two_fixed_polar_marks as previous
g=previous.g
PER=2*np.pi
HERMITE=BPoly.from_derivatives([0.,1.],np.eye(6).reshape(2,3,6))
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def dot(x,y):return np.sum(x*y,axis=-1)

def horizontal(W):
    """Return (h,h_z,h_zz,h_angle,h_zangle,rho), azimuth and d(z,azimuth)/d(s,u)."""
    X,T,U,A,M,C=W
    raw=np.cross(U,T);area=np.linalg.norm(raw,axis=1)
    if np.any(area<1e-9):raise ValueError('An actual donor column pair loses rank')
    N=raw/area[:,None]
    derivatives=[np.cross(M,T)+np.cross(U,A),np.cross(C,T)+np.cross(U,M)]
    derivatives=[(d-dot(d,N)[:,None]*N)/area[:,None] for d in derivatives]
    nh=np.linalg.norm(N[:,:2],axis=1)
    if np.min(nh)<1e-8:raise ValueError('The horizontal chart reaches a pole')
    n=N[:,:2]/nh[:,None];e=np.column_stack((-n[:,1],n[:,0]))
    ps,pu=[(N[:,0]*d[:,1]-N[:,1]*d[:,0])/nh**2 for d in derivatives]
    zs,zu=T[:,2],U[:,2];J=zs*pu-zu*ps
    if min(zs.min(),J.min())<=1e-9:raise ValueError('The true height/normal chart folds')
    a,b=[-d[:,2]/nh+N[:,2]*dot(d[:,:2],N[:,:2])/nh**3 for d in derivatives]
    rho=dot((zs[:,None]*U[:,:2]-zu[:,None]*T[:,:2])/J[:,None],e)
    return np.stack((dot(X[:,:2],n),-N[:,2]/nh,(pu*a-ps*b)/J,dot(X[:,:2],e),(zs*b-zu*a)/J,rho)),np.arctan2(n[:,1],n[:,0]),(zs,zu,ps,pu,J)

class Spindle:
    def __init__(self,S,h,H,alpha):
        self.S,self.h,self.H,self.alpha=S,h,H,alpha
        self.b=S*h
        self.cut=H-self.b*(1-np.cos(alpha/h+.005))

    def raw(self,z,u):
        # Free section angle is the angle on the horizontal circle in spherical latitude coordinates.
        S,h,b,H=self.S,self.h,self.b,self.H
        a=(z-H+b)/b
        g=np.sqrt(1-a*a);gz=-a/(b*g);gzz=-1/(b*b*g**3)
        c=np.cos(u);s=np.sin(u);A=g*c;Y=g*s
        fp=S*np.sqrt((1-h*h*A*A)/(1-A*A))
        fpp=fp*A*(1/(1-A*A)-h*h/(1-h*h*A*A))
        Az=gz*c;Au=-Y
        def vec(x,y,zz):return np.column_stack((x,b*y,np.broadcast_to(zz,x.shape)))
        return np.stack((vec(S*ellipeinc(np.arcsin(A),h*h),Y,z),vec(fp*Az,gz*s,1.),
                         vec(fp*Au,g*c,0.),vec(fp*gzz*c+fpp*Az**2,gzz*s,0.),
                         vec(-fp*gz*s+fpp*Az*Au,gz*c,0.),vec(-fp*A+fpp*Au**2,-Y,0.)))

    def section(self,z,phi):
        z=np.broadcast_to(z,np.shape(phi));u=np.array(phi,copy=True)
        for _ in range(18):
            H,az,(_,_,_,pu,_)=horizontal(self.raw(z,u))
            d=np.angle(np.exp(1j*(az-phi)))
            if abs(d).max()<1e-12:return H
            u-=np.clip(d/pu,-.5,.5)
        raise ArithmeticError('Spindle horizontal inverse failed')

def smooth(v):
    t=np.clip(v,0.,1.)
    return t**3*(10+t*(-15+6*t))

def stopped(t,width):
    """Identity through width; stop beyond twice width. Return value and two derivatives."""
    w=np.clip(t/width-1,0.,1.)
    integ=w-w**4*(2.5+w*(-3+w))
    y=np.where(t<=width,t,width*(1+integ))
    return y,1-smooth(w),-30*w*w*(1-w)**2/width


class Wide:
    def __init__(self,archive,ring):
        self.t=archive['t'];u=archive['u'];self.du=PER/len(u)
        if np.max(abs(u-self.du*np.arange(len(u))))>1e-13:raise ValueError('The complete original angular grid is required')
        self.ta=self.t[ring];self.count=len(u)
        first=max(0,ring-2);last=np.searchsorted(self.t,.21)+2
        self.grid=self.t[first:last];X,T,U,A,M,C=archive['jets'][first:last].transpose(1,0,2,3)
        def derivative(v):return (np.roll(v,-1,axis=1)-np.roll(v,1,axis=1))/(2*self.du)
        Au=derivative(A);Auu=(np.roll(A,-1,axis=1)-2*A+np.roll(A,1,axis=1))/self.du**2
        self.table=np.stack([np.stack(s,axis=2) for s in ((X,U,C),(T,M,derivative(M)),(A,Au,Auu))],axis=2)
        self.pilot=np.linspace(0,PER,4097)
        W=self.raw(np.full_like(self.pilot,.120),self.pilot)
        H,phi,J=horizontal(W);self.pilot_phi=np.unwrap(phi)
        if np.min(np.diff(self.pilot_phi))<=0:raise ValueError('The initial horizontal normal-angle chart folds')
    def raw(self,s,u):
        s=np.asarray(s);u=np.asarray(u)%PER
        if min((s-self.grid[0]).min(),(self.grid[-1]-s).min()) < -1e-10:raise ValueError('Native evaluation outside saved cells')
        i=np.clip(np.searchsorted(self.grid,s,side='right')-1,0,len(self.grid)-2)
        j=np.floor(u/self.du).astype(int)%self.count;t=s-self.grid[i];v=u/self.du-np.floor(u/self.du)
        ds=self.grid[i+1]-self.grid[i];powers=np.arange(3)
        radial=[HERMITE(t/ds,k)*np.tile(ds[:,None]**powers,2)/ds[:,None]**k for k in range(3)]
        angular=[HERMITE(v,k)*np.tile(self.du**powers,2)/self.du**k for k in range(3)]
        paired=[]
        for e in (0,1):
            b=np.concatenate([self.table[i+e,j],self.table[i+e,(j+1)%self.count]],axis=2)
            paired.append([np.einsum('nk,nrkc->nrc',bq,b) for bq in angular])
        return np.stack([np.einsum('nr,nrc->nc',radial[rs],np.concatenate((paired[0][us],paired[1][us]),axis=1)) for rs,us in ORDERS])
    def section(self,z,phi):
        z=np.broadcast_to(z,np.shape(phi));angle=self.pilot_phi[0]+(phi-self.pilot_phi[0])%PER
        u=np.interp(angle,self.pilot_phi,self.pilot);s=np.clip(z-.01,self.grid[0],self.grid[-1])
        for _ in range(22):
            W=self.raw(s,u);B,p,(zs,zu,ps,pu,J)=horizontal(W)
            dz=W[0,:,2]-z;dp=np.angle(np.exp(1j*(p-phi)))
            if max(np.max(abs(dz)),np.max(abs(dp)))<4e-11:return B
            s=np.clip(s-np.clip((pu*dz-zu*dp)/J,-.018,.018),self.grid[0],self.grid[-1])
            u-=np.clip((zs*dp-ps*dz)/J,-.18,.18)
        raise ValueError(f'Wide paired root failed: dz={np.max(abs(dz))} dp={np.max(abs(dp))}')

def jet_comp(f,s):
    p=s.a
    return np.stack((f[0],f[1]*p[1,:,None],f[2],f[3]*p[1,:,None]**2+f[1]*p[3,:,None],
                     f[4]*p[1,:,None],f[5]))
def bearing(W,ref):
    A=W[...,0]+1j*W[...,1];z=A/A[0];p=np.angle(A[0]*np.exp(-1j*ref))+ref
    return g.Jet(p,z[1].imag,z[2].imag,(z[3]-z[1]**2).imag,(z[4]-z[1]*z[2]).imag,(z[5]-z[2]**2).imag)
def stopped_jet(x,width):
    v,d,dd=stopped(x.a[0],width)
    return g.Jet(v,d*x.a[1],d*x.a[2],d*x.a[3]+dd*x.a[1]**2,d*x.a[4]+dd*x.a[1]*x.a[2],d*x.a[5]+dd*x.a[2]**2)
def pull(f,fz,fp,fzz,fzp,fpp,z,p):
    a,b=z.a,p.a
    def d(i,j,k):return fz*a[k]+fp*b[k]+fzz*a[i]*a[j]+fzp*(a[i]*b[j]+a[j]*b[i])+fpp*b[i]*b[j]
    return g.Jet(f,fz*a[1]+fp*b[1],fz*a[2]+fp*b[2],d(1,1,3),d(1,2,4),d(2,2,5))

class Body:
    def __init__(self,wide,t,L):
        self.wide,self.t,self.L=wide,t,L;self.beta=t*np.pi/2
        self.h=.69+.31*previous.parent.smooth(t);self.H=1.30;self.S=1.10;self.q=.83
        self.cap=previous.Cap(t,1);self.cap.h=self.h
        self.cap.cp=previous.donor.source.Cap([self.S,self.H,self.q,self.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],previous.donor.Identity(),0.,0.,0.)
        self.sp=Spindle(self.S,self.h,self.H,self.q)
        self.lo=.120
        self.hi=self.H-self.S*self.h*(1-np.cos(self.q/self.h+.008))
    def chart(self,x,u):
        x=g.Jet(x,1.,0.);l=stopped_jet(x,.004);r=1-stopped_jet(1-x,.0016);w=(x-l)/(r-l)
        s=self.wide.ta+self.L*l
        A=jet_comp(self.wide.raw(s.a[0],u+self.beta),s)
        d=self.L*(1-r)
        B=previous.Cap.rot(jet_comp(previous.donor.cap_field(self.cap.cp,d.a[0],u+self.cap.phase),d))
        Z=(1-w)*g.Jet.array(A[...,2])+w*g.Jet.array(B[...,2])
        p=(1-w)*bearing(A,u+self.beta)+w*bearing(B,u+self.beta)
        return Z,p
    def supports(self,z,p):
        z=np.asarray(z);p=np.asarray(p);B=np.empty((6,len(z)))
        lo=z<=self.lo;hi=z>=self.hi;mid=~(lo|hi)
        if lo.any():B[:,lo]=self.wide.section(z[lo],p[lo])
        if hi.any():B[:,hi]=self.sp.section(z[hi],p[hi])
        if mid.any():
            y=z[mid];u=p[mid]
            dl,lp,lpp=stopped(y-self.lo,.016);dr,rp,rpp=stopped(self.hi-y,.010)
            l=self.lo+dl;r=self.hi-dr;rpp=-rpp
            w=(y-l)/(r-l);wp=(1-lp-w*(rp-lp))/(r-l);wpp=(-lpp-w*(rpp-lpp)-2*wp*(rp-lp))/(r-l)
            A=self.wide.section(l,u);C=self.sp.section(r,u)
            V=(1-w)*A+w*C
            V[1]=(1-w)*A[1]*lp+w*C[1]*rp+wp*(C[0]-A[0])
            V[2]=(1-w)*(A[2]*lp**2+A[1]*lpp)+w*(C[2]*rp**2+C[1]*rpp)+2*wp*(C[1]*rp-A[1]*lp)+wpp*(C[0]-A[0])
            V[4]=(1-w)*A[4]*lp+w*C[4]*rp+wp*(C[3]-A[3])
            B[:,mid]=V
        if min(B[0].min(),B[5].min())<=0:raise ValueError('Nonpositive actual support or horizontal radius')
        return B
    def field(self,x,u):
        sh=x.shape;xx=x.ravel();uu=u.ravel();z,p=self.chart(xx,uu)
        det=z.a[1]*p.a[2]-z.a[2]*p.a[1]
        if det.min()<=0:raise ValueError(f'Material to physical height/bearing orientation failed: {det.min()}')
        # Every strictly convex positive section has bearing phi=alpha+atan(h_alpha/h).
        # Monotonicity gives a common bracket around each original material bearing.
        beta=p.a[0];lo=beta-np.pi/2;hi=beta+np.pi/2;alpha=beta.copy()
        for iteration in range(66):
            h,hz,hzz,k,b,rho=self.supports(z.a[0],alpha);rr=h*h+k*k
            gap=alpha-beta+np.arctan2(k,h)
            if abs(gap).max()<8e-11:break
            a=gap<0;lo=np.where(a,alpha,lo);hi=np.where(a,hi,alpha)
            nxt=alpha-gap*rr/(h*rho)
            settled=abs(gap)<5e-11
            margin=.12*(hi-lo)
            central=(nxt>lo+margin)&(nxt<hi-margin)&(iteration<16)
            alpha=np.where(settled,alpha,np.where(central,nxt,(lo+hi)/2))
        else:raise ArithmeticError(f'Positive bearing inverse residual {np.max(abs(gap))}')
        v=b/h-hz*k/h**2;w=-rr/h**2;c=h/rho
        f=pull(.5*np.log(rr),hz/h,k/h,hzz/h-hz**2/h**2-c*v*v,-c*v*w,rr/h**2-c*w*w,z,p).exp()
        X=np.stack(((f*p.cos()).a,(f*p.sin()).a,z.a),axis=-1)
        return X.reshape((6,)+sh+(3,)),dict(minimum_material_jacobian=float(det.min()),minimum_radius=float(rho.min()),minimum_support=float(h.min()),bearing_residual=float(abs(gap).max()))
