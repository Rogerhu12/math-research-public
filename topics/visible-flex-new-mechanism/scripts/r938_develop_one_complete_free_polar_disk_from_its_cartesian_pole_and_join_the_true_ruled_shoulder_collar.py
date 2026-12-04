"""Develop the whole free polar disk from its one regular Cartesian pole and restore a true open ruled collar."""
import numpy as np
from scipy.spatial.transform import Rotation
import r938_replace_the_entire_receiving_core_by_one_free_smooth_polar_scalar_and_a_regular_rotational_disk as disk
import r938_develop_the_scalar_polar_annulus_from_both_complete_hard_frames_and_measure_its_single_world_position as ann
s=disk.old
TAU=2*np.pi
def smooth(x,lo,hi):
    z=np.clip((x-lo)/(hi-lo),0,1);live=(x>lo)&(x<hi)
    return disk.smoothstep(z),np.where(live,30*z*z*(1-z)**2/(hi-lo),0.),np.where(live,60*z*(1-z)*(1-2*z)/(hi-lo)**2,0.)
def directions(u):
    zero=np.zeros_like(u);e=np.stack((-np.sin(u),np.cos(u),zero),axis=-1)
    t=np.stack((-np.cos(u),-np.sin(u),zero),axis=-1);n=np.stack((zero,zero,1+zero),axis=-1)
    return np.stack((e,t,n),axis=-1)
def local(G,c,full):
    D=G.raw(c,full);f=D['g'];R=D['R'];p=D['p'];v=D['v'];pole=(G.x==0)[:,None];den=np.where(pole,1.,p)
    hs,g,dg=ann.floor_squared(D['h2'],G.F.opt['support_floor']);h=np.sqrt(hs)
    m=D['M']/h;n=D['N']/h
    if not full:return m,n
    e=D['gradient_angular'];es=-D['M'];fs=f[1,0];fss=f[2,0];wp=2*(fs-fs*fss-e*es)
    ess=f[2,1]/den-2*v*f[1,1]/den**2+(2*(v/den)**2-D['acc']/den)*e
    wpp=2*(fss-fss**2-fs*f[3,0]-es**2-e*ess)
    loss=(g-1)*wp/(2*h);ls=((g-1)*wpp+dg*wp**2)/(2*h)-loss*g*wp/(2*h**2)
    V=np.stack((e,fs,h),axis=-1);Vs=np.stack((0*m,1+0*m,loss),axis=-1)
    Vss=np.stack((m*loss,n*loss,ls-n),axis=-1)
    return dict(V=V,Vs=Vs,Vss=Vss,p=p,h2=D['h2'],f=f[0,0],m=m,n=n)
def world(F,c,nrad,u):
    R=F.clock(c,[0])[0];nu=len(u);Wend=F.true(F.collar,u)
    x=np.unique(np.r_[0.,np.linspace(0,1,nrad+1),np.sqrt(np.unique(F.knots)),
        1-np.array([.0002,.25,.55,.83,1.])*F.opt['physical_blend_width']/R,
        np.linspace(.88,1,11),np.array([.0004,.003,.016])])
    if min(x)<0:raise ValueError('The physical collar covers the disk')
    def values(xx,full):
        v=[]
        for k in range(0,len(xx),40):v.append(local(disk.Samples(F,xx[k:k+40],u,Wend),c,full))
        if not full:return [np.concatenate([z[i] for z in v]) for i in (0,1)]
        return {a:np.concatenate([z[a] for z in v]) for a in v[0]}
    m,n=values((x[:-1]+x[1:])/2,False);q=[directions(u)]
    for i,dl in enumerate(R*np.diff(x)):
        w=-dl*np.stack((-n[i],m[i],0*m[i]),axis=-1)
        q.append(q[-1]@Rotation.from_rotvec(w).as_matrix())
    q=np.stack(q);d=values(x,True)
    V=ann.mult(q,d['V']);Vs=ann.mult(q,d['Vs']);Vss=ann.mult(q,d['Vss'])
    L=s.frame(Wend)@q[-1].swapaxes(-2,-1);w=Rotation.from_matrix(L).as_rotvec();theta=s.norm(w)
    v,v1,v2=smooth(x,*F.opt['orientation_window']);v1=-v1/R;v2=v2/R**2
    ww=disk.smoothstep(np.clip((np.pi-theta-.05)/.12,0,1))[None,:,None]
    rr=Rotation.from_rotvec((v[:,None,None]*w).reshape(-1,3)).as_matrix().reshape(len(x),nu,3,3)
    vc=np.cross(w,V);vcs=np.cross(w,Vs);cc=v1[:,None,None];dc=v2[:,None,None]
    gx=ann.mult(rr,V);gt=ann.mult(rr,Vs+cc*vc);ga=ann.mult(rr,Vss+2*cc*vcs+dc*vc+cc**2*np.cross(w,vc))
    e=ann.mult(L,V)-V;e1=ann.mult(L,Vs)-Vs;e2=ann.mult(L,Vss)-Vss
    dx=F.O+ww*gx+(1-ww)*(V+v[:,None,None]*e)
    dt=ww*gt+(1-ww)*(Vs+v[:,None,None]*e1+cc*e)
    da=ww*ga+(1-ww)*(Vss+v[:,None,None]*e2+2*cc*e1+dc*e)
    ds=R*(1-x);bl=F.opt['physical_blend_width'];cut,cut1,cut2=smooth(ds,0.,bl)
    raw=np.max(s.norm(dx[-1]-Wend[0,0]))
    for i in np.flatnonzero(ds<bl):
        W=Wend if ds[i]==0 else F.true(F.collar+ds[i],u)
        xx,tt,aa=W[0,0],W[1,0],W[2,0];d0=dx[i]-xx;d1=dt[i]-tt
        da[i]=aa+cut[i]*(da[i]-aa)+2*cut1[i]*d1+cut2[i]*d0
        dt[i]=tt+cut[i]*d1+cut1[i]*d0;dx[i]=xx+cut[i]*d0
    # Append literal shoulder at several positive distances all the way to the original hard edge.
    extra=F.collar*np.array([.75,.4,0.]);ex=[F.true(float(ss),u) for ss in extra]
    out=[np.concatenate((val,np.stack([b[j,0] for b in ex]))) for val,j in ((dx,0),(dt,1),(da,2))]
    rho=np.r_[R*x,R+F.collar-extra];p=np.r_[d['p'][:,0],F.pj+F.v*(extra-F.collar)]
    return out,rho,p,dict(R=R,pole=float(dx[0,:,2].mean()),pole_spread=float(np.max(s.norm(dx[0]-dx[0,:1]))),
        maximum_alignment=float(theta.max()),uncorrected_shoulder_position=float(np.max(s.norm(F.O+V[-1]-Wend[0,0]))),
        before_literal_collar_position=float(raw),minimum_h2=float(d['h2'].min()),
        regularized_fraction=float(np.mean(d['h2']<F.opt['support_floor']**2)),affine_fraction=float(np.mean(ww<1)))
def measure(F,c,nr,nu,phase,hard_cloud):
    u=TAU*(np.arange(nu)+phase)/nu
    (X,T,A),rho,p,report=world(F,c,nr,u);du=F.opt['angle_step'];parts=[]
    for rate in (-2.,-1.,1.,2.):
        take=world(F,c,nr,(u+rate*du)%TAU)[0];parts.append(take[:2])
    def d1(d):return (d[0]-8*d[1]+8*d[2]-d[3])/(12*du)
    a,b,e,f=[v[0] for v in parts];U=d1((a,b,e,f));M=d1([v[1] for v in parts]);D=(-a+16*b-30*X+16*e-f)/(12*du**2)
    W=np.stack((X,T,U,A,M,D));pole=F.pole(c);R=report['R'];h=np.sqrt(2*pole[0])
    k0=(1-2*(pole[1]+np.array([pole[2],-pole[2]]))/R**2)/h
    # Smooth Cartesian polar harmonics allow an independent low-frequency derivative evaluation near the common pole.
    polar=np.flatnonzero((rho>0)&(rho<.035*R))
    polar_diff=[]
    for ix in polar:
        XX=(X[ix:ix+1]-X[0,:1])[0]
        first=ann.angular(XX[None],1)[0];second=ann.angular(XX[None],2)[0];mixed=ann.angular(T[ix:ix+1],1)[0]
        polar_diff.append([float(np.max(s.norm(U[ix]-first))),float(np.max(s.norm(D[ix]-second)))])
        W[2,ix]=first;W[4,ix]=mixed;W[5,ix]=second
    # This subset is the literal donor in the physical definition. Preserve the independent stencil discrepancies first.
    at=np.flatnonzero(rho>=R);direct=[]
    for ix in at:
        s0=max(0.,R+F.collar-rho[ix]);ww=F.true(float(s0),u)
        direct.append([float(np.max(s.norm(W[i,ix]-ww[j,k]))) for i,(j,k) in enumerate(s.ORD)])
        for i,(j,k) in enumerate(s.ORD):W[i,ix]=ww[j,k]
    met,N=s.spatial.metric_report(W[:,1:],p[1:])
    ind=np.linspace(0,len(N)-1,25).round().astype(int);ju=np.linspace(0,nu-1,51).round().astype(int)
    px=np.vstack((X[1:][ind][:,ju].reshape(-1,3),X[0,:1],hard_cloud[0]))
    pn=np.vstack((N[ind][:,ju].reshape(-1,3),[[0.,0.,1.]],hard_cloud[1]))
    refl=np.array([1,1,-1]);roll=s.spatial.balls(np.vstack((px,px*refl)),np.vstack((pn,pn*refl)),.25,48)
    original=F.true(0.,u);seam=np.array([np.max(s.norm(W[i,-1]-original[j,k])) for i,(j,k) in enumerate(s.ORD)])
    met['smallest_origin_support']=float(np.min(s.dot(W[0,1:],N)))
    report.update(physical=met,ordered_balls=roll,polar_principal_curvatures=k0.tolist(),
        terminal_differences=seam.tolist(),open_collar_stencil_errors=np.max(direct,axis=0).tolist(),
        maximum_second_stencil_difference=float(np.max(s.norm(D-(e-2*X+b)/du**2))),
        polar_angular_stencil_difference=np.max(polar_diff,axis=0).tolist(),angular=nu,radial=len(rho),phase=phase)
    return report,dict(physical_radius_coordinate=rho,u=u,six=W,p=p,pole_principal_curvatures=k0,
        outward_normal_off_pole=N,pole_position=X[0,0])
