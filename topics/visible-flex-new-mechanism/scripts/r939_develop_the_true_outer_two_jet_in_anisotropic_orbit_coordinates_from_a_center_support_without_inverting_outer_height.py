"""Orbit-coordinate first and second spatial derivatives for a rolling outer surface.

A reader returns h, h_Z, h_ZZ, h_phi, h_Zphi and rho at center coordinates.
The physical coordinates are w=z/R**lam and beta=arg(X_x+iX_y).
"""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree

def fields(reader,z,phi,r,lam):
    H=reader(z,phi);h,p,k,t,b,rho=H;a=np.hypot(1.,p)
    n=np.c_[np.cos(phi),np.sin(phi),0.*phi];e=np.c_[-n[:,1],n[:,0],n[:,2]];ez=np.zeros_like(n);ez[:,2]=1.
    def mul(s,v):return s[:,None]*v
    N=mul(1/a,n-mul(p,ez))
    V=mul(p,n)+ez
    Nz=mul(-k/a**3,V);Nu=mul(1/a,e)-mul(b/a**3,V)
    C=mul(h,n)+mul(t,e)+mul(z,ez);X=C+r*N
    T=np.stack((V+mul(b,e)+r*Nz,mul(rho,e)+r*Nu),axis=1)
    radius=np.hypot(X[:,0],X[:,1])
    if np.any(radius<=0) or np.any(~np.isfinite(radius)):raise ArithmeticError('Orbit chart meets its horizontal axis')
    er=np.c_[X[:,0]/radius,X[:,1]/radius,0.*radius];et=np.c_[-er[:,1],er[:,0],er[:,2]]
    rl=radius**lam;w=X[:,2]/rl;az=np.arctan2(X[:,1],X[:,0])
    dR=np.einsum('nij,nj->ni',T,er)
    dw=(T[:,:,2]-lam*X[:,2,None]*dR/radius[:,None])/rl[:,None]
    db=np.einsum('nij,nj->ni',T,et)/radius[:,None]
    J=np.stack((dw,db),axis=1)
    AV=X.copy();AV[:,2]*=lam
    dot=np.einsum('ni,ni->n',N,AV)
    return dict(X=X,N=N,T=T,dN=np.stack((Nz,Nu),axis=1),J=J,w=w,beta=az,
                ray=AV,support=dot,er=er,et=et,ez=ez,R=radius,rl=rl,det=np.linalg.det(J))

def jets(v,lam):
    X,N,J=v['X'],v['N'],v['J'];R=v['R'];rl=v['rl']
    V=v['ray'];D=v['support'];n=len(R)
    if np.any(D<=1e-13) or np.any(abs(v['det'])<1e-13):raise ArithmeticError('Singular anisotropic orbit inversion')
    dN=np.einsum('nki,nkj->nij',np.linalg.inv(J),v['dN'])
    F=np.stack((rl[:,None]*v['ez'],R[:,None]*v['et']),axis=1)
    g=-np.einsum('ni,nji->nj',N,F)/D[:,None]
    P=F+g[:,:,None]*V[:,None,:]
    cross=F.copy();cross[:,0]*=lam
    agg=X.copy();agg[:,2]*=lam*lam
    H=np.empty((n,2,2,3))
    for i,j in ((0,0),(0,1),(1,1)):
        B=-(R[:,None]*v['er']) if i==j==1 else np.zeros_like(X)
        B=B+cross[:,i]*g[:,j,None]+cross[:,j]*g[:,i,None]+agg*(g[:,i]*g[:,j])[:,None]
        dot=np.einsum('ni,ni->n',N,B)
        dn=.5*(np.einsum('ni,ni->n',dN[:,i],P[:,j])+np.einsum('ni,ni->n',dN[:,j],P[:,i]))
        H[:,i,j]=H[:,j,i]=B-V*((dn+dot)/D)[:,None]
    return np.stack((X,P[:,0],P[:,1],H[:,0,0],H[:,0,1],H[:,1,1]))

def compose(W,a,b):
    def f(i):return W[1]*a[i,:,None]+W[2]*b[i,:,None]
    def second(i,j,k):
        return f(k)+W[3]*(a[i]*a[j])[:,None]+W[4]*(a[i]*b[j]+b[i]*a[j])[:,None]+W[5]*(b[i]*b[j])[:,None]
    return np.stack((W[0],f(1),f(2),second(1,1,3),second(1,2,4),second(2,2,5)))

def circular(d):return np.arctan2(np.sin(d),np.cos(d))

class Orbit:
    def __init__(self,reader,r,lam,lower,upper,nz=59,na=113):
        self.reader,self.r,self.lam=reader,r,lam;self.lower,self.upper=lower,upper
        z,u=np.meshgrid(np.linspace(lower,upper,nz),2*np.pi*np.arange(na)/na,indexing='ij')
        self.z=z.ravel();self.u=u.ravel()
        f=fields(reader,self.z,self.u,r,lam)
        self.prices=[float(f['det'].min()),float(f['support'].min())]
        self.tree=cKDTree(np.c_[f['w'],np.cos(f['beta']),np.sin(f['beta'])])
    def evaluate(self,w,beta,return_nodes=False):
        w=np.asarray(w).ravel();beta=np.asarray(beta).ravel()
        _,j=self.tree.query(np.c_[w,np.cos(beta),np.sin(beta)])
        z=self.z[j].copy();u=self.u[j].copy();ids=np.arange(len(w))
        W=np.empty((6,len(w),3));maxres=0.;mindet=np.inf;minflow=np.inf;maxmixed=0.;recovered=0
        def residual(f,ii):return np.c_[f['w']-w[ii],circular(f['beta']-beta[ii])]
        for it in range(45):
            if not len(ids):break
            f=fields(self.reader,z[ids],u[ids],self.r,self.lam);v=residual(f,ids);err=np.max(abs(v),axis=1)
            done=err<8.e-11
            if done.any():
                part={k:x[done] for k,x in f.items()}
                if part['det'].min()<=0:raise ArithmeticError('Converged orbit inverse has reversed orientation')
                block=jets(part,self.lam)
                dN=np.einsum('nki,nkj->nij',np.linalg.inv(part['J']),part['dN'])
                gap=np.einsum('ni,ni->n',dN[:,0],block[2])-np.einsum('ni,ni->n',dN[:,1],block[1])
                maxmixed=max(maxmixed,float(np.max(abs(gap))));minflow=min(minflow,float(part['support'].min()))
                W[:,ids[done]]=block;maxres=max(maxres,float(err[done].max()));mindet=min(mindet,float(part['det'].min()))
            active=~done
            if not active.any():ids=ids[:0];break
            J=f['J'][active];ids=ids[active];err=err[active]
            if np.any(np.abs(np.linalg.det(J))<1e-12):raise ArithmeticError('Singular two-coordinate inverse at an active iterate')
            step=np.linalg.solve(J,v[active,:,None])[:,:,0]
            scale=np.maximum(1.,np.maximum(abs(step[:,0])/(.18*(self.upper-self.lower)),abs(step[:,1])/.32))
            step/=scale[:,None];accepted=np.zeros(len(ids),bool)
            for power in range(12):
                todo=np.where(~accepted)[0]
                if not len(todo):break
                ii=ids[todo];sh=2.**(-power)
                zz=np.clip(z[ii]-sh*step[todo,0],self.lower,self.upper);uu=u[ii]-sh*step[todo,1]
                g=fields(self.reader,zz,uu,self.r,self.lam)
                ok=np.max(abs(residual(g,ii)),axis=1)<err[todo]
                z[ii[ok]]=zz[ok];u[ii[ok]]=uu[ok];accepted[todo[ok]]=True
            if not accepted.all():
                for slot in np.flatnonzero(~accepted):
                    ii=ids[slot];target=ii
                    def fun(x):
                        one=fields(self.reader,np.array([x[0]]),np.array([x[1]]),self.r,self.lam)
                        return np.array([one['w'][0]-w[target],circular(one['beta'][0]-beta[target])])
                    start=np.array([z[ii],u[ii]])
                    candidates=[start]
                    _,near=self.tree.query([w[ii],np.cos(beta[ii]),np.sin(beta[ii])],k=5)
                    for j0 in np.atleast_1d(near):
                        candidates.append(np.array([self.z[j0],start[1]+circular(self.u[j0]-start[1])]))
                    winner=None
                    for cand in candidates:
                        rec=least_squares(fun,cand,jac='3-point',bounds=([self.lower,start[1]-.65],[self.upper,start[1]+.65]),xtol=2e-14,ftol=2e-14,gtol=2e-14,max_nfev=65)
                        rerr=np.max(abs(fun(rec.x)))
                        if winner is None or rerr<winner[0]:winner=(rerr,rec.x.copy())
                        if rerr<5.e-11:break
                    if winner[0]>=min(8.e-11,.999*err[slot]):
                        raise ArithmeticError('Unresolved orbit; index, target w/bearing, center height/normal angle, least residual: '+str([int(ii),float(w[ii]),float(beta[ii]),float(winner[1][0]),float(winner[1][1]),float(winner[0])]))
                    z[ii],u[ii]=winner[1];recovered+=1
        if len(ids):raise ArithmeticError('Orbit inverse exceeded its iteration limit')
        meta=dict(maximum_inverse_residual=maxres,minimum_read_jacobian=mindet,minimum_positive_flow_support=minflow,unaveraged_mixed_normal_product_error=maxmixed,trust_region_recoveries=recovered)
        if return_nodes:return W,meta,z,u
        return W,meta
