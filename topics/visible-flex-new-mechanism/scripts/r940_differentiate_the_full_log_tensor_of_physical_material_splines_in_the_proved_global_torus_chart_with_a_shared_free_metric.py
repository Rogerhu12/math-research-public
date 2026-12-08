"""Matrix-free full log-Gram response of C4 material splines moving the actual world torus."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
import r940_fit_a_single_smooth_periodic_common_metric_to_the_registered_torus_with_positive_coefficients_and_full_matrix_cuts as fit

tr=lambda a:a.swapaxes(-1,-2)
def pack(a):
    return np.stack((a[...,0,0],np.sqrt(2)*a[...,0,1],a[...,1,1]),axis=-1)
def unpack(v):
    return np.stack((v[...,0],v[...,1]/np.sqrt(2),v[...,1]/np.sqrt(2),v[...,2]),axis=-1).reshape(v.shape[:-1]+(2,2))
def times(t,n):
    u=np.asarray(t)*(n-1);j=np.minimum(n-2,np.floor(u).astype(int));q=u-j
    a=np.zeros((len(t),n));a[np.arange(len(t)),j]=1-q;a[np.arange(len(t)),j+1]=q
    return a


class JetTensor:
    def __init__(self,world,metric,material,time,n=15,m=9,nt=13,hn=9,hm=6):
        self.X=world
        self.shape=(nt,n*m,3);self.hshape=(hn*hm,3);self.n=n;self.m=m
        self.nd=np.prod(self.shape);self.nvars=self.nd+np.prod(self.hshape)
        self.B=fit.spline_all(material,n,m);self.D=fit.design(material,hn,hm)
        self.W=times(time,nt);self.L=np.linalg.inv(np.linalg.cholesky(metric))
        self.T=self.L[None]@world[:,:,1:3]
        self.C=self.T@tr(self.T)
        self.lam,self.U=np.linalg.eigh(self.C)
        self.logs=np.log(self.lam)
        self.R=(self.U*self.logs[...,None,:])@tr(self.U)
        a,b=np.moveaxis(self.lam,-1,0);m0=(a+b)/2
        ratio=(b-a)/(2*m0)
        z=np.ones_like(a)
        np.divide(np.arctanh(ratio),ratio,out=z,where=ratio!=0)
        diag=np.stack((1/a,z/m0,z/m0,1/b),axis=-1)
        self.kernel=diag.reshape(self.C.shape)
    def parts(self,x):
        return x[:self.nd].reshape(self.shape),x[self.nd:].reshape(self.hshape)
    def logdiff(self,a):
        return self.U@(self.kernel*(tr(self.U)@a@self.U))@tr(self.U)
    def spatial(self,co,idx=(0,1,2,3,4,5)):
        """Evaluate a world vector spline and requested true material derivatives."""
        f=np.einsum('jk,kcd->cjd',self.W,co,optimize=True)
        cols=f.reshape(f.shape[0],-1)
        return np.stack([(self.B[i]@cols).reshape(-1,len(self.W),3).transpose(1,0,2) for i in idx],axis=2)
    def target(self,hh):
        return unpack(self.D@hh)
    def jvp(self,x):
        co,hh=self.parts(x);dv=self.spatial(co,(1,2));S=self.target(hh)
        u=self.L[None]@dv;c=u@tr(self.T)
        dC=c+tr(c)-(S[None]@self.C+self.C@S[None])*.5
        return self.logdiff(dC)
    def vjp(self,a):
        Q=self.logdiff(a);T=2*tr(self.L)[None]@Q@self.T
        c=sum(self.B[i+1].T@T[:,:,i].transpose(1,0,2).reshape(len(self.L),-1) for i in range(2))
        world=np.einsum('jk,cjd->kcd',self.W,c.reshape(-1,len(self.W),3),optimize=True)
        H=-(Q@self.C+self.C@Q).sum(axis=0)*.5
        hh=self.D.T@pack(H)
        return np.concatenate((world.ravel(),hh.ravel()))
    def finite(self,x,step):
        co,hh=self.parts(x)
        w=self.X+step*self.spatial(co)
        S=np.eye(2)+step*self.target(hh)
        eig,V=np.linalg.eigh(S)
        if eig.min()<=0:return w,None
        P=(V*(eig**-.5)[...,None,:])@tr(V)
        T=P[None]@self.L[None]@w[:,:,1:3]
        d,U=np.linalg.eigh(T@tr(T))
        if d.min()<=0:return w,None
        return w,(U*np.log(d)[...,None,:])@tr(U)
    def least_squares(self,exponent,iters=40,reg=.07):
        rate=abs(self.logs).max(axis=-1);q=np.minimum(1,rate/(np.quantile(rate,.995)+1e-12))
        root=np.sqrt(.08+q**exponent)
        n=len(root.ravel())*3
        residual=(root[:,:,None]*pack(self.R)).ravel()
        def mv(x):return np.r_[(root[:,:,None]*pack(self.jvp(x))).ravel(),reg*x]
        def tv(y):
            u=unpack(y[:n].reshape(*root.shape,3)*root[:,:,None])
            return self.vjp(u)+reg*y[n:]
        op=LinearOperator((n+self.nvars,self.nvars),dtype=float,matvec=mv,rmatvec=tv)
        res=lsmr(op,np.r_[-residual,np.zeros(self.nvars)],atol=2e-7,btol=2e-7,maxiter=iters)
        x=res[0]
        return x,dict(iters=int(res[2]),remaining=float(res[3]),normal=float(res[4]),
                      world_coefficient=float(abs(x[:self.nd]).max()),target_coefficient=float(abs(x[self.nd:]).max()))
    def geometry_direction(self,k,kind,ids,axis,normal):
        """Material-coordinate Hermite representer at a genuinely active station."""
        x=np.zeros(self.nvars);co,_=self.parts(x)
        if kind=='curvature':
            i=int(ids[0]);a,b=axis
            B=[self.B[j][i:i+1].toarray()[0] for j in range(6)]
            rows=np.stack([B[0],B[1],B[2],a*a*B[3]+2*a*b*B[4]+b*b*B[5]])
            target=np.array([0.,0.,0.,1.])
        else:
            i,j=map(int,ids)
            rows=np.stack([self.B[0][i:i+1].toarray()[0],self.B[0][j:j+1].toarray()[0]])
            target=np.array([.5,-.5])
        norms=np.linalg.norm(rows,axis=1);rows=rows/np.maximum(norms[:,None],1e-14)
        weights=rows.T@np.linalg.lstsq(rows@rows.T,target/np.maximum(norms,1e-14),rcond=1e-9)[0]
        co[k]=weights[:,None]*normal
        return x


def check(jet):
    rng=np.random.default_rng(612251)
    x=rng.normal(size=jet.nvars);x/=max(abs(x))
    Q=unpack(rng.normal(size=jet.R.shape[:-2]+(3,)))
    J=jet.jvp(x);left=float((J*Q).sum());right=float(x@jet.vjp(Q))
    eps=3e-6
    _,p=jet.finite(x,eps);_,m=jet.finite(x,-eps)
    err=float(abs((p-m)/(2*eps)-J).max()/(1+abs(J).max()))
    adj=abs(left-right)/(1+abs(left)+abs(right))
    if max(err,adj)>3e-6:raise ArithmeticError(('material normal equations',err,adj))
    return dict(fd=err,adjoint=adj)
