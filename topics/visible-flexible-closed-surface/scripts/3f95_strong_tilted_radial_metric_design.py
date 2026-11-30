"""Design a complete radial metric from true positions, then freeze and refine it.

Design output is not a refinement of g_(1/2).  The fixed mode evaluates the
literal frozen field's finite Fourier Parseval mean, including its shear.
"""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

HERE=Path(__file__).resolve().parent
def module(name):
    s=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    x=importlib.util.module_from_spec(s);s.loader.exec_module(x);return x
core=module('3f95_strong_tilted_disk_full_xyz')
seed=core.seed
dot,sha,emit=core.dot,core.sha,core.emit

def unmarked(parent):
    class Physical(type(parent)):
        def coordinates(self,s,u,phase):
            r,v=np.broadcast_arrays(s,u)
            z=np.zeros_like(r);one=z+1
            return r,v,(one,z,z,one,z,z,z,z,z,z)
    if hasattr(parent,'center_derivative'):
        obj=Physical(parent.path)
    else:
        class Circle(type(parent)):
            def evaluate(self,s,u,phase=0.,cartesian=False,keys=seed.KEYS):
                return seed.jets(s,u,B=self.B,phase=phase,cartesian=cartesian,keys=keys)
        obj=Circle(parent.path)
    return obj

class Grid(core.Grid):
    def __init__(self,b,mark,s,nu,shift,frozen=None):
        super().__init__(b,mark,s,nu,shift)
        self.mark=mark;self.frozen=frozen
    def target_for(self,c):
        r=self.s;beta,bp,_=seed.profile(r,self.mark.B)
        V=self.radial(c,1);U=core.theta(self.radial(c))
        V[:,1,0]+=1
        V[:,2,1]+=np.cos(beta)-r*bp*np.sin(beta)
        V[:,2,2]+=np.sin(beta)+r*bp*np.cos(beta)
        U[:,1,1]+=r*np.cos(beta);U[:,1,2]+=r*np.sin(beta)
        U[:,2,0]-=r
        if hasattr(self.mark,'center_derivative'):
            y,z,_,_=self.mark.center_derivative(r)
            V[:,0,1]+=y;V[:,0,2]+=z
        w=np.full(V.shape[1],.5);w[0]=1
        inner=lambda a,b:np.einsum('ijk,ijk,j->i',a,b,w)
        return np.column_stack((inner(V,V),inner(V,U),inner(U,U)))
    def target(self,c):return self.target_for(c if self.frozen is None else self.frozen)
    def normalizer(self,g):
        e,f,G=g.T;k=f/e;z=G-f*f/e
        if np.min(e)<=0 or np.min(z)<=0:raise ArithmeticError('designed target is not positive')
        T=np.zeros((len(e),3,3));T[:,0,0]=1/e
        v=np.sqrt(2)/np.sqrt(e*z);T[:,1,0]=-k*v;T[:,1,1]=v
        T[:,2,0]=k*k/z;T[:,2,1]=-2*k/z;T[:,2,2]=1/z
        return T
    def raw(self,c):
        dv,du=self.delta(c);V,U=self.base[1]+dv,self.base[2]+du
        g=self.target(c);T=self.normalizer(g)
        gram=np.stack((dot(V,V),dot(V,U),dot(U,U)),axis=-1)
        residual=np.einsum('rij,ruj->rui',T,gram-g[:,None,:])
        a,b,d=residual[...,0],residual[...,1]/np.sqrt(2),residual[...,2]
        peak=abs((a+d)/2)+np.hypot((a-d)/2,b)
        return residual,V,U,peak

class Eq:
    def __init__(self,g,c,smooth,power):
        self.g,self.c,self.smooth=g,c,smooth
        raw,self.V,self.U,peak=g.raw(c);self.T=g.normalizer(g.target(c))
        self.weight=np.sqrt(1+power*(peak/max(1e-30,float(peak.max())))**4)
        self.number=raw.size;self.rhs=-(raw*self.weight[...,None]).ravel()
        if smooth:self.rhs=np.r_[self.rhs,-smooth*g.hessian(c).ravel()]
        self.operator=LinearOperator((len(self.rhs),c.size),matvec=self.apply,rmatvec=self.back,dtype=float)
    def project(self,q):return q-q.mean(axis=1,keepdims=True) if self.g.frozen is None else q
    def apply(self,x):
        c=x.reshape(self.g.shape);V,U=self.g.delta(c)
        d=np.stack((2*dot(self.V,V),dot(self.V,U)+dot(self.U,V),2*dot(self.U,U)),axis=-1)
        q=np.einsum('rij,ruj->rui',self.T,self.project(d))
        out=(q*self.weight[...,None]).ravel()
        if self.smooth:out=np.r_[out,self.smooth*self.g.hessian(c).ravel()]
        return out
    def back(self,x):
        q=x[:self.number].reshape(len(self.g.s),self.g.nu,3)*self.weight[...,None]
        q=self.project(np.einsum('rji,ruj->rui',self.T,q))
        out=self.g.transpose(2*q[...,0,None]*self.V+q[...,1,None]*self.U,q[...,1,None]*self.V+2*q[...,2,None]*self.U)
        if self.smooth:out+=self.smooth*self.g.hessian_back(x[self.number:].reshape(len(self.g.s),self.g.nu,3,3))
        return out.ravel()

def field(path,b,mark):
    if path is None:return np.zeros(b.shape)
    with np.load(path,allow_pickle=False) as z:
        if str(z['base_mode'])!='unmarked':raise ValueError('not this actual native-coordinate problem')
    return core.load_field(path,b,mark)

def save(path,c,b,mark,old,mode,frozen):
    with path.open('xb') as f:np.savez_compressed(f,C=c,spans=b.n,modes=b.m,marking=mark.sha,base_mode='unmarked',mode=mode,frozen=frozen,previous=old)
    return sha(path)

def fixture(mark):
    rng=np.random.default_rng(30215);b=core.Regular(8,5);c=rng.normal(size=b.shape)*1e-5
    g=Grid(b,mark,np.linspace(.003,1,29),64,.271)
    gmean=g.target_for(c);_,V,U,_=g.raw(c)
    actual=np.stack((dot(V,V),dot(V,U),dot(U,U)),axis=-1).mean(axis=1)
    match=float(abs(actual-gmean).max())
    x=rng.normal(size=b.shape);q=Eq(g,c,.03,17.);y=rng.normal(size=len(q.rhs))
    aa=np.dot(q.apply(x.ravel()),y);bb=np.dot(x.ravel(),q.back(y));adj=abs(aa-bb)/max(1,abs(aa),abs(bb))
    # The frozen-normalizer derivative is the exact projected Gram derivative.
    eps=1e-7
    def residual(d):
        dv,du=g.delta(d);v,u=g.base[1]+dv,g.base[2]+du
        gram=np.stack((dot(v,v),dot(v,u),dot(u,u)),axis=-1)
        return np.einsum('rij,ruj->rui',q.T,gram-g.target_for(d)[:,None,:])*q.weight[...,None]
    fd=(residual(c+eps*x)-residual(c-eps*x))/(2*eps)
    difference=np.linalg.norm(fd.ravel()-q.apply(x.ravel())[:q.number])/np.linalg.norm(q.apply(x.ravel())[:q.number])
    if match>2e-12 or adj>2e-11 or difference>1e-7:raise ArithmeticError((match,adj,difference))
    emit('native-Parseval-and-design-operator',exact_finite_mean_match=match,adjoint=adj,difference=float(difference))

def run(o,mark):
    o.work.mkdir(parents=True,exist_ok=False);b=core.Regular(o.spans,o.modes)
    c=field(o.initial,b,mark);frozen=field(o.frozen,b,mark) if o.frozen else None
    grids=[Grid(b,mark,np.unique(np.r_[np.linspace(.001,1,2*b.n+3),np.linspace(.2,.85,b.n)]),4*b.m+32,.271,frozen),Grid(b,mark,np.linspace(.00073,1,4*b.n+7),4*b.m+46,.417,frozen),Grid(b,mark,np.linspace(.00031,1,3*b.n+17),4*b.m+54,.131,frozen)]
    witness=Grid(b,mark,[.375],4*b.m+32,0.,frozen)
    def scores(c):return [float(g.raw(c)[3].max()) for g in grids]
    def held(c):
        w=witness.jets(c)[0][0,witness.nu*3//4];p=grids[1].jets(c)[0].reshape(-1,3).copy();p[:,:2]*=-1
        return float(np.linalg.norm(p-w,axis=-1).min())
    emit('radial-target-physical-start',mode='fixed' if o.frozen else 'design',physical_parent=mark.sha,spans=b.n,modes=b.m,initial=sha(o.initial) if o.initial else None,frozen=sha(o.frozen) if o.frozen else None,peaks=scores(c),held_sample=held(c),geometry=grids[1].geometry(c,o.origin_z))
    old=o.initial;accepted=0
    for j in range(o.steps):
        q=Eq(grids[0],c,o.smoothing,o.power);d=lsmr(q.operator,q.rhs,damp=.003,atol=2e-10,btol=2e-10,maxiter=o.iterations)
        direction=d[0].reshape(c.shape);emit('radial-design-direction',step=j+1,relative_linear=float(d[3]/np.linalg.norm(q.rhs)),iterations=int(d[2]))
        before=scores(c);selected=None
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            z=c+a*direction
            if b.bound(z)>.25:continue
            geo=grids[1].geometry(z,o.origin_z)
            if geo['curvature']>3.18 or geo['support']<.315 or geo['norm']>1.55:continue
            after=scores(z);h=held(z)
            if all(x<y-1e-12 for x,y in zip(after,before,strict=True)) and h>o.held:
                selected=z,a,after,geo,h;break
        if selected is None:emit('radial-design-no-accepted',step=j+1,peaks=before);break
        c,a,after,geo,h=selected;path=o.work/f'position-{j+1:02}.npz'
        code=save(path,c,b,mark,sha(old) if old else None,'fixed' if o.frozen else 'design',sha(o.frozen) if o.frozen else None);old=path;accepted+=1
        emit('radial-design-selected-real-position',step=j+1,alpha=a,field=code,path=str(path),before=before,after=after,held_sample=h,geometry=geo)
    emit('radial-design-terminal',accepted=accepted,path=str(old) if old else None,field=sha(old) if old else None,peaks=scores(c),still_designing_metric=o.frozen is None,continuous_geometry_proved=False)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mark',type=Path,required=True);p.add_argument('--moving-centers',action='store_true');p.add_argument('--fixture',action='store_true')
    for name in ('work','initial','frozen'):p.add_argument('--'+name,type=Path)
    p.add_argument('--spans',type=int,default=20);p.add_argument('--modes',type=int,default=8);p.add_argument('--steps',type=int,default=12);p.add_argument('--iterations',type=int,default=320)
    p.add_argument('--smoothing',type=float,default=.025);p.add_argument('--power',type=float,default=20.);p.add_argument('--held',type=float,default=.17);p.add_argument('--origin-z',type=float,default=0.)
    o=p.parse_args();adapter=module('3f95_strong_tilted_centers_seed') if o.moving_centers else seed
    mark=unmarked(adapter.Mark(o.mark))
    if o.fixture:fixture(mark)
    elif o.work:run(o,mark)
    else:p.error('actual output folder or fixture required')
