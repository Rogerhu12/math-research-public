"""Price Gauss-sheet-specific compact controls on the actual returned odd-support torus."""
import numpy as np


def symmetric(A):
    return (A+A.swapaxes(-1,-2))/2


def target_and_focus_rows(T,N,G,dt,r,count):
    L=np.linalg.inv(np.linalg.cholesky(G));U=L@T;V=L@N
    d=np.einsum('pij,pjam->piam',L,dt);D=U@U.swapaxes(-1,-2)
    id2=np.eye(2)[None]
    tests=[id2-D,D-id2,r*r*(V@V.swapaxes(-1,-2))-D]
    values=[];loads=[]
    for sign,A in zip((-1,1,-1),tests):
        lam,Q=np.linalg.eigh(symmetric(A));j=np.argsort(lam[:,1])[-count:];v=Q[j,:,1]
        actual=np.einsum('pi,pia->pa',v,U[j])
        J=2*sign*np.einsum('pi,piam,pa->pm',v,d[j],actual)
        values.append(lam[j,1]);loads.append(J)
    return values,loads


def immutable_normal_metric(T,N,G,r):
    L=np.linalg.inv(np.linalg.cholesky(G));V=L@N
    return np.maximum(0,np.linalg.eigvalsh(symmetric(r*r*(V@V.swapaxes(-1,-2))))[:,1]-1)


def reconstruction_audit(T,N,H,r):
    # Compare the sharp one-site square-root formula to true tangent and normal tensors.
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    E=L@T;S=symmetric(-(L@N)@E.swapaxes(-1,-2))
    k=np.linalg.eigvalsh(S);ok=(np.min(abs(k),axis=1)>.15)&(np.max(abs(k),axis=1)<8.)
    if not np.any(ok):return [0,0.,0.]
    S=S[ok];R=np.linalg.inv(S);L=L[ok];Hp=L@H[ok]@L.swapaxes(-1,-2);M=symmetric(R@Hp@R)
    val,Q=np.linalg.eigh(M);inertia=np.sign(np.linalg.eigvalsh(S));grad_err=[];focal_err=[]
    for i in range(len(R)):
        root=np.sqrt(val[i]);sg=inertia[i]
        # If the original radius has mixed signature its larger eigenvector may switch.
        alts=[Q[i]@np.diag(root*z)@Q[i].T for z in (sg,sg[::-1])]
        W=min(alts,key=lambda w:np.linalg.norm(w-R[i]));C=R[i]-W
        B=(np.eye(2)-C@S[i]);grad_err.append(np.max(abs(B.T@B-Hp[i]))/(1+abs(Hp[i]).max()))
        Mnp=np.linalg.inv(np.linalg.cholesky(Hp[i]))
        wanted=np.max(np.linalg.eigvalsh(Mnp@(S[i]@S[i])@Mnp.T))
        got=np.max(abs(np.linalg.eigvalsh(np.linalg.inv(W))))**2
        focal_err.append(abs(got-wanted)/(1+wanted))
    if max(grad_err+focal_err)>3e-8:raise ArithmeticError('pointwise Gauss preserving reconstruction')
    return [len(R),float(max(grad_err)),float(max(focal_err))]


def features(x,T,n,N,a,e,b,lo,hi,side,degree=5):
    # The high sheet lies beyond the open forbidden strip. Opposite normals share the selector.
    z=n@a;s=np.abs(z);w=1-b;u=np.maximum(0.,(s-b)/w)
    m=x@e-(n@e)*np.sum(x*n,axis=1);pick=m>=hi if side==1 else m<=lo
    risk=(s>b)&(m>lo)&(m<hi)
    if np.any(risk):raise ValueError(('sheet separator crossed',int(np.sum(risk))))
    f=np.sign(z)*w*w*u**degree/(degree*(degree-1));df=w*u**(degree-1)/(degree-1)
    ddf=np.sign(z)*u**(degree-2);alpha=f-z*df
    V=df[:,None]*a+alpha[:,None]*n;tan=a[None]-z[:,None]*n
    D=(ddf[:,None]*(N@a))[:,:,None]*tan[:,None]+alpha[:,None,None]*N
    return V*pick[:,None],D*pick[:,None,None]


def make_catalogue(X,T,n,N,G,centres,pool,cap=.95,tries=6):
    # pool contains raw x,n samples at adjoining physical times in the same support window.
    xs=np.vstack([v[0] for v in pool]);ns=np.vstack([v[1] for v in pool])
    out=[]
    for j in centres:
        a=n[j].copy();axis=np.eye(3)[np.argmin(abs(a))]
        f=axis-a*(axis@a);f/=np.linalg.norm(f);g=np.cross(a,f)
        near=np.abs(ns@a)>cap-.012
        if np.sum(near)<8:continue
        xn=xs[near];nn=ns[near];p=xn-np.sum(xn*nn,axis=1)[:,None]*nn
        best=None
        for ang in np.pi*np.arange(tries)/tries:
            e=np.cos(ang)*f+np.sin(ang)*g
            vals=np.sort(p@e);delta=np.diff(vals)
            if len(delta)<5:continue
            i=2+int(np.argmax(delta[2:-2]));width=delta[i]
            if width<.025:continue
            lo=vals[i]+width*.18;hi=vals[i+1]-width*.18
            m=(X[j]-(X[j]@a)*a)@e
            if lo<m<hi:continue
            side=1 if m>=hi else -1
            merit=(width,min(i+1,len(vals)-i-1))
            if best is None or merit>best[0]:best=(merit,(a,e,float(cap),float(lo),float(hi),side))
        if best is None:continue
        row=best[1]
        if any(abs(row[0]@v[0])>.997 and abs(row[1]@v[1])>.95 and abs(row[3]-v[3])<.05 for v in out):continue
        out.append(row)
    return out
