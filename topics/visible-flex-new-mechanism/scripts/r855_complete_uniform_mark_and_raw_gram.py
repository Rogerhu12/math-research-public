"""Exact angular arclength construction, its finite representation and all material derivatives."""
import numpy as np


def dot(x,y):
    return np.sum(x*y,axis=-1)


def periodic(values,order):
    """Primitive anchored at the true reflection mark, or derivative of the same real interpolant."""
    n=values.shape[1]
    c=np.fft.rfft(values,axis=1)
    wave=np.arange(c.shape[1]).reshape((1,c.shape[1])+((1,)*(c.ndim-2)))
    if order==-1:
        c[:,0]=0
        c[:,1:]/=1j*wave[:,1:]
    elif order==1:
        c*=1j*wave
    else:
        raise ValueError(order)
    if n%2==0:c[:,-1]=0
    v=np.fft.irfft(c,n=n,axis=1)
    return v-v[:,:1] if order==-1 else v


def measure(patch,q):
    if len(patch.s)%2==0:raise ValueError("use odd equispaced angular nodes for the finite mark")
    Y,m,D=patch.field(q)
    y,yt,ys,ytt,yts,yss,ytts=Y
    v=np.linalg.norm(ys,axis=2)
    if np.min(v)<=1.e-9 or not np.isfinite(v).all():
        raise ValueError('vanishing angular tangent')
    T=ys/v[...,None]
    vt=dot(T,yts)
    w,wt,b,wtt,bt,bs,btt=patch.gauge
    bm=b.mean(axis=1);R=v.mean(axis=1)/bm;Rt=(vt.mean(axis=1)-R*bt.mean(axis=1))/bm
    I=R[:,None]*wt+periodic(vt-v*(Rt/R)[:,None]-R[:,None]*bt,-1)
    mean_remainder=(v-R[:,None]*b).mean(axis=1)
    W=v-mean_remainder[:,None];vW=v/W
    world_speed=R[:,None]*vW
    Ut=yt-(I*vW)[...,None]*T
    k=dot(Ut,T)
    a=dot(Ut,Ut)/m[:,None]**2-1
    f=k*world_speed/(m*D)[:,None]
    h=(world_speed/D[:,None])**2-1
    G=np.stack((a,np.sqrt(2)*f,h),axis=-1)
    eig=np.abs((a+h)/2)+np.hypot((a-h)/2,f)
    i=np.unravel_index(np.argmax(eig),eig.shape)
    beta=w+periodic(v-R[:,None]*b,-1)/R[:,None]
    V=yt-dot(yt,T)[...,None]*T
    normal_s=(yss-T*dot(T,yss)[...,None])/v[...,None]**2
    A=dot(V,V);B=dot(V,normal_s)
    angular_mean=lambda X:np.mean(W*X,axis=1)/W.mean(axis=1)
    return dict(Y=Y,m=m,D=D,v=v,W=W,vW=vW,world_speed=world_speed,mark_mean_remainder=mean_remainder,T=T,vt=vt,R=R,Rt=Rt,I=I,Ut=Ut,k=k,
                residual=G.reshape(-1),peak=float(eig[i]),rms=float(np.sqrt(np.mean(G**2))),
                witness=[float(patch.t[i[0]]),float(patch.s[i[1]]),float(beta[i])],
                beta=beta,physical_mean_A=angular_mean(A),physical_mean_B=angular_mean(B),
                radial_spread_A=float(np.max(np.abs(A-angular_mean(A)[:,None]))),
                radial_spread_B=float(np.max(np.abs(B-angular_mean(B)[:,None]))),
                markspeed_discrete_lower=float((W/R[:,None]).min()),raw_world_speed_min=float(v.min()),
                horizontal_jacobian_min=float(np.min(yt[...,0]*ys[...,1]-yt[...,1]*ys[...,0])))


def columns(patch,z,start,end):
    d,dlm,dlD=patch.direction(start,end)
    dt,ds,dts=d
    Y,m,D,v,T,vt,R,Rt,I,Ut,k=(z[key] for key in ('Y','m','D','v','T','vt','R','Rt','I','Ut','k'))
    dd=lambda x,y:np.einsum('tsc,tscl->tsl',x,y)
    dv=dd(T,ds);dT=(ds-T[...,None]*dv[:,:,None,:])/v[:,:,None,None]
    dvt=dd(Y[4],dT)+dd(T,dts)
    b=patch.gauge[2];bt=patch.gauge[4];bm=b.mean(axis=1)
    dR=dv.mean(axis=1)/bm[:,None];dRt=(dvt.mean(axis=1)-bt.mean(axis=1)[:,None]*dR)/bm[:,None]
    rat=Rt/R;drat=(dRt-rat[:,None]*dR)/R[:,None]
    dI=dR[:,None,:]*patch.gauge[1][...,None]+periodic(dvt-dv*rat[:,None,None]-v[...,None]*drat[:,None,:]-bt[...,None]*dR[:,None,:],-1)
    W=z["W"];vW=z["vW"];speed=z["world_speed"]
    dW=dv-(dv-b[:,:,None]*dR[:,None,:]).mean(axis=1)[:,None,:]
    dlogvW=dv/v[...,None]-dW/W[...,None]
    dlworld=(dR/R[:,None])[:,None,:]+dlogvW
    dU=dt-T[...,None]*(vW[...,None]*(dI+I[...,None]*dlogvW))[:,:,None,:]-(I*vW)[:,:,None,None]*dT
    dk=dd(T,dU)+dd(Ut,dT)
    da=2*dd(Ut,dU)/m[:,None,None]**2-2*dot(Ut,Ut)[:,:,None]*dlm[:,None,:]/m[:,None,None]**2
    df=(speed/(m*D)[:,None])[...,None]*(dk+k[...,None]*(dlworld-(dlm+dlD)[:,None,:]))
    dg=2*((speed/D[:,None])**2)[...,None]*(dlworld-dlD[:,None,:])
    return np.stack((da,np.sqrt(2)*df,dg),axis=2).reshape(len(z['residual']),end-start)


def six(patch,z):
    Y,R,Rt,v,vt,T,I=(z[k] for k in ('Y','R','Rt','v','vt','T','I'))
    y,yt,ys,ytt,yts,yss,ytts=Y
    R=R[:,None];Rt=Rt[:,None]
    w,wt,b,wtt,bt,bs,btt=patch.gauge
    vtt=(dot(yts,yts)-vt*vt)/v+dot(T,ytts)
    mean=lambda u:u.mean(axis=1,keepdims=True)
    Rtt=(mean(vtt)-R*mean(btt)-2*Rt*mean(bt))/mean(b)
    beta_t=I/R
    beta_tt=wtt+periodic(vtt-v*Rtt/R-R*btt,-1)/R-2*Rt/R*(beta_t-wt+periodic(bt,-1))
    b_s=z["W"]/R;b_ss=bs+periodic(v/R-b,1)
    db=(vt-v*Rt/R)/R;b_ts=db-mean(db-bt)
    st=-beta_t/b_s;sp=1/b_s
    stt=-(beta_tt+2*b_ts*st+b_ss*st**2)/b_s
    stp=-(b_ts+b_ss*st)*sp/b_s
    spp=-b_ss*sp**2/b_s
    q=lambda a:a[...,None]
    return np.stack((y,yt+q(st)*ys,q(sp)*ys,
              ytt+2*q(st)*yts+q(st**2)*yss+q(stt)*ys,
              q(sp)*yts+q(sp*st)*yss+q(stp)*ys,q(sp**2)*yss+q(spp)*ys))


def positive_interpolant_floor(patch,z):
    """Lower bound for every angle of this finite arclength interpolant at each supplied t."""
    v=z['v'];R=z['R'];b=patch.gauge[2]
    n=v.shape[1];j=np.arange(n//2+1);c=np.fft.rfft(v-R[:,None]*b,axis=1)/n
    weights=np.full(len(j),2.);weights[0]=1.
    if n%2==0:weights[-1]=1.
    from r855_balanced_enneper_world_source import ghost
    a=ghost(patch.t)[0]**2/3
    gauge_bound=64*a*(1+a)/(1-a)**3*patch.switch[0][:,0]
    second=gauge_bound*R+np.sum(np.abs(c)*j[None,:]**2*weights[None,:],axis=1)
    return z["W"].min(axis=1)-second*(2*np.pi/n)**2/8
