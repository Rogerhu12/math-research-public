"""Finite bidirectional affine contractions and a material lower support uniform over O(3)."""
import numpy as np
from scipy.optimize import linprog
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def support(load,left,right):
    C=load.T@left
    u,s,vt=np.linalg.svd(C,full_matrices=False)
    return float(np.einsum('ic,ic->',load,right)-s.sum()),u@vt


@measured('registered_finite_affine_contraction_fit_and_balanced_full_orthogonal_material_load')
def fit_contraction(X,Y,D,iterations=32):
    X=np.asarray(X,float);Y=np.asarray(Y,float)
    if X.shape!=Y.shape or X.ndim!=2 or X.shape[1]!=3 or not len(X) or not D>0.:
        raise ValueError('nonempty corresponding spatial labels and a positive scale are required')
    mx=X.mean(axis=0);my=Y.mean(axis=0)
    x=(X-mx)/D;y=(Y-my)/D
    n=len(x);axis=np.eye(3)
    rows=[];rhs=[];ids=[];vectors=[]
    def rotation_cut(u,v):
        row=np.zeros(13);row[:9]=np.outer(u,v).ravel()
        rows.append(row);rhs.append(1.);ids.append(-1);vectors.append(np.zeros(3))
    def residual_cut(i,u):
        row=np.zeros(13);row[:9]=-np.outer(u,x[i]).ravel();row[9:12]=-u;row[-1]=-1.
        rows.append(row);rhs.append(-float(u@y[i]));ids.append(i);vectors.append(u.copy())
    # Entry boxes follow from the spectral bound. A few genuine directional residuals initialize a bounded LP.
    for j,u in enumerate(axis):
        for v in (u,-u):residual_cut(int(np.argmax(y@v)),v)
    obj=np.zeros(13);obj[-1]=1.
    bounds=[(-1.,1.)]*9+[(None,None)]*3+[(0.,None)]
    best_upper=float(np.max(np.linalg.norm(y,axis=1)))
    best_lower=0.;best_load=np.zeros_like(x);best_A=np.zeros((3,3));best_c=np.zeros(3)
    log=[]
    for k in range(iterations):
        result=linprog(obj,A_ub=np.stack(rows),b_ub=rhs,bounds=bounds,method='highs')
        if not result.success:break
        A=result.x[:9].reshape(3,3);c=result.x[9:12];t=result.x[-1]
        U,S,V=np.linalg.svd(A,full_matrices=False)
        contraction=(U*np.minimum(S,1.))@V
        feasible=np.linalg.norm(y-x@contraction.T-c,axis=1).max()
        if feasible<best_upper:best_upper=float(feasible);best_A=contraction;best_c=c.copy()
        # Dual residual multipliers give a load on actual labels. Repair balance and norm independently of LP tolerances.
        weights=np.maximum(0.,-np.asarray(result.ineqlin.marginals))
        load=np.zeros_like(x)
        for i,u,w in zip(ids,vectors,weights,strict=True):
            if i>=0 and w:load[i]+=w*u
        mass=np.linalg.norm(load,axis=1)
        if mass.sum()>0.:
            q=int(np.argmax(mass));load[q]-=load.sum(axis=0)
            tv=float(np.linalg.norm(load,axis=1).sum())
            if tv>0.:
                load/=tv;value,_=support(load,x,y)
                if value>best_lower:best_lower=value;best_load=load.copy()
        log.append((k,t,best_lower,best_upper,float(S[0])))
        if best_upper-best_lower<3.e-8:break
        added=False
        for j in range(3):
            if S[j]>1.+1.e-9:rotation_cut(U[:,j],V[j]);added=True
        diff=y-x@A.T-c;sizes=np.linalg.norm(diff,axis=1)
        for i in np.argsort(sizes)[-min(15,n):]:
            if sizes[i]>t+1.e-9:
                residual_cut(int(i),diff[i]/sizes[i]);added=True
        if not added:break
    used=np.flatnonzero(np.any(best_load!=0.,axis=1));actual,_=support(best_load,X,Y)
    report=dict(active_indices=used,load=best_load[used],measured_finite_lower=actual,measured_finite_upper=D*best_upper,
                contraction=best_A,translation=my+D*best_c-best_A@mx,iterations=log,
                sum_load=best_load.sum(axis=0),total_variation=np.linalg.norm(best_load,axis=1).sum(),
                whole_material_upper_verified=False,directed_floating_bounds=False)
    return best_load,report


def both_directions(X,Y,D):
    f,fr=fit_contraction(X,Y,D);b,br=fit_contraction(Y,X,D)
    return [(False,f),(True,b)],dict(forward=fr,backward=br)


class MaterialSupport:
    """A finite control c changes both corresponding arrays affinely. Each evaluation remaximizes over all O(3)."""
    def __init__(self,load,backward,x,y,Jx,Jy):
        a,b,Ja,Jb=(y,x,Jy,Jx) if backward else (x,y,Jx,Jy)
        w=np.asarray(load,float)
        if np.max(abs(w.sum(axis=0)))>1.e-10 or np.linalg.norm(w,axis=1).sum()>1.+1.e-10:
            raise ValueError('invalid finite material dual load')
        self.C=w.T@a;self.dC=np.einsum('ni,njk->ijk',w,Ja)
        self.B=float(np.sum(w*b));self.dB=np.einsum('ni,nik->k',w,Jb)
    def value(self,c):
        M=self.C+self.dC@c
        U,S,V=np.linalg.svd(M,full_matrices=False);Q=U@V
        return self.B+self.dB@c-S.sum(),self.dB-np.einsum('ij,ijk->k',Q,self.dC)
