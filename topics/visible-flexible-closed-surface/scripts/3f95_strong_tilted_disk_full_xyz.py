"""Actual regular Cartesian disk positions for one unchanged complete metric.

The polar formulas are evaluation coordinates only.  Each Fourier coefficient
obeys the exact Cartesian C2 compatibility conditions at the disk centre;
all three outer control rows vanish.  No discrete geometry check is a proof.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('tilted_seed',HERE/'3f95_strong_tilted_circle_seed.py')
seed=importlib.util.module_from_spec(spec);spec.loader.exec_module(seed)

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw),allow_nan=False),flush=True)
def dot(a,b):return np.einsum('...i,...i->...',a,b)

def theta(c):
    q=np.zeros_like(c);k=np.arange(1,(c.shape[1]+1)//2)
    q[:,1::2]=c[:,2::2]*k[None,:,None]
    q[:,2::2]=-c[:,1::2]*k[None,:,None]
    return q

def synth(c,nu,offset):
    m=(c.shape[1]-1)//2
    if nu<=4*m:raise ValueError('observer must resolve the whole Gram polynomial')
    k=np.arange(1,m+1);f=np.zeros((len(c),nu,3),complex)
    f[:,0]=c[:,0];v=(c[:,1::2]-1j*c[:,2::2])/2*np.exp(1j*k*offset)[None,:,None]
    f[:,k]=v;f[:,-k]=v.conj()
    return np.fft.ifft(f*nu,axis=1).real

def analyze(v,m,offset):
    k=np.arange(1,m+1);f=np.fft.fft(v,axis=1)
    a=f[:,k]*np.exp(-1j*k*offset)[None,:,None]
    q=np.zeros((len(v),2*m+1,3));q[:,0]=f[:,0].real
    q[:,1::2]=a.real;q[:,2::2]=-a.imag
    return q

class Regular:
    def __init__(self,n,m):
        self.n,self.m=n,m
        self.kind=[0]+sum(([min(k,3)]*2 for k in range(1,m+1)),[])
        self.maps=[]
        for k in range(4):
            count=n+1 if k==0 else n if k<3 else n-1
            a=np.zeros((n+5,count))
            if k==0:
                a[0,0]=a[1,0]=1.;a[2:n+2,1:]=np.eye(n)
            elif k==1:
                a[1,0]=1.;a[2,0]=3.;a[3:n+2,1:]=np.eye(n-1)
            elif k==2:a[2:n+2]=np.eye(n)
            else:a[3:n+2]=np.eye(n-1)
            self.maps.append(a)
        self.offsets=np.r_[0,np.cumsum([self.maps[k].shape[1] for k in self.kind])]
        self.count=int(self.offsets[-1]);self.shape=(self.count,3)
        self.knots=np.r_[np.zeros(6),np.arange(1,n)/n,np.ones(6)]
        self.spline=BSpline(self.knots,np.eye(n+5),5)

    def control(self,c):
        q=np.zeros((self.n+5,2*self.m+1,3))
        for j,k in enumerate(self.kind):q[:,j]=self.maps[k]@c[self.offsets[j]:self.offsets[j+1]]
        return q

    def bound(self,c):
        a=np.abs(self.control(c));b=np.zeros(len(a))
        for j in range(a.shape[1]):
            for z in range(3):b=np.nextafter(b+a[:,j,z],np.inf)
        return float(b.max())

class Grid:
    def __init__(self,basis,mark,s,nu,shift=.271):
        self.basis=basis;self.s=np.asarray(s);self.nu=nu
        if self.s.min()<=0:raise ValueError('use positive evaluation radii; exact regularity is encoded in the basis')
        self.offset=2*np.pi*shift/nu;self.u=np.arange(nu)*2*np.pi/nu+self.offset
        self.m=basis.m;self.shape=basis.shape
        self.b=[ [csr_matrix(basis.spline(self.s,nu=j)@a) for a in basis.maps] for j in range(3)]
        self.base=mark.evaluate(self.s,self.u,cartesian=True)
        self.g=seed.target(self.s,B=mark.target_B)
        self.scale=np.column_stack((self.g[:,0],np.sqrt(self.g[:,0]*self.g[:,2]),self.g[:,2]))
        self.r=self.s[:,None,None]

    def radial(self,c,order=0):
        out=np.zeros((len(self.s),2*self.m+1,3))
        for j,k in enumerate(self.basis.kind):
            out[:,j]=self.b[order][k]@c[self.basis.offsets[j]:self.basis.offsets[j+1]]
        return out

    def back(self,c,order):
        out=np.zeros(self.shape)
        for j,k in enumerate(self.basis.kind):
            out[self.basis.offsets[j]:self.basis.offsets[j+1]]=self.b[order][k].T@c[:,j]
        return out

    def syn(self,c):return synth(c,self.nu,self.offset)
    def ana(self,c):return analyze(c,self.m,self.offset)
    def delta(self,c):return self.syn(self.radial(c,1)),self.syn(theta(self.radial(c)))
    def transpose(self,v,u):return self.back(self.ana(v),1)-self.back(theta(self.ana(u)),0)

    def jets(self,c):
        p,v,a=[self.radial(c,j) for j in range(3)]
        return [base+self.syn(q) for base,q in zip(self.base,(p,v,theta(p),a,theta(v),theta(theta(p))),strict=True)]

    def hessian(self,c):
        p,v,a=[self.radial(c,j) for j in range(3)]
        return np.stack((self.syn(a),np.sqrt(2)*(self.syn(theta(v))/self.r-self.syn(theta(p))/self.r**2),
                         self.syn(theta(theta(p)))/self.r**2+self.syn(v)/self.r),axis=2)

    def hessian_back(self,q):
        x,y,z=q[:,:,0],q[:,:,1],q[:,:,2]
        a0=theta(self.ana(np.sqrt(2)*y/self.r**2))+theta(theta(self.ana(z/self.r**2)))
        a1=-theta(self.ana(np.sqrt(2)*y/self.r))+self.ana(z/self.r)
        return self.back(a0,0)+self.back(a1,1)+self.back(self.ana(x),2)

    def raw(self,c):
        dv,du=self.delta(c);v,u=self.base[1]+dv,self.base[2]+du
        res=np.stack((dot(v,v)-self.g[:,None,0],np.sqrt(2)*(dot(v,u)-self.g[:,None,1]),dot(u,u)-self.g[:,None,2]),axis=-1)/self.scale[:,None,:]
        x,y,z=res[...,0],res[...,1]/np.sqrt(2),res[...,2]
        peak=abs((x+z)/2)+np.hypot((x-z)/2,y)
        return res,v,u,peak

    def geometry(self,c,origin_z=0.):
        p,v,u,a,b,d=self.jets(c);N=np.cross(v,u);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
        e,f,g=dot(v,v),dot(v,u),dot(u,u);ll,h,k=dot(N,a),dot(N,b),dot(N,d)
        det=e*g-f*f;mean=(ll*g+k*e-2*h*f)/(2*det);gauss=(ll*k-h*h)/det
        curv=abs(mean)+np.sqrt(np.maximum(0,mean*mean-gauss))
        pp=p.copy();pp[...,2]-=origin_z
        return dict(curvature=float(curv.max()),support=float(dot(pp,N).min()),norm=float(np.linalg.norm(p,axis=-1).max()),area_ratio=float((area/self.s[:,None]).min()))

def linear_rays(grid,c,limit,direction=None):
    raw,V,U,_=grid.raw(c)
    mat=np.empty(raw.shape[:2]+(2,2));mat[...,0,0]=raw[...,0];mat[...,1,1]=raw[...,2]
    mat[...,0,1]=mat[...,1,0]=raw[...,1]/np.sqrt(2)
    original=mat.copy()
    if direction is not None:
        dv,du=grid.delta(direction)
        mat[...,0,0]+=2*dot(V,dv)/grid.g[:,None,0]
        mat[...,1,1]+=2*dot(U,du)/grid.g[:,None,2]
        off=(dot(V,du)+dot(U,dv))/grid.scale[:,None,1]
        mat[...,0,1]+=off;mat[...,1,0]+=off
    values,vectors=np.linalg.eigh(mat)
    scores=abs(values).reshape(-1);take=np.argsort(scores)[-limit:]
    # Include both signs near every radius, not only one dense angular hot spot.
    ring=np.argmax(abs(values).reshape(len(grid.s),-1),axis=1)
    take=np.unique(np.r_[take,np.arange(len(grid.s))*grid.nu*2+ring])
    ii,jj,kk=np.unravel_index(take,values.shape)
    val=values[ii,jj,kk];sgn=np.sign(val);vec=vectors[ii,jj,:,kk]
    a=vec[:,0]/np.sqrt(grid.g[ii,0]);b=vec[:,1]/np.sqrt(grid.g[ii,2])
    T=a[:,None]*V[ii,jj]+b[:,None]*U[ii,jj]
    angles=grid.u[jj];basis=grid.basis
    B=[basis.spline(grid.s[ii],nu=k) for k in (0,1)]
    out=np.zeros((len(take),basis.count,3))
    for j,kind in enumerate(basis.kind):
        if j==0:f=np.ones(len(take));df=np.zeros(len(take))
        else:
            k=(j+1)//2
            f=np.cos(k*angles) if j%2 else np.sin(k*angles)
            df=-k*np.sin(k*angles) if j%2 else k*np.cos(k*angles)
        radial=a[:,None]*(B[1]@basis.maps[kind])*f[:,None]+b[:,None]*(B[0]@basis.maps[kind])*df[:,None]
        out[:,basis.offsets[j]:basis.offsets[j+1]]=2*sgn[:,None,None]*radial[:,:,None]*T[:,None,:]
    base=np.einsum('ni,nij,nj->n',vec,original[ii,jj],vec)*sgn
    return out.reshape(len(take),-1),base,float(abs(values).max())

def position_ray(b,s,u,vector):
    row=b.spline([s])[0];out=np.zeros(b.shape)
    for j,k in enumerate(b.kind):
        v=1. if j==0 else np.cos(((j+1)//2)*u) if j%2 else np.sin((j//2)*u)
        out[b.offsets[j]:b.offsets[j+1]]=(row@b.maps[k])[:,None]*v*vector[None,:]
    return out.ravel()

def minimax_direction(grids,witness,c,o):
    rows=[];levels=[]
    for g in grids:
        a,v,_=linear_rays(g,c,10**9 if o.initial_full else o.cuts);rows.append(a);levels.append(v)
    A=np.concatenate(rows);values=np.concatenate(levels)
    constraints=np.c_[A,-np.ones(len(A))];rhs=-values
    g=grids[1];j=witness.nu*3//4
    w=witness.jets(c)[0][0,j];p=g.jets(c)[0].reshape(-1,3).copy();p[:,:2]*=-1
    distance=np.linalg.norm(w-p,axis=-1)
    for index in np.argsort(distance)[:24]:
        i,k=divmod(int(index),g.nu);normal=(w-p[index])/distance[index]
        rotated=normal.copy();rotated[:2]*=-1
        row=position_ray(g.basis,.375,witness.u[j],normal)-position_ray(g.basis,g.s[i],g.u[k],rotated)
        constraints=np.r_[constraints,np.r_[-row,0.][None,:]]
        rhs=np.r_[rhs,distance[index]-o.held]
    objective=np.r_[np.zeros(c.size),1.]
    total_iterations=0
    for exchange in range(6):
        result=linprog(objective,A_ub=constraints,b_ub=rhs,bounds=[(-o.trust,o.trust)]*c.size+[(0,None)],method='highs-ipm',options={'presolve':True,'threads':1,'time_limit':55.})
        if not result.success:raise ArithmeticError(('actual minimax subproblem',result.message))
        total_iterations+=int(result.nit);direction=result.x[:-1].reshape(c.shape)
        later=[linear_rays(g,c,o.cuts,direction) for g in grids]
        checked=max(z[2] for z in later)
        if checked<=float(result.fun)+2e-7:break
        for a,v,_ in later:
            constraints=np.r_[constraints,np.c_[a,-np.ones(len(a))]]
            rhs=np.r_[rhs,-v]
    return direction,dict(cuts=len(rhs),linear_peak=float(result.fun),checked_linear_peak=checked,iterations=total_iterations,exchanges=exchange+1)

class Eq:
    def __init__(self,grid,c,smoothing,power):
        self.grid=grid;self.smooth=smoothing
        raw,self.v,self.u,peak=grid.raw(c)
        self.weight=np.sqrt(1+power*(peak/max(1e-30,float(peak.max())))**4)
        self.number=raw.size;self.rhs=-(raw*self.weight[...,None]).ravel()
        if smoothing:self.rhs=np.r_[self.rhs,-smoothing*grid.hessian(c).ravel()]
        self.operator=LinearOperator((len(self.rhs),c.size),matvec=self.apply,rmatvec=self.back,dtype=float)

    def apply(self,x):
        c=x.reshape(self.grid.shape);v,u=self.grid.delta(c)
        r=np.stack((2*dot(self.v,v),np.sqrt(2)*(dot(self.v,u)+dot(self.u,v)),2*dot(self.u,u)),axis=-1)/self.grid.scale[:,None,:]
        out=(r*self.weight[...,None]).ravel()
        if self.smooth:out=np.r_[out,self.smooth*self.grid.hessian(c).ravel()]
        return out

    def back(self,q):
        r=q[:self.number].reshape(len(self.grid.s),self.grid.nu,3)*self.weight[...,None]/self.grid.scale[:,None,:]
        out=self.grid.transpose(2*r[...,0,None]*self.v+np.sqrt(2)*r[...,1,None]*self.u,
                                np.sqrt(2)*r[...,1,None]*self.v+2*r[...,2,None]*self.u)
        if self.smooth:out+=self.smooth*self.grid.hessian_back(q[self.number:].reshape(len(self.grid.s),self.grid.nu,3,3))
        return out.ravel()

def fixture(mark):
    b=Regular(8,5);g=Grid(b,mark,np.linspace(.001,1,29),64)
    rng=np.random.default_rng(41622);c=rng.normal(size=b.shape)*1e-5;x=rng.normal(size=b.shape)
    q=Eq(g,c,.023,17);y=rng.normal(size=len(q.rhs));aa=np.dot(q.apply(x.ravel()),y);bb=np.dot(x.ravel(),q.back(y))
    adj=abs(aa-bb)/max(1,abs(aa),abs(bb));eps=1e-7
    fd=(g.raw(c+eps*x)[0]-g.raw(c-eps*x)[0])/(2*eps)*q.weight[...,None]
    diff=np.linalg.norm(fd.ravel()-q.apply(x.ravel())[:q.number])/np.linalg.norm(q.apply(x.ravel())[:q.number])
    ctrl=b.control(c);spl=BSpline(b.knots,ctrl,5);z=spl(0);d=spl(0,1);dd=spl(0,2)
    regular=max(float(abs(d[0]).max()),float(abs(z[1:]).max()),float(abs(dd[1:3]).max()),float(abs(d[3:]).max()),float(abs(dd[5:]).max()))
    end=max(float(abs(spl(1,j)).max()) for j in range(3))
    if adj>2e-11 or diff>1e-7 or regular>1e-12 or end>1e-12:raise ArithmeticError((adj,diff,regular,end))
    emit('regular-Cartesian-metric-operator',adjoint=adj,difference=float(diff),centre_compatibility=regular,outer_two_jet=end)

def save(path,c,b,mark,previous):
    with Path(path).open('xb') as f:np.savez_compressed(f,C=c,spans=b.n,modes=b.m,marking=mark.sha,seed=sha(HERE/'3f95_strong_tilted_circle_seed.py'),adapter=getattr(mark,'source_sha','base'),previous=previous)
    return sha(path)

def load_field(path,b,mark):
    if path is None:return np.zeros(b.shape)
    with np.load(path,allow_pickle=False) as z:
        old=z['C'];n,m=int(z['spans']),int(z['modes'])
        if str(z['marking'])!=mark.sha:raise ValueError('different actual marked physical parent')
    if m>b.m or n>b.n or b.n%n:raise ValueError('non-nested physical refinement')
    prev=Regular(n,m);ctrl=prev.control(old);s=BSpline(prev.knots,ctrl,5)
    for j in range(1,b.n):
        if (j*n)%b.n:s=s.insert_knot(j/b.n)
    out=np.zeros(b.shape)
    for j,k in enumerate(prev.kind):
        a=np.linalg.lstsq(b.maps[k],s.c[:,j],rcond=None)[0]
        if np.max(abs(b.maps[k]@a-s.c[:,j]))>1e-13:raise ArithmeticError('regular prolongation failed')
        out[b.offsets[j]:b.offsets[j+1]]=a
    return out

def run(o,mark):
    o.work.mkdir(parents=True,exist_ok=False);b=Regular(o.spans,o.modes);c=load_field(o.initial,b,mark)
    actual_start=o.initial
    if o.heave:
        s=np.linspace(0,1,4*b.n+13);B=b.spline(s)@b.maps[0]
        shape=o.heave*(1-s*s)**3
        c[b.offsets[0]:b.offsets[1],2]+=np.linalg.lstsq(B,shape,rcond=None)[0]
        actual_start=o.work/'starting-position.npz'
        save(actual_start,c,b,mark,sha(o.initial) if o.initial else None)
    points=np.unique(np.r_[np.linspace(.001,1,2*b.n+3),np.linspace(.2,.85,b.n)])
    grids=[Grid(b,mark,points,4*b.m+32),Grid(b,mark,np.linspace(.00073,1,4*b.n+7),4*b.m+46,.417),Grid(b,mark,np.linspace(.00031,1,3*b.n+17),4*b.m+54,.131)]
    witness=Grid(b,mark,[.375],4*b.m+32,0.)
    ufix=np.linspace(0,2*np.pi,161,endpoint=False)
    fixed=np.r_[seed.jets(np.linspace(1,seed.END,81),ufix,cartesian=True,keys=((0,0),))[0].reshape(-1,3),seed.jets(np.linspace(0,seed.END,121),ufix,B=seed.LOWER,lower=True,cartesian=True,keys=((0,0),))[0].reshape(-1,3)]
    def peaks(x):return [float(g.raw(x)[3].max()) for g in grids]
    def held(x):
        w=witness.jets(x)[0][0,witness.nu*3//4];pts=grids[1].jets(x)[0].reshape(-1,3).copy();pts[:,:2]*=-1
        return float(min(np.linalg.norm(pts-w,axis=-1).min(),np.linalg.norm(fixed-w,axis=-1).min()))
    before=peaks(c);emit('actual-whole-disk-start',spans=b.n,modes=b.m,dofs=c.size,marking=mark.sha,target_amplitude=mark.target_B,physical_amplitude=mark.B,initial=sha(actual_start) if actual_start else None,heave=o.heave,peaks=before,geometry=grids[1].geometry(c,o.origin_z),held_sample=held(c),C0_bound=b.bound(c))
    oldpath=actual_start;accepted=0
    for j in range(o.steps):
        if o.solver=='minimax':
            direction,record=minimax_direction(grids,witness,c,o)
        else:
            q=Eq(grids[0],c,o.smoothing,o.power)
            d=lsmr(q.operator,q.rhs,damp=o.damping,atol=2e-10,btol=2e-10,maxiter=o.iterations)
            direction=d[0].reshape(c.shape)
            record=dict(iterations=int(d[2]),relative_linear=float(d[3]/np.linalg.norm(q.rhs)))
        emit('actual-full-disk-direction',step=j+1,solver=o.solver,direction_bound=b.bound(direction),**record)
        before=peaks(c);selected=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=c+a*direction;bound=b.bound(trial)
            if bound>o.displacement:continue
            geo=grids[1].geometry(trial,o.origin_z)
            if geo['curvature']>o.curvature or geo['support']<.315 or geo['norm']>1.55:continue
            new=peaks(trial)
            if max(new)>=max(before)-1e-12:continue
            h=held(trial)
            if h<o.held:continue
            selected=(trial,a,new,geo,h,bound);break
        if selected is None:
            emit('no-accepted-physical-disk',step=j+1,peaks=before,probe=peaks(c+.015625*direction));break
        c,a,new,geo,h,bound=selected;path=o.work/f'physical-{j+1:02}.npz'
        code=save(path,c,b,mark,sha(oldpath) if oldpath else None);oldpath=path;accepted+=1
        emit('actual-physical-disk-selected',step=j+1,alpha=a,field=code,path=str(path),before=before,after=new,geometry=geo,held_sample=h,C0_bound=bound)
    emit('actual-physical-disk-terminal',accepted=accepted,field=sha(oldpath) if oldpath else None,path=str(oldpath) if oldpath else None,peaks=peaks(c),geometry=grids[1].geometry(c,o.origin_z),held_sample=held(c),continuous_geometry_proved=False)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mark',type=Path,required=True);p.add_argument('--fixture',action='store_true')
    p.add_argument('--initial',type=Path);p.add_argument('--work',type=Path)
    p.add_argument('--spans',type=int,default=20);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--iterations',type=int,default=240)
    p.add_argument('--power',type=float,default=25.);p.add_argument('--smoothing',type=float,default=.035);p.add_argument('--damping',type=float,default=.003)
    p.add_argument('--curvature',type=float,default=3.18);p.add_argument('--displacement',type=float,default=.25);p.add_argument('--held',type=float,default=.165);p.add_argument('--heave',type=float,default=0.)
    p.add_argument('--moving-centers',action='store_true');p.add_argument('--origin-z',type=float,default=0.)
    p.add_argument('--solver',choices=('lsmr','minimax'),default='lsmr');p.add_argument('--cuts',type=int,default=220);p.add_argument('--trust',type=float,default=.002)
    p.add_argument('--initial-full',action='store_true',help='Include both eigenrays at every point of every observer before cutting-plane refinement')
    o=p.parse_args()
    source=HERE/'3f95_strong_tilted_circle_seed.py'
    if o.moving_centers:
        source=HERE/'3f95_strong_tilted_centers_seed.py'
        module=importlib.util.spec_from_file_location('center_seed',source)
        adapter=importlib.util.module_from_spec(module);module.loader.exec_module(adapter)
    else:adapter=seed
    mark=adapter.Mark(o.mark);mark.source_sha=sha(source)
    if o.fixture:fixture(mark)
    elif o.work:run(o,mark)
    else:p.error('specify a new actual-output directory or --fixture')
