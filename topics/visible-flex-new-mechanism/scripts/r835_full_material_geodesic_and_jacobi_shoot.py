"""Original sigma-labelled normal geodesics and scalar Jacobi fields on measured complete world jets."""
import numpy as np
import r835_positive_triangular_material_map as model

A=.75710
B=.763
END=.76030
RETURN=(.767,.768,.772,.773)

def radial_nodes(ref):
    return np.unique(np.r_[np.linspace(A-.0015,B+.0015,25 if ref==1 else 37),
                           A,B,.7574,.75775,.75845,.759,.7591,.7593,END,.7606])

def geometry(jets):
    _,p,q,pp,pq,qq=jets
    E=np.sum(p*p,-1);F=np.sum(p*q,-1);G=np.sum(q*q,-1);det=E*G-F*F
    if np.any(det<=1.e-16) or not np.isfinite(det).all():raise ValueError('Degenerate measured normal chart.')
    unit=np.cross(p,q)/np.sqrt(det)[:,None]; h=[pp,pq,qq]
    aa=np.stack([np.sum(x*p,-1) for x in h]);bb=np.stack([np.sum(x*q,-1) for x in h])
    c1=(G*aa-F*bb)/det;c2=(E*bb-F*aa)/det
    l,m,n=[np.sum(x*unit,-1) for x in h];K=(l*n-m*m)/det
    U=np.sqrt(G/det);V=-F*U/G
    Es=2*np.sum(p*pq,-1);Fs=np.sum(pq*q+p*qq,-1);Gs=2*np.sum(q*qq,-1)
    ds=Es*G+E*Gs-2*F*Fs;Us=U*.5*(Gs/G-ds/det);Vs=-(Fs*U+F*Us)/G+F*U*Gs/G**2
    J=np.sqrt(G)
    # Derivative of the length of the transported angular tangent at launch.
    Jp=(np.sum(q*(U[:,None]*pq+V[:,None]*qq),-1)+F*Us+G*Vs)/J
    return np.stack((E,F,G,*c1,*c2,K,U,V,Us,Vs,J,Jp),axis=-1)

def interp(e,s,F,r,z,with_grad=False):
    if np.any((r<e[0])|(r>e[-1])) or not np.isfinite(r).all():
        raise ValueError('Actual geodesic exited the measured physical radial strip.')
    a=np.clip(np.searchsorted(e,r,side='right')-1,0,len(e)-2)
    v=np.mod(z,s[-1]);b=np.clip(np.searchsorted(s,v,side='right')-1,0,len(s)-2)
    h=e[a+1]-e[a];k=s[b+1]-s[b];x=((r-e[a])/h)[:,None];y=((v-s[b])/k)[:,None]
    p,t,q,w=F[a,b],F[a+1,b],F[a,b+1],F[a+1,b+1]
    val=(1-x)*((1-y)*p+y*q)+x*((1-y)*t+y*w)
    if not with_grad:return val
    return val,((1-y)*(t-p)+y*(w-q))/h[:,None],((1-x)*(q-p)+x*(w-t))/k[:,None]

def trace(e,s,actual,source,steps):
    if not (s[0]==0 and np.all(np.diff(s)>0)):raise ValueError('Original complete angular lift needs its two real seam ends.')
    P=s[-1];r=np.full_like(s,A);a=interp(e,s,actual,r,s)
    # z is represented by its periodic displacement from the original unwrapped material label.
    y=np.stack((r,np.zeros_like(r),a[:,10],a[:,11],np.zeros_like(r),np.ones_like(r),
                a[:,12],a[:,13],a[:,14],a[:,15]),-1)
    compare=lambda F: np.max(abs(F[:,-1]-F[:,0]),axis=0)
    def rhs(y):
        r,z,U,V,rs,zs,Us,Vs,J,Jp=y.T
        g,gr,gs=interp(e,s,actual,r,s+z,True)
        c=g[:,3:9].reshape(-1,2,3);cd=(rs[:,None]*gr[:,3:9]+zs[:,None]*gs[:,3:9]).reshape(-1,2,3)
        b=np.stack((U*U,2*U*V,V*V),-1);db=np.stack((2*U*Us,2*(Us*V+U*Vs),2*V*Vs),-1)
        acc=-np.einsum('nij,nj->ni',c,b)
        da=-np.einsum('nij,nj->ni',c,db)-np.einsum('nij,nj->ni',cd,b)
        return np.stack((U,V,*acc.T,Us,Vs,*da.T,Jp,-g[:,9]*J),axis=-1)
    u=np.unique(np.r_[np.linspace(A,B,steps+1),.7574,.75775,.75845,.759,.7591,.7593,END,.7606])
    states=[y];src=[]
    for a,b in zip(u[:-1],u[1:]):
        h=b-a;k1=rhs(y);k2=rhs(y+h*k1/2);k3=rhs(y+h*k2/2);k4=rhs(y+h*k3)
        y=y+h*(k1+2*k2+2*k3+k4)/6;states.append(y)
    Y=np.stack(states);r,z,U,V,rs,zs,Us,Vs,J,Jp=np.moveaxis(Y,-1,0)
    grad=(U*zs-V*rs)/U
    for k,x in enumerate(u):
        src.append(interp(e,s,source,np.full_like(s,x),s))
    src=np.stack(src)
    at=np.stack([interp(e,s,actual,r[i],s+z[i]) for i in range(len(u))])
    E,F,G=np.moveaxis(at[:,:,:3],-1,0)
    Er=E*U**2+2*F*U*V+G*V**2
    Fr=E*U*rs+F*(U*zs+V*rs)+G*V*zs
    Gr=E*rs**2+2*F*rs*zs+G*zs**2
    ramp=1-model.step((u-.7591)/(END-.7591))
    D=np.sum(np.diff(u)[:,None]*(ramp[:-1,None]*(U[:-1]-1.)+ramp[1:,None]*(U[1:]-1.))/2,axis=0)
    checks=dict(min_radial_velocity=float(np.min(U)),min_J=float(np.min(J)),min_fixed_R_angular=float(np.min(grad)),
                min_landing=float(np.min(r[-1])),max_return_mass=float(np.max(D)),seam=compare(Y))
    passed=bool(np.isfinite(Y).all() and np.min(U)>0 and np.min(J)>0 and np.min(grad)>0
                and np.min(r[-1])>=.7606 and np.max(D)<.005 and np.min(np.diff(r,axis=0))>0)
    return dict(available=passed,u=u,s=s,states=Y,source_K=src[:,:,9],source_J=np.sqrt(src[:,:,2]),
                physical_angular_rate=grad,mass=D,checks=checks,actual_K_on_ray=at[:,:,9],
                pullback_Gram_minus_source=np.stack((Er-src[:,:,0],Fr-src[:,:,1],Gr-src[:,:,2]),axis=-1),
                angular_minus_J_squared=Gr-J**2,remaining_J_squared_minus_source=J**2-src[:,:,2],continuous_bound=False)

def fit(shot,d):
    if not shot['available']:return dict(available=False,reason='Measured coverage, radial progress, Jacobi sign, or return mass failed.')
    u,s,Y=shot['u'],shot['s'],shot['states'];r,z,U=Y[:,:,0],Y[:,:,1],Y[:,:,2]
    P=s[-1];n,m=model.dims(d);c=model.angular(s,P,d)[:,:,0]
    radial=np.unique(np.r_[u,np.linspace(RETURN[0],RETURN[-1],17)])
    ramp=1-model.step((u-.7591)/(END-.7591))
    dr=np.vstack((1+ramp[:,None]*(U-1),np.ones((len(radial)-len(u),len(s))))) if np.all(radial[:len(u)]==u) else None
    if dr is None:raise ValueError('Altered physical shoot/return order.')
    dr[len(u):]-=model.bump(radial[len(u):],RETURN)[:,0,None]*shot['mass'][None,:]/.005
    if min(np.min(dr),np.min(shot['physical_angular_rate']))<=model.FLOOR:return dict(available=False,reason='Positive chart below finite square-density design floor.')
    ds=np.empty((len(u),len(s)));offset=np.empty(len(u));tv=np.asarray(shot['physical_angular_rate'])
    for i,x in enumerate(u):
        if x>.7606:ds[i]=1.;offset[i]=0.;continue
        if np.any(r[-1]<x):return dict(available=False,reason='Measured angular interpolation uncovered.')
        v=np.array([np.interp(x,r[:,j],tv[:,j]) for j in range(len(s))])
        w=1-model.step((x-.7593)/(.7606-.7593));ds[i]=1+w*(v-1)
        offset[i]=w*np.interp(x,r[:,0],z[:,0])
    if np.min(ds)<=model.FLOOR:return dict(available=False,reason='Registered angular density below design floor.')
    def weights(x):return np.sqrt(np.r_[np.diff(x)[0],np.diff(x)[:-1]+np.diff(x)[1:],np.diff(x)[-1]]/2)
    def fit2(x,values,skip):
        w=weights(x);h=weights(s);b=model.basis(x,d)[...,0];c1=c[:,skip:]
        target=np.sqrt(values-model.FLOOR)-model.BASE
        # Separable weighted least squares, retaining numerical ranks and literal residuals.
        tmp,_,rk,_=np.linalg.lstsq(w[:,None]*b,w[:,None]*target,rcond=None)
        out,_,sk,_=np.linalg.lstsq(h[:,None]*c1,h[:,None]*tmp.T,rcond=None)
        return out.T,[int(rk),int(sk)],float(np.max(abs(b@out.T@c1.T-target)))
    q=np.zeros((2,n,m));q[0],re,ee=fit2(radial,dr,0)
    q[1,:,1:],se,es=fit2(u,ds,1);w=weights(u);bs=model.basis(u,d)[...,0]
    q[1,:,0],_,ok,_=np.linalg.lstsq(w[:,None]*bs,w*offset,rcond=None)
    return dict(available=True,q=q.ravel(),ranks=[*re,*se,int(ok)],radial_fit_error=ee,angular_fit_error=es,
                origin_fit_error=float(np.max(abs(bs@q[1,:,0]-offset))))
