"""Two-input, one-output ambient shear with complete convex tangent windows on a fixed material metric."""
import numpy as np
from flint import arb

N=11
STEP=3/8
POS=np.arange(-(N//2),N//2+1)
DIM=N*N


def spline(x,order):
    u=x[...,None]/STEP-POS;v=np.abs(u)
    if order==0:return (np.maximum(2-v,0)**3-4*np.maximum(1-v,0)**3)/6
    if order==1:return np.sign(u)*(-3*np.maximum(2-v,0)**2+12*np.maximum(1-v,0)**2)/(6*STEP)
    if order==2:return (np.maximum(2-v,0)-4*np.maximum(1-v,0))/STEP**2
    raise ValueError('transverse derivative order')


def basis(x,E,order=2):
    z=x@E.T;U=[spline(z[...,0],i) for i in range(order+1)]
    V=[spline(z[...,1],i) for i in range(order+1)]
    ids=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)][:1 if order==0 else 3 if order==1 else 6]
    return np.stack([(U[i][..., :,None]*V[j][...,None,:]).reshape(*z.shape[:-1],DIM) for i,j in ids],axis=-2)


def tangents(X,T,axes,c):
    B=basis(X,axes[1:],1)[...,1:3,:]@c
    return T+((T@axes[1:].T)@B[...,None])*axes[0]


def jets(F,axes,c):
    b=basis(F[:,0],axes[1:])@c;proj=F[:,1:3]@axes[1:].T
    w=proj@b[:,1:3,None]
    hess=b[:,[3,4,4,5]].reshape(-1,2,2)
    H=proj@hess@proj.swapaxes(-1,-2)
    delta=(F[:,3:6]@axes[1:].T)@b[:,1:3,None]
    out=F.copy();out[:,0]+=b[:,0,None]*axes[0]
    out[:,1:3]+=w*axes[0];out[:,3:6]+=(delta+H[:,[0,0,1],[0,1,1],None])*axes[0]
    return out


def numerator_rows(X,T,second,axis,base_normal,foot,direction=None,other=None):
    """Rows of the true affine oriented normal numerator and the tangent lower lengths."""
    e=axis[0];E=axis[1:];p=X[foot];n=base_normal[foot];nu=n@e;G=basis(p,E)
    if direction is not None:
        w=direction@T[foot];d=w@E.T
        H=np.array([direction[0]**2,2*direction[0]*direction[1],direction[1]**2])@second[foot]
        den=w@w;nom=n@H
        dc=nu*(d[0]**2*G[3]+2*d[0]*d[1]*G[4]+d[1]**2*G[5])
        dv=2*(e@w)*(d@G[1:3])/den
    else:
        w=X[other]-p;d=w@E.T;den=w@w;nom=n@w
        u=basis(X[other],E,0)[0]-G[0]
        dc=nu*(u-d@G[1:3]);dv=2*(e@w)*u/den
    # Unnormalized new normal after applying the true determinant-one spatial map.
    ds=-nu*((n@E.T)@G[1:3])
    return den,nom,dc,ds,dv


def directed_point(x,C,den,frame):
    nums,k=frame
    e=np.array([[arb(int(v))/int(k) for v in row] for row in nums],object)
    z=e[1:]@np.asarray(x,object)
    def weights(t):
        out=[]
        for j in POS:
            u=abs(t*8/3-int(j))
            def plus(a):return (a+abs(a))/2
            out.append((plus(2-u)**3-4*plus(1-u)**3)/6)
        return out
    P,Q=weights(z[0]),weights(z[1]);s=arb(0)
    for i in range(N):
        for j in range(N):
            if int(C[N*i+j]):s+=int(C[N*i+j])*P[i]*Q[j]
    return np.asarray(x,object)+e[0]*(s/den)


def spectral_rows(X,T,axis,c,epsilon):
    """Separate the exact convex Gram windows on the sheet of the current tangent.

    T has two rows whitened by the one fixed comparison metric.  Each returned
    inequality has gradient·(new-c)+excess<=0.  A positive constant row with
    zero gradient signals an infeasible projected tangent at this tolerance.
    """
    a=axis[0];E=axis[1:];J=T@E.T;v0=T@a;K=J@J.T;D=basis(X,E,1)[1:3];A=J@D
    v=v0+A@c;mu,Q=np.linalg.eigh(K);vec=Q.T@v;der=Q.T@A
    tol=3.e-12;rows=[];upper=1+epsilon-mu
    if min(upper)<-tol:return [(np.zeros_like(c),1.)]
    # Use a direct upper eigenvector cut even at a singular headroom.
    M=K+np.outer(v,v);ev,direc=np.linalg.eigh(M);w=direc[:,-1]
    rows.append((2*(w@v)*(w@A),float(ev[-1]-1-epsilon)))
    lower=1-epsilon-mu;l,m=lower[0],-lower[1]
    if l<=0:return rows
    if m < -tol:return rows+[(np.zeros_like(c),float(-m))]
    base=Q[:,0]@v0
    sign=1 if base>=0 else -1
    if m<=tol:
        # The limiting sheet has transverse coordinate zero.
        rows.extend([(der[1],float(vec[1])),(-der[1],float(-vec[1])),
                     (-sign*der[0],float(np.sqrt(l)-sign*vec[0]))])
    else:
        val=np.hypot(np.sqrt(l),np.sqrt(l/m)*vec[1])
        grad=(l/m)*vec[1]/val*der[1]-sign*der[0]
        rows.append((grad,float(val-sign*vec[0])))
    return rows


def invariant_floor(T,axis):
    z=T@axis
    K=T@T.swapaxes(-1,-2)-z[...,None]*z[...,None,:]
    m=.5*(K[...,0,0]+K[...,1,1])
    r=np.hypot(.5*(K[...,0,0]-K[...,1,1]),K[...,0,1])
    return abs(m+r-1)


def period_rows(T,X,axis,H):
    B=basis(X,axis[1:],1)[...,1:3,:]
    z=(T@axis[1:].T)@B
    v=T@axis[0]
    dg=np.einsum('...ik,...j->k...ij',z,v)+np.einsum('...i,...jk->k...ij',v,z)
    trace=np.einsum('k...ij,...ji->k...',dg,H.inverse)
    dC=.5*trace[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@dg@H.inverse)
    dH=(H.D.swapaxes(-1,-2)@dC@H.D).mean(axis=(1,2))
    h=H.H;half=.5*np.trace(np.linalg.inv(h)@dH,axis1=-2,axis2=-1)
    return np.stack((dH[:,0,0]/h[0,0]-half,(dH[:,0,1]-h[0,1]*half)/np.sqrt(np.linalg.det(h))))


def exposed_geometry(F,count=7):
    X=F[:,0];T=F[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    B=np.einsum('nd,nid->ni',n,F[:,[3,4,4,5]]).reshape(-1,2,2)
    k,V=np.linalg.eigh(L@B@L.swapaxes(-1,-2));directions=[]
    for side in (0,1):
        score=(2*side-1)*k[:,side]
        for i in np.argsort(score)[-count:]:
            directions.append((int(i),V[i,:,side]@L[i]))
    extremes=[[],[]]
    for start in range(0,len(X),96):
        ids=np.arange(start,min(start+96,len(X)))
        D=X[None,:,:]-X[ids,None,:]
        den=np.einsum('nmc,nmc->nm',D,D)
        den[np.arange(len(ids)),ids]=np.inf
        if den.min()<=1.e-22:raise ArithmeticError('coincident physical sample')
        nom=2*np.einsum('nc,nmc->nm',n[ids],D)/den
        for side,sg in enumerate((-1,1)):
            a=sg*nom;a[np.arange(len(ids)),ids]=-np.inf
            j=np.argmax(a,axis=1)
            for r in np.argsort(a[np.arange(len(ids)),j])[-count:]:
                extremes[side].append((float(a[r,j[r]]),int(ids[r]),int(j[r])))
    pairs=[(i,j) for group in extremes for _,i,j in sorted(group,reverse=True)[:count]]
    return directions,pairs


def verify_normals(F,axis):
    c=.017*np.sin(np.arange(DIM)*.721)
    two=jets(F,axis,c);old=np.cross(F[:,1],F[:,2])
    den=np.linalg.norm(old,axis=1);n=old/den[:,None]
    N=np.cross(two[:,1],two[:,2])/den[:,None]
    p=0;v=np.array([.31,-.73]);vv=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
    _,nom,dc,_,_=numerator_rows(F[:,0],F[:,1:3],F[:,3:6],axis,n,p,v)
    residual=[abs(N[p]@(vv@two[p,3:6])-nom-dc@c)]
    for j in (1,len(F)-1):
        _,nom,dc,_,_=numerator_rows(F[:,0],F[:,1:3],F[:,3:6],axis,n,p,None,j)
        residual.append(abs(N[p]@(two[j,0]-two[p,0])-nom-dc@c))
    if max(residual)>2.e-9*(1+np.max(abs(F))):raise ArithmeticError(('exact planar shear normals',residual))
    return list(map(float,residual))


class ConvexPeriods:
    """Primal/dual marked energy majorants supported by the actual transformed normal."""
    def __init__(self,T,X,axis,target,base,Periods):
        T=np.asarray(T);Y=tangents(X,T,axis,base);p=Periods(Y)
        D=p.D.reshape(-1,2,2);R=np.array([[0.,-1.],[1.,0.]])
        C=np.linalg.cholesky(target);pot=R.T@D;f=T.reshape(-1,2,3)
        self.axis=axis[0]
        z=basis(X,axis[1:],1)[...,1:3,:].reshape(-1,2,DIM)
        world=(f@axis[1:].T)@z
        n=np.cross(f[:,0],f[:,1])
        updated=Y.reshape(-1,2,3);eta=np.cross(updated[:,0],updated[:,1])
        eta/=np.linalg.norm(eta,axis=1)[:,None]
        self.j0=np.einsum('ni,ni->n',n,eta)
        self.dj=-(n@axis[0])[:,None]*np.einsum('ni,nij->nj',eta@axis[1:].T,z)
        self.form=[]
        for Q in (pot@np.linalg.inv(C).T,pot@R.T@C):
            self.form.append((f.swapaxes(-1,-2)@Q,world.swapaxes(-1,-2)@Q))
        self.exact=p.H

    def rows(self,c):
        area=self.j0+self.dj@c
        if area.min()<=1.e-10:
            return [(-self.dj[i],float(1.e-10-area[i]),None) for i in np.argsort(area)[:6]]
        out=[]
        for F,Z in self.form:
            Y=F+self.axis[None,:,None]*np.einsum('nid,i->nd',Z,c)[:,None,:]
            H=np.einsum('nal,nam,n->lm',Y,Y,1/area)/len(Y)
            values,V=np.linalg.eigh(H)
            for k in (0,1):
                v=V[:,k];u=Y@v;w=Z@v
                grad=np.mean((2*(u@self.axis)/area)[:,None]*w-
                    (np.sum(u*u,axis=1)/area**2)[:,None]*self.dj,axis=0)
                out.append((grad,float(values[k]-1),1))
        return out

    def support_error(self,c,target):
        C=np.linalg.cholesky(target);L=np.linalg.inv(C)
        H=self.exact
        reference=np.r_[np.linalg.eigvalsh(L@H@L.T),np.linalg.eigvalsh(C.T@(np.linalg.det(H)*np.linalg.inv(H))@C)]-1
        attained=np.array([v for _,v,k in self.rows(c) if k==1])
        if attained.shape!=(4,):raise ArithmeticError('invalid tangent normal support at its origin')
        return float(np.max(abs(attained-reference)))
