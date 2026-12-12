"""Exact first variations of the stable near-diagonal material Hessian stencil and the full normal-chord quotient."""
import numpy as np
from scipy.sparse import hstack,vstack
from scipy.spatial import cKDTree
from direct_accepted_dyadic_world_and_protected_controls import parent,repair
from stable_dyadic_normal_chords import StableChords


class LinearizedChords(StableChords):
    def ordered(self,F,coeff,sign,r,neighbors=3):
        T=F[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        x=F[:,0];n=len(x);query=cKDTree(x).query(x+sign*r*N,k=min(neighbors+1,n))[1]
        ii=np.broadcast_to(np.arange(n)[:,None],query.shape).ravel();jj=query.ravel();take=ii!=jj
        i=ii[take];j=jj[take];d=x[j]-x[i];den=np.einsum('ij,ij->i',d,d)
        val=np.divide(2*r*sign*np.einsum('ij,ij->i',N[i],d),den,out=np.full_like(den,np.inf),where=den>0)
        if self.second is None:mask=np.zeros(len(i),bool);at=np.zeros(len(i),int)
        else:
            keys=i*n+j;at=np.searchsorted(self.codes,keys);mask=self.codes[np.minimum(at,len(self.codes)-1)]==keys
            k=at[mask];U=(self.second@coeff.reshape(-1,3))[k];e=self.unit[k];ell=self.length[k]
            d[mask]=np.einsum('ni,nij->nj',e,T[i[mask]])+ell[:,None]*U
            den[mask]=np.einsum('ij,ij->i',d[mask],d[mask])
            val[mask]=2*r*sign*np.einsum('ij,ij->i',N[i[mask]],U)/den[mask]
        if not np.all(den>0):raise ValueError('coincident distinct sites')
        return i,j,val,den,d,N,mask,at

    def linear(self,F,B,coeff,sign,r,count,forced=None):
        i,j,val,den,d,n,near,at=self.ordered(F,coeff,sign,r)
        ids=repair.top(val,count) if forced is None else np.asarray(forced,dtype=int);out=[]
        for z in ids:
            x,y=i[z],j[z];V=F[x,1:3];g=V@V.T
            A=np.zeros((1,6,3));fac=2*r*sign/den[z];s=-2*val[z]*d[z]/den[z]
            if not near[z]:
                change=fac*n[x]+s;u=np.linalg.solve(g,V@d[z]);A[0,1:3]=-fac*u[:,None]*n[x]
                A[0,0]=-change;E=np.zeros_like(A);E[0,0]=change
                out.append(repair.load_rows(B,[x],A)+repair.load_rows(B,[y],E))
                continue
            k=at[z];R=np.asarray(self.second.getrow(k)@coeff.reshape(-1,3)).ravel()
            u=np.linalg.solve(g,V@R)
            A[0,1:3]=self.unit[k,:,None]*s[None,:]-fac*u[:,None]*n[x]
            c=fac*n[x]+self.length[k]*s
            out.append(repair.load_rows(B,[x],A)+hstack([self.second.getrow(k)*v for v in c],format='csr'))
        return vstack(out,format='csr'),.996-val[ids]

    def audit(self,F,B,coeff,r):
        q=parent.points(coeff.shape[:2]);xyz=np.column_stack([np.sin(2*np.pi*((k+1)*q[:,0]+q[:,1])+.17*k) for k in range(3)])
        z=(.005*xyz).reshape(coeff.shape);dF=B.jets(z);h=2**-15;cost=0.;count=0
        for sign in (-1,1):
            i,j,val,_,_,_,near,at=self.ordered(F,coeff,sign,r)
            ids=np.unique(np.r_[repair.top(val,8),np.flatnonzero(near)[:8]])
            def eval_given(U,ctrl):
                a=i[ids];b=j[ids];n=np.cross(U[a,1],U[a,2]);n/=np.linalg.norm(n,axis=1)[:,None]
                v=U[b,0]-U[a,0];num=v.copy();take=near[ids]
                if np.any(take):
                    k=at[ids[take]];num[take]=self.second[k]@ctrl.reshape(-1,3)
                    v[take]=np.einsum('ni,nij->nj',self.unit[k],U[a[take],1:3])+self.length[k,None]*num[take]
                return 2*r*sign*np.einsum('ij,ij->i',n,num)/np.einsum('ij,ij->i',v,v)
            fd=(eval_given(F+h*dF,coeff+h*z)-eval_given(F-h*dF,coeff-h*z))/(2*h)
            m,_=self.linear(F,B,coeff,sign,r,8,ids);pred=m@z.transpose(2,0,1).ravel()
            err=np.max(np.abs(fd-pred)/np.maximum(1.,np.abs(pred)))
            cost=max(cost,float(err));count+=int(near[ids].sum())
        if cost>4e-5:raise ArithmeticError(('stable near and far normal chord actual derivative',count,cost))
        return dict(near=count,relative_error=cost)

    def fixed_line(self,F,dF,coeff,dcoeff,sign,r,count):
        i,j,val,_,secant,_,near,at=self.ordered(F,coeff,sign,r)
        rows=repair.top(val,count);I=i[rows];J=j[rows];near=near[rows];secant=secant[rows].copy()
        delta=dF[J,0]-dF[I,0];num=F[J,0]-F[I,0];dnum=delta.copy()
        if np.any(near):
            k=at[rows[near]]
            num[near]=self.second[k]@coeff.reshape(-1,3)
            dnum[near]=self.second[k]@dcoeff.reshape(-1,3)
            delta[near]=np.einsum('ni,nij->nj',self.unit[k],dF[I[near],1:3])+self.length[k,None]*dnum[near]
        return (sign,F[I,1:3],dF[I,1:3],num,dnum,secant,delta)


def full_cuts(F,B,V,C,wh,r,metric_level,stable,coeff):
    T,G,n,k,direc=repair.focal_state(F);blocks=[];rhs=[];kinds=[]
    for j,sg in ((0,-1.),(1,1.)):
        value=sg*r*k[:,j];ix=repair.top(value,16);v=direc[ix,j]
        vv=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        Hv=np.einsum('ni,nic->nc',vv,F[ix,3:]);tangent=np.einsum('ni,nic->nc',v,T[ix])
        a=np.linalg.solve(G[ix],(T[ix]@Hv[:,:,None]))[...,0]
        L=np.zeros((len(ix),6,3))
        L[:,1:3]=-sg*r*a[:,:,None]*n[ix,None,:]-2*value[ix,None,None]*v[:,:,None]*tangent[:,None,:]
        L[:,3:]=sg*r*vv[:,:,None]*n[ix,None,:]
        blocks.append(repair.load_rows(B,ix,L));rhs.extend(.992-value[ix]);kinds.extend(['focal']*len(ix))
    Z=wh@V[:,1:3];ev,Q=np.linalg.eigh(Z@Z.swapaxes(1,2))
    for j,sg in ((0,-1.),(1,1.)):
        value=sg*(ev[:,j]-1);ix=repair.top(value,10);q=Q[ix,:,j]
        v=np.einsum('ni,nij->nj',q,wh[ix]);u=np.einsum('ni,nij->nj',q,Z[ix])
        L=np.zeros((len(ix),3,3));L[:,1:3]=2*sg*v[:,:,None]*u[:,None,:]
        blocks.append(repair.load_rows(C,ix,L));rhs.extend(metric_level-value[ix]);kinds.extend(['spectrum']*len(ix))
    for sg in (-1,1):
        M,b=stable.linear(F,B,coeff,sg,r,8)
        blocks.append(M);rhs.extend(b);kinds.extend(['chord']*len(b))
    return vstack(blocks,format='csr'),np.asarray(rhs),kinds


def stable_prices(K,tk,ref,B,G,times,geot,ep,stable,den):
    from fractions import Fraction
    T0=B.jets(K[0].astype(float)/den)[:,1:3]
    W=(np.linalg.inv(np.linalg.cholesky(ref.at(B.x))),np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2))))
    sides=np.zeros((2,2));att=[np.inf,np.inf];lo=[np.inf,np.inf];prev=[None,None];nodes=set(tk);cache={}
    for t in times:
        T=repair.packet(K,t,tk,B,cache)[:,1:3]
        for i,wh in enumerate(W):
            z=wh@T;e=np.linalg.eigvalsh(z@z.swapaxes(1,2));sides[i]=np.maximum(sides[i],[1-e[:,0].min(),e[:,1].max()-1])
            att[i]=min(att[i],e[:,0].min())
            if t in nodes:
                if prev[i] is not None:
                    a,att[i],_=parent.whole_edge_lower(prev[i],z,att[i]);lo[i]=min(lo[i],a)
                prev[i]=z
    sides[:,0]=np.maximum(sides[:,0],1-np.asarray(lo));peak=np.zeros(3);worst=-1.;where=None
    r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    for t in geot:
        j,w=repair.at(t,tk);c=((1-w)*K[j]+w*K[j+1])/den
        V=repair.packet(K,t,tk,G,cache);v,hit,_,_=stable.price(V,c,r);peak=np.maximum(peak,v);ix=int(v.argmax())
        if v[ix]>worst:where=(t,hit[ix]);worst=v[ix]
    info=repair.exact_failure(K,where[0],tk,G.x,where[1],ep) if worst>=1 else None
    return dict(spectrum=sides.tolist(),geometry=peak.tolist(),focal_or_chord_failure=info,
                worst_time=float(where[0]),worst_point=G.x[where[1][1]].tolist())
