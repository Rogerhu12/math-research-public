"""Complete static sphere for the wide moving circular seat, with unambiguous material coordinates."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.fft import rfft,irfft
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.special import expit
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
B=3.55;w=.98;l=6.20;d=.12;klo=1/300;eps=1e-6
roundlen=np.pi-l*klo-d*(1+klo)
H=roundlen+l+2*d;P=2*H;qq=H/2;sp0=roundlen/2
W=.12;turn=.16;ta=.025;vmax=W+turn+W+ta;Y0=1.10+vmax;J=W+turn/np.pi
axis=np.array([0.,1.,0.]);n_s=cfg['angular_resolution'];draw=cfg['export_angles'];sel=np.arange(0,n_s,n_s//draw)
def curvature(u):
    x=np.clip((np.asarray(u)-sp0)/d,1e-9,1-1e-9)
    f=expit(1/(1-x)-1/x)
    g=f*(1-f)*(1/(1-x)**2+1/x**2)/d
    return 1-(1-klo)*f,-(1-klo)*g
def quarter_ode(u,x):
    k,_=curvature(u)
    return [float(k),-np.sin(x[0]),np.cos(x[0])]
sol=solve_ivp(quarter_ode,(0,qq),[0,0,0],dense_output=True,method='DOP853',
              rtol=2.3e-14,atol=2e-16,max_step=.012).sol
alpha,negA,b=sol(qq);A=-negA
def profile(s):
    period=np.mod(s,P);which=np.floor(period/qq).astype(int)%4;u=period-which*qq
    u=np.where(which%2,qq-u,u);th,xx,zz=sol(u);k,ku=curvature(u)
    sx=np.where((which==0)|(which==3),1.,-1.);sz=np.where(which<2,1.,-1.)
    n=np.stack([sx*np.cos(th),sz*np.sin(th)],axis=-1)
    tangent=np.stack([-n[:,1],n[:,0]],axis=-1)
    curve=np.stack([sx*(A+xx),sz*zz],axis=-1)
    return curve,n,tangent,k,np.where(which%2,-ku,ku)
def world(x,z):return np.stack([x,0*x,z],axis=-1)
Psol=solve_ivp(lambda v,z:[z[1],(.18*v)**2*z[0]],(0,J+.000001),[1.,0.],method='DOP853',
               rtol=2.3e-14,atol=1e-16,dense_output=True).sol
def start_state(s):
    X,N,T,k,kp=profile(s)
    return np.column_stack([k,0*k,world(X[:,0],X[:,1])+1.10*axis,world(T[:,0],T[:,1]),
                            np.broadcast_to(axis,(len(s),3)),-world(N[:,0],N[:,1])])
def solve_extension(s):
    n=len(s);mode=1j*np.arange(n//2+1)*2*np.pi/P;mode[-1]=0.
    def rhs(v,Y):
        k,m=Y[:,:2].T;X,E,V,N=np.split(Y[:,2:],4,axis=1);p,pv=Psol(v)
        nn=(m*m-(.18*v)**2)/k
        ds=irfft(rfft(np.column_stack([m,nn]),axis=0)*mode[:,None],n=n,axis=0)
        return np.column_stack([ds[:,0]/p+pv/p*(nn-k),ds[:,1]/p-2*pv/p*m,V,m[:,None]*N,nn[:,None]*N,
                                -m[:,None]*E-nn[:,None]*V])
    def extract(v,Y):
        k,m=Y[:,:2].T;X,E,V,N=np.split(Y[:,2:],4,axis=1);p,pv=Psol(v);nn=(m*m-(.18*v)**2)/k
        return np.stack([X,p*E,V,p*p*k[:,None]*N-p*pv*V,pv*E+p*m[:,None]*N,nn[:,None]*N],axis=1)
    phases=np.linspace(0,1,25);tails=np.linspace(0,1,9)
    forward=np.linspace(0,W,17)
    down=np.linspace(W,ta,13)
    req=list(forward)+[W+turn/np.pi*np.sin(np.pi*z) for z in phases]+list(down)+[ta*(1-z)**3*(1+z) for z in tails]
    knots=np.unique(np.round(req,14));Y=start_state(s);values={};v0=0
    for v in knots:
        steps=int(np.ceil((v-v0)/.00022))
        if steps:
            h=(v-v0)/steps
            for j in range(steps):
                x=v0+j*h;v1=rhs(x,Y);v2=rhs(x+h/2,Y+h*v1/2);v3=rhs(x+h/2,Y+h*v2/2);v4=rhs(x+h,Y+h*v3)
                Y+=h*(v1+2*v2+2*v3+v4)/6
        if Y[:,0].min()<=0 or not np.isfinite(Y).all():raise ValueError('nonpositive physical shoulder curvature')
        values[round(v,14)]=extract(v,Y)[sel];v0=v
    entries=[];Q=values[0.]
    for y in np.linspace(0,1.1,19):
        a=Q.copy();a[:,0]+=(y-1.10)*axis;entries.append((y,a))
    def put(v,j,jp,jpp):
        a=values[round(j,14)].copy();vv=a[:,2].copy()
        a[:,0]+=(v-j)*axis;a[:,2]=jp*vv+(1-jp)*axis;a[:,4]*=jp;a[:,5]=jp*jp*a[:,5]+jpp*(vv-axis)
        entries.append((1.10+v,a))
    for j in forward[1:]:put(j,j,1,0)
    for z in phases[1:]:
        j=W+turn/np.pi*np.sin(np.pi*z)
        put(W+turn*z,j,np.cos(np.pi*z),-np.pi/turn*np.sin(np.pi*z))
    for j in down[1:]:put(W+turn+W-j,j,-1,0)
    for z in tails[1:]:
        j=ta*(1-z)**3*(1+z);put(W+turn+W-ta+2*ta*z,j,-(1-z)**2*(1+2*z),6*z*(1-z)/(2*ta))
    return np.array([x[0] for x in entries]),np.array([x[1] for x in entries])
class Jet:
    """Values, (s,psi), and (ss,s psi,psi psi) partials, evaluated without differencing."""
    def __init__(self,v,s=0.,p=0.,ss=0.,sp=0.,pp=0.):
        self.c=tuple(np.asarray(value,dtype=float) for value in (v,s,p,ss,sp,pp))
    @property
    def v(self): return self.c[0]
    def __neg__(self): return Jet(*(-x for x in self.c))
    def __add__(self,y):return Jet(*(a+b for a,b in zip(self.c,asjet(y).c)))
    __radd__=__add__
    def __sub__(self,y):return self+-asjet(y)
    def __rsub__(self,y):return asjet(y)+-self
    def __mul__(self,y):
        v,s,p,ss,sp,pp=self.c;w,t,q,tt,tq,qq=asjet(y).c
        return Jet(v*w,s*w+v*t,p*w+v*q,ss*w+2*s*t+v*tt,sp*w+s*q+p*t+v*tq,pp*w+2*p*q+v*qq)
    __rmul__=__mul__
    def unary(self,f,d,dd):
        v,s,p,ss,sp,pp=self.c
        return Jet(f,d*s,d*p,d*ss+dd*s*s,d*sp+dd*s*p,d*pp+dd*p*p)
    def __pow__(self,n):
        if n==0:return Jet(np.ones_like(self.v))
        if n==1:return self
        return self.unary(self.v**n,n*self.v**(n-1),n*(n-1)*self.v**(n-2))
    def __truediv__(self,y):return self*asjet(y)**-1
    def __rtruediv__(self,y):return asjet(y)*self**-1
    def cos(self):return self.unary(np.cos(self.v),-np.sin(self.v),-np.cos(self.v))
    def sin(self):return self.unary(np.sin(self.v),np.cos(self.v),-np.sin(self.v))
def asjet(x):return x if isinstance(x,Jet) else Jet(x)
def select(cond,x,y):return Jet(*(np.where(cond,u,v) for u,v in zip(asjet(x).c,asjet(y).c)))
def smoothstep(x):
    t=select(x.v<0,0,select(x.v>1,1,x))
    return t**3*(10-15*t+6*t**2)
def mollified_abs(z):
    inside=np.abs(z.v)<=eps
    w=select(inside,z/eps,0.); coeff=315/128
    h1=coeff*(w-4*w**3/3+6*w**5/5-4*w**7/7+w**9/9)
    prim=lambda t:coeff*(t**2/2-t**4/3+t**6/5-t**8/14+t**10/90)
    h=eps*(1-prim(1)+prim(w))
    return select(inside,h,select(z.v<0,-z,z)),select(inside,h1,select(z.v<0,-1.,1.))

def cap(s,psi_values):
    G,N,T,k,kp=profile(s);C=G-w*N;Cs=(1-w*k[:,None])*T
    Css=-w*kp[:,None]*T-(1-w*k[:,None])*k[:,None]*N
    Ns=k[:,None]*T;Nss=kp[:,None]*T-k[:,None]**2*N
    X,Z=[Jet(C[:,i],Cs[:,i],0.,Css[:,i]) for i in range(2)]
    nx,nz=[Jet(N[:,i],Ns[:,i],0.,Nss[:,i]) for i in range(2)]
    psi=Jet(psi_values,0.,1.);cp,sp=psi.cos(),psi.sin()
    ax=2.7;az=.015
    rad=((X/ax)**2+(Z/az)**2)**.5
    bx=X/ax/rad;bz=Z/az/rad
    # Near the pole first contract radial magnitudes at fixed elliptical angle, then redistribute angle.
    shrink=smoothstep((psi-1.0)/.14)
    modified=(1-shrink)*rad+shrink
    bx1=C[:,0]/ax;bz1=C[:,1]/az;bxs=Cs[:,0]/ax;bzs=Cs[:,1]/az
    bxss=Css[:,0]/ax;bzss=Css[:,1]/az;den=bx1*bx1+bz1*bz1
    ths=(bx1*bzs-bz1*bxs)/den
    th=Jet(np.unwrap(np.arctan2(bz1,bx1)),ths,0.,(bx1*bzss-bz1*bxss)/den-2*ths*(bx1*bxs+bz1*bzs)/den)
    angle=th+smoothstep((psi-1.16)/.20)*(Jet(2*np.pi*s/P,2*np.pi/P)-th)
    x=modified*ax*angle.cos()*cp;z=modified*az*angle.sin()*cp
    # The reduced meridian clock places the full rounding on fixed material parallels.
    p0=np.arctan(np.sqrt(.996)); p1=np.arctan(np.sqrt(.998))
    u=(psi-p0)/(p1-p0);mix=smoothstep(u)
    cap_y=((B*sp)**2-x**2)**.5
    y=(1-mix)*(Y0+.003*u)*cp+mix*cap_y
    fa=cp**2;fc=select(psi.v>=p1,sp**2,(x**2+y**2)/(B*B));ratio=(fa-fc)/(fa+fc)
    h,hp=mollified_abs(ratio);scale=((fa+fc)*(1+h)/2)**-.5
    wa=(1+h+(1-ratio)*hp)/2;wc=(1+h-(1+ratio)*hp)/2
    supp=X*nx+Z*nz
    v=[wa*cp*nx/supp+wc*x/(B*B),wc*y/(B*B),wa*cp*nz/supp]
    scale_n=sum(q*q for q in v)**-.5
    normal=[q*scale_n for q in v]
    pos=[q*scale+w*b for q,b in zip([x,y,z],normal)]
    W=np.stack([np.stack(np.broadcast_arrays(*[q.c[i] for q in pos]),axis=-1) for i in range(6)],axis=-2)
    N=np.stack(np.broadcast_arrays(*[q.v for q in normal]),axis=-1)
    return W,N
def normalize(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def forms(W):
    T=W[...,1:3,:];g=T@T.swapaxes(-1,-2);N=normalize(np.cross(T[...,1,:],T[...,0,:]))
    b=np.sum(W[...,3:6,:]*N[...,None,:],axis=-1);b=b[...,[0,1,1,2]].reshape(g.shape)
    L=np.linalg.inv(np.linalg.cholesky(g))
    curv=np.linalg.eigvalsh(L@b@L.swapaxes(-1,-2))
    return g,N,curv
def rel(g,ref):
    L=np.linalg.inv(np.linalg.cholesky(ref))
    q=L@g@L.swapaxes(-1,-2)-np.eye(2)
    return np.abs(np.linalg.eigvalsh(q)).max(axis=-1)
def sphere_tri(m,n):
    # Material rings run from lower to upper pole. Each has the same circumferential material order.
    k=np.arange(m*n).reshape(m,n);nxt=np.roll(k,-1,axis=1)
    f=np.concatenate([np.stack([k[:-1],k[1:],nxt[1:]],axis=-1).reshape(-1,3),
                      np.stack([k[:-1],nxt[1:],nxt[:-1]],axis=-1).reshape(-1,3),
                      np.stack([k[0],nxt[0],0*k[0]+m*n],axis=-1),
                      np.stack([k[-1],0*k[-1]+m*n+1,nxt[-1]],axis=-1)])
    return f


def save():
    s=np.arange(n_s)*P/n_s;y,Wfull=solve_extension(s);s=s[sel]
    p0=np.arctan(np.sqrt(.996));u1=.5*np.arccos(eps);u2=.5*np.arccos(-eps)
    levels=np.r_[np.linspace(p0,u1,24)[1:],np.linspace(u1,u2,49)[1:],np.linspace(u2,np.pi/2,81)[1:-1]]
    U,Nu=cap(s,levels[:,None]);g,N,k=forms(Wfull);gg,Nu_num,ku=forms(U)
    W=np.concatenate([Wfull,U]);norm=np.concatenate([N,Nu]);n=len(s);m=len(W)
    reflect=np.array([1.,-1.,1.]);full=np.concatenate([W[:0:-1]*reflect,W]);norm=np.concatenate([norm[:0:-1]*reflect,norm])
    V=np.concatenate([full[:,:,0].reshape(-1,3),[[0.,-B-w,0.],[0.,B+w,0.]]]);F=sphere_tri(2*m-1,n)
    # The reported two-jets on both halves use the locally outward axial chart; reverse v for global lower-to-upper rows.
    two=full.copy();two[:m-1,:,[2,4],:]*=-1
    frac=np.clip((y-(1.10+W0))/(vmax-W0),0,1)
    mask=frac**3*(10-15*frac+6*frac**2)
    masky=30*frac**2*(1-frac)**2/(vmax-W0)
    maskyy=60*frac*(1-frac)*(1-2*frac)/(vmax-W0)**2
    mx=np.column_stack([mask,masky,maskyy])
    mx=np.concatenate([mx,np.tile([1.,0.,0.],(len(levels),1))])
    mx=np.concatenate([mx[:0:-1]*np.array([1.,-1.,1.]),mx])
    hard=(np.r_[np.zeros(len(levels)),abs(y[::-1])<=1.10+W0+1e-10,abs(y[1:])<=1.10+W0+1e-10,np.zeros(len(levels))]).astype(bool)
    ss=np.around(s,10);station=(qq-1.95+0*s)
    seat=(s>=qq-1.95-1.10-1e-10)&(s<=qq-1.95+1.10+1e-10)
    arc=(s>=qq-l/2)&(s<=qq+l/2)
    centers=V[:-2].reshape(2*m-1,n,3)[mx[:,0]>.02].reshape(-1,3)
    retain=np.unique(np.floor(centers/.39).astype('int32'),axis=0,return_index=True)[1]
    centers=centers[retain]
    pp=np.einsum('ijk,ijk->ij',full[:,:,0],norm)
    print('true whole static carrier',len(V),len(F),'axis',A,b,'period',P,'support',pp.min(),
          'wall curvature',abs(k).max(),'roof curvature',abs(ku).max(),'seat',s[seat].min(),s[seat].max(),
          'centers',len(centers),'roof normal residual',np.max(np.linalg.norm(Nu-Nu_num,axis=-1)),flush=True)
    # Both pole samples also have ordinary regular Cartesian tangent charts.
    pole_six=np.zeros((2,6,3));pole_six[:,0,1]=[-B-w,B+w]
    pole_six[0,1]=[1,0,0];pole_six[0,2]=[0,0,1];pole_six[0,3]=[0,1/(B+w),0]
    pole_six[1,1]=[0,0,1];pole_six[1,2]=[1,0,0];pole_six[1,5]=[0,-1/(B+w),0]
    np.savez_compressed(out/'complete-static-high-sphere-for-a-rotational-metric-and-one-large-rigid-seat.npz',
        V=V,F=F,world_six_global_rows=two,world_normal=norm,material_s=s,upper_wall_y=y,high_cap_psi=levels,
        radial_material_mask_jets=mx,complete_hard_rows=hard,initial_true_seat_s_mask=seat,constant_circular_arc=arc,
        pole_six=pole_six,center_initial_s=qq-1.95,maximum_material_shift=3.90,period=P,real_source_chart_normals=Nu,wall_curvatures=k,
        high_cap_curvatures=ku,centerline_circular_radius=300.,bounded_soft_pu_centers=centers,pu_radius=.85,
        positive_seat_width=2.20,poles=np.array([[0,-B-w,0],[0,B+w,0]]))
    (out/'static-carrier-parameters.json').write_text(json.dumps(dict(A=A,b=b,period=P,rim_window=[qq-l/2,qq+l/2],
        material_seat=[qq-1.95-1.10,qq-1.95+1.10],angular_samples=n_s,axes=['x','y','z']),indent=2))
W0=W
save()
