"""Joint working cones for both full induced Gram matrices and the two marked harmonic periods."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from affine_conformal_rows import Periods


def harmonic(field,shape,probes=None):
    X,T,n,_=field.raw
    ph=Periods(T.reshape(*shape,2,3))
    density=ph.density.ravel()
    if probes is None:
        inv=np.linalg.inv(np.linalg.cholesky(ph.H))
        a=2**-.5
        probes=np.array([[1.,0.],[0.,1.],[a,a],[a,-a]])@inv
    values=np.einsum('mi,ij,mj->m',probes,ph.H,probes)
    flux=probes@(ph.D.swapaxes(-1,-2).reshape(-1,2,2)@ph.inverse.reshape(-1,2,2)@T)
    tangent=np.eye(3)-n[:,:,None]*n[:,None,:]
    rows=[]
    for j in range(len(probes)):
        z=flux[:,j]
        S=(z*z).sum(1)[:,None,None]*tangent-2*z[:,:,None]*z[:,None,:]
        rows.append(np.einsum('nij,knij->k',density[:,None,None]*S,field.dV,optimize=True)/(len(T)*values[j]))
    area=density.mean()
    area_row=np.einsum('nij,knij->k',density[:,None,None]*tangent,field.dV,optimize=True)/(len(T)*area)
    rows.append(area_row)
    return np.log(np.r_[values,area]),np.stack(rows),probes


def fit(times,clock,objects,epsilon,limit=.075,periods=None,group_size=None):
    lower,upper=(1-epsilon,1+epsilon) if np.ndim(epsilon)==0 else epsilon
    n=len(clock)
    m=objects[0].nparam
    dim=n*m+1
    X=np.zeros((n,m))
    c=np.r_[np.zeros(n*m),1.]
    rows=[]
    rhs=[]
    where=[]
    def add(offset,terms,last):
        i=len(rhs)
        for ix,w in terms:
            for ind in np.flatnonzero(w):
                rows.append((i,ix*m+ind,float(w[ind])))
        if last:rows.append((i,dim-1,-1.))
        rhs.append(-float(offset))
    group_size=group_size or m
    if m%group_size:raise ValueError('incomplete chord support coefficient block')
    for k in range(n):
        for j in range(0,m,group_size):
            mask=np.zeros(m)
            mask[j:j+group_size]=1.
            add(-limit,[(k,mask)],False)
    for t in times:
        k=int(np.clip(np.searchsorted(clock,t,'right')-1,0,n-2))
        a=(t-clock[k])/(clock[k+1]-clock[k])
        where.append((k,np.array([1.-a,a])))
    itstats=[]
    model=-1e9
    for step in range(28):
        init=objects[0]
        V0,G0,L0=init.matrices(X[0])
        worst=-1.e9
        geom=-1.e9
        for index,(obj,(k,f)) in enumerate(zip(objects,where)):
            a=f@X[k:k+2]
            U,G,L=obj.matrices(a)
            if obj is not init:
                for up,ff,mat in ((True,upper,G-upper*L0),(False,lower,lower*G0-L)):
                    ev,V=np.linalg.eigh(mat)
                    res=ev[:,1]
                    which=np.argsort(res)[-min(4,len(res)):]
                    for i in which:
                        z=V[i,:,1]
                        worst=max(worst,res[i])
                        if up:
                            gt=2*(z@U[i])@np.einsum('a,abk->bk',z,obj.W[i])
                            gi=-ff*np.einsum('a,abk,b->k',z,init.lin[i],z)
                        else:
                            gi=2*ff*(z@V0[i])@np.einsum('a,abk->bk',z,init.W[i])
                            gt=-np.einsum('a,abk,b->k',z,obj.lin[i],z)
                        add(res[i]-gt@a-gi@X[0],[(k,f[0]*gt),(k+1,f[1]*gt),(0,gi)],True)
            if periods is not None and index:
                h0,j0=periods[0]
                ht,jt=periods[index]
                # Every comparison shares the same physical initial period derivative.
                base=ht-h0
                weight,goal=periods[-1]
                for sign in (-1.,1.):
                    for row in range(len(base)):
                        w=float(np.broadcast_to(weight,base.shape)[row])
                        bound=float(np.broadcast_to(goal,base.shape)[row])
                        gt=sign*w*jt[row]
                        gi=-sign*w*j0[row]
                        off=w*(sign*base[row]-bound)
                        worst=max(worst,off+gt@a+gi@X[0])
                        add(off,[(k,f[0]*gt),(k+1,f[1]*gt),(0,gi)],True)
            for off,g in obj.contact(a):
                geom=max(geom,off+g@a)
                add(off,[(k,f[0]*g),(k+1,f[1]*g)],False)
        if step and worst-model<2e-7 and geom<2e-7:break
        r=np.array(rows)
        M=coo_matrix((r[:,2],(r[:,0].astype(int),r[:,1].astype(int))),shape=(len(rhs),dim)).tocsr()
        z=linprog(c,A_ub=M,b_ub=rhs,bounds=[(0.,limit)]*(dim-1)+[(-2.,5.)],method='highs')
        if not z.success:return None,dict(status=int(z.status),steps=step+1)
        model=float(z.fun)
        X=z.x[:-1].reshape(n,m)
        itstats.append([step+1,model,float(worst),float(geom)])
    return X,dict(status=0,history=itstats)
