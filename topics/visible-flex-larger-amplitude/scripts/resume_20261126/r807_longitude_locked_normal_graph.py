"""R807 a true normal graph, exact longitude lengths and a joint two-period jet.

Material s and v may be arrays. Physical coordinate xi is found on the
full real lift before reducing the R803 curve station modulo its period.
Only the positive-width physical right head enters the scalar length root.
"""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64", True)
import jax.numpy as j
from jax import lax
import r803_wide_dent_closed_track_torus as ref
from r740_rolled_disk_seed import rule

A=ref.A
P=ref.period(24)
PI=np.pi
WIDTH=.20
AMPLITUDE=.0006
SLIP=.05


def radius_bump(x,xp):
    y=x/WIDTH
    z=xp.maximum(1.-y*y,0.)
    return z**6,-12*y*z**5/WIDTH,-12*z**4*(1.-11*y*y)/WIDTH**2


def station(x,phase):
    x=np.asarray(x,float)
    flat=x.ravel()
    xm=np.mod(flat,P)
    theta=ref.stations(xm,float(phase),24)
    cuts,tab=ref.table(float(phase),24)
    ii=np.clip(np.searchsorted(cuts,theta,side="right")-1,0,len(cuts)-2)
    pos=tab[ii]+ref.integrate(cuts[ii],theta,float(phase),24)
    gx,gy,gxx,gyy,gxxx,gyyy=ref.rates(theta,float(phase))
    speed=np.hypot(gx,gy);det=gx*gyy-gy*gxx
    k=det/speed**3
    ks=(gx*gyyy-gy*gxxx)/speed**4-3*det*(gx*gxx+gy*gyy)/speed**6
    t=np.stack((gx/speed,gy/speed,np.zeros_like(gx)),axis=-1)
    n=np.stack((gy/speed,-gx/speed,np.zeros_like(gx)),axis=-1)
    curve=np.stack((1+pos[:,0]+ref.dent(theta)[0],pos[:,1],np.zeros_like(gx)),axis=-1)
    co,si=np.cos(theta),np.sin(theta)
    angular=theta+np.arctan2(-si*gy-co*gx,-si*gx+co*gy)+2*PI*np.floor(flat/P)
    shape=x.shape
    return (curve.reshape(shape+(3,)),t.reshape(shape+(3,)),n.reshape(shape+(3,)),
            k.reshape(shape),ks.reshape(shape),angular.reshape(shape))


def prefix(x,q,c,eps,nodes,weights,xp):
    # Unsigned integral from 0 to x, with x in [0, .20].
    u=x*nodes
    g,gp,_=radius_bump(u,xp)
    amp=eps*xp.maximum(q,0.)**4
    z=1.+A*q+q*q*(amp*g+c)
    h=amp*gp
    speed=xp.sqrt(z*z+q*q*h*h)
    return x*xp.sum(weights*(amp*g+h*h/(speed+z)),axis=-1,keepdims=True)


@lru_cache(maxsize=16)
def angular_kernel(order):
    nodes,weights=map(j.asarray,rule(order))
    def row(v,eps,slip):
        q=j.cos(v)
        def eqn(c):
            return 2*j.pi*c+2*prefix(WIDTH,q,c,eps,nodes,weights,j).squeeze()
        def solve(f,initial):
            def each(i,c):
                y,d=jax.jvp(f,(c,),(j.ones_like(c),))
                return c-y/d
            return lax.fori_loop(0,5,each,initial)
        c=lax.custom_root(eqn,j.array(0.),solve,lambda g,b:b/g(j.ones_like(b)))
        b=eps*j.maximum(q,0.)**4
        beta=slip*j.sin(v)*j.maximum(q,0.)**4
        return j.stack((c,b,beta,eqn(c)))
    def jet(v,eps,slip):
        f=lambda u:row(u,eps,slip)
        return j.stack((f(v),jax.jacfwd(f)(v),jax.jacfwd(jax.jacfwd(f))(v)))
    return jax.jit(jax.vmap(jet,in_axes=(0,None,None)))


@lru_cache(maxsize=384)
def angular_words(phase,order,vwords):
    v=np.frombuffer(vwords,dtype="<f8")
    scale=np.sin(phase)**2
    chunks=[]
    for i in range(0,len(v),64):
        block=v[i:i+64]
        pad=np.pad(block,(0,64-len(block)),mode="edge")
        chunks.append(np.asarray(angular_kernel(order)(pad,AMPLITUDE*scale,SLIP*scale))[:len(block)])
    return np.concatenate(chunks)


def length(x,v,q,c,eps,order,phase):
    # The head remainder is periodic, while the first two summands use lifts.
    n,w=rule(order)
    turns=np.floor((x+P/2)/P)
    r=x-turns*P
    side=np.minimum(np.abs(r),WIDTH)
    def calc(d):return prefix(d[:,None],q[:,None],c[:,None],eps,n,w,np)[:,0]
    cut=calc(side)
    whole=calc(np.full_like(side,WIDTH))
    theta=station(x,phase)[-1]
    return x+(A*q+q*q*c)*theta+q*q*(2*turns*whole+np.sign(r)*cut)


@lru_cache(maxsize=16)
def longitudinal_angular_kernel(order):
    nodes,wt=map(j.asarray,rule(order))
    def row(x,v,theta,eps,c,cv,cvv):
        count=j.floor((x+P/2)/P)
        rr=x-count*P
        width=j.minimum(j.abs(rr),WIDTH)
        def fun(u):
            q=j.cos(u)
            d=u-v
            cj=c+d*cv+.5*d*d*cvv
            def K(y):return prefix(y,q,cj,eps,nodes,wt,j).squeeze()
            return x+(A*q+q*q*cj)*theta+q*q*(2*count*K(WIDTH)+j.sign(rr)*K(width))
        return j.stack((jax.jacfwd(fun)(v),jax.jacfwd(jax.jacfwd(fun))(v)))
    return jax.jit(jax.vmap(row,in_axes=(0,0,0,None,0,0,0)))


def chart_jet(s,v,phase=0.,order=24,details=False):
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float));shape=s.shape
    s=(s.ravel()+P/2)%P-P/2;v=v.ravel()
    us,ii=np.unique(s,return_inverse=True)
    _,_,_,k0,ks0,theta0=station(us,0.)
    k0,ks0,theta0=k0[ii],ks0[ii],theta0[ii]
    uq,jj=np.unique(v,return_inverse=True)
    ar=angular_words(float(phase),order,uq.astype("<f8").tobytes())[jj]
    c,b,beta,res=ar[:,0].T
    cv,bv,betav,_=ar[:,1].T
    cvv,bvv,betavv,_=ar[:,2].T
    q,si=np.cos(v),np.sin(v);eps=AMPLITUDE*np.sin(phase)**2
    target=s+A*q*theta0+beta
    # Use the whole physical period for each bracket. The signed target is
    # between -L0(v) and L0(v), even at the two original section cuts.
    lo=np.full_like(s,-P);hi=-lo
    x=s.copy()
    for step in range(10):
        val=length(x,v,q,c,eps,order,phase)-target
        lo=np.where(val<0,x,lo);hi=np.where(val>=0,x,hi)
        rr=(x+P/2)%P-P/2;g,gp,_=radius_bump(rr,np)
        k=station(x,phase)[3]
        rad=A+q*(b*g+c)
        slope=np.hypot(1+k*rad*q,q*b*gp)
        new=x-val/slope
        # Preserve an already converged interior physical root.
        x=np.where(np.abs(val)<2e-14,x,np.where((new>lo)&(new<hi),new,(lo+hi)/2))
    final=length(x,v,q,c,eps,order,phase)-target
    remaining=np.flatnonzero(np.abs(final)>8e-14)
    if len(remaining):
        # Safeguarded completion for all remaining monotone physical roots.
        ip=remaining
        left=lo[ip].copy();right=hi[ip].copy()
        for _ in range(50):
            mid=(left+right)/2
            err=length(mid,v[ip],q[ip],c[ip],eps,order,phase)-target[ip]
            left=np.where(err<0,mid,left);right=np.where(err>=0,mid,right)
        x[ip]=(left+right)/2
        final[ip]=length(x[ip],v[ip],q[ip],c[ip],eps,order,phase)-target[ip]
    center,t,n,k,ks,theta=station(x,phase)
    rr=(x+P/2)%P-P/2
    g,gp,gpp=radius_bump(rr,np)
    h=b*g+c;hv=bv*g+cv;hvv=bvv*g+cvv
    u=q*h;uv=-si*h+q*hv;uvv=-q*h-2*si*hv+q*hvv
    ux=q*b*gp;uxx=q*b*gpp;uxv=(-si*b+q*bv)*gp
    rad=A+u;z=1.+k*rad*q;zx=ks*rad*q+k*ux*q;zv=k*(uv*q-rad*si)
    speed=np.hypot(z,ux)
    sx=(z*zx+ux*uxx)/speed
    sv=(z*zv+ux*uxv)/speed
    # Fixed-xi angular derivatives of the actual physical length primitive.
    partial=[]
    for i in range(0,len(s),64):
        sl=slice(i,i+64);nrow=len(s[sl])
        pad=lambda a:np.pad(a[sl],(0,64-nrow),mode="edge")
        partial.append(np.asarray(longitudinal_angular_kernel(order)(
            pad(x),pad(v),pad(theta),eps,pad(c),pad(cv),pad(cvv)))[:nrow])
    lv,lvv=np.concatenate(partial).T
    target_s=1.+A*k0*q
    xs=target_s/speed
    xv=(-A*si*theta0+betav-lv)/speed
    xss=(A*q*ks0-sx*xs*xs)/speed
    xsv=(-A*si*k0-xs*(sx*xv+sv))/speed
    xvv=(-A*q*theta0+betavv-lvv-sx*xv*xv-2*sv*xv)/speed
    col=lambda a:a[:,None]
    up=np.array([0.,0.,1.])
    er=col(q)*n+col(si)*up;ephi=-col(si)*n+col(q)*up
    y=center+col(rad)*er
    yx=col(z)*t+col(ux)*er
    yv=col(uv)*er+col(rad)*ephi
    yxx=col(zx+k*q*ux)*t-col(k*z)*n+col(uxx)*er
    yxv=col(zv)*t+col(uxv)*er+col(ux)*ephi
    yvv=col(uvv-rad)*er+col(2*uv)*ephi
    pack=np.stack((y,col(xs)*yx,yv+col(xv)*yx,col(xs**2)*yxx+col(xss)*yx,
           col(xs)*(col(xv)*yxx+yxv)+col(xsv)*yx,
           yvv+col(2*xv)*yxv+col(xv**2)*yxx+col(xvv)*yx),axis=1)
    pack=pack.reshape(shape+(6,3))
    if details:
        return pack,{k:z.reshape(shape) for k,z in {"physical_xi":x,"height":u,"scalar_C":c,
                       "length_root_residual":res,"inverse_residual":final,
                       "normal_cosine":1./np.sqrt(1+(ux/z)**2+(uv/rad)**2)}.items()}
    return pack


def project_to_guide(points,phase):
    """Finite closest-station diagnostics, including actual station residual.

    A root with vanishing orthogonality residual and centerline distance
    below .22 belongs to the unique R803 centerline normal chart. Failed
    numerical roots are returned as failures and do not certify a bound.
    """
    p=np.asarray(points,float)
    if p.shape[-1]!=3:raise ValueError("expected world triples")
    shape=p.shape[:-1];p=p.reshape(-1,3)
    from scipy.spatial import cKDTree
    coarse=np.linspace(0,P,512,endpoint=False)
    centers=station(coarse,phase)[0]
    start=cKDTree(centers[:,:2]).query(p[:,:2],k=1)[1]
    s=coarse[start]
    for _ in range(12):
        curve,t,n,k,_,_=station(s,phase)
        dif=p-curve
        tangent=np.sum(dif*t,axis=1);normal=np.sum(dif*n,axis=1)
        slope=1+k*normal
        step=np.divide(tangent,slope,out=np.zeros_like(slope),where=np.abs(slope)>1e-9)
        s=np.mod(s+np.clip(step,-.1,.1),P)
    curve,t,n,_,_,_=station(s,phase)
    dif=p-curve;tangent=np.sum(dif*t,axis=1);normal=np.sum(dif*n,axis=1)
    radius=np.hypot(normal,p[:,2]);v=np.arctan2(p[:,2],normal)
    radial=n*np.cos(v[:,None])+np.array([0.,0.,1.])*np.sin(v[:,None])
    good=(np.abs(tangent)<1e-10)&(radius>1e-9)&(np.linalg.norm(dif,axis=1)<.22)
    return {"s":s.reshape(shape),"v":v.reshape(shape),"signed_distance":(radius-A).reshape(shape),
            "normal":radial.reshape(shape+(3,)),"station_residual":tangent.reshape(shape),
            "finite_normal_chart":good.reshape(shape)}
