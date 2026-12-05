"""Fit one spherical-cap-compatible full tensor to all moving worlds in their shared material coordinates."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_define_one_periodic_positive_material_tensor_and_compose_two_capped_positive_labels_on_the_moving_sphere as charts


def transpose(a):
    return a.swapaxes(-1,-2)


def sym(x):
    out=np.empty((len(x),2,2))
    out[:,0,0]=x[:,0]
    out[:,1,0]=out[:,0,1]=x[:,1]
    out[:,1,1]=x[:,2]
    return out


class Correction:
    def __init__(self,base,nr,na):
        self.base=base
        self.pole=base.pole
        self.S=base.S
        self.na=na
        self.limit=.15
        bound=self.pole-.687*self.S
        knots=np.linspace(-bound,bound,nr+1)
        knots=np.r_[[knots[0]]*4,knots[1:-1],[knots[-1]]*4]
        self.rad=BSpline(knots,np.eye(len(knots)-4),3,extrapolate=False)
        self.n=len(self.rad.c)*na
        self.coef=np.zeros((self.n,3))

    def basis(self,s,u,der=None):
        # Four positive periodic cardinal cubic weights per angular cell.
        a=(u%(2*np.pi))*(self.na/(2*np.pi))
        j=np.floor(a).astype(int)
        w=a-j
        W=np.stack([(1-w)**3,3*w**3-6*w*w+4,-3*w**3+3*w*w+3*w+1,w**3],axis=1)/6
        if der=='u':
            W=np.stack([-3*(1-w)**2,9*w*w-12*w,-9*w*w+6*w+3,3*w*w],axis=1)*(self.na/(12*np.pi))
        aj=(j[:,None]+np.arange(-1,3))%self.na
        z=(self.pole-abs(s))/self.S
        v,d=charts.gate((z-.694)/.23)
        d*=-np.sign(s)/(.23*self.S)
        rr=np.nan_to_num(self.rad(s),nan=0.)
        if der=='s':
            rr=np.nan_to_num(self.rad(s,nu=1),nan=0.)*v[:,None]+d[:,None]*rr
        else:
            rr*=v[:,None]
        i,k=np.nonzero(rr)
        rows=np.repeat(i,4)
        cols=(k[:,None]*self.na+aj[i]).ravel()
        values=(rr[i,k,None]*W[i]).ravel()
        return sparse.csr_matrix((values,(rows,cols)),shape=(len(s),self.n))

    def jets(self,s,u):
        base,bs,bu=self.base.jets(s,u)
        L=np.linalg.cholesky(base)
        inv=np.linalg.inv(L)
        V=np.eye(2)+sym(self.basis(s,u)@self.coef)
        G=L@V@transpose(L)
        def derivative(dG,tag):
            A=np.tril(inv@dG@transpose(inv))
            A[:,0,0]*=.5
            A[:,1,1]*=.5
            h=A@V
            return L@(h+transpose(h)+sym(self.basis(s,u,tag)@self.coef))@transpose(L)
        return G,derivative(bs,'s'),derivative(bu,'u')


def frame(correction,s,u,J,I):
    G=correction.base.jets(s,u)[0]
    L=np.linalg.cholesky(G)
    T=transpose(L)@J
    ti=np.linalg.inv(T)
    return (correction.basis(s,u),transpose(ti)@I@ti,s,u)


def extremes(frames,x):
    peak=0.
    total=0.
    n=0
    for B,A,s,u in frames:
        V=np.eye(2)+sym(B@x)
        M=np.linalg.inv(np.linalg.cholesky(V))
        e=np.linalg.eigvalsh(M@A@transpose(M))-1
        peak=max(peak,float(np.max(abs(e))))
        total+=float(np.sum(e*e))
        n+=e.size
    return peak,np.sqrt(total/n)


def active(B,A,s,u,x,epsilon):
    V=np.eye(2)+sym(B@x)
    matrices=[]
    bounds=[]
    # Individual angular sectors and radial thirds prevent the same small patch
    # from taking every row. Each inequality remains necessary for the target.
    category=np.clip(np.floor((s/7+1)*2).astype(int),0,3)*8+np.floor((u%(2*np.pi))/(2*np.pi)*8).astype(int).clip(0,7)
    for sign in [-1,1]:
        a=1+sign*epsilon
        val,dirs=np.linalg.eigh(sign*(A-a*V))
        residual=val[:,1]
        cone=[]
        for cat in np.unique(category):
            ids=np.flatnonzero(category==cat)
            rank=np.argsort(residual[ids])
            cone.extend(ids[rank[-2:]])
        ids=np.unique(np.r_[cone,np.argsort(residual)[-12:]])
        v=dirs[ids,:,1]
        v0,v1=v.T
        k=v0*v0,2*v0*v1,v1*v1
        # Unknowns are stored by tensor component, and candidate x is physical.
        matrices.append(sparse.hstack([-sign*a*B[ids].multiply(q[:,None]) for q in k],format='csr'))
        bounds.append(-sign*(np.einsum('ni,nij,nj->n',v,A[ids],v)-a))
    return sparse.vstack(matrices,format='csr'),np.concatenate(bounds)


def fit(correction,frames,levels):
    count=3*correction.n
    eye=sparse.eye(count,format='csr')
    zero=sparse.csr_matrix((count,1))
    C=correction.coef
    history=[]
    for eps in levels:
        matrices=[]
        bounds=[]
        for _ in range(3):
            for f in frames:
                cut,rhs=active(*f,C,eps)
                matrices.append(cut)
                bounds.append(rhs)
            M=sparse.vstack(matrices,format='csr')
            n=M.shape[0]
            lhs=sparse.vstack([sparse.hstack([M,-np.ones((n,1)),sparse.csr_matrix((n,count))]),
                sparse.hstack([eye,zero,-eye]),sparse.hstack([-eye,zero,-eye])],format='csr')
            obj=np.r_[np.zeros(count),1.,np.full(count,0.000065)]
            res=linprog(obj,A_ub=lhs,b_ub=np.r_[np.concatenate(bounds),np.zeros(2*count)],
                bounds=[(-correction.limit,correction.limit)]*count+[(None,None)]+[(0.,None)]*count,method='highs')
            if not res.success:
                raise RuntimeError(res.message)
            X=res.x[:count].reshape(3,correction.n).T
            trials=[(a,extremes(frames,C+a*(X-C))) for a in [0.,.25,.5,.75,1.]]
            best=min(trials,key=lambda z:z[1][0]+.025*z[1][1])
            C=C+best[0]*(X-C)
            history.append(dict(target=eps,slack=float(res.x[count]),rows=n,chosen=best[0],trials=trials))
            # At the same candidate the next set of separating rows is identical.
            if best[0]==0.:
                break
    correction.coef=C
    if np.max(abs(C))>correction.limit+1e-10:
        raise ValueError('positive tensor control box')
    return history
