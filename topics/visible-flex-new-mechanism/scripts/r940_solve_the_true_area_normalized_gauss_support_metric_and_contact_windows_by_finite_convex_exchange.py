"""Finite physical support changes with one common, candidate-dependent area scale."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree


def contract(v,T):
    return np.einsum('ni,...nic->...nc',v,T)


class Scale:
    """Quadratic relative signed area and its two finite, first-order-tight bounds."""
    def __init__(self,row,B=None):
        self.row=row
        self.B=np.zeros((len(row),len(row))) if B is None else (B+B.T)/2
        ev,Q=np.linalg.eigh(self.B)
        self.up=(Q*np.maximum(ev,0))@Q.T
        self.neg=(Q*np.maximum(-ev,0))@Q.T
    def offsets(self,x):
        u=self.up@x;v=self.neg@x
        return x@u,x@v,2*u,2*v
    def value(self,x):
        return 1+self.row@x+x@self.B@x


class Geometry:
    def __init__(self,X,T,n,dn,U,V,r,area,top=20):
        G=T@T.swapaxes(1,2);w=np.linalg.inv(np.linalg.cholesky(G))
        b=-T@dn.swapaxes(1,2)
        e,q=np.linalg.eigh(w@((b+b.swapaxes(1,2))/2)@w.swapaxes(1,2))
        self.scale=area if isinstance(area,Scale) else Scale(area);self.area=self.scale.row;self.tests=[]
        def add(z,u,a,du,gamma):
            zz=np.einsum('ic,ic->i',z,z)
            if np.any(zz<=0):raise ArithmeticError('degenerate original tangent or chord')
            # Normalize by the OLD squared length. Each row has the exact origin value when a is nonzero.
            eta=np.maximum(abs(a),.005*zz/gamma)
            v=2*np.einsum('ic,kic->ik',z,u)/zz[:,None]
            self.tests.append((a,du,eta,gamma/zz,v))
        for side in (0,1):
            v=(w.swapaxes(1,2)@q[:,:,side,None])[:,:,0]
            ix=np.argsort(abs(e[:,side]))[-top:]
            z=contract(v[ix],T[ix]);u=contract(v[ix],V[:,ix]);d=contract(v[ix],dn[ix])
            add(z,u,-np.einsum('ic,ic->i',z,d),-np.einsum('kic,ic->ik',u,d),r)
        # Also sample directions that need not begin at a principal axis.
        for angle in np.arange(8)*np.pi/8:
            v=np.array([np.cos(angle),np.sin(angle)])@w
            z=contract(v,T);d=contract(v,dn)
            a=-np.einsum('ic,ic->i',z,d);ix=np.argsort(abs(a))[-top//2:]
            u=contract(v[ix],V[:,ix]);add(z[ix],u,a[ix],-np.einsum('kic,ic->ik',u,d[ix]),r)
        tree=cKDTree(X);ids=np.arange(len(X))
        for sg in (-1.,1.):
            nei=tree.query(X+sg*r*n,k=4)[1]
            for m in (0,1,2):
                j=np.where(nei[:,m]!=ids,nei[:,m],nei[:,m+1])
                d=X[j]-X;zz=np.einsum('ic,ic->i',d,d)
                if zz.min()<=0:raise ValueError('coincident material sites')
                a=np.einsum('ic,ic->i',n,d);ix=np.argsort(abs(a)/zz)[-top:]
                u=U[:,j[ix]]-U[:,ix]
                add(d[ix],u,a[ix],np.einsum('ic,kic->ik',n[ix],u),2*r)

    def value_rows(self,x):
        up,_,duq,_=self.scale.offsets(x);c=1+self.area@x+up;dc=self.area+duq;all_v=[];all_j=[]
        for a,du,eta,g,v in self.tests:
            h=a+du@x
            all_v.append(g*.5*(h*h/eta+eta*c)-1-v@x)
            all_j.append(g[:,None]*((h/eta)[:,None]*du+.5*eta[:,None]*dc)-v)
        return np.concatenate(all_v),np.vstack(all_j)


class Metric:
    def __init__(self,T,V,w,area):
        self.T=w@T;self.V=w[None]@V;self.scale=area if isinstance(area,Scale) else Scale(area);self.area=self.scale.row
        self.G=self.T@self.T.swapaxes(1,2)
        self.cross=np.einsum('nic,knjc->knij',self.T,self.V)
        self.cross+=self.cross.swapaxes(2,3).copy()

    def constraints(self,x,eps):
        count=len(self.T);jump=np.einsum('k,knij->nij',x,self.V)
        Y=self.T+jump;G=Y@Y.swapaxes(1,2)
        upper,v=np.linalg.eigh(G);v=v[:,:,-1]
        low,vv=np.linalg.eigh(self.G+np.einsum('k,knij->nij',x,self.cross));vv=vv[:,:,0]
        c=1+self.area@x;up,neg,dup,dneg=self.scale.offsets(x)
        j=2*np.einsum('ic,kic->ik',contract(v,Y),contract(v,self.V))-(1+eps)*(self.area-dneg)
        jj=(1-eps)*(self.area+dup)-np.einsum('ni,knij,nj->nk',vv,self.cross,vv)
        return np.r_[upper[:,-1]-(1+eps)*(c-neg),(1-eps)*(c+up)-low[:,0],.5-c+neg],np.vstack((j,jj,-self.area+dneg))

    def initial_error(self):
        e=np.linalg.eigvalsh(self.G)
        return max(1-e[:,0].min(),e[:,1].max()-1)


def search(metric,geom,laws,trust,tol=1.e-8,maxiter=25):
    n=len(metric.area);seed=np.zeros(n)
    gv,_=geom.value_rows(seed)
    if gv.max()>tol:return seed,dict(origin_geometry=float(gv.max()),feasible=False)
    lo=0.;hi=float(metric.initial_error()+5.e-8);best=seed.copy();record=[]
    def feasibility(eps):
        # All support cuts remain valid for their fixed eps. The true Gram window is convex only at fixed eps.
        A=[np.r_[-metric.area,0.]];b=[.5]
        for row,y in laws:
            for sg in (-1,1):A.append(np.r_[sg*row,-1.]);b.append(-sg*y)
        x=best.copy()
        for it in range(maxiter):
            a,j=metric.constraints(x,eps);g,h=geom.value_rows(x);a=np.r_[a,g];j=np.vstack((j,h))
            if a.max()<=tol and it:return x,it,True
            for ix in np.argsort(a)[-20:]:
                if a[ix]>=-1.e-6:
                    A.append(np.r_[j[ix],0.]);b.append(float(j[ix]@x-a[ix]))
            q=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,bounds=[(-trust,trust)]*n+[(0,None)],method='highs',
                      options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
            if not q.success:return x,it,False
            x=q.x[:n]
        a,_=metric.constraints(x,eps);g,_=geom.value_rows(x)
        return x,maxiter,bool(max(a.max(),g.max())<=tol)
    for j in range(18):
        e=(lo+hi)/2;x,it,ok=feasibility(e)
        record.append([e,it,ok])
        if ok:best=x;hi=e
        else:lo=e
    return best,dict(origin_geometry=float(gv.max()),initial=float(metric.initial_error()),attained=hi,
                     coefficient_linf=float(max(abs(best))),search=record)
