"""Full material area coordinates of the variable oval's entire outside disk."""
import numpy as np
from scipy.integrate import cumulative_trapezoid as cum
from scipy.interpolate import CubicSpline, PchipInterpolator, RectBivariateSpline
from math import comb

TWOPI=2*np.pi
TMAX=399/401
OMEGA=.01
LINK=1.25
C=(np.pi-2*OMEGA*LINK)/4


def integ(f,x,axis=-1):
    return cum(f,x,axis=axis,initial=0)


def step(x):
    t=np.clip(x,1e-6,1-1e-6)
    aa=np.exp(-1/t)
    bb=np.exp(-1/(1-t))
    return aa/(aa+bb)


def clock_initial(x):
    eta=.00025
    a=1-2*eta
    Cj=np.array([(-1)**j*comb(5,j) for j in range(6)])
    den=sum(2*Cj[j]/(2*j+1) for j in range(6))
    def H(v):
        z=np.clip(v/eta,-1,1)
        mid=sum(Cj[j]*(z*(z**(2*j+1)+1)/(2*j+1)-(z**(2*j+2)-1)/(2*j+2)) for j in range(6))
        return np.where(v<=-eta,0,np.where(v>=eta,v,eta*mid/den))
    d=a*(H(x+a)-2*H(x)+H(x-a))
    return x-d,x+d


def make_oval(t,n,with_theta=False):
    e=.00025
    x=np.unique(np.r_[np.linspace(-1,1,n+1),np.concatenate(
        [a+np.linspace(-e,e,41) for a in [-1+2*e,0,1-2*e]])])
    U,V=clock_initial(x)
    ss=[0.]
    th=[0.]
    kap=[OMEGA]
    for j in range(2):
        u,v=(U,V) if j==0 else (V,U)
        tmax=TMAX if j==0 else -TMAX
        R=lambda tt:np.sqrt((1+tt*v)/(1+tt*u))
        lam=integ(C*R(tmax),u)
        theta=integ(C*R(t),u)
        eps=.002
        local=np.linspace(0,eps,1001)
        speed=OMEGA+(1-OMEGA)*step(local/eps)
        lam0=integ(speed,local)
        length=lam[-1]+(1-OMEGA)*eps
        s=np.where(lam<lam0[-1],np.interp(lam,lam0,local),lam+(1-OMEGA)*eps/2)
        s=np.where(lam>lam[-1]-lam0[-1],length-np.interp(lam[-1]-lam,lam0,local),s)
        sf=OMEGA+(1-OMEGA)*step(np.minimum(s,length-s)/eps)
        k=sf*R(t)/R(tmax)
        start,end=ss[-1],th[-1]
        ss.extend(start+s[1:]); th.extend(end+theta[1:]); kap.extend(k[1:])
        a,b=ss[-1],th[-1]
        link=np.linspace(0,LINK,n//20+1)[1:]
        ss.extend(a+link);th.extend(b+OMEGA*link);kap.extend(np.full(len(link),OMEGA))
    s=np.asarray(ss); theta=np.asarray(th);k=np.asarray(kap)
    half_error=abs(theta[-1]-np.pi)
    dx=integ(np.cos(theta),s);dz=integ(np.sin(theta),s)
    # Center by the first-half endpoint. The true defining half-turn is pi.
    x=dx-dx[-1]/2;z=dz-dz[-1]/2
    shalf=s[-1]
    s=np.r_[s,shalf+s[1:]]
    theta=np.r_[theta,np.pi+theta[1:]]
    k=np.r_[k,k[1:]]
    x=np.r_[x,-x[1:]];z=np.r_[z,-z[1:]]
    p=x*np.cos(theta)+z*np.sin(theta)
    h=x*np.sin(theta)-z*np.cos(theta)
    area=np.trapezoid(h,s)/2
    if with_theta:
        return s,k,p,h,theta,area,half_error
    return s,k,p,h,area,half_error


def turn_values(n):
    eps=.015
    b=.86
    length=b*np.pi/2+eps
    l=np.unique(np.r_[np.linspace(0,length,n+1),np.linspace(0,eps,19),
                        length-np.linspace(0,eps,19)])
    speed=step(np.minimum(l,length-l)/eps)
    angle=integ(speed,l)/b
    return l,angle


def raw_geometry(t,n,ns):
    s,k,p,h,A,turnerr=make_oval(t,ns)
    P=s[-1]
    H2=.0002+(21.40-A)/P
    if H2<=0: raise ArithmeticError("computed extra cylinder has negative length")
    neg=np.linspace(0,.4,n//2+1)
    alpha=-.1*np.sin(np.pi*neg/.4)**2
    lturn,alpha2=turn_values(n)
    l=np.r_[np.linspace(0,H2,12),H2+neg[1:],H2+.4+lturn[1:]]
    al=np.r_[np.zeros(12),alpha[1:],alpha2[1:]]
    keep=np.r_[True,np.diff(l)>1e-13]
    l,al=l[keep],al[keep]
    u=integ(np.sin(al),l)
    us=np.sin(al);ys=np.cos(al)
    U=u[:,None]; K=k[None,:]; mu=1-U*K
    G00=mu**2;G01=np.zeros_like(mu);G11=np.ones_like(mu)
    rho=mu
    rho_l=-us[:,None]*K
    # The entire polar annulus is parameterized by convex support functions.
    nring=max(160,n*2)
    w=np.linspace(0,.02,nring+1)[1:]
    v=w/.02
    f=35*v**4-84*v**5+70*v**6-20*v**7
    fp=140*v**3*(1-v)**3/.02
    fpp=420*v**2*(1-v)**2*(1-2*v)/.02**2
    f,fp,fpp,wc=[a[:,None] for a in [f,fp,fpp,w]]
    rc=.12
    diff=h[None,:]-u[-1]-rc
    a=(1-f)*(1-u[-1]*K)+K*(f*rc-wc)
    av=-fp*(1-u[-1]*K)+K*(fp*rc-1)
    c=1+fp*diff
    b=-fp*p[None,:]
    if min(a.min(),c.min())<=0: raise ArithmeticError("polar foliation lost orientation")
    g=[np.concatenate((q,r),axis=0) for q,r in zip(
        [G00,G01,G11,rho,rho_l],[a*a,a*b,b*b+c*c,a*c,av*c+a*fpp*diff])]
    return s,np.r_[l,l[-1]+w],g,dict(P=float(P),initial_area=float(A),
        half_turn_error=float(turnerr),inserted_outer_length=float(H2),
        polar_face_inset=float(u[-1]),entire_flat_disk_lower_radius=float(h.min()-u[-1]))


def map_data(t,n,ns,nu,nv):
    s,l,gg,report=raw_geometry(t,n,ns)
    g0,g1,g2,rho,rho_l=gg
    pref=integ(rho,s,axis=1); pref1=integ(rho_l,s,axis=1)
    m=pref[:,-1];md=pref1[:,-1]
    angle=pref/m[:,None]
    angle_l=(pref1-angle*md[:,None])/m[:,None]
    area=integ(m,l)
    report["outer_annular_area"]=float(area[-1])
    av=np.linspace(0,1,nv)
    # Phase-dependent natural levels correspond to a single full area cylinder.
    ltarget=PchipInterpolator(area/area[-1],l)(av)
    zi=np.searchsorted(l,ltarget,side="right")-1
    zi=np.clip(zi,0,len(l)-2)
    weight=(ltarget-l[zi])/(l[zi+1]-l[zi])
    u=np.linspace(0,1,nu+1)
    out=np.empty((nv,nu,3))
    for i,(j,ww) in enumerate(zip(zi,weight)):
        mix=lambda a:a[j]*(1-ww)+a[j+1]*ww
        angular=mix(angle)
        def take(a): return np.interp(u[:-1],angular,mix(a))
        ls=area[-1]/mix(m)
        su=mix(m)/take(rho)
        sv=-su*ls*take(angle_l)
        G00,G01,G11=(take(g) for g in [g0,g1,g2])
        A=su*su*G00;B=su*(G00*sv+G01*ls)
        C=G00*sv*sv+2*G01*sv*ls+G11*ls*ls
        out[i]=np.stack((A,B,C),axis=-1)
    det=out[:,:,0]*out[:,:,2]-out[:,:,1]**2
    if det.min()<=0: raise ArithmeticError("pulled back outer Gram is not positive")
    report["relative_discrete_area_error"]=float(np.max(abs(np.sqrt(det)/area[-1]-1)))
    return out,report

def stress_shape(M,N):
    a,b,c=np.moveaxis(M,-1,0); h,k,l=np.moveaxis(N,-1,0)
    d=a*c-b*b;d0=h*l-k*k
    return np.maximum(0,(l*a-2*k*b+h*c)/(2*np.sqrt(d*d0))-1)


def summarize(M,N):
    D=stress_shape(M,N)
    e=np.arccosh(1+D)
    return dict(energy=float(D.mean()),max_shear_log=float(e.max()),
                rms_shear_log=float(np.sqrt(np.mean(e*e))),
                diameter_ordered_quantile99=float(np.quantile(e,.99)))


def kernel(u,z,mode):
    m,c,w,phase=mode
    k=TWOPI*m
    x=(z-c)/w
    q=np.maximum(0,1-x*x)
    b=q**6
    bp=-12*x*q**5/w
    bpp=(-12*q**5+120*x*x*q**4)/w**2
    si=np.sin(k*u+phase);co=np.cos(k*u+phase)
    return k*co*b,si*bp,-k*k*si*b,k*co*bp,si*bpp


def grid(M):
    nz,nu=M.shape[:2]
    return np.meshgrid(np.arange(nu)/nu,np.linspace(0,1,nz))


def evalu(M,u,z):
    nz,nu=M.shape[:2]
    x=(u%1)*nu
    y=np.clip(z,0,1)*(nz-1)
    i=np.floor(x).astype(int)%nu;j=np.minimum(np.floor(y).astype(int),nz-2)
    wx=(x-np.floor(x))[...,None];wy=(y-j)[...,None]
    return (1-wy)*((1-wx)*M[j,i]+wx*M[j,(i+1)%nu])+wy*((1-wx)*M[j+1,i]+wx*M[j+1,(i+1)%nu])


def loss_slope(M,N,mode):
    nz,nu=M.shape[:2];u,z=grid(M)
    hu,hz,huu,huz,hzz=kernel(u,z,mode)
    Gu=(np.roll(M,-1,axis=1)-np.roll(M,1,axis=1))*nu/2
    Gz=np.gradient(M,1/(nz-1),axis=0)
    da,db,dc=np.moveaxis(Gu*hz[...,None]-Gz*hu[...,None],-1,0)
    a,b,c=np.moveaxis(M,-1,0);h,k,l=np.moveaxis(N,-1,0)
    da=da+2*a*huz-2*b*huu;db=db+a*hzz-c*huu
    dc=dc+2*b*hzz-2*c*huz
    d=a*c-b*b;d0=h*l-k*k
    F=(l*a-2*k*b+h*c)/(2*np.sqrt(d*d0))
    return np.mean((l*da-2*k*db+h*dc)/(2*np.sqrt(d*d0))-F*(c*da-2*b*db+a*dc)/(2*d))


def pull(M,mode,amount):
    u,z=grid(M)
    v=z.copy()
    for _ in range(10):
        hu,hv,huu,huv,hvv=kernel(u,v,mode)
        v-=(v+amount*hu-z)/(1+amount*huv)
    hu,hv,huu,huv,hvv=kernel(u,v,mode)
    residual=np.max(abs(v+amount*hu-z))
    vol=1+amount*huv
    vu=-amount*huu/vol;vz=1/vol
    U=u+amount*hv;Uu=vol+amount*hvv*vu;Uz=amount*hvv*vz
    a,b,c=np.moveaxis(evalu(M,U,v),-1,0)
    out=np.stack((a*Uu**2+2*b*Uu*vu+c*vu**2,
                  a*Uu*Uz+b*(Uu*vz+Uz*vu)+c*vu*vz,
                  a*Uz**2+2*b*Uz*vz+c*vz**2),axis=-1)
    return out,dict(implicit_error=float(residual),area_Jacobian_error=float(
        np.max(abs(Uu*vz-Uz*vu-1))),minimum_partial=float(vol.min()))


def choose(M,N):
    modes=[(m,c,w,p) for m in [1,2,3,4,6] for c,w in [(.15,.14),(.3,.25),(.5,.35),(.68,.28),(.86,.13)]
           for p in [0,np.pi/2]]
    ranking=[]
    for mode in modes:
        amp=.45*mode[2]/(2.26*TWOPI*mode[0])
        d=loss_slope(M,N,mode)
        ranking.append((abs(d)*amp,mode,-np.sign(d)*amp))
    chosen=None
    best=summarize(M,N)["energy"]
    for _,mode,amp in sorted(ranking,reverse=True)[:8]:
        for sc in [1,.5,.25,.125]:
            out,diag=pull(M,mode,sc*amp)
            after=summarize(out,N)
            if after["energy"]<best:
                best=after["energy"]
                chosen=(mode,sc*amp)
    return chosen


def main():
    import argparse,json
    cmd=argparse.ArgumentParser()
    cmd.add_argument("config")
    cmd.add_argument("--out",required=True)
    args=cmd.parse_args()
    with open(args.config,encoding="utf8") as f:
        cfg=json.load(f)
    tlist=[-TMAX,-.8,-.35,0.,.4,.8,.98]
    stages=[]
    curve=[]
    for si,opt in enumerate(cfg["grids"]):
        first,r0=map_data(tlist[0],**opt)
        stage=[dict(t=tlist[0],geometry=r0,base=summarize(first,first))]
        for j,t in enumerate(tlist[1:]):
            G,rep=map_data(t,**opt)
            pick=choose(G,first) if si==0 else curve[j]
            if si==0: curve.append(pick)
            ent=dict(t=t,geometry=rep,base=summarize(G,first),map=pick)
            if pick:
                new,diag=pull(G,*pick)
                ent["after"]=summarize(new,first);ent["map_diagnostics"]=diag
            stage.append(ent)
        stages.append(stage)
        with open(args.out,"w",encoding="utf8") as out:
            json.dump(dict(grids=cfg["grids"],stages=stages,coefficient_nodes=curve,
                           phases=tlist,maximum_absolute_partial_change=.45),out,indent=2)
        print("R940_ENTIRE_AREA_ANNULUS",si,json.dumps(stage),flush=True)


if __name__=="__main__":
    main()
