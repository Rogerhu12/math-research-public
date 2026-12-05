"""Exact paired evaluation of a saved tensor-product shoulder and its constant-height support."""
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import ellipeinc
import r939_develop_the_analytic_support_waist_and_bending_spherical_caps_and_read_all_original_material_derivatives_on_the_entire_shoulder as native

PER=2*np.pi
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
HERMITE=BPoly.from_derivatives([0.,1.],np.eye(6).reshape(2,3,6))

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

class NativeShoulder:
    def __init__(self,data):
        self.grid=np.r_[data['u'],data['u'][0]+PER]
        self.rad=data['s']
        self.first=max(0,np.searchsorted(self.rad,.37)-2)
        self.polys=np.stack([native.CubicPrimitive(data['u'],f,m).poly.c for f,m in zip(data['source'][self.first:],data['means'][self.first:])])
        u=np.linspace(0,PER,4097)
        H,angle,_=horizontal(self.raw(np.full_like(u,.45),u))
        self.angular=np.unwrap(angle);self.labels=u
        if np.min(np.diff(self.angular))<=0:raise ValueError('Non-monotone shoulder pilot')

    def raw(self,s,u):
        s=np.asarray(s);u=self.grid[0]+(np.asarray(u)-self.grid[0])%PER
        if s.min()<self.rad[self.first]-1e-12 or s.max()>self.rad[-1]+1e-12:raise ValueError('Shoulder query leaves the saved radial cells')
        i=np.clip(np.searchsorted(self.rad,s,side='right')-1,self.first,len(self.rad)-2)
        j=np.clip(np.searchsorted(self.grid,u,side='right')-1,0,len(self.grid)-2)
        ds=self.rad[i+1]-self.rad[i];t=(s-self.rad[i])/ds;w=u-self.grid[j]
        vals=[]
        # The angular double primitive is linear in every radial endpoint jet.
        # Its fifth-order polynomials and radial Hermite interpolation therefore commute exactly.
        for end in (0,1):
            c=self.polys[i+end-self.first,:,j,:,:]
            val=c[:,0];du=np.zeros_like(val);duu=np.zeros_like(val);dx=w[:,None,None]
            for a in range(1,c.shape[1]):
                duu=dx*duu+2*du;du=dx*du+val;val=dx*val+c[:,a]
            vals.append(np.stack((val,du,duu),axis=1))
        vals=np.concatenate(vals,axis=2)
        scale=np.column_stack((1+0*ds,ds,ds**2,1+0*ds,ds,ds**2))
        H=[HERMITE(t,l)*scale/ds[:,None]**l for l in range(3)]
        return np.stack([np.einsum('nj,njc->nc',H[l],vals[:,k]) for l,k in ORDERS])

    def section(self,z,phi):
        phi=np.asarray(phi);z=np.broadcast_to(z,phi.shape)
        a=self.angular[0]+(phi-self.angular[0])%PER
        u=np.interp(a,self.angular,self.labels);s=np.clip(z+.003,self.rad[self.first],self.rad[-1])
        for _ in range(24):
            W=self.raw(s,u);H,az,(zs,zu,ps,pu,J)=horizontal(W)
            dz=W[0,:,2]-z;da=np.angle(np.exp(1j*(az-phi)))
            if max(abs(dz).max(),abs(da).max())<1e-12:return H
            s=np.clip(s-np.clip((pu*dz-zu*da)/J,-.035,.035),self.rad[self.first],self.rad[-1])
            u-=np.clip((zs*da-ps*dz)/J,-.18,.18)
        raise ArithmeticError(f'Native height/normal inverse residual {np.max(abs(dz))}, {np.max(abs(da))}')

class Spindle:
    def __init__(self,S,h,H,alpha):
        self.S,self.h,self.H,self.alpha=S,h,H,alpha
        self.b=S*h
        self.cut=H-self.b*(1-np.cos(alpha/h+.005))

    def intrinsic(self,s,u):
        return native.graphs.cap_six(self.S,self.h,self.H,self.alpha-s/self.S,u)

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

class Sections:
    def __init__(self,data,tau):
        self.left=NativeShoulder(data);b,h,q,_=data['cap']
        # These saved caps share S and the original intrinsic cut alpha.
        self.S=b/h;self.alpha=q*h
        h=.445+.525*tau;H=1.50+.15*smooth((h-.80)/.17)
        self.right=Spindle(self.S,h,H,self.alpha)
        self.lo=.445;self.hi=self.right.cut;self.tau=tau

    def base(self,z,angle):
        z=np.asarray(z);a=np.asarray(angle);B=np.empty((6,len(z)))
        left=z<=self.lo;right=z>=self.hi;middle=~(left|right)
        for mask,obj in ((left,self.left),(right,self.right)):
            if np.any(mask):B[:,mask]=obj.section(z[mask],a[mask])
        if np.any(middle):
            t=z[middle];u=a[middle]
            yl,lp,lpp=stopped(t-self.lo,.008)
            yr,rp,rpp=stopped(self.hi-t,.014)
            l=self.lo+yl;r=self.hi-yr;rpp=-rpp
            w=(t-l)/(r-l);wp=(1-lp-w*(rp-lp))/(r-l)
            wpp=(-lpp-w*(rpp-lpp)-2*wp*(rp-lp))/(r-l)
            A=self.left.section(l,u);C=self.right.section(r,u)
            V=(1-w)*A+w*C
            V[1]=(1-w)*A[1]*lp+w*C[1]*rp+wp*(C[0]-A[0])
            V[2]=(1-w)*(A[2]*lp**2+A[1]*lpp)+w*(C[2]*rp**2+C[1]*rpp)+2*wp*(C[1]*rp-A[1]*lp)+wpp*(C[0]-A[0])
            V[4]=(1-w)*A[4]*lp+w*C[4]*rp+wp*(C[3]-A[3])
            B[:,middle]=V
        return B

    def chart(self,x,u):
        # Interior maps agree with the originally registered shoulder and spherical disk on open collars.
        L=1.18  # Same original radial arclength scale on both hard collars at every time.
        dl,lp,_=stopped(x,.014);dr,rp,_=stopped(1-x,.014)
        l=dl;r=1-dr
        w=(x-l)/(r-l);wp=(1-lp-w*(rp-lp))/(r-l)
        A=self.left.raw(.418+L*l,u);C=self.right.intrinsic(-L*(1-r),u)
        _,a,ja=horizontal(A);_,c,jc=horizontal(C)
        # Both horizontal angles have continuous degree-one lifts relative to the same true angular label.
        a=u+np.angle(np.exp(1j*(a-u)));c=u+np.angle(np.exp(1j*(c-u)))
        def blend(a,b,ax,bx,au,bu):
            return (1-w)*a+w*b,(1-w)*ax*lp+w*bx*rp+wp*(b-a),(1-w)*au+w*bu
        return np.array([blend(A[0,:,2],C[0,:,2],L*ja[0],L*jc[0],ja[1],jc[1]),
                         blend(a,c,L*ja[2],L*jc[2],ja[3],jc[3])])

def geometry(B,z,u):
    h,hz,hzz,hp,hzp,rho=B
    n=np.column_stack((np.cos(u),np.sin(u),0*u));e=np.column_stack((-n[:,1],n[:,0],0*u))
    X=h[:,None]*n+hp[:,None]*e;X[:,2]=z
    T=hz[:,None]*n+hzp[:,None]*e;T[:,2]=1.
    U=rho[:,None]*e;den=np.hypot(1,hz)
    N=n/den[:,None];N[:,2]=-hz/den
    frame=np.stack((T,U),axis=1);I=frame@frame.transpose(0,2,1)
    II=np.zeros_like(I);II[:,0,0]=-hzz/den;II[:,1,1]=rho/den
    Linv=np.linalg.inv(np.linalg.cholesky(I))
    K=np.linalg.eigvalsh(Linv@II@Linv.transpose(0,2,1))
    return X,N,frame,I,II,K
