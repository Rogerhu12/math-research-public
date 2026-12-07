"""Closed racetrack torus and its entire width-.5 isometric periodic strip."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipe, ellipeinc
from scipy.optimize import brentq
from scipy.spatial.distance import cdist

PI=np.pi
def jrot(v):
    return np.stack([-v[...,1],v[...,0]],axis=-1)

def unit(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True)

def core(t,cfg):
    c,s=np.cos(t),np.sin(t)
    f=c**6+s**6;fp=6*(-c**5*s+s**5*c)
    p=np.stack([c,s],axis=-1)*f[...,None]**(-1/6)
    dp=jrot(p)-p*(fp/(6*f))[...,None]
    x,y=p[...,0],p[...,1]
    h=x**10+y**10
    k=5*x**4*y**4/(cfg['rounding_size']*h**1.5)
    return p,dp,k

def centerline(ux,cfg):
    b,c,d,R=map(cfg.get,['half_long','half_short','rounding_size','guide_radius'])
    super_length=quad(lambda t:d*np.linalg.norm(core(np.array(t),cfg)[1]),0.,PI/2,epsabs=1e-14)[0]
    corner_length=super_length+PI*R/2
    sides=np.array([2*b,2*c,2*b,2*c]); L=sum(sides)+4*corner_length
    station=np.mod(ux,L)
    xy=np.zeros((len(station),2)); out=xy.copy(); k=np.zeros(len(station)); ku=k.copy()
    ctr=[[-b,c],[-b,-c],[b,-c],[b,c]]
    normals=np.array([[0.,1.],[-1.,0.],[0.,-1.],[1.,0.]])
    def position(t):
        a=quad(lambda w:d*np.linalg.norm(core(np.array(w),cfg)[1]),0.,t,epsabs=1e-14)[0]
        return a+R*np.arctan2(np.sin(t)**5,np.cos(t)**5)
    for i in range(4):
        n=normals[i];T=jrot(n);last=np.array(ctr[i])+(R+d)*n
        q=(station>=0)&(station<sides[i])
        xy[q]=last+(station[q]-sides[i])[:,None]*T
        out[q]=n;station-=sides[i]
        q=(station>=0)&(station<corner_length)
        t=np.array([brentq(lambda w:position(w)-s,0,PI/2,xtol=2e-15) for s in station[q]])
        if len(t):
            p,dp,ks=core(t,cfg)
            ns=unit(np.stack([np.cos(t)**5,np.sin(t)**5],axis=-1))
            kp=np.imag(core(t+1e-20j,cfg)[2])/1e-20
            fr=np.stack([n,T])
            xy[q]=np.array(ctr[i])+(d*p+R*ns)@fr
            out[q]=ns@fr
            k[q]=ks/(1+R*ks)
            ku[q]=kp/(d*np.linalg.norm(dp,axis=-1)*(1+R*ks)**3)
        station-=corner_length
    return xy,out,jrot(out),k,ku,L

def meridian(sigma,t,cfg):
    a,e0,e1,w0=map(cfg.get,['long_ellipse','initial_short_ellipse','final_short_ellipse','initial_offset'])
    e=e0+(e1-e0)*t
    power=1-(e/a)**2
    pe=4*a*ellipe(power)
    P=4*a*ellipe(1-(e0/a)**2)+2*PI*w0
    w=(P-pe)/(2*PI)
    s=np.mod(sigma,P)
    lo=np.zeros_like(s);hi=np.zeros_like(s)+2*PI
    for _ in range(54):
        th=(lo+hi)/2
        ell=a*(ellipeinc(th-PI/2,power)+ellipe(power))
        angle=np.mod(np.arctan2(a*np.sin(th),e*np.cos(th)),2*PI)
        small=ell+w*angle<s
        lo=np.where(small,th,lo);hi=np.where(small,hi,th)
    th=(lo+hi)/2
    x,y=np.cos(th),np.sin(th)
    speed=np.hypot(a*y,e*x)
    nu=np.stack([e*x/speed,a*y/speed],axis=-1)
    p=np.stack([a*x,e*y],axis=-1)+w*nu
    k0=a*e/speed**3
    return p,nu,jrot(nu),k0/(1+w*k0),w,pe,P

def combine(x,zz):
    return np.concatenate([x[...,None],zz],axis=-1)

def fields(U,S,t,cfg,pre=None):
    xy,n,T,k,ku,L=pre if pre is not None else centerline(U,cfg)
    p,nu,tan,km,w,pe,P=meridian(S,t,cfg)
    K=k[:,None]
    A=1+K*p[None,:,1]
    shp=A.shape
    rep=lambda f:np.broadcast_to(f,shp)
    ex=lambda f:np.broadcast_to(f,shp+(2,))
    N=combine(rep(nu[None,:,0]),n[:,None,:]*nu[None,:,1,None])
    F=combine(rep(p[None,:,0]),xy[:,None,:]+n[:,None,:]*p[None,:,1,None])
    Fs=combine(rep(tan[None,:,0]),n[:,None,:]*tan[None,:,1,None])
    Fu=combine(np.zeros(shp),A[...,None]*T[:,None,:])
    Fss=-km[None,:,None]*N
    Fsu=combine(np.zeros(shp),K[...,None]*tan[None,:,1,None]*T[:,None,:])
    Fuu=combine(np.zeros(shp),ku[:,None,None]*p[None,:,1,None]*T[:,None,:]-(A*K)[...,None]*n[:,None,:])
    W=np.stack([F,Fs,Fu,Fss,Fsu,Fuu],axis=-2)
    shape=np.stack([rep(km[None,:]),K*nu[None,:,1]/A],axis=-1)
    return W,N,A,shape,(w,pe,P,L)

def faces(n,m):
    a=np.arange(n*m).reshape(n,m)
    b=np.roll(a,-1,axis=0);c=np.roll(b,-1,axis=1);d=np.roll(a,-1,axis=1)
    # Parameter winding (s,u) with outward normal.
    return np.concatenate([np.stack([a,d,c],axis=-1).reshape(-1,3),
                           np.stack([a,c,b],axis=-1).reshape(-1,3)])

def run(cfg,out):
    P=meridian(np.zeros(1),0,cfg)[-1]
    L=centerline(np.zeros(1),cfg)[-1]
    hard_u=np.linspace(0,2*cfg['half_long'],cfg['strip_u'])
    all_rims=[];all_shapes=[];allN=[]; allG=[];allstats=[]
    for level,(n,m) in enumerate(cfg['grids']):
        U=L*np.arange(n)/n; S=P*np.arange(m)/m
        cen=centerline(U,cfg); cen_h=centerline(hard_u,cfg)
        baseA=None; stats=[]
        tri=faces(n,m)
        for t in np.linspace(0,1,cfg['phases']):
            data=fields(U,S+t*P/4,t,cfg,cen)
            W,N,A,k,(w,pe,_,_)=data
            Wh,Nh,Ah,kh,_=fields(hard_u,S+t*P/4,t,cfg,cen_h)
            if baseA is None:baseA=A.copy()
            p=Wh[cfg['strip_u']//2,:,0]
            F=W[...,0,:]
            ids=np.arange(0,n,max(1,n//32))
            jds=np.arange(0,m,max(1,m//64))
            pts=F[ids][:,jds].reshape(-1,3)
            normals=N[ids][:,jds].reshape(-1,3)
            r=.98; gap=(cdist(pts+r*normals,pts-r*normals)-2*r).min()
            e=cfg['initial_short_ellipse']+t*(cfg['final_short_ellipse']-cfg['initial_short_ellipse'])
            volume=L*(PI*cfg['long_ellipse']*e+w*pe+PI*w*w)
            gram=(A/baseA)**2-1
            row=dict(t=float(t),min_A=A.min(),curvature_max=abs(k).max(),signed_center_gap=gap,
                     area=L*P,volume=volume,gmax=abs(gram).max(),diameter_sample=cdist(pts,pts).max(),
                     hard_chord=np.linalg.norm(p[0]-p[m//2]),strip_gram_error=abs(Ah-1).max(),
                     strip_gauss_abs=np.abs(kh.prod(axis=-1)).max())
            stats.append(row)
            if level==len(cfg['grids'])-1:
                all_rims.append(Wh);allN.append(Nh);all_shapes.append(kh);allG.append(k.prod(axis=-1))
                np.savez_compressed(out/f'complete-racetrack-mesh-phase-{len(stats)-1}.npz',vertices=F,
                                    faces=tri,world_six=W,world_normals=N,U=U,S=S,principal=k,metric_uu=A**2)
        np.savez_compressed(out/f'whole-initial-transverse-data-level-{level}.npz',U=U,S=S,initial_gram_uu=baseA**2)
        allstats.append(stats)
        print('physical level',n,m,'initial',stats[0],'terminal',stats[-1],
              'alltime max metric',max(x['gmax'] for x in stats),flush=True)
    np.savez_compressed(out/'whole-periodic-strip-all-material-six-jets.npz',phase=np.linspace(0,1,cfg['phases']),
                        u=hard_u,s=S,six=all_rims,outward=allN,principal=all_shapes,whole_K=allG)
    (out/'measured-full-torus-and-exact-strip.json').write_text(json.dumps(allstats,indent=2))

if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    run(cfg,out)
