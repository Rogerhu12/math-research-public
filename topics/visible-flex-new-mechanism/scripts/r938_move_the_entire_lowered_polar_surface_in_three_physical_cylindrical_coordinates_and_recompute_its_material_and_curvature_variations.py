"""A three-dimensional deformation of the complete polar shell in physical height and azimuth."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as labels


def product(a,b):
    """Product of six symmetric scalar jets, with unit or multiple trailing columns."""
    A,X,U,XX,XU,UU=a
    B,Y,V,YY,YV,VV=b
    return np.stack((A*B,X*B+A*Y,U*B+A*V,XX*B+2*X*Y+A*YY,
                     XU*B+X*V+U*Y+A*YV,UU*B+2*U*V+A*VV))


def cylindrical(W):
    l=W[...,0]+1j*W[...,1]
    if np.min(abs(l[0]))<=1e-8:raise ValueError('A working annular point touches the spatial axis')
    q=l[1]/l[0];p=l[2]/l[0]
    log=np.stack((np.log(l[0]),q,p,l[3]/l[0]-q*q,l[4]/l[0]-q*p,l[5]/l[0]-p*p))
    R=np.exp(log[0].real)
    raw=log.real
    jets=np.stack((R,R*raw[1],R*raw[2],R*(raw[3]+raw[1]**2),R*(raw[4]+raw[1]*raw[2]),R*(raw[5]+raw[2]**2)))
    return jets,log.imag,W[...,2]


def trig(a,phase):
    f=np.cos(a[0]+phase);d=-np.sin(a[0]+phase)
    return np.stack((f,d*a[1],d*a[2],d*a[3]-f*a[1]**2,d*a[4]-f*a[1]*a[2],d*a[5]-f*a[2]**2))


def compose_columns(f,z,a):
    v,d,g,dd,dg,gg=f
    Z=z[...,None];A=a[...,None]
    out=[v,d*Z[1]+g*A[1],d*Z[2]+g*A[2]]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out.append(d*Z[k]+g*A[k]+dd*Z[i]*Z[j]+dg*(Z[i]*A[j]+A[i]*Z[j])+gg*A[i]*A[j])
    return np.stack(out)


class Ambient:
    def __init__(self,knots,modes):
        self.knots=np.array(knots)
        t=np.r_[np.repeat(self.knots[0],5),self.knots,np.repeat(self.knots[-1],5)]
        self.b=BSpline(t,np.eye(len(t)-6)[:,3:-3],5,extrapolate=False)
        self.rad=self.b.c.shape[1];self.frequencies=[2*np.arange(modes+1),2*np.arange(1,modes+1),2*np.arange(modes+1)]
        self.breaks=np.r_[0,np.cumsum([self.rad*len(v) for v in self.frequencies])]
        self.size=int(self.breaks[-1])

    def basis(self,W):
        R,a,z=cylindrical(W)
        b=[np.nan_to_num(self.b(z[0],d)) for d in range(3)]
        out=[]
        for family,f in enumerate(self.frequencies):
            op=np.sin if family==1 else np.cos
            ang=[f**k*op(a[0,:,None]*f+k*np.pi/2) for k in range(3)]
            blocks=[np.einsum('ni,nj->nij',b[i],ang[j]).reshape(len(z[0]),-1)
                    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
            out.append(compose_columns(blocks,z,a))
        return R,a,z,out

    def evaluate(self,data,c,columns=False):
        R,a,z,bs=data;fields=[]
        for j,old in enumerate((R,a,z)):
            fields.append(old+bs[j]@c[self.breaks[j]:self.breaks[j+1]])
        R,a,z=fields
        if np.min(R[0])<.08:raise ArithmeticError('The horizontal radius became too small')
        cs=trig(a,0.);sn=trig(a,-np.pi/2)
        W=np.stack((product(R,cs),product(R,sn),z),axis=2)
        if not columns:return W
        n=len(z[0]);D=np.zeros((6,n,3,self.size))
        s0,s1,s2,s3=self.breaks
        D[:,:,0,s0:s1]=product(cs[...,None],bs[0]);D[:,:,1,s0:s1]=product(sn[...,None],bs[0])
        Y=product(R,sn);X=product(R,cs)
        D[:,:,0,s1:s2]=-product(Y[...,None],bs[1]);D[:,:,1,s1:s2]=product(X[...,None],bs[1])
        D[:,:,2,s2:s3]=bs[2]
        return W,D

    def coordinate_bound(self,c):
        rows=[]
        for i in (2,1):
            v=c[self.breaks[i]:self.breaks[i+1]].reshape(self.rad,-1)
            f=self.frequencies[i];b=BSpline(self.b.t,self.b.c@v,5)
            rows.append([abs(b.derivative().c).sum(axis=1).max(),(abs(b.c)*f).sum(axis=1).max()])
        return float(np.linalg.norm(rows,2))


def curvature(W,D=None):
    X,T,U,A,M,C=W
    raw=np.cross(U,T);area=np.linalg.norm(raw,axis=1);N=raw/area[:,None]
    J=np.stack((T,U),axis=1);I=J@J.transpose(0,2,1)
    if np.min(area)<1e-9:raise ArithmeticError('Rank loss in actual physical graph')
    normal=-np.einsum('ni,kni->kn',N,W[3:])
    H=np.stack((normal[[0,1]],normal[[1,2]]),axis=1).transpose(2,0,1)
    L=np.linalg.inv(np.linalg.cholesky(I));K,Q=np.linalg.eigh(L@H@L.transpose(0,2,1))
    if D is None:return K,N
    tangent,angle=D[1].transpose(0,2,1),D[2].transpose(0,2,1)
    dn=np.cross(angle,T[:,None,:])+np.cross(U[:,None,:],tangent)
    dn=(dn-np.einsum('nmc,nc->nm',dn,N)[:,:,None]*N[:,None,:])/area[:,None,None]
    dN=dn.transpose(0,2,1);rays=L.transpose(0,2,1)@Q;grad=[]
    for j in range(2):
        v=rays[:,:,j];vv=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
        Y=np.einsum('kn,knc->nc',vv,W[3:]);dY=np.einsum('kn,kncm->ncm',vv,D[3:])
        V=np.einsum('ni,nic->nc',v,J);dV=np.einsum('ni,incm->ncm',v,D[1:3])
        grad.append(-np.einsum('nc,ncm->nm',Y,dN)-np.einsum('nc,ncm->nm',N,dY)-2*K[:,j,None]*np.einsum('nc,ncm->nm',V,dV))
    return K,N,np.stack(grad,axis=1),dN


def gram_rows(Z,metric,Q,A,baseQ,baseA,D,basis_q,basis_a):
    val,(T,e,V)=labels.metric_read(Z,metric,Q[0]);P,lam,dP,dl=metric.first(Q[0])
    inv=lambda q,a:np.linalg.inv(np.stack((q[1:3].T,a[1:3].T),axis=-1))
    J=inv(Q,A);K=inv(baseQ,baseA);scale=np.stack((lam,P),axis=1)
    physical=D[1:3].transpose(1,0,2,3)
    sh=np.einsum('nij,njcm->nicm',J@K,physical)/scale[:,:,None,None]
    dph=-np.einsum('nij,jnm,nc->nicm',J,basis_q[1:3],Z[1])/scale[:,:,None,None]
    dph-=np.einsum('ni,nic,nm->nicm',np.stack((dl,dP),axis=1),T,basis_q[0])
    dang=-np.einsum('nij,jnm,nc->nicm',J,basis_a[1:3],Z[2])/scale[:,:,None,None]
    delta=np.concatenate((sh,dph,dang),axis=3);res=[]
    for j in range(2):
        v=V[:,:,j];ray=np.einsum('ni,nic->nc',v,T)
        res.append((np.log(e[:,j]),2*np.einsum('ni,nc,nicm->nm',v,ray,delta)/e[:,j,None]))
    return res


def linear_step(groups,scales,weights,limit=80):
    n=len(scales);ng=len(weights);H=[];rhs=[]
    for m,v,J in groups:
        ids=np.argsort(v)[-limit:];slack=np.zeros((len(ids),ng));slack[:,m]=-1
        H.append(hstack((csr_matrix(J[ids]*scales),csr_matrix(slack)),format='csr'));rhs.extend(-v[ids])
    M=vstack(H,format='csr');I=eye(n);Z=csr_matrix((n,ng))
    A=vstack((hstack((M,csr_matrix((M.shape[0],n)))),hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    sol=linprog(np.r_[np.zeros(n),weights,np.full(n,.018/n)],A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],
                bounds=[(-1,1)]*n+[(0,None)]*ng+[(0,1)]*n,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n]*scales,sol.x[n:n+ng]
