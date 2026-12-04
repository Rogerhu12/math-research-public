"""Evaluate finite convex constraints on actual moving normal-ball pairs of a scalar radius graph."""
import numpy as np
from scipy.spatial import cKDTree


def select(layout,Y,N,settings):
    X,V=layout.cloud(Y[0],N);ns=layout.n;free=8*ns;tree=cKDTree(X)
    pairs=[];b=1/layout.B
    for sign in (-1,1):
        center=X+sign*b*V;dist,idx=tree.query(center,k=settings['neighbors'])
        I=np.arange(len(X))[:,None];D=X[idx]-X[:,None]
        ok=(np.sum(D**2,axis=2)>=settings['minimum_chord']**2)&(I<free)
        best=np.where(ok,dist,np.inf);j=np.argmin(best,axis=1);rows=np.arange(len(X))
        gap=best[rows,j]-b
        group=set()
        for i in np.argsort(gap,kind='stable'):
            if not np.isfinite(gap[i]) or len(group)>=settings['contacts_per_sign']:break
            target=int(idx[i,j[i]])
            if target<free:
                # Equal source and target indices with different *relative* world reflections
                # can represent different signed contacts.
                key=(i%ns,target%ns,tuple((layout.flips[i//ns]*layout.flips[target//ns]).tolist()))
            else:key=(i%ns,target,tuple(layout.flips[i//ns].tolist()))
            if key in group:continue
            group.add(key);pairs.append((int(i),target))
    return X,V,np.asarray(sorted(set(pairs)),int).reshape(-1,2)


class Pairs:
    def __init__(self,layout,controls,settings):
        s=layout.s;Y,V=s.fields(layout.x,layout.u,controls,True)
        tan=Y[[1,2]].reshape(2,-1,3);normal=np.cross(tan[1],tan[0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        X,normals,pairs=select(layout,Y,normal.reshape(Y[0].shape),settings)
        if not len(pairs):raise ValueError('No distinct moving-source pair selected')
        self.indices=pairs;self.b=b=1/layout.B
        n=layout.n;free=8*n;rank=s.n
        i,j=pairs.T;d0=X[j]-X[i];self.d0=d0
        src=i%n;reflect=layout.flips[i//n];J0=tan[:,src].transpose(1,2,0)*reflect[:,:,None]
        matrix=J0.transpose(0,2,1)
        xi=np.linalg.solve(matrix@J0,(matrix@d0[:,:,None]))[:,:,0]
        self.q0=d0-(J0@xi[:,:,None])[:,:,0]
        _,parent=s.parent.fields(layout.x,layout.u,s.parent_z,True)
        # These three arrays are the radius and its two tangent derivatives, affine
        # in all new coefficients. Their products below are only scalar squares.
        A=s.radial_basis(parent)[:3].reshape(3,n,rank)
        r=V['radius'][:3].reshape(3,n);e=V['eta'][:3].reshape(3,n);p=V['phi'][:3].reshape(3,n)
        lo=(1-settings['radius_fraction'])*r[0];l=s.lam
        if not 0<l<=1 or np.min(lo)<=0:raise ValueError('Invalid radial derivative range')
        a2=l*(1-l)*lo**(l-2);a3=l*(1-l)*(2-l)*lo**(l-3)
        fp=l*r[0]**(l-1);fpp=l*(l-1)*r[0]**(l-2)
        c=np.cos(p[0]);ss=np.sin(p[0]);m=np.stack((c,ss,e[0]*fp),axis=1)
        dm=np.stack([np.stack((-ss*p[k],c*p[k],e[k]*fp+e[0]*fpp*r[k]),axis=1) for k in (1,2)])
        self.vectors=np.zeros((len(i),4,rank));self.weights=np.zeros((len(i),4))
        self.rlimits=np.full((len(i),2),np.inf)
        self.rlimits[:,0]=settings['radius_fraction']*r[0,src]
        self.vectors[:,0]=A[0,src];dsrc=m[src,:,None]*A[0,src,None,:]*reflect[:,:,None]
        self.dmat=-dsrc
        source_weights=(b+abs(d0[:,2]))*abs(e[0,src])*a2[src]
        self.weights[:,0]=source_weights
        djxi=np.zeros_like(dsrc)
        for k in range(2):
            xcol=xi[:,k];gamma=settings['young_scales'][k]
            if gamma<=0:raise ValueError('Positive Young scale required')
            slope=A[k+1,src];self.vectors[:,2+k]=slope
            dj=(m[src,:,None]*slope[:,None,:]+dm[k,src,:,None]*A[0,src,None,:])*reflect[:,:,None]
            djxi+=xcol[:,None,None]*dj
            coeff=b*abs(xcol)
            self.weights[:,0]+=coeff*(abs(e[k+1,src])*a2[src]+abs(e[0,src]*r[k+1,src])*a3[src]+abs(e[0,src])*a2[src]*gamma)
            self.weights[:,2+k]=coeff*abs(e[0,src])*a2[src]/gamma
        movable=j<free
        dst=j[movable]%n;fl=layout.flips[j[movable]//n]
        self.vectors[movable,1]=A[0,dst];self.rlimits[movable,1]=settings['radius_fraction']*r[0,dst]
        self.dmat[movable]+=m[dst,:,None]*A[0,dst,None,:]*fl[:,:,None]
        self.weights[movable,1]=(b+abs(d0[movable,2]))*abs(e[0,dst])*a2[dst]
        self.qmat=self.dmat-djxi;self.linear=2*np.einsum('mc,mcn->mn',d0,self.dmat)
        old_abs=np.abs(np.einsum('mc,mc->m',normals[i],d0))
        # Use each pair's own stronger sign so both balls of that pair are protected.
        sq=np.sum(d0*d0,axis=1)
        old_pen=np.maximum(0.,b-np.sqrt(np.maximum(0.,sq+b*b-2*b*old_abs)))
        tau=old_pen+settings['pair_penetration_slack']
        if np.any(tau>=b):raise ValueError('No positive distance left in a pair trust budget')
        self.tau=tau;self.base=sq+tau*(2*b-tau)
        self.zero_penetrations=old_pen

    def values(self,d,derivative=False):
        q=self.q0+self.qmat@d;norm=np.linalg.norm(q,axis=1)
        scalar=self.vectors@d
        val=2*self.b*norm+(self.weights*scalar**2).sum(axis=1)-self.base-self.linear@d
        if not derivative:return val
        unit=np.divide(q,norm[:,None],out=np.zeros_like(q),where=norm[:,None]>0)
        grad=(2*self.b*np.einsum('mi,min->mn',unit,self.qmat)
              +2*np.einsum('mk,mkn->mn',self.weights*scalar,self.vectors)-self.linear)
        return val,grad

    def fit_fraction(self,delta):
        # Radius trust and convex cone both contain zero, so every shorter
        # fraction of an actually admitted step remains in them.
        rate=np.max(abs(self.vectors[:,:2]@delta)/self.rlimits)
        cap=min(1.,1/max(1.,rate))
        if np.max(self.values(np.zeros_like(delta)))>1e-9:raise ArithmeticError('Incoming pair bound is infeasible')
        if np.max(self.values(cap*delta))<=0:return cap
        lo,hi=0.,cap
        for _ in range(38):
            mid=(lo+hi)/2
            if np.max(self.values(mid*delta))<=0:lo=mid
            else:hi=mid
        return lo
