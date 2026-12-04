"""Radial orthogonal development of one squared-distance scalar, registered in both physical frames."""
import numpy as np
from scipy.spatial.transform import Rotation
import r938_fit_the_registered_squared_distance_and_the_physical_rotational_metric_on_the_whole_polar_annulus as s
TAU=s.TAU


def floor_squared(w,h0):
    a=h0*h0/2;b=h0*h0;d=b-a;z=np.clip((w-a)/d,0.,1.);inside=(w>a)&(w<b)
    v=z**3*(10+z*(-15+6*z));v1=30*z*z*(1-z)**2/d;v2=60*z*(1-z)*(1-2*z)/d**2
    return np.where(w>=b,w,a+(w-a)*v),np.where(w>=b,1.,v+(w-a)*v1),np.where(inside,2*v1+(w-a)*v2,0.)
def angular(v,order):
    n=v.shape[1];k=np.arange(n//2+1);fac=(1j*k)**order
    if n%2==0 and order%2:fac[-1]=0
    return np.fft.irfft(np.fft.rfft(v,axis=1)*fac[None,:,None],n=n,axis=1)
def mult(M,v):return np.einsum('...ij,...j->...i',M,v)
def local(F,c,u,views,pos,full):
    order=s.ORD+(((3,0),(2,1)) if full else ())
    w=F.evaluate(pos,u,views,c,order)
    p,v,a=[F.radius(pos,c,i)[:,None] for i in range(3)]
    f,fs,fu,fss,fsu,fuu=[w[k] for k in s.ORD];e=fu/p;es=fsu/p-e*v/p
    h2=2*f-fs**2-e**2;hsq,g,dg=floor_squared(h2,F.opt['support_floor']);h=np.sqrt(hsq)
    m=-es/h;n=(1-fss)/h;ell=(1-fuu/p**2-v*fs/p)/h
    if not full:return m,n
    wp=2*(fs-fs*fss-e*es);fsss=w[3,0];fssu=w[2,1]
    ess=fssu/p-2*v*fsu/p**2+(2*(v/p)**2-a/p)*e
    wpp=2*(fss-fss**2-fs*fsss-es**2-e*ess);h1=g*wp/(2*h)
    loss=(g-1)*wp/(2*h)
    loss_s=((g-1)*wpp+dg*wp**2)/(2*h)-loss*h1/h
    body=np.stack((e,fs,h),axis=-1)
    vel=np.stack((0*m,np.ones_like(m),loss),axis=-1)
    acc=np.stack((m*loss,n*loss,loss_s-n),axis=-1)
    return dict(body=body,vel=vel,acc=acc,m=m,n=n,ell=ell,p=p,h2=h2,h=h,f=f,K=-a/p)
def position(F,c,nr,u):
    nu=len(u);rims=F.primaries(u);views=F.views(u)
    # Include the cutoff boundaries relevant to the saved angular jets in the physical integration mesh.
    hkeys=np.unique(np.r_[F.width[0][::max(1,len(F.width[0])//25)],F.width[0][-1],
        F.L-F.width[1][::max(1,len(F.width[1])//25)],F.L-F.width[1][-1]])
    x=np.unique(np.r_[0.,np.linspace(0.,F.L,nr+1),hkeys,F.L]);dx=np.diff(x);xm=(x[:-1]+x[1:])/2
    if min(dx)<=0:raise ValueError('Unordered physical integration panels')
    base=s.frame(rims[0]);end=s.frame(rims[1]);Q=[base]
    def rowlocal(xx,full):
        fields=[]
        for first in range(0,len(xx),30):fields.append(local(F,c,u,views,xx[first:first+30],full))
        if not full:return [np.concatenate([r[i] for r in fields]) for i in (0,1)]
        return {k:np.concatenate([r[k] for r in fields]) for k in fields[0]}
    m,n=rowlocal(xm,False)
    for j,h in enumerate(dx):
        rot=h*np.stack((-n[j],m[j],0*m[j]),axis=-1)
        Q.append(Q[-1]@Rotation.from_rotvec(rot).as_matrix())
    q=np.stack(Q);d=rowlocal(x,True);V=mult(q,d['body']);Vs=mult(q,d['vel']);Vss=mult(q,d['acc'])
    relative=end@q[-1].swapaxes(-2,-1);w=Rotation.from_matrix(relative).as_rotvec();theta=np.linalg.norm(w,axis=1)
    z=x/F.L;chi=z**3*(10+z*(-15+6*z));chi1=30*z*z*(1-z)**2/F.L;chi2=60*z*(1-z)*(1-2*z)/F.L**2
    # The logarithm is used only below the cut locus. A smooth taper replaces it by the affine two-frame
    # interpolation near a half turn so every material longitude still defines a continuous periodic world.
    zz=np.clip((np.pi-theta-.045)/.12,0.,1.);weight=(zz**3*(10+zz*(-15+6*zz)))[None,:,None]
    rr=Rotation.from_rotvec((chi[:,None,None]*w[None,:,:]).reshape(-1,3)).as_matrix().reshape(len(x),nu,3,3)
    wv=np.cross(w,V);wvs=np.cross(w,Vs);c1=chi1[:,None,None];c2=chi2[:,None,None]
    gx=mult(rr,V);gs=mult(rr,Vs+c1*wv);ga=mult(rr,Vss+2*c1*wvs+c2*wv+c1*c1*np.cross(w,wv))
    rv=mult(relative,V)-V;rvs=mult(relative,Vs)-Vs;rva=mult(relative,Vss)-Vss
    X=F.O+weight*gx+(1-weight)*(V+chi[:,None,None]*rv)
    T=weight*gs+(1-weight)*(Vs+chi[:,None,None]*rvs+c1*rv)
    A=weight*ga+(1-weight)*(Vss+chi[:,None,None]*rva+2*c1*rvs+c2*rv)
    return x,X,T,A,d,rims,q,w,V,theta,weight
def develop(F,c,nr,nu,shift,cap_cloud,rim_cloud):
    u=TAU*(np.arange(nu)+shift)/nu
    x,X,T,A,d,rims,q,w,V,theta,weight=position(F,c,nr,u)
    du=F.opt['angular_difference_step']
    neighbors=[]
    for factor in (-2.,-1.,1.,2.):
        block=position(F,c,nr,(u+factor*du)%TAU);neighbors.append((block[1],block[2]))
    def d1(v1,v2,v3,v4):return (v1-8*v2+8*v3-v4)/(12*du)
    a,b,e,f=[v[0] for v in neighbors]
    Xu=d1(a,b,e,f);Xuu=(-a+16*b-30*X+16*e-f)/(12*du**2);Xsu=d1(*(v[1] for v in neighbors))
    W=np.stack((X,T,Xu,A,Xsu,Xuu));coarse=(e-b)/(2*du);coarse2=(e-2*X+b)/du**2
    result,N=s.spatial.metric_report(W,d['p'][:,0])
    idx=np.linspace(0,len(x)-1,19).round().astype(int);ju=np.linspace(0,nu-1,52).round().astype(int)
    ax=X[idx][:,ju].reshape(-1,3);an=N[idx][:,ju].reshape(-1,3)
    ax=np.vstack((ax,rim_cloud[0],cap_cloud[0],[[0.,0.,F.par['H']]]))
    an=np.vstack((an,rim_cloud[1],cap_cloud[1],[[0.,0.,1.]]));flip=np.array([1.,1.,-1.])
    ball=s.spatial.balls(np.vstack((ax,ax*flip)),np.vstack((an,an*flip)),.25,48)
    seam=[]
    for i,k in enumerate([0,-1]):
        ref=np.array([rims[i][a,b] for a,b in s.ORD]);seam.append(np.max(s.norm(W[:,k]-ref),axis=1).tolist())
    unc=V[-1]+F.O-rims[1][0,0]
    scalar_error=np.max(abs(.5*s.dot(X-F.O,X-F.O)-d['f']))
    # Bound in the registered starting gauge, before the explicitly measured terminal rotation.
    E=d['h']**2*(d['ell']*d['n']-d['m']**2-d['K']);ferr=d['p']*abs(E)*s.norm(d['body'])/d['h']**3
    integ=np.vstack((np.zeros(nu),np.cumsum((ferr[:-1]+ferr[1:])*dx[:,None]/2,axis=0)))
    twice=np.vstack((np.zeros(nu),np.cumsum((integ[:-1]+integ[1:])*dx[:,None]/2,axis=0)))
    delta=np.minimum(s.norm(d['body'])*integ,twice)/d['p']
    rep=dict(physical=result,ordered_balls=ball,seams=seam,radial_count=len(x),angular_count=nu,shift=shift,derivative_step=du,
        angular_stencil_discrepancy=[float(np.max(s.norm(Xu-coarse))),float(np.max(s.norm(Xuu-coarse2)))],
        minimum_squared_support=float(d['h2'].min()),regularized_fraction=float(np.mean(d['h2']<F.opt['support_floor']**2)),
        preclosure_right_position=float(np.max(s.norm(unc))),maximum_frame_rotation=float(theta.max()),minimum_frame_rotation=float(theta.min()),
        affine_fallback_fraction=float(np.mean(weight<1)),squared_distance_identity_error=float(scalar_error),
        unrotated_numerical_gram_bound=float(np.max(2*delta+delta**2)) if np.all(d['h2']>=F.opt['support_floor']**2) else None,
        maximum_absolute_origin_radius=float(s.norm(X).max()))
    return rep,dict(s=x,u=u,six=W,normalized_radius=d['p'][:,0],positive_normal=N,registered_rotations=q,
        end_alignment_vectors=w,angular_log_weight=weight[0,:,0],origin=F.O)
