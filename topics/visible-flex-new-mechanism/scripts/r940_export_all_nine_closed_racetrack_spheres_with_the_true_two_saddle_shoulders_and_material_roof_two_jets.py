"""Reconstruct the whole racetrack spheres including their material jets through the rounded core roof."""
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
from scipy.fft import rfft, irfft
from scipy.integrate import solve_ivp
from scipy.spatial.distance import cdist

cfg=json.loads(Path(sys.argv[1]).read_text())
bank=Path(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('geometry',cfg['geometry_source'])
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
geom=json.loads(Path(cfg['geometry_config']).read_text())
B=3.55; a=3.1; eps=1e-6
J=.5+.4/np.pi; axis=np.array([0.,1.,0.]); sig=np.array([1.,-1.,1.])
native_z=base.centerline(np.array([.5]),geom)[0][0,1]
gauge=np.array([0.,0.,native_z])
Psol=solve_ivp(lambda v,y:[y[1],(.055*v)**2*y[0]],(0,J+1e-6),[1.,0.],method='DOP853',
               dense_output=True,rtol=2.3e-14,atol=2e-16).sol

class Jet:
    """Values, (s,psi), and (ss,s psi,psi psi) partials, evaluated without differencing."""
    def __init__(self,v,s=0.,p=0.,ss=0.,sp=0.,pp=0.):
        self.c=(np.asarray(v),np.asarray(s),np.asarray(p),np.asarray(ss),np.asarray(sp),np.asarray(pp))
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
def upper_az(t,s):
    _,_,_,_,w,_,P=base.meridian(np.zeros(1),t,geom)
    p,nn,_,_,_,_,_=base.meridian(s+t*P/4,t,geom)
    e=.03+.025*t; pe=p-w*nn
    th=np.unwrap(np.arctan2(pe[:,1]/e,pe[:,0]/a))
    ell=np.hypot(a*np.sin(th),e*np.cos(th))
    speed=ell+w*a*e/(ell*ell)
    d_speed=(a*a-e*e)*np.sin(th)*np.cos(th)/ell*(1-2*w*a*e/ell**3)
    return Jet(th,1/speed,0.,-d_speed/speed**3),Jet(2*np.pi*s/P+t*np.pi/2,2*np.pi/P),w,e
def cap(t,s,psi_values):
    theta,theta_pole,w,e=upper_az(t,s)
    psi=Jet(psi_values,0.,1.)
    blend=smoothstep((psi-1.05)/.30)
    theta=theta+(theta_pole-theta)*blend
    cp,sp=psi.cos(),psi.sin()
    x=a*theta.cos()*cp; z=e*theta.sin()*cp
    start=np.arctan(np.sqrt(.995)); stop=np.arctan(np.sqrt(.998))
    u=(psi-start)/(stop-start)
    mix=smoothstep(u)
    cap_y=((B*sp)**2-x**2)**.5
    y=(1-mix)*(1.70+.003*u)*cp+mix*cap_y
    f=cp**2
    # On all of the sharp rounded region this clock enforces f_C=sin(psi)^2 identically.
    g=select(psi.v>=stop,sp**2,(x**2+y**2)/(B*B))
    zz=(f-g)/(f+g)
    h,hp=mollified_abs(zz)
    rr=((f+g)*(1+h)/2)**-.5
    fa=(1+h+(1-zz)*hp)/2;fb=(1+h-(1+zz)*hp)/2
    G=[fa*x/a**2+fb*x/B**2,fb*y/B**2,fa*z/e**2]
    inv=(sum(v**2 for v in G))**-.5
    normal=[q*inv for q in G]
    pos=[u*rr+w*n for u,n in zip([x,y,z],normal)]
    W=np.stack([np.stack(np.broadcast_arrays(*[q.c[k] for q in pos]),axis=-1) for k in range(6)],axis=-2)
    N=np.stack(np.broadcast_arrays(*[q.v for q in normal]),axis=-1)
    return W,N

def angles_grid(t,s):
    # The common polar clock fixes both ends of the very narrow curvature transition.
    p0=np.arctan(np.sqrt(.995)); e1=.5*np.arccos(eps);e2=.5*np.arccos(-eps)
    q=np.r_[np.linspace(p0,e1,17)[1:],np.linspace(e1,e2,49)[1:],np.linspace(e2,np.pi/2,65)[1:-1]]
    return np.broadcast_to(q[:,None],(len(q),len(s))).copy()
def six(y,v):
    P,Pv=Psol(v);d=.055*v;k,m=y[:,:2].T
    X,E,V,N=np.split(y[:,2:],4,axis=1)
    n=(m*m-d*d)/k
    return np.stack([X,P*E,V,P**2*k[:,None]*N-P*Pv*V,Pv*E+P*m[:,None]*N,n[:,None]*N],axis=1)
def step_between(y,j,end,delta,mode):
    n=len(y)
    def rhs(v,z):
        k,m=z[:,:2].T; X,E,V,N=np.split(z[:,2:],4,axis=1)
        P,Pv=Psol(v);nv=(m*m-(.055*v)**2)/k
        du=irfft(rfft(np.column_stack([m,nv]),axis=0)*mode[:,None],n=n,axis=0)
        return np.column_stack([du[:,0]/P+Pv/P*(nv-k),du[:,1]/P-2*Pv/P*m,V,
                                m[:,None]*N,nv[:,None]*N,-m[:,None]*E-nv[:,None]*V])
    steps=max(1,int(np.ceil((end-j)/delta)));h=(end-j)/steps
    for i in range(steps):
        v=j+i*h; A=rhs(v,y); C=rhs(v+h/2,y+h*A/2);D=rhs(v+h/2,y+h*C/2);E=rhs(v+h,y+h*D)
        y=y+h*(A+2*C+2*D+E)/6
    return y

def moving_walls(i,t):
    raw=np.load(bank/f'genuine-two-full-meridional-shoulders-at-phase-{i}.npz')
    s=raw['s'];n=len(s);P=s[-1]+s[1];mode=1j*np.arange(n//2+1)*2*np.pi/P;mode[-1]=0
    selected=np.arange(0,n,n//cfg['drawing_n'])
    def port(w):
        x=w[selected]*sig
        x[:,0]-=gauge
        return x
    levels=raw['depth']
    W={round(v,12):port(w) for v,w in zip(levels,raw['right_six'])}
    # The old half-unit integration is never repeated. Only the two formerly absent ranges of stations are integrated.
    yz=raw['state'].copy();prev=.5; zs=np.linspace(0,.5,25)[1:]
    for z in zs:
        j=.5+.4/np.pi*np.sin(np.pi*z)
        yz=step_between(yz,prev,j,.00025,mode);prev=j;W[round(j,12)]=port(six(yz,j))
    init=raw['right_six'][0];N=-raw['right_outward'][0]
    k=(N*init[:,3]).sum(axis=1); yz=np.column_stack([k,0*k,init[:,0],init[:,1],init[:,2],N]);prev=0.
    tail=np.linspace(0,1,9)
    for z in tail[-2:0:-1]:
        j=.05*(1-z)**3*(1+z);yz=step_between(yz,prev,j,.00025,mode);prev=j
        W[round(j,12)]=port(six(yz,j))
    entries=[]
    for y in np.linspace(0,.25,5):
        V=W[0.].copy();V[:,0]+=(y-.25)*axis;entries.append((y,V))
    def put(v,j,p,pp):
        Q=W[round(j,12)].copy();baseV=Q[:,2].copy()
        Q[:,0]+=(v-j)*axis;Q[:,2]=p*baseV+(1-p)*axis;Q[:,4]*=p;Q[:,5]=p*p*Q[:,5]+pp*(baseV-axis)
        entries.append((.25+v,Q))
    for j in levels[1:]:put(j,j,1,0)
    for z in np.linspace(0,1,49)[1:]:
        j=.5+.4/np.pi*np.sin(np.pi*z);put(.5+.4*z,j,np.cos(np.pi*z),-np.pi/.4*np.sin(np.pi*z))
    for j in levels[-2:0:-1]:put(1.40-j,j,-1,0)
    for z in tail[1:]:put(1.35+.10*z,.05*(1-z)**3*(1+z),-(1-z)**2*(1+2*z),60*z*(1-z))
    return s[selected],np.array([u for u,_ in entries]),np.array([a for _,a in entries])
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

records=[];basis=None;q0=None;wall0=None
for i,t in enumerate(np.linspace(0,1,9)):
    s,y,Z=moving_walls(i,t); g,N,k=forms(Z)
    p=angles_grid(t,s)
    if q0 is None:q0=p.copy()
    U,Nu=cap(t,s,p);gu,Nu_,ku=forms(U)
    fixed,Nf=cap(t,s,q0);gf,_,_=forms(fixed)
    if basis is None:basis=gf;wall0=g
    if i==0:
        assert np.max(abs(np.linalg.norm(np.cross(U[...,2,:],U[...,1,:]),axis=-1))/np.sqrt(np.linalg.det(gu))-1)<1e-6
    # Keep the true cap outward from the allowed convex core.
    W=np.concatenate([Z,U]);Ns=np.concatenate([N,Nu])
    ws=np.concatenate([W[:0:-1]*np.array([1.,-1.,1.]),W])
    ns=np.concatenate([Ns[:0:-1]*np.array([1.,-1.,1.]),Ns]);m,n=ws.shape[:2]
    pole=B+upper_az(t,s)[2]
    X=np.concatenate([ws[:,:,0].reshape(-1,3),[[0,-pole,0],[0,pole,0]]])
    F=sphere_tri(m,n)
    pts=X[:-2].reshape(m,n,3)[::7,::6].reshape(-1,3);norm=ns[::7,::6].reshape(-1,3)
    normgap=(cdist(pts+.925*norm,pts-.925*norm)-1.85).min()
    hard=y<=.75+1e-10
    h=rel(g,wall0);d=rel(gf,basis)
    item=dict(t=t,n_vertices=len(X),n_faces=len(F),euler=len(X)-len(F)//2,whole_sample_support_min=(X[:-2]*ns.reshape(-1,3)).sum(axis=1).min(),
              wall_curvature=np.abs(k).max(),roof_curvature=np.abs(ku).max(),extrinsic_signed_ball_gap=normgap,
              hard_gram=h[hard].max(),full_return_gram=h.max(),full_registered_roof_gram=d.max(),min_sampled_cap_orientation=(Nu_*Nu).sum(axis=-1).min())
    print('covered closed sphere',item,flush=True);records.append(item)
    np.savez_compressed(out/f'whole-racetrack-closed-sphere-{i}.npz',s=s,upper_wall_y=y,upper_wall_six=Z,upper_wall_normal=N,
        drawing_cap_psi=p,drawing_cap_six=U,drawing_cap_out=Nu,fixed_material_cap_psi=q0,fixed_material_cap_six=fixed,
        whole_vertices=X,whole_faces=F,wall_curvature=k,cap_curvature=ku,wall_gram=g,cap_fixed_gram=gf,
        wall_relative=h,cap_relative=d,phase=t)
(out/'all-nine-complete-spheres.json').write_text(json.dumps(records,indent=2))
