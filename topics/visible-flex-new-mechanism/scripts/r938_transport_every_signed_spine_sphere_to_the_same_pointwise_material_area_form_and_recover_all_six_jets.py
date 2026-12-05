"""Construct a regular, single-valued equal-area material map for all frames of the signed-spine sphere."""
import importlib
import numpy as np

p0=importlib.import_module('r938_deform_bent_spheres_with_a_fixed_polar_metric_area_and_distance_and_a_balanced_positive_gauss_measure')
S=p0.S=4+2*p0.cap(1.)[0]
parent0=p0.Profile(0.)
C=p0.TARGET=parent0.target
PATCH=p0.PATCH
EPS=p0.EPS

def step_primitive(x):
    return 2.5*x**4-3*x**5+x**6

def cap_rows(prof,m):
    ell=prof.c-m
    q=np.clip(ell/prof.c*p0.Q,0,p0.Q)
    for _ in range(6):
        y=np.clip((q-p0.Q+2*PATCH)/PATCH,0,1)
        t=PATCH*step_primitive(y)+np.maximum(q-(p0.Q-PATCH),0.)
        h=prof.a+(1-prof.a)*p0.step(y)
        q=np.clip(q-(prof.a*q+(1-prof.a)*t-ell)/h,0,p0.Q)
    val=prof.cap(q)
    ang,h,rate=p0.cap_data(q,prof.a)
    return prof.wend[0]+val[:,2],prof.A-val[:,1],ang,rate/h,prof.I-(prof.A*val[:,0]-val[:,3])

def physical_rows(p,s,need=True):
    # The scalar cumulative mass z and its single angular primitive b are valid even in caps.
    s=np.asarray(s)
    side=np.where(s<=S/2,-1.,1.)
    m=np.minimum(s,S-s)
    core=m>=p.c+p.width
    cap=m<p.c
    stem=~(cap|core)
    z=np.zeros_like(s);bmass=np.zeros_like(s)
    r=np.full_like(s,p.A);rs=np.zeros_like(s);rss=np.zeros_like(s)
    beta=side*p.th/2;bp=np.zeros_like(s);bpp=np.zeros_like(s)
    scale=np.ones_like(s);scale2=np.zeros_like(s);ext=np.zeros_like(s)
    if np.any(core):
        ix=core;x=(s[ix]-p.c-p.width)/p.L
        H=p0.cdf(x,EPS)
        beta[ix]=p.th*(H-.5)
        bp[ix]=p.th*p0.density(x,EPS)/p.L
        y=np.clip(np.minimum(x,1-x)/EPS,0,1)
        bpp[ix]=p.th*np.where(x<.5,1,-1)*30*y*y*(1-y)**2/(EPS*(1-EPS)*p.L**2)
        bmass[ix]=-p.A**2*p.th*H
        z[ix]=p.I+p.A*p.width+p.wend[2]+p.A*p.L*x-bmass[ix]
    def store_rows(ix,e,R,ang,om,zleft):
        ext[ix]=e;r[ix]=R;rs[ix]=-side[ix]*np.sin(ang);rss[ix]=-om*np.cos(ang)
        scale[ix]=np.cos(ang);scale2[ix]=-side[ix]*om*np.sin(ang)
        z[ix]=np.where(side[ix]<0,zleft,C-zleft)
        bmass[ix]=np.where(side[ix]<0,0.,-p.A**2*p.th)
    if np.any(cap):
        store_rows(cap,*cap_rows(p,m[cap]))
    if np.any(stem):
        ix=stem
        x=np.clip((p.c+p.width-m[ix])/p.width,0.,1.)
        e,dr,g=p.wave(x).T;ang,om=p0.wave_angle(x,p.delta)
        z0=p.I+p.A*p.width*(1-x)+p.wend[2]-g
        store_rows(ix,e,p.A+dr,ang,om/p.width,z0)
    if not need:
        return z,bmass,r,bp
    pos=side[:,None]*p.cend[None,:]/2
    if np.any(core):
        pos[core]=p.spine((s[core]-p.c-p.width)/p.L)-p.cend/2
    pos+=p.A*np.column_stack([np.sin(beta),1-np.cos(beta)])
    pos+=side[:,None]*ext[:,None]*np.column_stack([np.cos(beta),np.sin(beta)])
    return pos,beta,bp,bpp,r,rs,rss,scale,scale2,z,bmass

def bulk(w):
    edge=.001*C; length=.12*C; norm=C-2*edge-length
    dist=np.minimum(w,C-w)
    x=np.clip((dist-edge)/length,0,1)
    psi=p0.step(x)/norm
    dpsi=np.where(w<C/2,1.,-1.)*30*x*x*(1-x)**2/(length*norm)
    ddpsi=60*x*(1-x)*(1-2*x)/(length**2*norm)
    half=(length*step_primitive(x)+np.maximum(dist-edge-length,0.))/norm
    F=np.where(w<C/2,half,1-half)
    return F,psi,dpsi,ddpsi

def raw_jets(p,s,v,rows):
    pos,b,bp,bpp,r,rs,rss,cx,cxx,z,bmass=rows
    J=lambda a:a[:,None]
    cq,sq=np.cos(v),np.sin(v)
    T=np.column_stack([np.cos(b),0*b,np.sin(b)])
    B=np.column_stack([-np.sin(b),0*b,np.cos(b)])
    ey=np.array([0.,1.,0.])
    U=J(cq)*B+J(sq)*ey;V=-J(sq)*B+J(cq)*ey
    d=np.column_stack([pos[:,0],0*b,pos[:,1]])
    f=cx+(1-cq)*p.A*bp
    fs=cxx+(1-cq)*p.A*bpp
    return [d+J(r)*U,J(f)*T+J(rs)*U,J(r)*V,J(fs)*T+J(f*bp)*B+J(rss)*U,
        J(p.A*sq*bp)*T+J(rs)*V,-J(r)*U]

def compose(jets,x1,x2,x11,x12,x22):
    x,a,b,aa,ab,bb=jets
    def first(j):
        return a*j[0][:,None]+b*j[1][:,None]
    def second(i,j,ij):
        return first(ij)+aa*(i[0]*j[0])[:,None]+ab*(i[0]*j[1]+i[1]*j[0])[:,None]+bb*(i[1]*j[1])[:,None]
    return [x,first(x1),first(x2),second(x1,x1,x11),second(x1,x2,x12),second(x2,x2,x22)]

def material(p,y,u):
    # Coordinates y in [0,pi] and world-area target w=C sin^2(y/2); u is periodic.
    y=np.asarray(y);w=C*np.sin(y/2)**2
    wy=C*np.sin(y)/2;wyy=C*np.cos(y)/2
    m=-p.A**2*p.th
    P,psi,ps,pss=bulk(w)
    v=u.copy()
    for _ in range(7):
        v-=(v+m*psi*np.sin(v)-u)/(1+m*psi*np.cos(v))
    co,si=np.cos(v),np.sin(v)
    g=1+m*psi*co
    # A monotonic signed cumulative area gives a bracket independent of both chart seam positions.
    lo=np.zeros_like(w);hi=np.full_like(w,S)
    guess=S*y/np.pi
    for _ in range(30):
        z,b,r,bp=physical_rows(p,guess,False)
        resid=z-w+(b-m*P)*co
        f=r*(1+p.A*bp*(1-co))
        lo=np.where(resid<0,guess,lo);hi=np.where(resid>0,guess,hi)
        move=guess-resid/np.maximum(f,1.e-15)
        ok=(move>=lo)&(move<=hi)
        nxt=np.where(ok,move,(lo+hi)/2)
        if np.max(np.abs(nxt-guess))<1.e-12:
            break
        guess=nxt
    s=guess
    rows=physical_rows(p,s)
    pos,beta,bp,bpp,r,rs,rss,cx,cxx,z,b=rows
    jac=r*(1+p.A*bp*(1-co))
    residual=np.max(np.abs(z-w+(b-m*P)*co))
    if residual>2e-10 or np.min(g)<=0:
        raise ValueError(('true area inverse',residual,np.min(g)))
    f_v=-(b-m*P)*si;f_w=-g
    f_ss=rs*(1+p.A*bp*(1-co))+r*p.A*bpp*(1-co)
    f_sv=r*p.A*bp*si;f_vv=-(b-m*P)*co;f_vw=m*psi*si;f_ww=-m*ps*co
    vy=-m*ps*si*wy/g;vu=1/g
    sy=-(f_v*vy+f_w*wy)/jac;su=-f_v*vu/jac
    zero=np.zeros_like(w)
    def second(s1,s2,v1,v2,d1,d2,dd):
        vvv=(m*psi*si*v1*v2-m*ps*co*(d1*v2+d2*v1)-m*pss*si*d1*d2-m*ps*si*dd)/g
        sss=-(f_ss*s1*s2+f_sv*(s1*v2+s2*v1)+f_vv*v1*v2+f_vw*(v1*d2+v2*d1)+f_ww*d1*d2+f_v*vvv+f_w*dd)/jac
        return sss,vvv
    yy=second(sy,sy,vy,vy,wy,wy,wyy)
    yu=second(sy,su,vy,vu,wy,zero,zero)
    uu=second(su,su,vu,vu,zero,zero,zero)
    world=compose(raw_jets(p,s,v,rows),(sy,vy),(su,vu),yy,yu,uu)
    return world,(s,v,residual)
