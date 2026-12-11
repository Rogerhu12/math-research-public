"""A compact trivariate cubic spatial map with exact endpoint and whole-map derivative budgets."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,diags,eye,vstack
from scipy.sparse.linalg import splu

N=9
H=F(1,2)
DEN=2**27


def cubic(x):
    b=np.column_stack(((1-x)**3,3*x**3-6*x*x+4,-3*x**3+3*x*x+3*x+1,x**3))/6
    d=np.column_stack((-.5*(1-x)**2,1.5*x*x-2*x,-1.5*x*x+x+.5,.5*x*x))/float(H)
    h=np.column_stack((1-x,3*x-2,1-3*x,x))/float(H)**2
    return b,d,h


class Trace:
    def __init__(self,W):
        # W carries a proper position and its actual first or first-and-second material derivatives.
        n=len(W);order=W.shape[1]
        if order not in (3,6):raise ValueError('three or six physical jets required')
        x=W[:,0]/float(H)+(N-1)/2;floor=np.floor(x).astype(int);w=[cubic(x[:,j]-floor[:,j]) for j in range(3)]
        taps=np.indices((4,4,4)).reshape(3,-1).T
        ixs=np.empty((n,len(taps)),np.int32)
        vals=np.zeros((order,n,len(taps)));rows=np.broadcast_to(np.arange(n)[:,None],ixs.shape)
        for j,(i,k,l) in enumerate(taps):
            pos=floor+[i-1,k-1,l-1];valid=np.all((0<=pos)&(pos<N),axis=1)
            ixs[:,j]=np.where(valid,(pos[:,0]*N+pos[:,1])*N+pos[:,2],0)
            base=[w[t][0][:,b] for t,b in enumerate((i,k,l))]
            der=[w[t][1][:,b] for t,b in enumerate((i,k,l))]
            vals[0,:,j]=np.prod(base,axis=0)
            grad=np.stack([der[t]*base[(t+1)%3]*base[(t+2)%3] for t in range(3)],axis=1)
            vals[1:3,:,j]=np.einsum('nva,na->vn',W[:,1:3],grad)
            if order==6:
                second=np.zeros((n,3,3))
                for a,basis_index in enumerate((i,k,l)):
                    second[:,a,a]=w[a][2][:,basis_index]*base[(a+1)%3]*base[(a+2)%3]
                    b=(a+1)%3;second[:,a,b]=second[:,b,a]=der[a]*der[b]*base[(a+2)%3]
                vals[3:,:,j]=np.einsum('nva,na->vn',W[:,3:],grad)
                for p,a,b in ((3,1,1),(4,1,2),(5,2,2)):
                    vals[p,:,j]+=np.einsum('ni,nij,nj->n',W[:,a],second,W[:,b])
            vals[:,~valid,j]=0
        self.rows=[]
        for v in vals:
            a=coo_matrix((v.ravel(),(rows.ravel(),ixs.ravel())),shape=(n,N**3)).tocsr();a.eliminate_zeros();self.rows.append(a)

    def add(self,W,A):
        return W+np.stack([v@A.reshape(-1,3) for v in self.rows],axis=1)


def penalties():
    index=np.arange(N**3).reshape(N,N,N);forms=[]
    for j in range(3):
        line=np.moveaxis(index,j,0)
        ids=np.stack((line[:-2],line[1:-1],line[2:]),axis=-1).reshape(-1,3)
        row=np.broadcast_to(np.arange(len(ids))[:,None],ids.shape)
        a=np.broadcast_to(np.array([1.,-2.,1.]),ids.shape)
        forms.append(coo_matrix((a.ravel(),(row.ravel(),ids.ravel())),shape=(len(ids),N**3)).tocsr())
    return vstack(forms).tocsr()


def cap(C,t):
    # Keep the first world exactly, with ample room in the true terminal motion and Hausdorff witnesses.
    if t==0:return np.zeros_like(C,dtype=np.int64)
    field=C.reshape(N,N,N,3);p=np.pad(field,((1,1),(1,1),(1,1),(0,0)))
    lip=sum(float(np.linalg.norm(np.diff(p,axis=k),axis=-1).max())/float(H) for k in range(3))
    mx=float(np.linalg.norm(field,axis=-1).max());a=(.017+.070*4*t*(1-t))*min(1.,16*t)
    return np.rint(DEN*min(1.,a/max(1e-15,mx),.43/max(1e-15,lip))*field).astype(np.int64)


def fit(W,L,t,smooth,penalty):
    if t==0:return np.zeros((N,N,N,3),np.int64),[0.,0.]
    T=np.linalg.solve(L,W[:,1:3]);gram=T@T.swapaxes(1,2);ev,V=np.linalg.eigh(gram)
    gap=np.max(abs(ev-1.),axis=1);peak=float(gap.max())
    weight=np.sqrt(.08+1.7*(gap/max(peak,.001))**4)/np.sqrt(len(W))
    inverse=(V/np.sqrt(ev)[:,None,:])@V.swapaxes(1,2);ideal=inverse@T-T
    warped=W.copy();warped[:,1:3]=T
    operators=Trace(warped).rows[1:3]
    K=vstack([diags(weight)@a for a in operators]).tocsr()
    rhs=np.vstack([weight[:,None]*ideal[:,j] for j in range(2)])
    system=(K.T@K+smooth*(penalty.T@penalty)+.000015*eye(N**3)).tocsc()
    c=splu(system).solve(K.T@rhs)
    return cap(c,t),[peak,float(np.sqrt(np.mean((K@c-rhs)**2)))]


def supnorm(C):
    d=np.asarray(C,np.int64).reshape(-1,3)
    a=int((d*d).sum(1).max())
    n=isqrt(a*10**24);return F(n+(n*n<a*10**24),10**12*DEN)


def bound(cp,previous):
    cp=np.asarray(cp,np.int64)
    if cp.shape[1:]!=(N,N,N,3) or cp[0].any():raise ArithmeticError('initial map or spatial basis')
    if max(abs(int(cp.min())),abs(int(cp.max())))>=2**26:raise ArithmeticError('invalid dyadic coefficient budget')
    first=F(0);second=F(0)
    for c in cp:
        p=np.pad(c,((2,2),(2,2),(2,2),(0,0)))
        a=[np.diff(p,axis=k) for k in range(3)]
        first=max(first,sum(supnorm(k)/H for k in a))
        second=max(second,sum(supnorm(np.diff(k,axis=j))/H**2 for k in a for j in range(3)))
    end=supnorm(cp[-1]);small=F(previous['D_lower']);r=F(previous['R'])
    down=lambda x:float(np.nextafter(float(x),-np.inf))
    if first>=1:return None
    reach=r*(1-first)**2/(1+first+r*second)
    signs=[[sg,down(F(val)-end/small)] for sg,val in previous['signed']]
    out=dict(D_upper=previous['D_upper'],D_lower=previous['D_lower'],signed=signs,image=down(F(previous['image'])-end),
       R=down(reach),world_derivative_upper=float(np.nextafter(float(first),np.inf)),world_second_upper=float(np.nextafter(float(second),np.inf)))
    out['valid']=min(v for _,v in signs)>.3 and out['image']>0
    return out
