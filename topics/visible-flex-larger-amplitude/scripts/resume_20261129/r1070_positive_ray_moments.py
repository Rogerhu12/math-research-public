"""Implicit positive endpoint moments and genuine positive cubic density primitives."""
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
import numpy as np
from jax.scipy.special import logsumexp

def dot(x,y):
    return j.sum(x*y,axis=-1)

def solve3(a,b):
    return j.linalg.solve(a,b[...,None])[...,0]

def probabilities(logweight,tangent,c):
    return jax.nn.softmax(logweight+j.einsum("...ki,...i->...k",tangent,c),axis=-1)

def stats(logweight,tangent,c):
    p=probabilities(logweight,tangent,c)
    mean=j.einsum("...k,...ki->...i",p,tangent)
    centered=tangent-mean[...,None,:]
    cov=j.einsum("...k,...ki,...kj->...ij",p,centered,centered)
    return p,mean,cov

@jax.custom_jvp
def moment(logweight,tangent,target):
    """The three-vector entropy root. Columns with zero reserve have fixed logweight."""
    c0=j.zeros_like(target)
    # Whiten even a very shallow physical tangent hull in true world coordinates.
    _,_,cov0=stats(logweight,tangent,c0)
    eig,vec=j.linalg.eigh(cov0)
    whitening=vec*(1/j.sqrt(j.maximum(eig,1e-17)))[...,None,:]
    d=j.einsum("...ki,...ij->...kj",tangent-target[...,None,:],whitening)
    def step(_,c):
        p,err,h=stats(logweight,d,c)
        grad=j.max(j.abs(err),axis=-1)
        # Positive-definite damping is confined to the numerical primal iteration.
        eps=1e-14+j.minimum(5e-7,2e-5*grad)
        dx=solve3(h+eps[...,None,None]*j.eye(3),err)
        dotdx=j.einsum("...ki,...i->...k",d,dx)
        logp=j.log(j.maximum(p,1e-300))
        gd=dot(dx,err)
        def search(_,state):
            scale,accepted=state
            trial=logsumexp(logp-scale[...,None]*dotdx,axis=-1)
            ok=(trial<=-1e-4*scale*gd+8e-16)|accepted
            return j.where(ok,scale,.5*scale),ok
        def advance(z):
            it,scale,ok=z
            s1,k1=search(it,(scale,ok))
            return it+1,s1,k1
        _,scale,ok=jax.lax.while_loop(lambda z:(z[0]<19)&~j.all(z[2]),advance,
            (0,j.ones_like(grad),j.zeros_like(grad,dtype=bool)))
        return j.where(((grad<2e-12)|~ok)[...,None],c,c-scale[...,None]*dx)
    def next_state(state):
        count,last,again=state
        nxt=step(count,last)
        p=probabilities(logweight,d,nxt)
        resid=j.einsum("...k,...ki->...i",p,d)
        return count+1,nxt,j.max(j.abs(resid))>3e-12
    _,c,_=jax.lax.while_loop(lambda st:(st[0]<32)&st[2],next_state,(0,c0,j.array(True)))
    return j.einsum("...ij,...j->...i",whitening,c)

@moment.defjvp
def moment_jvp(primals,tangents):
    logw,t,d=primals
    dl,dt,dd=tangents
    c=moment(logw,t,d)
    p,mean,cov=stats(logw,t,c)
    direct=dl+j.einsum("...ki,...i->...k",dt,c)
    rhs=dd-j.einsum("...k,...ki->...i",p,dt)-j.einsum(
        "...k,...ki,...k->...i",p,t-mean[...,None,:],direct)
    return c,solve3(cov,rhs)

def controls(v):
    """Per interval four coefficients, with constant endpoint continuation."""
    n=v.shape[1]-1
    ids=j.clip(j.arange(n)[:,None]+j.arange(-1,3),0,n)
    return v[:,ids]

def weights(n):
    ids=np.clip(np.arange(n)[:,None]+np.arange(-1,3),0,n)
    ans=np.zeros(n+1)
    np.add.at(ans,ids,np.broadcast_to(np.array([1.,11.,11.,1.])/(24*n),ids.shape))
    return ans

def basis(x,k):
    if k==-1:
        return j.stack(((1-(1-x)**4)/24,(4*x-2*x**3+.75*x**4)/6,
            (x+1.5*x*x+x**3-.75*x**4)/6,x**4/24),-1)
    if k==0:
        return j.stack(((1-x)**3/6,(4-6*x*x+3*x**3)/6,
            (1+3*x+3*x*x-3*x**3)/6,x**3/6),-1)
    return j.stack((-.5*(1-x)**2,-2*x+1.5*x*x,.5+x-1.5*x*x,.5*x*x),-1)

def prefixes(v):
    c=controls(v)
    seg=j.einsum("...jv,j->...v",c,j.array([1.,11.,11.,1.])/(24*c.shape[1]))
    return j.concatenate((j.zeros_like(seg[:,:1]),j.cumsum(seg,axis=1)),axis=1)

def evaluate(v,y,k,pref=None):
    n=v.shape[1]-1
    u=j.clip(y,0.,1.)*n
    idx=j.clip(j.floor(u).astype(j.int32),0,n-1)
    x=u-idx
    lane=j.arange(v.shape[0])[:,None]
    cc=controls(v)[lane,idx]
    val=j.einsum("...j,...jv->...v",basis(x,k),cc)
    if k==-1:
        return pref[lane,idx]+val/n
    return val*(n if k==1 else 1)

@jax.custom_jvp
def inverse_density(v,levels):
    """Invert this same strictly positive cubic primitive on its true interval."""
    n=v.shape[1]-1
    pref=prefixes(v[...,None])[...,0]
    idx=jax.vmap(lambda p,y:j.searchsorted(p,y,side="right"))(pref,levels)-1
    idx=j.clip(idx,0,n-1)
    row=j.arange(len(v))[:,None]
    cc=controls(v[...,None])[row,idx,...,0]
    target=(levels-pref[row,idx])*n
    mass=(pref[row,idx+1]-pref[row,idx])*n
    x0=j.clip(target/mass,0.,1.)
    def step(_,state):
        lo,hi,x=state
        er=j.sum(basis(x,-1)*cc,-1)-target
        rho=j.sum(basis(x,0)*cc,-1)
        done=j.abs(er)<2e-14*j.maximum(1.,mass)
        lo=j.where((er<0)&~done,x,lo);hi=j.where((er>0)&~done,x,hi)
        prop=x-er/rho
        x=j.where(done,x,j.where((prop>lo)&(prop<hi),prop,(lo+hi)/2))
        return lo,hi,x
    def advance(st):
        count,lo,hi,xx,again=st
        a,b,p=step(count,(lo,hi,xx))
        er=j.sum(basis(p,-1)*cc,-1)-target
        return count+1,a,b,p,j.any(j.abs(er)>2e-14*j.maximum(1.,mass))
    _,_,_,x,_=jax.lax.while_loop(lambda st:(st[0]<43)&st[4],advance,
        (0,j.zeros_like(x0),j.ones_like(x0),x0,j.array(True)))
    y=(idx+x)/n
    return j.where(levels<=0,0.,j.where(levels>=pref[:,-1,None],1.,y))

@inverse_density.defjvp
def inverse_jvp(primals,tangents):
    v,levels=primals
    dv,dl=tangents
    y=inverse_density(v,levels)
    da=evaluate(dv[...,None],y,-1,prefixes(dv[...,None]))[...,0]
    rho=evaluate(v[...,None],y,0)[...,0]
    return y,(dl-da)/rho
