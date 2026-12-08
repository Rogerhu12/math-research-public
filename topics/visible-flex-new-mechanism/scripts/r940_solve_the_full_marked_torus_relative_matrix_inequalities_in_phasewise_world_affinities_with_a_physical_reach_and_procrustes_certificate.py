"""Small conic exchange for spatially affine world maps of a closed movie."""
from fractions import Fraction

import numpy as np
from scipy.sparse import coo_matrix,diags
import clarabel


PAIRS=((0,0),(0,1),(1,1),(0,2),(1,2),(2,2))
P3=np.zeros((6,3,3))
for k,(i,j) in enumerate(PAIRS):
    P3[k,i,j]=P3[k,j,i]=1.
P2=np.array([[[1.,0.],[0.,0.]],[[0.,1.],[1.,0.]],[[0.,0.],[0.,1.]]])
SQ=np.sqrt(2.)


def time_basis(knots,times):
    out=np.zeros((len(times),len(knots)))
    j=np.clip(np.searchsorted(knots,times,side='right')-1,0,len(knots)-2)
    z=(times-knots[j])/(knots[j+1]-knots[j])
    w=z**3*(10+z*(-15+6*z))
    out[np.arange(len(times)),j]=1-w;out[np.arange(len(times)),j+1]=w
    return out


def roots(P):
    w,v=np.linalg.eigh(P)
    if np.any(w<=0):raise ArithmeticError('world affinity lost positive definiteness')
    return (v*np.sqrt(w)[...,None,:])@v.swapaxes(-1,-2)


def macro_value(A,B,w,P):
    w=w/w.sum()
    x=A-w@A;y=B-w@B
    C=x.T@(w[:,None]*y);sb=y.T@(w[:,None]*y)
    cross=C@roots(P)
    singular=np.linalg.svd(cross,compute_uv=False)
    value=float(np.sum(w*np.sum(x*x,axis=1))+np.sum(sb*P)-2*singular.sum())
    return value,sb


def macro_halfspace(A,B,w):
    # 2 tr sqrt(X) <= tr(S)+tr(S^-1 X) for every SPD S, also for
    # singular X. Choose S in the left singular basis of C at P=I.
    w=w/w.sum();x=A-w@A;y=B-w@B;C=x.T@(w[:,None]*y)
    sb=y.T@(w[:,None]*y)
    U,s,V=np.linalg.svd(C,full_matrices=False)
    regular=np.hypot(s,1e-10*max(1.,s.max()))
    d=s*s/regular
    lower=float(np.sum(w*np.sum(x*x,axis=1))+np.trace(sb)-np.sum(regular+d))
    return lower,sb-(V.T*d)@V


def pack2(a):
    return np.stack([.5*(a[...,0,0]+a[...,1,1]),.5*(a[...,0,0]-a[...,1,1]),a[...,0,1]],axis=-1)


def pack3(a):
    return np.stack([a[...,0,0],SQ*a[...,0,1],a[...,1,1],SQ*a[...,0,2],SQ*a[...,1,2],a[...,2,2]],axis=-1)


class ConeRows:
    def __init__(self,size):
        self.size=size;self.cones=[];self.b=[];self.row=[];self.col=[];self.data=[]

    def add(self,base,idx,mat,cone):
        base=np.atleast_1d(base);mat=np.asarray(mat).reshape(len(base),len(idx))
        start=len(self.b);r,c=np.nonzero(mat)
        self.b.extend(base);self.row.extend((start+r).tolist())
        self.col.extend(np.asarray(idx)[c].tolist());self.data.extend((-mat[r,c]).tolist())
        self.cones.append(cone)

    def matrices(self):
        return coo_matrix((self.data,(self.row,self.col)),shape=(len(self.b),self.size)).tocsc(),np.asarray(self.b)


def optimize(E,times,knots,active,epsilon,mark,macro_floor):
    """E[time,label,2,3] is the true tangent in a fixed local metric chart.

    The free entries of every common target are normalized by that one fixed
    chart. Each exchange row is exact for its time and material point.
    """
    sites=np.unique(active[:,1]);lookup={v:k for k,v in enumerate(sites)}
    btime=time_basis(knots,times);nk=len(knots);off=7*(nk-1)
    slack=off+3*len(sites);size=slack+1;rows=ConeRows(size)
    I=np.eye(3);i2=np.eye(2)
    # Positive-semidefinite triangle order agrees with Clarabel's sqrt(2)
    # off-diagonal convention. The fixed initial affinity has no variables.
    for j in range(1,nk):
        idx=np.arange(7*(j-1),7*j)
        for multip,sg in ((1.,1.),(2.,-1.)):
            coeff=pack3(np.concatenate([sg*P3,(-multip*sg*I)[None]])).T
            rows.add(np.zeros(6),idx,coeff,clarabel.PSDTriangleConeT(3))
    val,der=macro_halfspace(*mark)
    pm=np.einsum('ab,kab->k',der,P3)
    rows.add(val-macro_floor**2,np.arange(7*(nk-2),7*(nk-2)+6),pm[None],clarabel.NonnegativeConeT(1))
    for t,p in active:
        T=E[t,p];G=T@T.T
        Pload=np.einsum('ia,kab,jb->kij',T,P3,T)
        diag=np.flatnonzero(btime[t,1:]>0)+1
        loc=off+3*lookup[p]+np.arange(3)
        for sg,c in ((1.,1-epsilon),(-1.,1+epsilon)):
            base=sg*(G-c*i2)
            idx=[];cc=[]
            for j in diag:
                idx.extend(np.arange(7*(j-1),7*(j-1)+6));cc.extend(sg*btime[t,j]*Pload)
            idx.extend(loc);cc.extend(-sg*c*P2)
            idx.append(slack);cc.append(i2)
            rows.add(pack2(base),idx,pack2(np.asarray(cc)).T,clarabel.SecondOrderConeT(3))
    A,b=rows.matrices();q=np.zeros(size);q[-1]=1.
    reg=np.full(size,3e-8);reg[-1]=0.
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=120
    settings.tol_gap_abs=2e-8;settings.tol_gap_rel=2e-8
    result=clarabel.DefaultSolver(diags(reg,format='csc'),q,A,b,rows.cones,settings).solve()
    if str(result.status) not in ('Solved','AlmostSolved'):
        return None,dict(status=str(result.status),finite_rows=len(active),n_material=len(sites))
    x=np.asarray(result.x);p=x[:off].reshape(nk-1,7)
    P=np.array([I,*list(I+np.einsum('tk,kij->tij',p[:,:6],P3))])
    # Scale the tensors towards an interior homothety by a measured margin if
    # rounding left a tiny negative semidefinite guard. P0 stays exactly I.
    for i,u in enumerate(p[:,6],start=1):
        lo,hi=np.linalg.eigvalsh(P[i])[[0,-1]]
        add=max(0.,(hi-2*lo+1),1-lo)+4e-10
        P[i]+=add*I
    lam=np.linalg.eigvalsh(P)
    return P,dict(status=str(result.status),raw_slack=float(x[-1]),
        iterations=int(result.iterations),finite_rows=len(active),n_material=len(sites),
        raw_primal_residual=float(result.r_prim),raw_dual_residual=float(result.r_dual),
        reach_certificate_margin=float(np.min(2*lam[:,0]-lam[:,-1]-1)),
        procrustes_after=float(np.sqrt(max(0.,macro_value(*mark,P[-1])[0]))))

def certify_unshrinking(P):
    """All principal minors, including the small directions at the identity."""
    certificates=[]
    for pi in P:
        if np.array_equal(pi,np.eye(3)):
            certificates.append([0,1]);continue
        w=np.linalg.eigvalsh(pi)
        u=Fraction.from_float(float(.5*(max(0.,(w[-1]-1)/2)+w[0]-1)))
        if u<0:raise ArithmeticError('negative growth control')
        modes=[[Fraction.from_float(float(pi[i,j])) for j in range(3)] for i in range(3)]
        for sign,scale in [(1,1+u),(-1,1+2*u)]:
            aa=[[sign*(modes[i][j]-(scale if i==j else 0)) for j in range(3)] for i in range(3)]
            one=[aa[i][i] for i in range(3)]
            two=[aa[i][i]*aa[j][j]-aa[i][j]**2 for i in range(3) for j in range(i)]
            det=sum(aa[0][i]*(aa[1][(i+1)%3]*aa[2][(i+2)%3]-aa[1][(i+2)%3]*aa[2][(i+1)%3]) for i in range(3))
            if min(one+two+[det])<0:raise ArithmeticError('dyadic world shape cone')
        certificates.append([str(u.numerator),str(u.denominator)])
    return certificates
