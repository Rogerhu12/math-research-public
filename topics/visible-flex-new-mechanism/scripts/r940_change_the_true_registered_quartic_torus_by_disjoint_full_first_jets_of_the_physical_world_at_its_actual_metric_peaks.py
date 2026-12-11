"""Disjoint Cartesian first-jet changes supported on full spatial balls of a closed torus."""
import numpy as np
from fractions import Fraction as F
from nonconformal_quartic_world_loads import moments_and_loads,extrema
from density_mob import data

DEN=2**24
SITES=10
R=F(9,64)


def sites(W,T,metric):
    whiten=np.linalg.inv(np.linalg.cholesky(metric))
    Y=whiten@T;ev,P=np.linalg.eigh(Y@Y.swapaxes(1,2))
    vec=P.swapaxes(1,2)@Y/np.sqrt(ev)[:,:,None]
    error=np.column_stack((1-ev[:,0],ev[:,1]-1))
    order=np.argsort(error,axis=0)[::-1];idx=[];centers=[];operators=[]
    for k in range(len(W)):
        for col in (0,1):
            i=order[k,col];c=np.rint(DEN*W[i,0]).astype(np.int64)
            if any(np.linalg.norm((c-old)/DEN)<=float(2*R)+1.e-5 for old in centers):continue
            normal=np.cross(vec[i,0],vec[i,1]);normal/=np.linalg.norm(normal)
            gain=np.clip(1/np.sqrt(ev[i])-1,-.8,.8)
            A=vec[i].T@(gain[:,None]*vec[i]);N=np.outer(normal,normal)
            idx.append(i);centers.append(c);operators.append(np.rint(DEN*np.stack((A,N))).astype(np.int64))
            if len(centers)==SITES:break
        if len(centers)==SITES:break
    if len(idx)<SITES:raise ArithmeticError('not enough distinct ambient balls')
    C=np.array(centers);d=C[:,None,:]-C[None,:,:];sq=np.sum(d*d,axis=2);np.fill_diagonal(sq,2**60)
    if int(sq.min())<=int(2*R*DEN)**2:raise ArithmeticError('true ambient balls overlap')
    return C,np.array(operators),idx


def basis(W,ci,operators):
    """True jets of chi(|X-c|^2) A(X-c), including all product-rule shoulder terms."""
    h=float(R);x=W[:,0,None]-ci[None]/DEN
    u=np.maximum(0.,1-(x*x).sum(-1)/h**2);f=u**4
    tx=np.einsum('nqc,nic->niq',x,W[:,1:3])
    d=-8*u[:,None,:]**3*tx/h**2
    V=np.empty((len(W),6,len(ci),3))
    V[:,0]=f[:,:,None]*x
    for j in range(2):
        V[:,1+j]=d[:,j,:,None]*x+f[:,:,None]*W[:,1+j,None]
    for p,(j,k) in enumerate(((0,0),(0,1),(1,1))):
        U=W[:,3+p]
        dd=48*u**2*tx[:,j]*tx[:,k]/h**4-8*u**3*(np.einsum('nqc,nc->nq',x,U)+(W[:,1+j]*W[:,1+k]).sum(-1)[:,None])/h**2
        V[:,3+p]=(dd[:,:,None]*x+d[:,j,:,None]*W[:,1+k,None]
                    +d[:,k,:,None]*W[:,1+j,None]+f[:,:,None]*U[:,None])
    A=operators.astype(float)/DEN
    return np.einsum('nkqc,qrbc->nkqrb',V,A,optimize=True).reshape(len(W),6,len(ci)*2,3)


def contract(V,c):return np.einsum('mkid,i->mkd',V,c,optimize=True)


def knots(t,times):
    j=int(np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2))
    h=(t-times[j])/(times[j+1]-times[j])
    return [(j,1-h),(j+1,h)]


def sup_bound(c,ops):
    # Certified Frobenius upper bound for the actual dyadic linear map on each disjoint ball.
    weights=c.astype(object).reshape(-1,2,1,1)
    X=(weights*ops.astype(object)).sum(axis=1)
    m=max(sum(int(x)**2 for x in M.flat) for M in X)
    from math import isqrt
    k=isqrt(m);return F(k+(k*k<m),DEN**2)


def normal_load(W,V,metric,Jmat,scale,dlogs):
    T=Jmat@W[:,1:3];D=np.einsum('nab,nbvc->navc',Jmat,V[:,1:3])
    L=np.linalg.inv(np.linalg.cholesky(metric));M=L@T;e,Q=np.linalg.eigh(M@M.swapaxes(1,2))
    e*=scale**2;err=np.column_stack((1-e[:,0],e[:,1]-1));rows=[]
    for k,sg in ((0,-1.),(1,1.)):
        i=np.argsort(err[:,k])[-18:];a=Q[i,:,k,None]
        vel=(a.swapaxes(1,2)@M[i])[:,0]
        tang=(a.swapaxes(1,2)@L[i])[:,0]
        line=2*scale**2*np.einsum('ni,nivc,nc->nv',tang,D[i],vel)+2*e[i,k,None]*dlogs
        rows.append((sg*line,err[i,k],0))
    return rows


def loads(W,V,sh,r):
    J,N,G,cur,_=data(W);T=W[:,1:3];inv=np.linalg.inv(G)
    dl=-.5*np.einsum('n,nac,navc->v',J/J.sum(),inv@T,V[:,1:3],optimize=True)
    val,laws=moments_and_loads(W,sh,True)
    jj=np.einsum('rnac,navc->rv',laws,V[:,1:3],optimize=True)
    b=np.einsum('naic,nc->nai',V[:,[3,4,4,5]],N).reshape(len(W),2,2,-1)
    dn=-np.einsum('navc,nc,nak,nkd->nvd',V[:,1:3],N,inv,T,optimize=True)
    b+=np.einsum('nabc,nvc->nabv',W[:,[3,4,4,5]].reshape(-1,2,2,3),dn)
    L=np.linalg.inv(np.linalg.cholesky(G))
    II=np.einsum('nakc,nc->nak',W[:,[3,4,4,5]].reshape(-1,2,2,3),N)
    e,P=np.linalg.eigh(L@II@L.swapaxes(1,2));v=P.swapaxes(1,2)@L
    i,k=np.unravel_index(np.argsort(abs(e).ravel())[-22:],e.shape);v=v[i,k]
    dv=2*np.einsum('na,navc,nc->nv',v,V[i,1:3],np.einsum('ni,nic->nc',v,T[i]))
    dc=np.einsum('ni,nj,nijv->nv',v,v,b[i])-e[i,k,None]*dv
    geo=[(r*np.sign(e[i,k,None])*dc-r*abs(e[i,k,None])*dl,r*abs(e[i,k]),4)]
    X=W[:,0];feet=extrema(X,N,cur)
    for k,sg in ((0,1.),(1,-1.)):
        i=np.argsort(feet[:,k])[-8:];D=X[None]-X[i,None];d2=(D*D).sum(-1)
        d2[np.arange(len(i)),i]=np.inf;a=2*sg*np.einsum('ijn,in->ij',D,N[i])/d2;j=np.argmax(a,axis=1)
        u=D[np.arange(len(i)),j];ds=d2[np.arange(len(i)),j];dx=V[j,0]-V[i,0]
        price=r*a[np.arange(len(i)),j]
        grad=2*r*sg*(np.einsum('nid,nd->ni',dn[i],u)+np.einsum('nid,nd->ni',dx,N[i]))/ds[:,None]
        grad-=price[:,None]*(2*np.einsum('nid,nd->ni',dx,u)/ds[:,None]+dl)
        geo.append((grad,price,4))
    return val,jj,dl,geo
