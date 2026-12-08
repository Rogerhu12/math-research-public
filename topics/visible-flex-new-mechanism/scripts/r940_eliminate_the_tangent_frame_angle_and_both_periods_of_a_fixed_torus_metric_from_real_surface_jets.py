"""Gauss and tangent spin for one chosen metric. The world frame is global."""
import numpy as np
from scipy.spatial.transform import Rotation

def material_jet(surface,points,definitions,base):
    W=np.array([surface.six(float(h),points) for h in definitions]).swapaxes(0,1)
    T=W[:,:,1:3]
    G=T@T.swapaxes(-1,-2)
    dd=W[:,:,[3,4,4,5]].reshape(*T.shape[:2],2,2,3)
    dG=[]
    for i in range(2):
        q=dd[:,:,:,i,:]@T.swapaxes(-1,-2)
        dG.append(q+q.swapaxes(-1,-2))
    out=[]
    for start in range(0,len(points),80):
        rows=slice(start,start+80)
        gg=G[rows];H,info=base.fit(gg,True)
        f=info['soft_value'];y=info['hyperbolic_center']
        dtarget=np.zeros((len(H),2,2,2))
        for i,j in [(0,0),(0,1),(1,1)]:
            load=np.zeros_like(H);load[:,i,j]=1 if i==j else .5
            if i!=j:load[:,j,i]=.5
            pull=base.center.target_pullback(gg,y,load,*base.FINE[-1])
            weighted=np.cosh(f)[:,None,None,None]*pull
            weighted+=(np.sinh(f)*H[:,i,j])[:,None,None,None]*info['metric_load']
            for k in range(2):
                dtarget[:,k,i,j]=dtarget[:,k,j,i]=np.einsum('ntab,ntab->n',weighted,dG[k][rows])
        Hb=H*np.cosh(f)[:,None,None];L=np.linalg.cholesky(Hb);inv=np.linalg.inv(L)
        dL=[]
        for k in range(2):
            z=inv@dtarget[:,k]@inv.swapaxes(1,2)
            dL.append(L@(np.tril(z,-1)+.5*np.eye(2)[None]*z))
        dL=np.stack(dL,axis=1)
        curls=dL[:,0,1,:]-dL[:,1,0,:]
        B=np.stack([L[:,1,1],-L[:,0,1],-L[:,1,0],L[:,0,0]],axis=1).reshape(-1,2,2)
        alpha=np.linalg.solve(B,curls[...,None])[...,0]
        out.append((L,dL,alpha))
    return tuple(np.concatenate([v[i] for v in out]) for i in range(3))


def world_frame(W):
    T=W[:,1:3];dd=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    b=T[:,0]/np.linalg.norm(T[:,0],axis=1)[:,None]
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    z=np.cross(n,b)
    alpha=np.einsum('pd,pkd->pk',z,dd[:,0])/np.linalg.norm(T[:,0],axis=1)[:,None]
    h=np.einsum('pd,pikd->pik',n,dd)
    dn=-(np.linalg.solve(T@T.swapaxes(1,2),h).swapaxes(1,2)@T)
    spin=np.stack([-np.einsum('pd,pkd->pk',a,dn) for a in [b,z]],axis=1)
    return np.stack((b,z,n),axis=1),alpha,spin,dn


def exp_rotate(frame,alpha,second,dn,omega,domega):
    angle=np.linalg.norm(omega,axis=1)
    a=np.full(len(angle),.5);b=np.full(len(angle),1/6)
    good=angle>1e-4
    a[good]=2*np.sin(angle[good]/2)**2/angle[good]**2
    b[good]=(angle[good]-np.sin(angle[good]))/angle[good]**3
    a[~good]-=angle[~good]**2/24;b[~good]-=angle[~good]**2/120
    c=np.cross(omega[:,None,:],domega)
    body=domega-a[:,None,None]*c+b[:,None,None]*np.cross(omega[:,None,:],c)
    rot=Rotation.from_rotvec(omega).as_matrix()
    oldn=frame[:,2];newframe=frame@rot.swapaxes(1,2)
    newalpha=alpha+np.einsum('pd,pkd->pk',oldn,body)
    axes=np.cross(frame[:,:2],oldn[:,None,:])
    newsecond=second+axes@body.swapaxes(1,2)
    newdn=(dn+np.cross(body,oldn[:,None,:]))@rot.swapaxes(1,2)
    return newframe,newalpha,newsecond,newdn


class Gauge:
    def __init__(self,n,m):
        self.n,self.m=n,m
        u,v=np.meshgrid(2*np.pi*np.fft.fftfreq(n)*n,2*np.pi*np.fft.fftfreq(m)*m,indexing='ij')
        self.k=np.stack([u,v],axis=-1)
        self.den=u*u+v*v;self.den[0,0]=1.
    def potential(self,a):
        z=np.fft.fftn(a.reshape(self.n,self.m,2,-1),axes=(0,1))
        coeff=-1j*np.einsum('nmi,nmic->nmc',self.k,z)/self.den[...,None]
        p=np.fft.ifftn(coeff,axes=(0,1)).real.reshape(self.n*self.m,-1)
        dp=np.fft.ifftn(1j*self.k[...,None]*coeff[:,:,None,:],axes=(0,1)).real.reshape(self.n*self.m,2,-1)
        return p,dp
    def gradients(self,field):
        z=np.fft.fftn(field.reshape(self.n,self.m,-1),axes=(0,1))
        return np.fft.ifftn(1j*self.k[...,None]*z[:,:,None,:],axes=(0,1)).real.reshape(self.n*self.m,2,-1)


def turn(frame,second,phi):
    c=np.cos(phi);s=np.sin(phi)
    R=np.stack([c,s,-s,c],axis=1).reshape(-1,2,2)
    return R@frame[:,:2],R@second


def normal_curl(L,m):
    return np.sum(m[:,:,0]*L[:,1,:]-m[:,:,1]*L[:,0,:],axis=1)


def eliminated(L,alpha_H,frame,alpha,m,gauge,T,fraction=1.):
    difference=alpha_H-alpha
    phi,dp=gauge.potential(difference[...,None])
    p=fraction*phi[:,0];grad=fraction*dp[:,:,0]
    deficit=difference-grad
    bs,ms=turn(frame,m,p);alt=np.stack((bs[:,1],-bs[:,0]),axis=1)
    ma=np.stack((ms[:,1],-ms[:,0]),axis=1)
    A0=L@bs;A1=L@alt
    c0=normal_curl(L,ms);c1=normal_curl(L,ma)
    # Normalize the scalar normal curl by the material area form. Scale
    # the two periods in the same fixed chart by fixed positive weights.
    rho=np.linalg.det(L)
    curves=np.stack([c0/rho,c1/rho])
    harm=np.stack([A0.mean(0),A1.mean(0)]).reshape(2,6)
    Q=curves@curves.T/len(L)+harm@harm.T
    eig,v=np.linalg.eigh(Q)
    ray=v[:,0]
    A=ray[0]*A0+ray[1]*A1
    if np.sum(A*T)<0:ray=-ray;A=-A
    sigma=float(np.arctan2(ray[1],ray[0]));bs,ms=turn(frame,m,p+sigma)
    return A,dict(phi=p,gradient=grad,basis=bs,second=ms,sigma=sigma,
        gamma=deficit,normal_curl=normal_curl(L,ms),periods=A.mean(0),
        optimal_phase_eigenvalues=eig,Q=Q,target_spin_mean=difference.mean(0))


def residual(A,info,L):
    count=len(A)
    return np.r_[info['gamma'].reshape(-1)/np.sqrt(count),
        info['normal_curl']/(np.linalg.det(L)*np.sqrt(count)),info['periods'].ravel()]


def linear_columns(A,L,state,frame,dn,gauge,basis):
    n=len(A);normal=frame[:,2];rho=np.linalg.det(L)
    axes=np.cross(state['basis'],normal[:,None])
    P=basis.shape[-1];eye=np.eye(3)
    output=np.empty((3*n+6,3*P))
    for j in range(0,P,6):
        sub=basis[:,:,j:j+6];v=sub[:,0];d=sub[:,1:3]
        m=v.shape[1]
        eta=(v[:,:,None,None]*eye[None,None]).reshape(n,3*m,3)
        deta=(d[:,:,:,None,None]*eye[None,None,None]).reshape(n,2,3*m,3)
        dalpha=np.einsum('pi,pami->pam',normal,deta)
        df,ddf=gauge.potential(-dalpha)
        dgamma=-dalpha-ddf
        de=deta+dn[:,:,None,:]*df[:,None,:,None]
        dm=np.einsum('pei,pami->peam',axes,de)
        dc=np.sum(dm[:,:,0]*L[:,1,:,None]-dm[:,:,1]*L[:,0,:,None],axis=1)
        zeta=eta+df[:,:,None]*normal[:,None,:]
        period=np.cross(zeta[:,None,:,:],A[:,:,None,:]).mean(0).transpose(0,2,1)
        output[:,3*j:3*(j+m)]=np.vstack([dgamma.reshape(2*n,3*m)/np.sqrt(n),
            dc/(rho[:,None]*np.sqrt(n)),period.reshape(6,3*m)])
    return output


def spin_update(W,L,alpha_H,gauge,basis,frequency,iterations=3,check=False):
    """The nonlinear spin is eliminated again after every true SO(3) rotation."""
    T=W[:,1:3];frame,alpha,second,dn=world_frame(W)
    log=[];A,cur=eliminated(L,alpha_H,frame,alpha,second,gauge,T)
    initial=fval=float(residual(A,cur,L)@residual(A,cur,L))
    check_rows=[]
    for step in range(iterations):
        J=linear_columns(A,L,cur,frame,dn,gauge,basis)
        r=residual(A,cur,L);rhs=J.T@r
        # Uniform rotations only affect the world gauge. All modes here have
        # zero mean. Penalize large derivatives of the actual world-frame field.
        reg=np.repeat(.0008*(1+np.sum(frequency**2,axis=1)/(2*np.pi)**2),3)
        coef=np.linalg.solve(J.T@J+np.diag(reg),-rhs).reshape(-1,3)
        for size in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            omega=basis[:,0]@coef;ds=basis[:,1:3]@coef
            if step==0 and size==1 and check:
                slope=2*float(rhs@coef.ravel())
                for small in [.002,.0005,.000125]:
                    f=[]
                    for factor in [-small,small]:
                        fr,a,m,t=exp_rotate(frame,alpha,second,dn,factor*omega,factor*ds)
                        y,st=eliminated(L,alpha_H,fr,a,m,gauge,T)
                        z=residual(y,st,L);f.append(float(z@z))
                    check_rows.append([small,(f[1]-f[0])/(2*small),slope])
            fr,a,m,t=exp_rotate(frame,alpha,second,dn,size*omega,size*ds)
            y,st=eliminated(L,alpha_H,fr,a,m,gauge,T)
            z=residual(y,st,L);f=float(z@z)
            if f<fval-1e-12:
                log.append(dict(step=step,accepted=size,before=fval,after=f,
                    tangential=float(np.mean(np.sum(st['gamma']**2,axis=1))),
                    normal=float(np.mean((st['normal_curl']/np.linalg.det(L))**2)),
                    periods=float(np.sum(st['periods']**2)),angle=st['sigma']))
                frame,alpha,second,dn=fr,a,m,t;A,cur=y,st;fval=f;break
        else:break
    gram=np.max(abs(A@A.swapaxes(-1,-2)-L@L.swapaxes(-1,-2)))
    return A,dict(steps=log,baseline=initial,final=fval,angle=cur['sigma'],
        eigenvalues=cur['optimal_phase_eigenvalues'].tolist(),differential_test=check_rows,
        worst_gram_error=float(gram),spin_mean=np.mean(cur['gamma'],axis=0).tolist())


class FrozenChart:
    """A positive global smooth metric defined from one fixed odd table of
    true 48-phase center evaluations. The finite Fourier log-Cholesky
    coefficients, not the data sampling rule, now define the metric exactly.
    """
    def __init__(self,H,n,m):
        self.n,self.m=n,m
        L=np.linalg.cholesky(H).reshape(n,m,2,2)
        v=np.stack([np.log(L[:,:,0,0]),L[:,:,1,0],np.log(L[:,:,1,1])],axis=-1)
        self.c=np.fft.fftn(v,axes=(0,1),norm='forward')
        self.ku=2*np.pi*np.fft.fftfreq(n)*n;self.kv=2*np.pi*np.fft.fftfreq(m)*m
    def eval(self,x):
        val=[];der=[]
        for p in np.array_split(x,max(1,(len(x)+119)//120)):
            e=np.exp(1j*p[:,0,None]*self.ku[None]);f=np.exp(1j*p[:,1,None]*self.kv[None])
            cm=np.einsum('pa,abc->pbc',e,self.c,optimize=True)
            raw=np.einsum('pb,pbc->pc',f,cm).real
            ddx=np.einsum('pa,abc->pbc',e*(1j*self.ku),self.c,optimize=True)
            dx=np.einsum('pb,pbc->pc',f,ddx).real
            dy=np.einsum('pb,pbc->pc',f*(1j*self.kv),cm).real
            z=np.zeros((len(p),2,2));z[:,0,0]=np.exp(raw[:,0]);z[:,1,0]=raw[:,1];z[:,1,1]=np.exp(raw[:,2])
            dz=np.zeros((len(p),2,2,2))
            for k,dk in enumerate((dx,dy)):
                dz[:,k,0,0]=z[:,0,0]*dk[:,0];dz[:,k,1,0]=dk[:,1]
                dz[:,k,1,1]=z[:,1,1]*dk[:,2]
            val.append(z);der.append(dz)
        L=np.concatenate(val);dL=np.concatenate(der)
        curl=dL[:,0,1,:]-dL[:,1,0,:]
        B=np.stack([L[:,1,1],-L[:,0,1],-L[:,1,0],L[:,0,0]],axis=1).reshape(-1,2,2)
        return L,dL,np.linalg.solve(B,curl[...,None])[...,0]
