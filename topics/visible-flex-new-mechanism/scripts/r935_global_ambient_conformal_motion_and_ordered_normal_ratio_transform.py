"""A global ambient special conformal motion followed by three invertible linear and quadratic shears."""
import numpy as np

INNER=29/20
OUTER=18/5
WINV=1/INNER-1/OUTER
MAX_W=9/50


def product(a,b):
    out=a*b[:,0,None]+a[:,0,None]*b
    out[:,0]=a[:,0]*b[:,0]
    out[:,3]+=2*a[:,1]*b[:,1]
    out[:,4]+=a[:,1]*b[:,2]+a[:,2]*b[:,1]
    out[:,5]+=2*a[:,2]*b[:,2]
    return out


def compose(a,f,fp,fpp):
    out=a*fp[:,None];out[:,0]=f
    out[:,3]+=fpp*a[:,1]**2
    out[:,4]+=fpp*a[:,1]*a[:,2]
    out[:,5]+=fpp*a[:,2]**2
    return out


def reciprocal(a):
    f=1/a[:,0]
    return compose(a,f,-f*f,2*f**3)


def cutoff(s):
    q=s[:,0];mask=(q>INNER**2)&(q<OUTER**2)
    chi=(q<=INNER**2).astype(float);d=np.zeros_like(q);dd=d.copy()
    r=np.sqrt(q[mask]);v=(1/INNER-1/r)/WINV
    vp=.5/(WINV*r**3);vpp=-.75/(WINV*r**5)
    chi[mask]=1-v**3*(10-15*v+6*v*v)
    k=-30*v*v*(1-v)**2
    d[mask]=k*vp;dd[mask]=k*vpp-60*v*(1-v)*(1-2*v)*vp**2
    return compose(s,chi,d,dd)


def controls(q,t,leg):
    c=t*t*(q[leg]+4*(1-t*t)*q[2])
    w=c[:3]/np.sqrt(1+c[:3]@c[:3]/MAX_W**2)
    return w,np.exp(c[3]),c[4:7],c[7:10]


def transform(Y,q,t,leg):
    if t==0 or not np.any(q):return Y
    w,scale,linear,quadratic=controls(q,t,leg)
    x=[Y[:,:,i] for i in range(3)]
    rr=sum(product(v,v) for v in x);ch=cutoff(rr)
    one=np.zeros_like(rr);one[:,0]=1
    den=one+2*product(ch,sum(wi*v for wi,v in zip(w,x)))+(w@w)*product(ch,product(ch,rr))
    factor=scale*reciprocal(den);rh=product(ch,rr)
    x=[product(factor,v+wi*rh) for wi,v in zip(w,x)]
    for j,(a,b) in enumerate(zip(linear,quadratic)):
        if not (a or b):continue
        v=x[j];g=product(v,v)
        x[(j+1)%3]=x[(j+1)%3]+a*v+b*product(g,reciprocal(one+g))
    return np.stack(x,axis=-1)


def geometry(Y,L):
    X=Y[:,0];T=Y[:,1:3]
    N=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(N,axis=1)
    if np.min(area)<1e-11:raise ValueError('singular measured material tangent')
    N/=area[:,None]
    B=L@T;G=B@B.swapaxes(1,2)
    gram,V=np.linalg.eigh(G)
    I=T@T.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(I))
    II=np.einsum('ni,nji->nj',N,Y[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    k,W=np.linalg.eigh(inv@II@inv.swapaxes(1,2))
    return X,N,gram,k


def directed_ratios(X,N,source,target):
    d=X[target]-X[source]
    dd=np.einsum('ni,ni->n',d,d)
    if np.any(dd<=1e-28):raise ValueError('two distinct registered labels have unresolved near-coincidence')
    return 2*np.einsum('ni,ni->n',d,N[source])/dd


def extrema(X,N):
    ids=np.arange(len(X));lows=[];highs=[]
    for start in range(0,len(ids),96):
        sub=ids[start:start+96];d=X[None]-X[sub,None]
        dd=np.einsum('ijk,ijk->ij',d,d);dd[np.arange(len(sub)),sub]=np.inf
        if np.min(dd)<=1e-28:raise ValueError('unresolved distinct physical labels in signed partner search')
        K=2*np.einsum('ijk,ik->ij',d,N[sub])/dd
        K[np.arange(len(sub)),sub]=np.inf;lows.extend(np.argmin(K,axis=1))
        K[np.arange(len(sub)),sub]=-np.inf;highs.extend(np.argmax(K,axis=1))
    return np.asarray(lows),np.asarray(highs)


def conformal_rows(X,N,gram,k,ball,w,scale):
    xx=np.einsum('ij,ij->i',X,X);ww=w@w
    u=(1+2*(X@w)+ww*xx)/scale
    dn=2*(N@w+ww*np.einsum('ij,ij->i',N,X))/scale
    return gram/u[:,None]**2,u[:,None]*k+dn[:,None],u[:,None]*ball+dn[:,None]
