"""Fit a spatially constant world quadratic form on a real torus slice."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.spatial import cKDTree


def covector(x):
    a,b,c=np.moveaxis(x,-1,0)
    return np.stack((a*a,b*b,c*c,2*a*b,2*a*c,2*b*c),axis=-1)


def unpack(p):
    a,b,c,h,k,l=p
    return np.array([[1+a,h,k],[h,1+b,l],[k,l,1+c]])


def transform(F,T,n,N,p):
    L=np.linalg.cholesky(unpack(p));dual=np.linalg.inv(L).T
    raw=n@dual;length=np.linalg.norm(raw,axis=-1);nn=raw/length[:,None]
    U=N@dual
    dN=(U-np.einsum('...ia,...a->...i',U,nn)[:,:,None]*nn[:,None,:])/length[:,None,None]
    return F@L,T@L,nn,dN


def harmonic_rows(P,H,dirs=None):
    if dirs is None:_,dirs=eigh(P.H,H)
    out=[];rhs=[]
    n=np.cross(P.T[...,0,:],P.T[...,1,:]);n/=np.linalg.norm(n,axis=-1)[...,None]
    projector=np.array([1.,1.,1.,0.,0.,0.])-covector(n)
    for v in dirs.T:
        alpha=(P.D@v[...,None])[...,0];flux=(P.inverse@alpha[...,None])[...,0]
        world=np.einsum('...i,...ia->...a',flux,P.T)
        length=(world*world).sum(-1)
        local=.5*length[...,None]*projector-covector(world)
        out.append((local*P.density[...,None]).mean(axis=(0,1))/(v@P.H@v))
        rhs.append(np.log((v@P.H@v)/(v@H@v)))
    return np.asarray(out),np.asarray(rhs)

    

def marked_coordinates(H):
    root=np.sqrt(np.linalg.det(H))
    return np.array([np.log(H[0,0]/root),H[0,1]/root])


def marked_rows(P):
    """Differentiate two independent marked conformal coordinates, including the off-diagonal."""
    normal=np.cross(P.T[...,0,:],P.T[...,1,:]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    projector=np.array([1.,1.,1.,0.,0.,0.])-covector(normal)
    flux=np.einsum('...im,...ia->...ma',P.inverse@P.D,P.T)
    derivative=np.empty((2,2,6))
    for i,j in ((0,0),(0,1),(1,1)):
        left,right=flux[...,i,:],flux[...,j,:]
        cross=(covector(left+right)-covector(left-right))/4
        stress=.5*np.sum(left*right,axis=-1)[...,None]*projector-cross
        derivative[i,j]=derivative[j,i]=(stress*P.density[...,None]).mean(axis=(0,1))
    common=.5*np.einsum('ij,jik->k',np.linalg.inv(P.H),derivative)
    h=marked_coordinates(P.H)
    return np.stack((derivative[0,0]/P.H[0,0]-common,
                     derivative[0,1]/np.sqrt(np.linalg.det(P.H))-h[1]*common)),h

def integral_rows(T,n,N):
    G=T@T.swapaxes(1,2);area=np.sqrt(np.linalg.det(G))
    second=-T@N.swapaxes(1,2);K=np.linalg.det(second)/np.linalg.det(G)
    mass=np.maximum(K,0.)*area
    if area.mean()<=0 or mass.mean()<=0:raise ArithmeticError('degenerate closed-slice integral')
    identity=np.array([1.,1.,1.,0.,0.,0.])
    nn=covector(n)
    area_row=.5*((identity-nn)*area[:,None]).mean(0)/area.mean()
    curvature_row=.5*((3*nn-identity)*mass[:,None]).mean(0)/mass.mean()
    return np.array([area.mean(),mass.mean()]),np.stack((area_row,curvature_row))


def signed_quadratic_rows(T,n,N):
    """Physical second-curvature moments and their log derivatives in each signed region."""
    G=T@T.swapaxes(1,2)
    area=np.sqrt(np.linalg.det(G))
    K=np.linalg.det(-T@N.swapaxes(1,2))/np.linalg.det(G)
    nn=covector(n);identity=np.array([1.,1.,1.,0.,0.,0.])
    weights=np.stack((np.maximum(K,0.)**2*area,np.minimum(K,0.)**2*area),axis=1)
    totals=weights.mean(0)
    if min(totals)<=0:raise ArithmeticError('positive and negative curvature needed')
    rows=weights.T@(-1.5*identity+3.5*nn)/len(T)/totals[:,None]
    return totals,rows


def top(rows,k):
    return np.arange(len(rows)) if len(rows)<=k else np.argpartition(rows,-k)[-k:]


class Slice:
    def __init__(self,F,T,n,N,H,r,period_load,period_value):
        self.E=np.linalg.solve(np.linalg.cholesky(H),T)
        base=T@T.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(base))
        self.U=inv@T;self.r=r
        second=-T@N.swapaxes(1,2)
        self.II=inv@(.5*(second+second.swapaxes(1,2)))@inv.swapaxes(1,2)
        n=n/np.linalg.norm(n,axis=1)[:,None]
        self.nc=covector(n)
        tree=cKDTree(F);pairs=[]
        for sign in (-1.,1.):
            j=tree.query(F+sign*r*n,k=min(14,len(F)))[1]
            i=np.broadcast_to(np.arange(len(F))[:,None],j.shape)
            pairs.append(np.stack([i[i!=j],j[i!=j]],axis=1))
        i,j=np.unique(np.concatenate(pairs),axis=0).T
        delta=F[j]-F[i];length2=(delta*delta).sum(1)
        if np.any(length2<=0):raise ArithmeticError('coincident nonidentical sampled feet')
        self.chord=covector(delta)/length2[:,None]
        self.factor=r*abs((delta*n[i]).sum(1))/length2
        self.normal=self.nc[i]
        self.period_load,self.period_value=period_load,period_value

    def separate(self,x,hweight,margin):
        p=x[:6];P=unpack(p);e=x[6];out=[];bound=[];excess=[]
        def append(A,b,penalty):
            rows=np.column_stack((A,np.full(len(b),penalty)))
            err=rows@x-b
            ix=top(err,12);out.append(rows[ix]);bound.append(b[ix]);excess.append(float(err.max()))
        metric=self.E@P@self.E.swapaxes(1,2)
        val,V=np.linalg.eigh(metric)
        for side,idx in ((-1.,0),(1.,1)):
            w=V[:,:,idx]
            world=np.einsum('na,nai->ni',w,self.E)
            a=covector(world)
            append(side*a,side*(1-(world*world).sum(1)),-1.)
        tau=1+.5*(self.nc@p)
        for sign in (-1.,1.):
            scale=sign*self.r/margin
            window=self.U@P@self.U.swapaxes(1,2)+scale*tau[:,None,None]*self.II
            vals,vec=np.linalg.eigh(window)
            w=vec[:,:,0];world=np.einsum('na,nai->ni',w,self.U)
            beta=scale*np.einsum('ni,nij,nj->n',w,self.II,w)
            append(-covector(world)-.5*beta[:,None]*self.nc,1+beta,0.)
        f=self.factor/margin
        append(-self.chord+f[:,None]*self.normal,1-2*f,0.)
        if hweight:
            for sign in (-1.,1.):
                append(sign*hweight*self.period_load,-sign*hweight*self.period_value,-1.)
        return np.vstack(out),np.concatenate(bound),max(excess)

    def fit(self,trust,hweight=2.5,guard=.9995,iterations=18):
        witnessed=max(self.r*np.max(np.abs(np.linalg.eigvalsh(self.II))),2*np.max(self.factor))
        guard=min(1.-1e-8,max(guard,witnessed+1e-9))
        base=np.zeros(7);A,b,_=self.separate(base,hweight,guard)
        box=[(-trust,trust)]*6+[(0.,8.)];C=np.r_[np.zeros(6),1.]
        # The Gershgorin bound 1-3*trust applies to every coefficient interpolation.
        if not 0<trust<1/3:raise ValueError('uniform positive world tensor required')
        for j in range(iterations):
            sol=linprog(C,A_ub=A,b_ub=b,bounds=box,method='highs')
            if not sol.success:return np.zeros(6),{'status':int(sol.status),'iterations':j+1}
            rows,rhs,err=self.separate(sol.x,hweight,guard)
            if err<1e-8:break
            A=np.vstack([A,rows]);b=np.r_[b,rhs]
        return sol.x[:6],dict(status=0,iterations=j+1,estimated_peak=float(sol.x[-1]),separation=float(err))

def combined_step(raw,shape,Href,probes,integral_target,seed,signed_target=None):
    from affine_conformal_rows import Periods
    orthonormal=np.array([1.,1.,1.,1/np.sqrt(2),1/np.sqrt(2),1/np.sqrt(2)])
    def evaluate(p,load):
        _,T,n,N=transform(*raw,p)
        ph=Periods(T.reshape(*shape,2,3))
        amounts,extra=integral_rows(T,n,N)
        energy=np.log(np.diag(probes.T@ph.H@probes)/np.diag(probes.T@Href@probes))
        value=np.r_[energy,np.log(amounts/integral_target)]
        if signed_target is not None:
            moments,grad=signed_quadratic_rows(T,n,N)
            value=np.r_[value,np.log(moments/signed_target)];extra=np.vstack((extra,grad))
        if not load:return value,None
        rows,_=harmonic_rows(ph,Href,probes)
        return value,np.vstack((rows,extra))*orthonormal
    p=seed.copy();scores=[]
    for _ in range(3):
        value,A=evaluate(p,True)
        old=np.linalg.norm(value);scores.append(float(old))
        U,w,V=np.linalg.svd(A,full_matrices=False)
        dz=-V.T@((w/(w*w+1.e-6))*(U.T@value))
        dz*=min(1.,.022/max(1.e-15,np.linalg.norm(dz)))
        L=np.linalg.cholesky(unpack(p))
        for gain in (1.,.5,.25,.125):
            P=L@unpack(gain*orthonormal*dz)@L.T
            proposed=np.array([P[0,0]-1,P[1,1]-1,P[2,2]-1,P[0,1],P[0,2],P[1,2]])
            if np.max(abs(proposed))>.061:continue
            trial,_=evaluate(proposed,False)
            if np.linalg.norm(trial)<old-1.e-9:
                p=proposed;break
        else:break
    return p,scores
