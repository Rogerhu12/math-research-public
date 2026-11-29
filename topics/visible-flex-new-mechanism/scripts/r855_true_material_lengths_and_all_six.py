"""Evaluate the same deformed material at prescribed physical angles and differentiate its inverse mark."""
import numpy as np
from r855_balanced_enneper_world_source import Patch,ghost,package,unpack
from r855_complete_uniform_mark_and_raw_gram import measure,dot,positive_interpolant_floor

def coeff(v):
    return np.fft.rfft(v,axis=1)[:,1:]/v.shape[1]

def read(c,E,order):
    k=np.arange(1,c.shape[1]+1)
    A=(E-1)/(1j*k) if order==-1 else E*(1j*k)**order
    return 2*np.einsum('tpk,tk...->tp...',A,c,optimize=True).real


def inverse_grid(p,z,phi):
    w,wt,b,wtt,bt,bs,btt=p.gauge
    v=z['v'];R=z['R'][:,None];Rt=z['Rt'][:,None];vt=z['vt']
    floor=positive_interpolant_floor(p,z)
    if floor.min()<=1.e-10:raise ValueError('nonpositive finite marking bound')
    c=coeff(v/R-b);k=np.arange(1,c.shape[1]+1)
    t=p.t[:,None];a=ghost(t)[0]**2/3;gate=p.switch[0]
    target=np.broadcast_to(phi[None,:],(len(p.t),len(phi))).copy()
    lo=np.zeros_like(target);hi=np.full_like(target,2*np.pi);s=target.copy()
    for j in range(52):
        w=1-a*np.exp(-4j*s);E=np.exp(1j*s[...,None]*k)
        delta=(s-target)+gate*np.angle(w)+read(c,E,-1)
        if np.max(abs(delta))<2e-14:break
        b=1+gate*(4j*a*np.exp(-4j*s)/w).imag+read(c,E,0)
        if np.min(b)<=0:raise ValueError('finite arclength mark folds')
        lo=np.where(delta<0,s,lo);hi=np.where(delta>0,s,hi)
        n=s-delta/b
        s=np.where(abs(delta)<1e-14,s,np.where((n>lo)&(n<hi),n,(lo+hi)/2))
    E=np.exp(1j*s[...,None]*k)
    f=Patch(p.t,s,p.degree,p.design_degree,p.net,p.tail)
    error=np.max(abs(f.gauge[0]+read(c,E,-1)-target))
    if error>4e-12:raise ArithmeticError('true material angular inverse unresolved')
    return f,E,c,float(error),float(floor.min())


def physical(p,q,phi):
    z=measure(p,q)
    f,E,c,err,floor=inverse_grid(p,z,np.asarray(phi))
    Y,m,D=f.field(q)
    w,wt,b,wtt,bt,bs,btt=p.gauge
    W,Wt,B,Wtt,Bt,Bs,Btt=f.gauge
    v=z['v'];vt=z['vt'];R=z['R'][:,None];Rt=z['Rt'][:,None]
    y,yt,ys,ytt,yts,yss,_=Y
    raw=z['Y'];T0=z['T']
    mean=lambda v:v.mean(axis=1,keepdims=True)
    vtt=(dot(raw[4],raw[4])-vt**2)/v+dot(T0,raw[6])
    Rtt=(mean(vtt)-R*mean(btt)-2*Rt*mean(bt))/mean(b)
    h1=(vt-v*Rt/R)/R
    h2=(vtt-v*Rtt/R)/R-2*(Rt/R)*h1
    ct=coeff(h1-bt)
    bs0=B+read(c,E,0)
    bss=Bs+read(c,E,1)
    bts=Bt+read(ct,E,0)
    bT=Wt+read(ct,E,-1)
    bTT=Wtt+read(coeff(h2-btt),E,-1)
    if bs0.min()<=0:raise ValueError('nonpositive actual marked speed')
    st=-bT/bs0;sp=1/bs0
    stt=-(bTT+2*bts*st+bss*st**2)/bs0
    stp=-(bts+bss*st)*sp/bs0
    spp=-bss*sp**2/bs0
    qv=lambda a:a[...,None]
    U=yt+qv(st)*ys;V=qv(sp)*ys
    F=np.stack((y,U,V,ytt+2*qv(st)*yts+qv(st**2)*yss+qv(stt)*ys,
                qv(sp)*yts+qv(st*sp)*yss+qv(stp)*ys,qv(sp**2)*yss+qv(spp)*ys))
    m=m[:,None];D=D[:,None]
    a=dot(U,U)/m**2-1;f0=dot(U,V)/(m*D);h=dot(V,V)/D**2-1
    residual=np.stack((a,np.sqrt(2)*f0,h),axis=-1)
    eig=abs((a+h)/2)+np.hypot((a-h)/2,f0);i=np.unravel_index(np.argmax(eig),eig.shape)
    weights=np.zeros(len(p.t));dt=np.diff(p.t)
    weights[:-1]+=dt/2;weights[1:]+=dt/2
    if p.t[0]!=0. or p.t[-1]!=1. or np.min(dt)<=0:raise ValueError('true meridian quadrature endpoints')
    actual=weights@np.linalg.norm(U,axis=-1);target=float(weights@m[:,0])
    length_scale=np.sqrt(3*len(weights))/p.net['reference_length']
    full=np.r_[residual.ravel(),length_scale*(actual-target)]
    return dict(residual=full,six=F,sigma=f.s,raw_world=Y,meridian_weights=weights,length_row_scale=length_scale,
                meridian_target_on_this_lattice=target,actual_material_meridian_lengths=actual,
                meridian_length_error_max=float(np.max(abs(actual-target))),
                meridian_length_range=[float(np.min(actual)),float(np.max(actual))],
                peak=float(eig[i]),component_peaks=np.max(abs(residual),axis=(0,1)),
                rms=float(np.sqrt(np.mean(residual**2))),
                witness=[float(p.t[i[0]]),float(phi[i[1]]),float(f.s[i])],
                inverse_error=err,ideal_inverse_angle_error_bound=err/np.min(positive_interpolant_floor(p,z)/z["R"]),mark_floor=floor,raw=z,st=st,sp=sp,bs0=bs0,bT=bT,
                bts=bts,bss=bss,chart=E,angular_map_c=c,target_tables=package(f),
                m=m[:,0],design_radius=D[:,0],curvature_angular_G_defect=float(np.max(abs(h))))


def derivative(p,q,result,start,end):
    z=result['raw'];E=result['chart'];f=unpack(result['target_tables'])
    raw,dm,dD=p.direction(start,end);target,_,_=f.direction(start,end)
    dyt,dys,_=target
    _,rs,rts=raw
    Y=result['raw_world'];ys=Y[2];yts=Y[4];yss=Y[5]
    old=z['Y'];T0=z['T'];v=z['v'];vt=z['vt'];R=z['R'][:,None];Rt=z['Rt'][:,None]
    b=p.gauge[2];bt=p.gauge[4];bm=b.mean(axis=1)
    dd=lambda a,b:np.einsum('tsc,tscl->tsl',a,b)
    dv=dd(T0,rs);dT=(rs-T0[...,None]*dv[:,:,None,:])/v[:,:,None,None]
    dvt=dd(T0,rts)+dd(old[4],dT)
    dR=dv.mean(axis=1)/bm[:,None];dRt=(dvt.mean(axis=1)-bt.mean(axis=1)[:,None]*dR)/bm[:,None]
    R0=R[:,0];rat=Rt/R;dl=dR/R0[:,None]
    drat=(dRt-rat*dR)/R0[:,None]
    dh=(dv-v[...,None]*dl[:,None,:])/R[...,None]
    dh1=(dvt-dv*rat[...,None]-v[...,None]*drat[:,None,:]-
         (vt-v*rat)[...,None]*dl[:,None,:])/R[...,None]
    c=coeff(dh)
    db=read(c,E,0);dw=read(c,E,-1);dwt=read(coeff(dh1),E,-1)
    st=result['st'];sp=result['sp'];bts=result['bts'];bss=result['bss']
    ds=-sp[...,None]*dw
    dst=-sp[...,None]*(dwt+st[...,None]*db)
    dsp=-(sp**2)[...,None]*db
    U,V=result['six'][1:3]
    Us=yts+st[...,None]*yss-(sp*(bts+bss*st))[...,None]*ys
    Vs=sp[...,None]*yss-(bss*sp**2)[...,None]*ys
    dU=dyt+st[:,:,None,None]*dys+ys[...,None]*dst[:,:,None,:]+Us[...,None]*ds[:,:,None,:]
    dV=sp[:,:,None,None]*dys+ys[...,None]*dsp[:,:,None,:]+Vs[...,None]*ds[:,:,None,:]
    m=result['m'][:,None,None];D=result['design_radius'][:,None,None]
    a=(2*dd(U,dU)-2*dot(U,U)[...,None]*dm[:,None,:])/m**2
    h=(2*dd(V,dV)-2*dot(V,V)[...,None]*dD[:,None,:])/D**2
    mix=(dd(U,dV)+dd(V,dU)-dot(U,V)[...,None]*(dm+dD)[:,None,:])/(m*D)
    base=np.stack((a,np.sqrt(2)*mix,h),axis=2).reshape(-1,end-start)
    speed=np.linalg.norm(U,axis=-1)
    delta=dd(U,dU)/speed[...,None]-m*dm[:,None,:]
    length=result['length_row_scale']*np.einsum('t,tsl->sl',result['meridian_weights'],delta)
    return np.vstack((base,length))
