"""True XYZ refinements of the fixed 48-phase metric on the finite packet strip.

All position corrections vanish to order two on the four patch edges. The
holding platform and the outer closed shell therefore stay exactly unchanged.
Reports are samples; continuous whole-surface certification is separate.
"""
import argparse, hashlib, importlib.util, json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location("packet_seed",HERE/"3f95_root_packet_seed.py")
seed=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(seed)
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
def dot(a,b):return np.einsum("...c,...c->...",a,b)
def time_basis(t,m):
    return np.stack([np.ones_like(t)]+[f(k*t) for k in range(1,m+1) for f in (np.cos,np.sin)],axis=1)
def knots(n,left,right,extra=()):
    inner=np.unique(np.round(np.r_[np.linspace(left,right,n+1),extra],15))
    inner=inner[(inner>left)&(inner<right)]
    return np.r_[np.full(6,left),inner,np.full(6,right)]
def spline(t,x):
    full=len(t)-6;b=BSpline(t,np.eye(full),5)
    return [b(x,nu=j)[:,3:-3] for j in range(3)]
def field_bound(c):
    return float(np.max(np.sum(np.linalg.norm(c,axis=-1),axis=-1)))

class Basis:
    def __init__(self,nx,ny,m):
        self.nx,self.ny,self.m=nx,ny,m
        self.tx=knots(nx,seed.FLAT,seed.END)
        self.ty=knots(ny,-3*seed.WIDTH,3*seed.WIDTH,seed.Y_KNOTS)
        self.shape=(len(self.tx)-12,len(self.ty)-12,2*m+1,3)
        self.mask=np.zeros((2*m+1,3));self.mask[0,:2]=1
        for k in range(1,m+1):
            self.mask[2*k-1:2*k+1,2 if k%2 else slice(0,2)]=1
    def load(self,path):
        if path is None:return np.zeros(self.shape)
        with np.load(path,allow_pickle=False) as z:
            if str(z["seed_sha"])!=sha(HERE/"3f95_root_packet_seed.py"):raise ValueError("physical seed identity differs")
            old=z["C"];tx=z["tx"];ty=z["ty"]
        whole=np.zeros((len(tx)-6,len(ty)-6,old.shape[2],3));whole[3:-3,3:-3]=old
        if not set(tx).issubset(set(self.tx)) or not set(ty).issubset(set(self.ty)):
            raise ValueError("refinement must contain all old knots exactly")
        obj=BSpline(tx,whole,5,axis=0)
        for v in sorted(set(self.tx)-set(tx)):obj=obj.insert_knot(v)
        whole=obj.c
        obj=BSpline(ty,np.moveaxis(whole,1,0),5,axis=0)
        for v in sorted(set(self.ty)-set(ty)):obj=obj.insert_knot(v)
        whole=np.moveaxis(obj.c,0,1)[3:-3,3:-3]
        out=np.zeros(self.shape);out[:,:,:whole.shape[2]]=whole
        return out*self.mask[None,None,:,:]

class Grid:
    def __init__(self,b,x,y,t,order):
        self.b,self.x,self.y,self.t=b,np.asarray(x),np.asarray(y),np.asarray(t)
        self.X=spline(b.tx,self.x);self.Y=spline(b.ty,self.y);self.T=time_basis(self.t,b.m)
        self.base=seed.evaluate(self.x,self.y,self.t,order)
        self.target=seed.frozen_metric(self.x,self.y,order)
        e,f,g=np.moveaxis(self.target,-1,0);k=f/e;z=g-f*f/e
        if min(e.min(),z.min())<=0:raise ArithmeticError("target not positive")
        self.W=np.zeros((*e.shape,3,3))
        self.W[...,0,0]=1/e
        self.W[...,1,0]=-np.sqrt(2)*k/np.sqrt(e*z);self.W[...,1,1]=np.sqrt(2)/np.sqrt(e*z)
        self.W[...,2,0]=k*k/z;self.W[...,2,1]=-2*k/z;self.W[...,2,2]=1/z
        self.shape=b.shape
    def component(self,c,dx=0,dy=0):
        return np.einsum("xi,yj,tk,ijkc->txyc",self.X[dx],self.Y[dy],self.T,c,optimize=True)
    def transpose(self,v,dx=0,dy=0):
        return np.einsum("xi,yj,tk,txyc->ijkc",self.X[dx],self.Y[dy],self.T,v,optimize=True)
    def jets(self,c):
        return tuple(a+self.component(c,*key) for a,key in zip(self.base,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))))
    def residual(self,c):
        V=self.base[1]+self.component(c,1,0);U=self.base[2]+self.component(c,0,1)
        d=np.stack((dot(V,V),dot(V,U),dot(U,U)),axis=-1)-self.target[None]
        r=np.einsum("xyij,txyj->txyi",self.W,d)
        a,b,c0=r[...,0],r[...,1]/np.sqrt(2),r[...,2]
        peak=abs((a+c0)/2)+np.hypot((a-c0)/2,b)
        return r,V,U,peak
    def hessian(self,c):
        return np.stack((self.component(c,2,0),np.sqrt(2)*self.component(c,1,1),self.component(c,0,2)),axis=-1)
    def hessian_back(self,v):
        return self.transpose(v[...,0],2,0)+np.sqrt(2)*self.transpose(v[...,1],1,1)+self.transpose(v[...,2],0,2)
    def geometry(self,c):
        P,V,U,VV,VU,UU=self.jets(c)
        E,F,G=dot(V,V),dot(V,U),dot(U,U);det=E*G-F*F
        n=np.cross(V,U);n/=np.linalg.norm(n,axis=-1)[...,None]
        aa,bb,cc=dot(n,VV),dot(n,VU),dot(n,UU)
        h=(aa*G+cc*E-2*bb*F)/(2*det);K=(aa*cc-bb*bb)/det
        curv=abs(h)+np.sqrt(np.maximum(0,h*h-K))
        return dict(K=float(curv.max()),nx=float(abs(n[...,0]).max()),ny=float(abs(n[...,1]).max()),height=float(abs(P[...,2]).max()),det=float(det.min()),min_projection=float((V[...,0]*U[...,1]-V[...,1]*U[...,0]).min()))

class Eq:
    def __init__(self,g,c,smoothing,power,gain):
        self.g,self.smoothing=g,smoothing
        r,self.V,self.U,peak=g.residual(c)
        self.weight=np.sqrt(1+power*(peak/max(1e-30,float(peak.max())))**4)
        self.scale=np.array([1.,1.,gain])*g.b.mask[None,None,:,:]
        self.number=r.size
        self.rhs=-(r*self.weight[...,None]).ravel()
        if smoothing:self.rhs=np.r_[self.rhs,-smoothing*g.hessian(c).ravel()]
        self.operator=LinearOperator((len(self.rhs),c.size),matvec=self.apply,rmatvec=self.back,dtype=float)
    def apply(self,x):
        c=x.reshape(self.g.shape)*self.scale
        v=self.g.component(c,1,0);u=self.g.component(c,0,1)
        q=np.stack((2*dot(self.V,v),dot(self.V,u)+dot(self.U,v),2*dot(self.U,u)),axis=-1)
        r=np.einsum("xyij,txyj->txyi",self.g.W,q)*self.weight[...,None]
        out=r.ravel()
        if self.smoothing:out=np.r_[out,self.smoothing*self.g.hessian(c).ravel()]
        return out
    def back(self,x):
        r=x[:self.number].reshape(self.V.shape)*self.weight[...,None]
        q=np.einsum("xyji,txyj->txyi",self.g.W,r)
        out=self.g.transpose(2*q[...,0,None]*self.V+q[...,1,None]*self.U,1,0)+self.g.transpose(q[...,1,None]*self.V+2*q[...,2,None]*self.U,0,1)
        if self.smoothing:out+=self.smoothing*self.g.hessian_back(x[self.number:].reshape((*self.V.shape,3)))
        return (out*self.scale).ravel()

def grids(b,order):
    result=[]
    for factor,shift in ((2.5,.0),(3.5,.31),(4.25,.17)):
        nx=int(factor*b.nx)+5;ny=int(factor*b.ny)+7;nt=2*b.m+4+(0 if factor==2.5 else 4)
        xs=np.unique(np.r_[np.linspace(seed.FLAT,seed.END,nx),seed.FLAT+(seed.END-seed.FLAT)*np.array([.04,.46,.54,.96]),.2496,.1181174,.1178,.1184])
        ys=np.unique(np.r_[np.linspace(-3*seed.WIDTH,3*seed.WIDTH,ny),seed.Y_KNOTS,.0066932,.00665,.00674,-.0066932])
        ts=np.unique(np.r_[np.pi*(np.arange(nt)+shift)/nt,np.pi/12,7*np.pi/12,np.arctan2(16,63),np.arctan2(16,63)+np.pi/2])
        result.append(Grid(b,xs,ys,ts,order))
    return result

def fixture():
    rng=np.random.default_rng(363);b=Basis(4,6,2)
    g=Grid(b,np.linspace(.117,.365,5),np.linspace(-.028,.028,9),np.linspace(.1,2.9,5),12)
    c=rng.normal(size=b.shape)*1e-10*b.mask;eq=Eq(g,c,3e-7,7,20)
    x=rng.normal(size=c.shape)*1e-8;y=rng.normal(size=eq.rhs.size)
    aa=float(eq.apply(x.ravel())@y);bb=float(x.ravel()@eq.back(y))
    adj=abs(aa-bb)/max(abs(aa),abs(bb),1e-30)
    direction=x*eq.scale;h=1e-3
    fd=(g.residual(c+h*direction)[0]-g.residual(c-h*direction)[0])/(2*h)*eq.weight[...,None]
    err=float(np.linalg.norm(fd.ravel()-eq.apply(x.ravel())[:eq.number])/np.linalg.norm(eq.apply(x.ravel())[:eq.number]))
    if adj>1e-10 or err>1e-5:raise ArithmeticError((adj,err))
    return dict(adjoint=adj,true_gram_difference=err)

def run(o):
    o.out.mkdir(parents=True,exist_ok=False)
    b=Basis(o.x,o.y,o.modes);c=b.load(o.warm);gs=grids(b,o.order)
    scores=lambda z:[float(g.residual(z)[3].max()) for g in gs]
    initial=scores(c);old=o.warm;accepted=0
    emit("actual-packet-start",basis=[o.x,o.y,o.modes],dofs=c.size,nonzero_dofs=int(np.count_nonzero(b.mask)*b.shape[0]*b.shape[1]),warm=sha(old) if old else None,peaks=initial,geometry=gs[1].geometry(c),g="physical seed 48 fixed phases")
    for j in range(o.steps):
        eq=Eq(gs[0],c,o.smoothing,o.power,o.gain)
        sol=lsmr(eq.operator,eq.rhs,damp=o.damping,atol=2e-11,btol=2e-11,maxiter=o.iterations)
        direction=sol[0].reshape(c.shape)*eq.scale
        emit("true-xyz-direction",step=j+1,iterations=int(sol[2]),linear_relative=float(sol[3]/np.linalg.norm(eq.rhs)))
        with (o.out/f"direction-{j+1:02}.npz").open("xb") as f:
            np.savez_compressed(f,direction=direction,base=c,tx=b.tx,ty=b.ty,modes=b.m,source=sha(__file__),seed_sha=sha(HERE/"3f95_root_packet_seed.py"),warm=sha(old) if old else "")
        before=scores(c);selected=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=c+a*direction
            bound=field_bound(trial)
            if bound>o.displacement:continue
            after=scores(trial)
            if max(after)>=max(before)-1e-13:
                emit("line-rejected-metric",step=j+1,alpha=a,peaks=after);continue
            geo=gs[1].geometry(trial)
            if geo["K"]>o.curvature_guard or geo["nx"]>.0023 or geo["ny"]>.043 or geo["min_projection"]<.998:
                emit("line-rejected-geometry",step=j+1,alpha=a,peaks=after,geometry=geo);continue
            selected=trial,a,after,geo,bound;break
        if selected is None:
            emit("no-accepted-real-position",step=j+1,before=before);break
        c,a,after,geo,bound=selected
        path=o.out/f"position-{j+1:02}.npz"
        with path.open("xb") as f:np.savez_compressed(f,C=c,tx=b.tx,ty=b.ty,modes=b.m,seed_sha=sha(HERE/"3f95_root_packet_seed.py"),previous=sha(old) if old else "",g_spec="native exact arithmetic mean at j*pi/48, j=0..47")
        old=path;accepted+=1
        emit("accepted-real-position",step=j+1,alpha=a,path=str(path),field=sha(path),coefficients=hashlib.sha256(np.asarray(c,dtype="<f8").tobytes()).hexdigest(),before=before,after=after,geometry=geo,C0_bound=bound)
        if max(after)<o.tolerance:break
    report=dict(source=sha(__file__),seed=sha(HERE/"3f95_root_packet_seed.py"),basis=[o.x,o.y,o.modes],initial=initial,final=scores(c),accepted=accepted,path=str(old) if old else None,field=sha(old) if old else None,geometry=gs[1].geometry(c),C0_bound=field_bound(c),whole_continuous_proof=False,full_time_target_unchanged=True)
    (o.out/"actual.json").write_text(json.dumps(report,indent=2));emit("actual-packet-terminal",**report)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fixture",action="store_true");p.add_argument("--out",type=Path);p.add_argument("--warm",type=Path)
    p.add_argument("--x",type=int,default=8);p.add_argument("--y",type=int,default=24);p.add_argument("--modes",type=int,default=4);p.add_argument("--order",type=int,default=12)
    p.add_argument("--steps",type=int,default=12);p.add_argument("--iterations",type=int,default=280);p.add_argument("--power",type=float,default=24.)
    p.add_argument("--smoothing",type=float,default=3e-7);p.add_argument("--gain",type=float,default=20.);p.add_argument("--damping",type=float,default=1e-7)
    p.add_argument("--displacement",type=float,default=.00008);p.add_argument("--tolerance",type=float,default=3e-8)
    p.add_argument("--curvature-guard",type=float,default=9.38)
    o=p.parse_args()
    if o.fixture:emit("physical-packet-fixture",seed=seed.fixture(),newton=fixture())
    else:run(o)

