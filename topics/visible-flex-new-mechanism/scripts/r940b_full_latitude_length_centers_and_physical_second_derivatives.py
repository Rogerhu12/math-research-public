"""Full physical two-jets for the R940B circumference-normalized candidate."""
import numpy as np
from functools import lru_cache
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_returned_vertical_spine_and_registered_equal_length_meridians as spatial

TWOPI=2*np.pi


def compose(X,J,H):
    V=X[:,1:3]
    M=X[:,[3,4,4,5]].reshape(-1,2,2,3)
    first=np.einsum('nki,nkx->nix',J,V)
    second=np.einsum('nai,nbj,nabx->nijx',J,J,M)+np.einsum('nkij,nkx->nijx',H,V)
    return np.stack((X[:,0],first[:,0],first[:,1],second[:,0,0],second[:,0,1],second[:,1,1]),axis=1)


def parent_six(q,t,p,kind):
    if kind!='tube' or not(np.any(q[base.SLICES[2]]) or np.any(q[base.SLICES[3]])):
        return spatial.spatial_jets(t,p,q,kind)
    dv=base.dictionary(t,p)@q[base.SLICES[2]]
    u=t+dv[:,0];dp=base.dictionary(u,p)@q[base.SLICES[3]]
    J=np.zeros((len(t),2,2));H=np.zeros((len(t),2,2,2))
    a=1+dv[:,1];b=dv[:,2];J[:,0,0]=a;J[:,0,1]=b
    J[:,1,0]=dp[:,1]*a;J[:,1,1]=1+dp[:,2]+dp[:,1]*b
    H[:,0]=dv[:,[3,4,4,5]].reshape(-1,2,2)
    H[:,1,0,0]=dp[:,3]*a*a+dp[:,1]*dv[:,3]
    H[:,1,0,1]=H[:,1,1,0]=dp[:,3]*a*b+dp[:,4]*a+dp[:,1]*dv[:,4]
    H[:,1,1,1]=dp[:,3]*b*b+2*dp[:,4]*b+dp[:,5]+dp[:,1]*dv[:,5]
    return compose(spatial.spatial_jets(u,p+dp[:,0],q,kind),J,H)


def target_radius(t,kind):
    if kind=='tube':
        k=np.pi/base.L
        s=np.sin(k*t);c=np.cos(k*t)
        return base.A-s**4/512,-4*k*s**3*c/512,-4*k*k*(3*s*s*c*c-s**4)/512
    if kind.endswith('flat'):return t,np.ones_like(t),np.zeros_like(t)
    Q=spatial._ZERO_VERTICAL
    z=base.cap(t,np.zeros_like(t),kind.startswith('lower'),Q,folded=False)
    return z[:,0,0],z[:,1,0],z[:,3,0]


def angle_terms(six):
    X,T,P,TT,TP,PP=np.moveaxis(six,-2,0)
    v=np.linalg.norm(P,axis=-1)
    if np.min(v)<1.e-13:raise ArithmeticError('constant or singular regular ring')
    unit=P/v[...,None]
    def dot(a,b):return np.sum(a*b,axis=-1)
    vp=dot(unit,PP);vt=dot(unit,TP);b=dot(unit,TT)
    Tu=(PP-unit*vp[...,None])/v[...,None]
    w=(dot(TP,TP)-vt*vt)/v-dot(Tu,TT)
    J=X*v[...,None];Jt=T*v[...,None]+X*vt[...,None]
    Jtt=TT*v[...,None]+2*T*vt[...,None]+X*w[...,None]-P*b[...,None]
    return v,vt,vp,w,b,J,Jt,Jtt


def integrate_spectrum(coeff,x):
    # Odd number of angular points. Constant plus the exact anchored integral of its real interpolant.
    modes=np.arange(1,coeff.shape[-2])
    phase=np.exp(1j*x[:,None]*modes)
    return coeff[:,0].real*x[:,None]+2*np.einsum('nkd,nk->nd',coeff[:,1:],(phase-1)/(1j*modes)).real


def spatial_field(t,p,co):
    from math import comb
    x=t/base.L
    def b(n,j):return 0. if j<0 or j>n else comb(n,j)*x**j*(1-x)**(n-j)
    out=np.zeros((len(x),6,3))
    for ji,j in enumerate((3,5)):
        br=b(8,j);dr=8*(b(7,j-1)-b(7,j))/base.L
        ddr=56*(b(6,j-2)-2*b(6,j-1)+b(6,j))/base.L**2
        for ki,(k,sine) in enumerate(((2,False),(2,True),(3,False),(3,True))):
            coe=co[ji,ki]
            if not np.any(coe):continue
            cs=np.cos(k*p);sn=np.sin(k*p)
            a,da=(sn,k*cs) if sine else (cs,-k*sn)
            out+=np.stack((br*a,dr*a,br*da,ddr*a,dr*da,-br*k*k*a),axis=1)[:,:,None]*coe
    return out


@lru_cache(maxsize=36)
def parent_cached(qbytes,tbytes,pbytes,kind):
    return parent_six(np.frombuffer(qbytes),np.frombuffer(tbytes),np.frombuffer(pbytes),kind)


class Reader:
    def __init__(self,q,order,coeff=None):
        if order<17 or order%2!=1:raise ValueError('odd angular order required')
        self.q=np.asarray(q,float).copy();self.order=order;self.angle=TWOPI*np.arange(order)/order
        self.coeff=np.zeros((2,4,3)) if coeff is None else np.asarray(coeff,float).reshape(2,4,3).copy()

    def raw(self,t,p,kind):
        Y=parent_cached(spatial.number(self.q),spatial.number(t),spatial.number(p),kind)
        if kind=='tube' and np.any(self.coeff):return Y+spatial_field(t,p,self.coeff)
        return Y

    @lru_cache(maxsize=24)
    def table(self,kind,data):
        t=np.frombuffer(data,dtype=np.float64);r,a=np.meshgrid(t,self.angle,indexing='ij')
        six=self.raw(r.ravel(),a.ravel(),kind).reshape(len(t),self.order,6,3)
        v,vt,_,w,b,J,Jt,Jtt=angle_terms(six)
        L=TWOPI*np.mean(v,axis=1);Lt=TWOPI*np.mean(vt,axis=1);Ltt=TWOPI*np.mean(w,axis=1)
        C=TWOPI*np.mean(J,axis=1)/L[:,None]
        Ct=(TWOPI*np.mean(Jt,axis=1)-C*Lt[:,None])/L[:,None]
        Ctt=(TWOPI*np.mean(Jtt,axis=1)-2*Ct*Lt[:,None]-C*Ltt[:,None])/L[:,None]
        spec=np.fft.rfft(np.stack((v,vt,w),axis=2),axis=1)/self.order
        modes=np.arange(spec.shape[1])
        fine=np.fft.irfft(spec[:,:,0],n=4*self.order,axis=1)*(4*self.order)
        floor=np.min(fine,axis=1)-np.pi/(4*self.order)*2*np.sum(modes[None,:]*np.abs(spec[:,:,0]),axis=1)
        # Lipschitz enclosure for the finite trigonometric velocity interpolant.
        return L,Lt,Ltt,C,Ct,Ctt,spec,b[:,0],floor

    def read(self,kind,t,p,size,arclength):
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        if t.ndim!=1 or not(0<=arclength<=1):raise ValueError('regular labelled vector and positive clock')
        if not size and not arclength:return self.raw(t,p,kind)
        # Both flat wings are genuine planar isometries, including their cylindrical whole-face bends.
        if kind.endswith('flat'):return self.raw(t,p,kind)
        unique,index=np.unique(t,return_inverse=True)
        L,Lt,Ltt,C,Ct,Ctt,spec,b0,floor=self.table(kind,spatial.number(unique))
        if np.any(1-arclength+arclength*TWOPI*floor/L<=0):raise ArithmeticError('uncertified finite angular inverse')
        L,Lt,Ltt,C,Ct,Ctt,spec,b0=(a[index] for a in (L,Lt,Ltt,C,Ct,Ctt,spec,b0))
        D,Dt,Dtt=target_radius(t,kind);l=Lt/L
        logder=size*(Dt/D-l)
        lam=(TWOPI*D/L)**size
        dl=lam*logder
        ddl=lam*(logder**2+size*(Dtt/D-(Dt/D)**2-Ltt/L+l*l))
        fac=arclength*TWOPI/L
        want=np.mod(p,TWOPI)
        if arclength:
            lo=np.zeros_like(t);hi=np.full_like(t,TWOPI)
            for _ in range(42):
                u=(lo+hi)/2;U=integrate_spectrum(spec[:,:,:1],u)[:,0]
                left=(1-arclength)*u+fac*U<want
                lo=np.where(left,u,lo);hi=np.where(left,hi,u)
            u=np.where(want==0,0.,(lo+hi)/2)
        else:u=want
        U,Ut,W=integrate_spectrum(spec,u).T
        six=self.raw(t,u,kind);X,T,P,TT,TP,PP=np.moveaxis(six,1,0)
        v,vt,vp,_,b,*_=angle_terms(six);Utt=W+b-b0
        At=fac*(Ut-l*U);Ap=1-arclength+fac*v
        if np.min(Ap)<=0 or not np.all(np.isfinite(Ap)):raise ArithmeticError('angular derivative')
        step=np.abs((1-arclength)*u+fac*U-want)
        if np.max(step)>2.e-9:raise ArithmeticError('angular inverse residual')
        Atp=fac*(vt-l*v);App=fac*vp
        Att=fac*(Utt-2*l*Ut+(2*l*l-Ltt/L)*U)
        ut=-At/Ap;up=1/Ap
        utt=-(Att+2*Atp*ut+App*ut*ut)/Ap
        utp=-(Atp+App*ut)*up/Ap;upp=-App*up*up/Ap
        J=np.zeros((len(t),2,2));H=np.zeros((len(t),2,2,2));J[:,0,0]=1
        J[:,1,0]=ut;J[:,1,1]=up
        H[:,1]=np.stack((utt,utp,utp,upp),axis=1).reshape(-1,2,2)
        la,d1,d2=lam[:,None],dl[:,None],ddl[:,None]
        Y=np.stack((C+la*(X-C),Ct+d1*(X-C)+la*(T-Ct),la*P,
                    Ctt+d2*(X-C)+2*d1*(T-Ct)+la*(TT-Ctt),d1*P+la*TP,la*PP),axis=1)
        return compose(Y,J,H)


def jet_shift(Y,values,first,second,turn):
    # Y has already been evaluated at p+turn(t). The first three columns concern world translation.
    v=first[:,3,None];a=second[:,3,None];X,T,P,TT,TP,PP=np.moveaxis(Y,1,0)
    return np.stack((X+values[:,:3],T+v*P+first[:,:3],P,
        TT+2*v*TP+v*v*PP+a*P+second[:,:3],TP+v*PP,PP),axis=1)
