"""R807 full-circle transverse coordinate fields and the regular scalar length lock."""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from jax import lax
import r807_longitude_locked_normal_graph as guide

P=guide.P
A=guide.A
PI=np.pi


def keys(m,k,family):
    bands=(0,1) if family=="localized-transverse" else (0,)
    return [(i,h,si,sh,b) for b in bands for i in range(m+1) for h in range(k+1)
            for si in range(1+(i>0)) for sh in range(1+(h>0))]


def free(axes):
    a=np.asarray(axes)
    even=(a[:,2]+a[:,3])%2==0
    beta=(a[:,0]==0)&(a[:,3]==1)&(a[:,4]==0)
    return np.stack((even,~even,beta),axis=-1)


def ramp(x):
    y=j.clip(x,0.,1.)
    return y**4*(35.+y*(-84.+y*(70.-20.*y)))


def windows(x,v):
    s=(x+P/2)%P-P/2
    av=j.abs(v%(2*PI)-PI)
    m=1.-(1.-ramp((j.abs(s)-.248)/.20))*(1.-ramp((av-.10)/.28))
    # Zeros of this second factor are isolated pairs of material labels.
    marker=1.-j.exp(-(j.sin(2*PI*x/P)/.18)**2-(1.-j.cos(v))/.06)
    wb=ramp((av-.10)/.28)
    return m*marker,wb


def theta_jet(theta,k,ks):
    return j.stack((theta,k,ks),axis=-1)


def words(v,phase):
    v=np.asarray(v,dtype="<f8").ravel()
    ar=guide.angular_words(float(phase),24,v.tobytes())
    return ar.copy()


def raw_factory(axes,family):
    a=np.array(axes)
    m,k,si,sk,band=map(j.asarray,a.T)
    freedom=j.asarray(free(axes))
    def value(x,v,c,coef,v0,ar):
        shift=v-v0
        angular=ar[0]+shift*ar[1]+.5*shift**2*ar[2]
        old_c,old_amp,beta0,_=angular
        q=j.cos(v);sn=j.sin(v)
        r=(x+P/2)%P-P/2
        bump=guide.radius_bump(r,j)[0]
        base=A+q*(old_amp*bump+old_c)
        zeta=2*PI*x/P
        sx=j.where(si,j.sin(m*zeta),j.cos(m*zeta))
        sv=j.where(sk,j.sin(k*v),j.cos(k*v))
        window,wb=windows(x,v)
        local=j.exp(-((1+j.cos(zeta))/.20)**2)+.65*j.exp(-(q/.34)**2)
        phi=sx*sv*j.where(band,local,1.)
        coef=coef*freedom
        perturb=window*(phi@coef[:,:2])
        if family=="polar-released":
            rad=base+perturb[0]
            angle=v+perturb[1]/A
            transverse=j.stack((rad*j.cos(angle),rad*j.sin(angle)))
        else:
            transverse=base*j.stack((q,sn))+perturb
        # Physical n direction supplies length sensitivity at q=0 as well.
        transverse=transverse.at[0].add(window*c)
        beta=beta0+wb*(sv@coef[:,2])
        return transverse,beta
    return value


def hermite_weights(xs,nodes,xp):
    # Integrated cubic Hermite interpolation of longitude speed defect.
    # Value and first derivative of the interpolant agree at every node.
    x=xp.asarray(xs)
    turns=xp.floor(x/P)
    r=x-turns*P
    i=xp.clip(xp.searchsorted(nodes,r,side="right")-1,0,len(nodes)-2)
    ds=nodes[i+1]-nodes[i]
    y=(r-nodes[i])/ds
    ww=xp.stack((ds*(y-y**3+.5*y**4),ds*(y**3-.5*y**4),
                 ds**2*(.5*y**2-(2./3)*y**3+.25*y**4),
                 ds**2*(-y**3/3+.25*y**4)),axis=-1)
    wd=xp.stack((1-3*y**2+2*y**3,3*y**2-2*y**3,
                 ds*(y-2*y**2+y**3),ds*(-y**2+y**3)),axis=-1)
    wdd=xp.stack(((-6*y+6*y**2)/ds,(6*y-6*y**2)/ds,
                   1-4*y+3*y**2,-2*y+3*y**2),axis=-1)
    return turns,i,ww,wd,wdd


def periodic_repair(x,xp):
    # Lifted angular length discrepancy is also reported before removal.
    # The physical numerical chart keeps the full s period even if a scalar
    # Newton residual is nonzero. Its actual d/ds is charged in all Gram rows.
    turns=xp.floor(x/P);r=x-turns*P
    width=P-.60;y=xp.clip((r-.30)/width,0.,1.)
    z=y**4*(35.+y*(-84.+y*(70.-20.*y)))
    dz=140*y**3*(1-y)**3/width
    ddz=420*y*y*(1-y)**2*(1-2*y)/width**2
    return z,dz,ddz


def primitives(x,nodes,d,dd,xp):
    h=nodes[1:]-nodes[:-1]
    panels=.5*h*(d[1:]+d[:-1])+h*h*(dd[:-1]-dd[1:])/12.
    prefix=xp.concatenate((xp.zeros((1,),dtype=d.dtype),xp.cumsum(panels)))
    turn,i,w,wd,wdd=hermite_weights(x,nodes,xp)
    z=xp.stack((d[i],d[i+1],dd[i],dd[i+1]),axis=-1)
    zz,zx,zxx=periodic_repair(x,xp)
    return (prefix[i]+xp.sum(w*z,axis=-1)-zz*prefix[-1],
            xp.sum(wd*z,axis=-1)-zx*prefix[-1],xp.sum(wdd*z,axis=-1)-zxx*prefix[-1])


@lru_cache(maxsize=96)
def bank(phase,n):
    tab=guide.ref.table(float(phase),24)[1][:,2]
    rem=tab[(tab>0)&(tab<P)]
    e=np.array([.0,.20,.248,.448,P/2,P-.448,P-.248,P-.20,P])
    all_cuts=np.clip(np.r_[np.linspace(0.,P,n+1),rem,e],0.,P)
    half=np.unique(np.minimum(all_cuts,P-all_cuts))
    half=half[np.r_[True,np.diff(half)>1e-11]]
    half=half[half<P/2-1e-11]
    cuts=np.r_[half,P/2,P-half[::-1]]
    _,_,_,k,ks,theta=guide.station(cuts,float(phase))
    return cuts,k,ks,theta


def quintu(x,nodes,theta,k,ks):
    # A smooth, increasing initial-curve turning table is used only in the
    # training inverse; the independent actual material evaluator uses R803.
    turns=j.floor(x/P);r=x-turns*P
    i=j.clip(j.searchsorted(nodes,r,side="right")-1,0,len(nodes)-2)
    dx=nodes[i+1]-nodes[i];u=(r-nodes[i])/dx
    y0=theta[i];d0=k[i]*dx;a0=.5*ks[i]*dx**2
    y=theta[i+1]-y0-d0-a0
    d=k[i+1]*dx-d0-2*a0
    a=ks[i+1]*dx**2-2*a0
    return 2*PI*turns+y0+d0*u+a0*u**2+(10*y-4*d+.5*a)*u**3+(-15*y+7*d-a)*u**4+(6*y-3*d+.5*a)*u**5


def inverse_initial(value,v,station):
    nodes,k,ks,theta=station
    fn=lambda s:s+A*j.cos(v)*quintu(s,nodes,theta,k,ks)-value
    def solve(f,x):
        def it(i,z):
            val,der=jax.jvp(f,(z,),(j.ones_like(z),))
            return z-val/j.maximum(der,.20)
        return lax.fori_loop(0,7,it,x)
    return lax.custom_root(fn,value,solve,lambda g,b:b/g(j.ones_like(b)))


@lru_cache(maxsize=80)
def kernels(m,k,family):
    axes=keys(m,k,family);value=raw_factory(axes,family)
    def transverse(x,v,c,z,v0,ar):return value(x,v,c,z,v0,ar)[0]
    dx=jax.jacfwd(transverse,argnums=0)
    dxx=jax.jacfwd(dx,argnums=0)
    rawbank=jax.vmap(lambda x,v,c,z,v0,ar:(transverse(x,v,c,z,v0,ar),dx(x,v,c,z,v0,ar),
                                           dxx(x,v,c,z,v0,ar)),in_axes=(0,None,None,None,None,None))
    def speed(x,kk,ks,v,c,z,v0,ar):
        u,ux,uxx=rawbank(x,v,c,z,v0,ar)
        j0=1.+kk*u[:,0]
        jx=ks*u[:,0]+kk*ux[:,0]
        vsq=j.sum(ux**2,axis=-1)
        lam=j.sqrt(j0*j0+vsq)
        val=kk*(u[:,0]-A*j.cos(v))+vsq/(lam+j0)
        dvx=(j0*jx+j.sum(ux*uxx,axis=-1))/lam-A*j.cos(v)*ks
        return val.at[-1].set(val[0]),dvx.at[-1].set(dvx[0])
    def line(v,z,v0,ar,bankdata):
        x,kk,ks,_=bankdata
        def integral(c):
            g,gx=speed(x,kk,ks,v,c,z,v0,ar)
            ds=x[1:]-x[:-1]
            return j.sum(.5*ds*(g[1:]+g[:-1])+ds**2*(gx[:-1]-gx[1:])/12.)
        def solve(f,start):
            def it(i,c):
                y,dd=jax.jvp(f,(c,),(j.ones_like(c),))
                sign=j.where(dd>=0.,1.,-1.)
                return c-j.clip(y/(sign*j.maximum(j.abs(dd),1e-7)),-.025,.025)
            return lax.fori_loop(0,9,it,start)
        c=lax.custom_root(integral,j.array(0.),solve,lambda g,b:b/g(j.ones_like(b)))
        g,gx=speed(x,kk,ks,v,c,z,v0,ar)
        val,slope=jax.jvp(integral,(c,),(j.ones_like(c),))
        beta=value(j.array(0.),v,c,z,v0,ar)[1]
        return j.concatenate((j.stack((c,beta,val,slope)),g,gx))
    def material(x,v,c,cv,cvv,z,v0,ar):
        def pos(a):
            xx,vv=a
            delta=vv-v
            cc=c+cv*delta+.5*cvv*delta**2
            return transverse(xx,vv,cc,z,v0,ar)
        a=j.stack((x,v));p=pos(a);d=jax.jacfwd(pos)(a);dd=jax.jacfwd(jax.jacfwd(pos))(a)
        return j.stack((p,d[:,0],d[:,1],dd[:,0,0],dd[:,0,1],dd[:,1,1]))
    def linejet(v,z,ar,bd):
        fn=lambda u:line(u,z,v,ar,bd)
        val,der=jax.jvp(fn,(v,),(j.ones_like(v),))
        return j.stack((val,der,jax.jvp(lambda u:jax.jvp(fn,(u,),(j.ones_like(u),))[1],
                                       (v,),(j.ones_like(v),))[1]))
    mapped=jax.jit(jax.vmap(material,in_axes=(0,0,0,0,0,None,0,0)))
    return line,linejet,jax.jit(linejet),mapped,material


def spatial(jets,world):
    center,t,n,kk,ks,_=world
    up=np.array([0.,0.,1.])
    p,x,v,xx,xv,vv=np.moveaxis(np.asarray(jets),-2,0)
    X,Z=p.T
    J=1.+kk*X
    col=lambda a:a[:,None]
    Y=center+col(X)*n+col(Z)*up
    Yx=col(J)*t+col(x[:,0])*n+col(x[:,1])*up
    Yv=col(v[:,0])*n+col(v[:,1])*up
    Yxx=col(ks*X+2*kk*x[:,0])*t+col(xx[:,0]-kk*J)*n+col(xx[:,1])*up
    Yxv=col(kk*v[:,0])*t+col(xv[:,0])*n+col(xv[:,1])*up
    Yvv=col(vv[:,0])*n+col(vv[:,1])*up
    return (Y,Yx,Yv,Yxx,Yxv,Yvv)


@lru_cache(maxsize=512)
def one_line(phase,m,k,family,n,v,zbytes):
    axes=keys(m,k,family)
    coef=np.frombuffer(zbytes,dtype="<f8").reshape(len(axes),3)
    a=words([v],phase)[0]
    info=kernels(m,k,family)[2](j.asarray(v),j.asarray(coef),j.asarray(a),
                                 tuple(map(j.asarray,bank(phase,n))))
    return np.asarray(info)


def split_info(info,n):
    return info[...,:4],info[...,4:4+n],info[...,4+n:]


def angle_world(angle,t):
    # The unknown is the actual guide normal-angle parameter here. Its
    # physical arclength is a single call to the unchanged R803 quadrature,
    # eliminating an inner 44-step arclength inversion in every outer step.
    lifted=np.floor(angle/(2*PI))
    theta=np.mod(angle,2*PI)
    cuts,tab=guide.ref.table(float(t),24)
    ix=np.clip(np.searchsorted(cuts,theta,side="right")-1,0,len(cuts)-2)
    row=tab[ix]+guide.ref.integrate(cuts[ix],theta,float(t),24)
    gx,gy,gxx,gyy,gxxx,gyyy=guide.ref.rates(theta,float(t))
    speed=np.hypot(gx,gy);det=gx*gyy-gy*gxx
    k=det/speed**3
    ks=(gx*gyyy-gy*gxxx)/speed**4-3*det*(gx*gxx+gy*gyy)/speed**6
    zeros=np.zeros_like(gx)
    tan=np.stack((gx/speed,gy/speed,zeros),axis=-1)
    normal=np.stack((gy/speed,-gx/speed,zeros),axis=-1)
    ctr=np.stack((1+row[:,0]+guide.ref.dent(theta)[0],row[:,1],zeros),axis=-1)
    co,si=np.cos(theta),np.sin(theta)
    turning=angle+np.arctan2(-si*gy-co*gx,-si*gx+co*gy)
    return lifted*P+row[:,2],speed,(ctr,tan,normal,k,ks,turning)


def actual(s,v,t,coef,spec,family,detail=False):
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float));shape=s.shape
    s=(s.ravel()+P/2)%P-P/2;v=v.ravel()
    m,k,n=spec["s_modes"],spec["v_modes"],spec["nodes"]
    if t==0. and not detail:return guide.ref.chart_jet(s,v,0.,24).reshape(shape+(6,3))
    bd=bank(float(t),n);nodes=bd[0]
    coef=np.ascontiguousarray(coef,dtype="<f8")
    uv,vi=np.unique(v,return_inverse=True)
    line=np.stack([one_line(float(t),m,k,family,n,float(y),coef.tobytes()) for y in uv])
    heads,d,d1=split_info(line,len(nodes))
    extra=words(uv,float(t))[vi]
    us,si=np.unique(s,return_inverse=True)
    world0=guide.station(us,0.)
    kk0,ks0,th0=(world0[jj][si] for jj in (3,4,5))
    q,sn=np.cos(v),np.sin(v)
    c,beta,res,slope=heads[vi,0,:].T
    cv,bv=heads[vi,1,:2].T;cvv,bvv=heads[vi,2,:2].T
    target=s+A*q*th0+beta
    def integral(xx,index):
        turn,ii,w,wd,wdd=hermite_weights(xx,nodes,np)
        ds=nodes[1:]-nodes[:-1]
        a=d[:,index];b=d1[:,index]
        sums=np.c_[np.zeros(len(uv)),np.cumsum(.5*ds*(a[:,1:]+a[:,:-1])+
                        ds**2*(b[:,:-1]-b[:,1:])/12.,axis=1)]
        zz=np.stack([a[vi,ii],a[vi,ii+1],b[vi,ii],b[vi,ii+1]],axis=-1)
        pr,prx,prxx=periodic_repair(xx,np)
        end=sums[vi,-1]
        return (sums[vi,ii]+np.sum(w*zz,axis=-1)-pr*end,
                np.sum(wd*zz,axis=-1)-prx*end,np.sum(wdd*zz,axis=-1)-prxx*end)
    def target_equation(angle):
        xx,angular_speed,ww=angle_world(angle,float(t))
        zz,zx,_=integral(xx,0)
        return xx+A*q*ww[5]+zz-target,(1+A*q*ww[3]+zx)*angular_speed
    lo=np.full_like(s,-2*PI);hi=-lo;angle=th0.copy()
    for i in range(11):
        val,speed=target_equation(angle)
        if np.all(np.abs(val)<5e-14):break
        lo=np.where(val<0,angle,lo);hi=np.where(val>=0,angle,hi)
        new=angle-val/np.maximum(speed,1e-8)
        angle=np.where(np.abs(val)<5e-14,angle,np.where((new>lo)&(new<hi),new,.5*(lo+hi)))
    iv,_=target_equation(angle)
    if np.any(np.abs(iv)>2e-13):
        bad=np.abs(iv)>2e-13
        for i in range(48):
            mid=(lo+hi)/2
            val,_=target_equation(mid)
            lo=np.where((val<0)&bad,mid,lo);hi=np.where((val>=0)&bad,mid,hi)
        angle=np.where(bad,.5*(lo+hi),angle)
        iv,_=target_equation(angle)
    xx,_,world=angle_world(angle,float(t))
    _,px,pxx=integral(xx,0)
    pv,pxv,_=integral(xx,1);pvv,_,_=integral(xx,2)
    lam=1+A*q*world[3]+px;lx=A*q*world[4]+pxx
    lv=-A*sn*world[5]+pv;lxv=-A*sn*world[3]+pxv;lvv=-A*q*world[5]+pvv
    if np.any(lam<=0.) or np.max(np.abs(iv))>2e-9:
        raise FloatingPointError("independent longitudinal inverse has nonpositive local derivative or unresolved root")
    xs=(1+A*q*kk0)/lam
    xv=(-A*sn*th0+bv-lv)/lam
    xss=(A*q*ks0-lx*xs**2)/lam
    xsv=(-A*sn*kk0-xs*(lx*xv+lxv))/lam
    xvv=(-A*q*th0+bvv-lvv-lx*xv**2-2*lxv*xv)/lam
    rng=range(0,len(v),64);chunk=[]
    material=kernels(m,k,family)[3]
    for i in rng:
        sl=slice(i,i+64);num=len(v[sl])
        pad=lambda a:np.pad(a[sl],(0,64-num),mode="edge")
        ee=np.pad(extra[sl],((0,64-num),(0,0),(0,0)),mode="edge")
        chunk.append(np.asarray(material(pad(xx),pad(v),pad(c),pad(cv),pad(cvv),coef,pad(v),ee))[:num])
    raw=np.concatenate(chunk)
    Y,Yx,Yv,Yxx,Yxv,Yvv=spatial(raw,world)
    col=lambda a:a[:,None]
    jj=np.stack((Y,col(xs)*Yx,Yv+col(xv)*Yx,col(xs**2)*Yxx+col(xss)*Yx,
                  col(xs)*(col(xv)*Yxx+Yxv)+col(xsv)*Yx,
                  Yvv+col(2*xv)*Yxv+col(xv*xv)*Yxx+col(xvv)*Yx),axis=1).reshape(shape+(6,3))
    if not detail:return jj
    yspeed=np.linalg.norm(Yx,axis=-1)
    cross=np.cross(Yx,Yv)
    shear=np.sum(Yx*Yv,axis=-1)/yspeed+yspeed*xv
    normal=cross/np.maximum(np.linalg.norm(cross,axis=-1),1e-16)[:,None]
    rad=np.linalg.norm(raw[:,0],axis=-1)
    er=(raw[:,0,0,None]*world[2]+raw[:,0,1,None]*np.array([0.,0.,1.]))/np.maximum(rad,1e-16)[:,None]
    data={"C":c,"C_equation":res,"C_slope":slope,"transport_residual":iv,
          "true_speed_minus_numerical":yspeed-lam,"signed_transport_speed":lam,"material_d":shear/A,
          "material_j":np.linalg.norm(cross,axis=-1)/(yspeed*A)-1.,
          "guide_height":rad-A,"centerline_radius":rad,"guide_normal_cosine":np.sum(normal*er,axis=-1)}
    return jj,{a:b.reshape(shape) for a,b in data.items()}


@lru_cache(maxsize=32)
def quadrature_bank(phase,n,order):
    nodes=bank(phase,n)[0]
    q,w=guide.rule(order)
    scale=np.diff(nodes)
    x=(nodes[:-1,None]+scale[:,None]*q).ravel()
    weights=(scale[:,None]*w).ravel()
    k=guide.station(x,float(phase))[3]
    return x,weights,k


@lru_cache(maxsize=32)
def independent_length_kernel(m,k,family):
    val=raw_factory(keys(m,k,family),family)
    def at(x,v,c,words,ar):
        fun=lambda y:val(y,v,c,words,v,ar)[0]
        p,dx=jax.jvp(fun,(x,),(j.ones_like(x),))
        w,wx=jax.jvp(lambda y:windows(y,v)[0],(x,),(j.ones_like(x),))
        return p,dx,w,wx
    row=jax.vmap(at,in_axes=(0,None,None,None,None))
    def whole(x,wt,kap,v,c,coef,ar):
        p,px,w,wx=row(x,v,c,coef,ar)
        z=1+kap*p[:,0];vel2=j.sum(px**2,axis=1);lam=j.sqrt(z*z+vel2)
        err=kap*(p[:,0]-A*j.cos(v))+vel2/(lam+z)
        deriv=(z*kap*w+px[:,0]*wx)/lam
        return j.stack((wt@err,wt@deriv,j.min(z),j.min(lam)))
    return jax.jit(whole)


def independent_length(v,t,coef,spec,family):
    m,k,n,order=(spec[key] for key in ("s_modes","v_modes","nodes","audit_order"))
    x,wt,kap=map(j.asarray,quadrature_bank(float(t),n,order))
    coeff=np.asarray(coef,dtype="<f8").tobytes()
    out=[]
    fn=independent_length_kernel(m,k,family)
    for vv,ar in zip(v,words(v,float(t))):
        c=one_line(float(t),m,k,family,n,float(vv),coeff)[0,0]
        out.append(np.asarray(fn(x,wt,kap,j.asarray(vv),j.asarray(c),j.asarray(coef),j.asarray(ar))))
    return np.stack(out)
