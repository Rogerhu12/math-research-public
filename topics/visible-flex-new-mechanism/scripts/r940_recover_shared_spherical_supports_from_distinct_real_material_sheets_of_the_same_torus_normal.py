"""Price one spherical support tensor on distinct inverse sheets of the same true torus normal."""
import numpy as np
from scipy.spatial import cKDTree

ROOT2=np.sqrt(2.)
E=np.array([[[1.,0.],[0.,0.]],[[0.,1/ROOT2],[1/ROOT2,0.]],[[0.,0.],[0.,1.]]])


def vector(S):
    return np.stack((S[...,0,0],(S[...,0,1]+S[...,1,0])/ROOT2,S[...,1,1]),axis=-1)


def surface(six):
    x=six[:,0];T=six[:,1:3]
    cross=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(cross,axis=-1);n=cross/J[:,None]
    G=T@T.swapaxes(1,2);b=(six[:,[3,4,4,5]]@n[:,:,None])[...,0].reshape(-1,2,2)
    dn=-b@np.linalg.solve(G,T)
    return x,T,n,dn


def frame(n):
    a=np.eye(3)[np.argmin(abs(n))];u=np.cross(n,a);u/=np.linalg.norm(u)
    return np.stack((u,np.cross(n,u)))


def radii(T,dn,g,F):
    d=dn@F.T;sv=np.linalg.svd(d,compute_uv=False)
    if sv[-1]<1e-6*max(1.,sv[0]):return None
    inv=np.linalg.inv(d);R=-inv@(T@F.T)
    if np.linalg.norm(R-R.T)>1e-6*max(1.,np.linalg.norm(R)):return None
    return (R+R.T)/2,inv@g@inv.T


def difference(first,second):
    R1,B1=first;R2,B2=second
    D=R1-R2;S=vector(E@D+D@E).T;sv=np.linalg.svd(S,compute_uv=False)
    if sv[-1]<2e-5*max(1.,sv[0]):return None
    old=R1@R1-R2@R2;target=B1-B2
    c0=np.einsum('k,kij->ij',np.linalg.solve(S,vector(old)),E)
    c1=np.einsum('k,kij->ij',np.linalg.solve(S,-vector(target)),E)
    v=R1-c0;a=float(np.sum(c1*c1));b=float(-2*np.sum(v*c1)-np.trace(B1));c=float(np.sum(v*v))
    roots=[]
    if a>0 and b*b>=4*a*c:
        q=-.5*(b+np.copysign(np.sqrt(b*b-4*a*c),b))
        roots=[q/a,c/q] if q else [-b/(2*a)]
    elif not a:roots=[-c/b]
    roots=[float(z) for z in roots if z>0 and np.isfinite(z)]
    def defect(z):
        C=c0+z*c1
        return max(np.linalg.norm(np.linalg.solve(np.linalg.cholesky(B),(R-C))@
               np.linalg.solve(np.linalg.cholesky(B),(R-C)).T/z-np.eye(2),2) for R,B in (first,second))
    return D,old-target,dict(smallest=float(sv[-1]),fixed_defect=defect(1.),roots=roots,defects=[defect(z) for z in roots])


def find_pairs(sample,target,q,rank,limit=10):
    _,T,N,DN=sample(q);tree=cKDTree(N);initial=[];left=[]
    for i in rank:
        if any(N[i]@N[j]>.992 for j in left):continue
        for j in np.atleast_1d(tree.query(N[i],k=min(44,len(q)))[1])[1:]:
            if np.linalg.norm((q[i]-q[j]+.5)%1-.5)>.13 and N[i]@N[j]>.965:
                left.append(int(i));initial.append(int(j));break
        if len(left)>=4*limit:break
    if not left:return []
    I=np.asarray(left);goal=N[I];F=np.stack([frame(n) for n in goal]);w=q[initial].copy()
    for _ in range(11):
        _,_,v,d=sample(w)
        y=np.einsum('nc,nsc->ns',v-goal,F);A=d@F.swapaxes(1,2)
        step=-np.einsum('nij,nj->ni',np.linalg.pinv(A.swapaxes(1,2),rcond=1e-9),y)
        gain=np.minimum(1.,.037/np.maximum(1e-30,np.linalg.norm(step,axis=1)))
        w=(w+gain[:,None]*step)%1.
    _,u,n,d=sample(w);g1=target(q[I]);g2=target(w);result=[]
    for j,i in enumerate(I):
        residual=np.linalg.norm(goal[j]-n[j])
        if residual>1e-8 or np.linalg.norm((w[j]-q[i]+.5)%1-.5)<.095:continue
        one=radii(T[i],DN[i],g1[j],F[j]);two=radii(u[j],d[j],g2[j],F[j])
        if one is None or two is None:continue
        info=difference(one,two)
        if info is None:continue
        D,B,source=info
        source.update(material=[q[i].tolist(),w[j].tolist()],normal=goal[j].tolist(),residual=float(residual))
        result.append((goal[j],F[j],D,B,source))
        if len(result)>=limit:break
    return result


def modes():
    n=9;j=np.arange(n);z=(j+.5)/n;angle=(np.sqrt(5)-1)*np.pi*j
    axes=np.stack((np.sqrt(1-z*z)*np.cos(angle),np.sqrt(1-z*z)*np.sin(angle),z),axis=1)
    # Exact rational input axes of norm at most one.
    axes=np.trunc(axes*2**20).astype(np.int64)
    return np.repeat(axes,3,axis=0),np.tile(np.array([2,3,4]),n)


def mask(n,landmarks,cut=.885):
    value=np.ones(len(n));grad=np.zeros((len(n),3));hess=np.zeros((len(n),3,3))
    for e in landmarks:
        dot=n@e
        i=np.flatnonzero(dot>cut)
        if not len(i):continue
        x=(dot[i]-cut)/(1-cut);f=1-x**4
        a=(-4*x**3/(1-cut))[:,None]*e
        b=(-12*x*x/(1-cut)**2)[:,None,None]*np.outer(e,e)
        hess[i]=f[:,None,None]*hess[i]+value[i,None,None]*b+grad[i,:,None]*a[:,None,:]+a[:,:,None]*grad[i,None,:]
        grad[i]=f[:,None]*grad[i]+value[i,None]*a;value[i]*=f
    return value,grad,hess


class Features:
    def __init__(self,n,axes,degree,landmarks):
        self.n=n;self.a=axes/2**20;self.degree=degree
        s=n@self.a.T
        self.value=s**degree
        self.linear=degree*s**(degree-1)
        self.second=degree*(degree-1)*s**(degree-2)
        self.m,self.mg,self.mh=mask(n,landmarks)

    def apply(self,c,dn):
        a=self.a;n=self.n
        f=self.value@c
        v=(self.linear*c)@a
        outer=(a[:,:,None]*a[:,None,:]).reshape(len(a),9)
        H=((self.second*c)@outer).reshape(-1,3,3)
        h=self.m*f
        grad=self.m[:,None]*v+f[:,None]*self.mg
        H=self.m[:,None,None]*H+f[:,None,None]*self.mh+self.mg[:,:,None]*v[:,None,:]+v[:,:,None]*self.mg[:,None,:]
        lam=h-np.sum(n*grad,axis=-1)
        position=grad+lam[:,None]*n
        M=dn@H
        tangent=M-np.sum(M*n[:,None],axis=-1)[:,:,None]*n[:,None]+lam[:,None,None]*dn
        return position,tangent

    def area_projection(self,T,dn):
        G=T@T.swapaxes(1,2);b=-T@dn.swapaxes(1,2)
        trace=np.trace(np.linalg.solve(G,b),axis1=1,axis2=2)
        J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        row=-(J*trace*self.m)@self.value/len(T)
        z=row@row
        return (z*np.eye(len(row))-np.outer(row,row))/(z+.001**2),row

    def columns(self,dn,P):
        a=[self.apply(c,dn) for c in P.T]
        return np.stack([z for z,_ in a]),np.stack([y for _,y in a])


def geometry(X,T,n,dn,r):
    cross=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(cross,axis=1)
    if np.any(J==0) or np.any(np.sum(cross*n,axis=1)<=1e-10*J):return np.full(3,np.inf)
    G=T@T.swapaxes(1,2);b=-T@dn.swapaxes(1,2);w=np.linalg.inv(np.linalg.cholesky(G))
    k=np.linalg.eigvalsh(w@((b+b.swapaxes(1,2))/2)@w.swapaxes(1,2))
    result=[float(np.max(abs(k))*r)];tree=cKDTree(X);ids=np.arange(len(X))
    for s in (-1.,1.):
        cand=tree.query(X+s*r*n,k=2)[1];j=np.where(cand[:,0]!=ids,cand[:,0],cand[:,1])
        d=X[j]-X;dd=np.sum(d*d,axis=1)
        if np.any(dd<=0):return np.full(3,np.inf)
        result.append(float(np.max(2*s*r*np.sum(d*n,axis=1)/dd)))
    return np.array(result)
