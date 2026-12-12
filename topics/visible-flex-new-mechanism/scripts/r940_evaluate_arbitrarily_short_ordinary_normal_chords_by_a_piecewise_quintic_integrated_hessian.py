"""Price ordered short normal chords through an integrated Hessian stencil on a biperiodic quintic surface."""
from fractions import Fraction
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from direct_accepted_dyadic_world_and_protected_controls import parent,repair,SH


class StableChords:
    def __init__(self,q,cutoff=.00045):
        self.q=np.asarray(q,float)%1.
        if len(np.unique(self.q,axis=0))!=len(q):raise ValueError('the input material sites must be distinct modulo one')
        pair=cKDTree(self.q,boxsize=1.).query_pairs(cutoff,output_type='ndarray')
        self.pairs=np.concatenate((pair,pair[:,::-1]),axis=0)
        n=len(q);self.codes=self.pairs[:,0]*n+self.pairs[:,1];order=np.argsort(self.codes)
        self.pairs=self.pairs[order];self.codes=self.codes[order]
        points=[];weights=[];rows=[];self.unit=[];self.length=[]
        s0,w0=leggauss(5)
        for k,(i,j) in enumerate(self.pairs):
            a=self.q[i].copy();z=[]
            for v,x in zip(self.q[j],a):
                u=Fraction(float(v))-Fraction(float(x));u-=round(u);z.append(u)
            d=np.asarray(z,dtype=float);ell=float(np.linalg.norm(d))
            if not ell>0:raise ArithmeticError('periodically identical sample')
            self.length.append(ell);self.unit.append(d/ell)
            edge=[Fraction(0),Fraction(1)]
            for foot,u,size in zip(a,z,SH):
                if not u:continue
                x=size*Fraction(float(foot));step=size*u;y=x+step
                first=min(x,y).__floor__()+1;last=max(x,y).__ceil__()
                edge.extend((h-x)/step for h in range(first,last))
            edge=sorted(set(edge))
            for lo,hi in zip(edge,edge[1:]):
                half=float(hi-lo)/2;ss=float(lo)+half*(s0+1)
                points.extend((a[None]+ss[:,None]*d)%1)
                weights.extend(half*w0*(1-ss));rows.extend([k]*len(ss))
        self.unit=np.asarray(self.unit).reshape(-1,2);self.length=np.asarray(self.length)
        if len(points):
            rows=np.asarray(rows);t=self.unit[rows];B=parent.geom.Basis(np.asarray(points),*SH,2)
            H=B.b[3].multiply(t[:,:1]**2)+B.b[4].multiply(2*t[:,:1]*t[:,1:])+B.b[5].multiply(t[:,1:]**2)
            combine=coo_matrix((weights,(rows,np.arange(len(rows)))),shape=(len(self.pairs),len(rows))).tocsr()
            self.second=(combine@H).tocsr()
        else:self.second=None

    def price(self,F,coeff,r,neighbors=3):
        T,_,N,curv,dirs=repair.focal_state(F)
        i,k=np.unravel_index(abs(curv).argmax(),curv.shape)
        scores=[r*abs(curv[i,k])];witness=[('focal',int(i),dirs[i,k])]
        x=F[:,0];tree=cKDTree(x);n=len(x);old=[];stats=[]
        remainder=self.second@coeff.reshape(-1,3) if self.second is not None else None
        for sign in (-1,1):
            query=tree.query(x+sign*r*N,k=min(neighbors+1,n))[1]
            I=np.broadcast_to(np.arange(n)[:,None],query.shape).ravel();J=query.ravel()
            take=I!=J;I=I[take];J=J[take]
            d=x[J]-x[I];ds=np.einsum('ij,ij->i',d,d)
            normal_dot=np.einsum('ij,ij->i',N[I],d)
            raw=np.divide(2*sign*r*normal_dot,ds,out=np.full_like(ds,np.inf),where=ds>0);v=raw.copy()
            if remainder is not None:
                key=I*n+J;at=np.searchsorted(self.codes,key);near=self.codes[np.minimum(at,len(self.codes)-1)]==key
                u=at[near];R=remainder[u]
                tv=np.einsum('ni,nic->nc',self.unit[u],T[I[near]])
                secant=tv+self.length[u,None]*R
                v[near]=2*r*sign*np.einsum('ij,ij->i',N[I[near]],R)/np.einsum('ij,ij->i',secant,secant)
            else:near=np.zeros(len(I),dtype=bool)
            j=int(np.argmax(v));old_j=int(np.argmax(raw))
            scores.append(v[j]);witness.append(('chord',int(I[j]),(int(J[j]),sign)))
            old.append(float(raw[old_j]));stats.append(dict(near_queries=int(near.sum()),raw_argmax_was_near=bool(near[old_j]),
                raw_pair=[int(I[old_j]),int(J[old_j])],stable_at_raw_argmax=float(v[old_j])))
        return np.asarray(scores),witness,old,stats
