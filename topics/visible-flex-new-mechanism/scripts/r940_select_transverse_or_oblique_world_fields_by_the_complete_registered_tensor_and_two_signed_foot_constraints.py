"""Finite metric and normal-chord cones with full harmonic and curvature loads."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import linprog
from full_normal_chord_prices import chords
from affine_conformal_rows import Periods


def top(x,k):
    return np.arange(len(x)) if len(x)<=k else np.argpartition(x,-k)[-k:]


class Slice:
    def __init__(self,K,raw,H,r,g,gate):
        X,T,n,N=raw;self.K=K;self.gate=gate
        self.U=np.linalg.solve(np.linalg.cholesky(H),T);self.G=self.U@self.U.swapaxes(1,2)
        data=K.data(X,g);self.M=np.stack([K.first(data,u) for u in self.U.transpose(1,0,2)],axis=1)
        L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));E=L@T
        b=L@(-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2)))@L.swapaxes(1,2)
        _,a=np.linalg.eigh(b);self.convex=[]
        for k in range(10):
            v=np.cos(k*np.pi/10)*a[:,:,0]+np.sin(k*np.pi/10)*a[:,:,1]
            c=np.einsum('ni,nij,nj->n',v,b,v);keep=top(abs(c),32)
            sub=tuple(z[keep] for z in data);u=np.einsum('ni,nij->nj',v[keep],E[keep]);normal=n[keep];cc=c[keep]
            derivative=K.first(sub,u);hess=cc[:,None]*K.first(sub,normal)+K.second(sub,u,u)
            self.convex.append((r,cc[:,None]*normal,hess,np.ones(len(u)),2*derivative[:,:,None]*u[:,None,:]))
        tr=cKDTree(X);pairs=[]
        for s in (-1.,1.):
            jj=tr.query(X+s*r*n,k=min(10,len(X)))[1];ii=np.broadcast_to(np.arange(len(X))[:,None],jj.shape)
            i,j=ii[ii!=jj],jj[ii!=jj];d=X[j]-X[i]
            val=s*2*r*np.einsum('ni,ni->n',d,n[i])/(d*d).sum(1);q=top(val,24);pairs.extend(zip(i[q],j[q]))
        _,ij=chords(X,n,r);pairs.extend(ij);pairs.extend(ij[:,::-1])
        rr=[K.chord(X[i],X[j],n[i],g) for i,j in sorted(set(map(tuple,pairs)))]
        d,f,p,a=(np.array(v) for v in zip(*rr))
        self.convex.append((2*r,f,a,(d*d).sum(1),2*p[:,:,None]*d[:,None,:]))

    def cuts(self,x,measure,trust):
        c=x[:-1].reshape(-1,3);e=x[-1];d=self.M@c;U=self.U+d
        new=U@U.swapaxes(1,2);lin=self.G+self.U@d.swapaxes(1,2)+d@self.U.swapaxes(1,2)
        rows=[];rhs=[];err=-1e9
        def add(f,g,last):
            nonlocal err
            A=np.column_stack((g.reshape(len(f),-1),np.full(len(f),last)))
            rows.append(A);rhs.append(A@x-f);err=max(err,float(f.max()))
        for sign,mat,Z in ((1.,new-np.eye(2),U),(-1.,np.eye(2)-lin,self.U)):
            w,v=np.linalg.eigh(mat);f=w[:,1]-e;ix=top(f,8);v=v[ix,:,1]
            M=np.einsum('na,nak->nk',v,self.M[ix]);z=np.einsum('na,nai->ni',v,Z[ix])
            add(f[ix],2*sign*M[:,:,None]*z[:,None,:],-1.)
        for scale,base,J,old,dl in self.convex:
            z=base+J@c;length=np.linalg.norm(z,axis=1)
            f=(scale*length-old-np.einsum('nki,ki->n',dl,c))/old;ix=top(f,7)
            v=z[ix]/np.maximum(length[ix,None],1.e-24)
            add(f[ix],(scale*J[ix,:,None]*v[:,None,:]-dl[ix])/old[ix,None,None],0.)
        v,J=self.K.budget(c,self.gate);add(np.array([v-trust]),J[None],0.)
        if measure is not None:
            v,J=measure
            for s in (-1.,1.):add(s*(v+J@c.ravel())-e,s*J,-1.)
        return np.vstack(rows),np.concatenate(rhs),err

    def solve(self,trust,measure):
        n=3*self.K.dim;x=np.zeros(n+1);rows=[];rhs=[];C=np.r_[np.zeros(n),1.]
        for it in range(32):
            A,b,e=self.cuts(x,measure,trust)
            if it and e<3.e-7:break
            rows.append(A);rhs.append(b)
            z=linprog(C,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=[(-.055,.055)]*n+[(0.,4.)],method='highs')
            if not z.success:return np.zeros((self.K.dim,3)),{'status':int(z.status),'iter':it}
            x=z.x
        c=x[:-1].reshape(-1,3);v=self.K.budget(c,self.gate)[0]
        c=c*min(1.,(trust-1.e-7)/max(v,1.e-25))
        return c,dict(status=0,iterations=it+1,merit=float(x[-1]),violation=float(e))


def response(raw,shape,K,g,H,r,loads=False,probes=None):
    X,T,n,N=raw;P=Periods(T.reshape(*shape,2,3));den=P.density.ravel()
    R=np.linalg.inv(np.linalg.cholesky(H));_,v=np.linalg.eigh(R@P.H@R.T);w=2**-.5
    if probes is None:probes=np.array([[1,0],[0,1],[w,w],[w,-w]])@v.T@R
    values=np.einsum('mi,ij,mj->m',probes,P.H,probes)
    b=-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2));curv=np.linalg.det(b)/den**2
    u=r*r*curv;m=np.hypot(u,.008)
    funcs=np.stack((np.ones_like(u),(u+m)/2,u*u/(1+u*u)))
    pr=np.stack((np.zeros_like(u),r*r*(1+u/m)/2,2*r*r*u/(1+u*u)**2))
    masses=(funcs*den).mean(1);arr=np.log(np.r_[values,masses])
    if not loads:return arr,P,probes
    data=K.data(X,g);nn=n[:,:,None]*n[:,None,:];Pi=np.eye(3)-nn
    flux=probes@(P.D.swapaxes(-1,-2).reshape(-1,2,2)@P.inverse.reshape(-1,2,2)@T);der=[]
    for j in range(4):
        z=flux[:,j];S=(z*z).sum(1)[:,None,None]*Pi-2*z[:,:,None]*z[:,None,:]
        der.append((K.load(data,den[:,None,None]*S)/(len(X)*values[j])).ravel())
    adj=b[:,::-1,::-1].copy();adj[:,0,1]*=-1;adj[:,1,0]*=-1
    du=T@K.u.T;de=T@K.e
    second=(data[3]*np.einsum('nik,nij,njk->nk',du,adj,du)+data[4]*np.einsum('ni,nij,nj->n',de,adj,de)[:,None])/den[:,None]
    for f,p,v in zip(funcs,pr,masses):
        s=curv*p;S=den[:,None,None]*((f-2*s)[:,None,None]*Pi+2*s[:,None,None]*nn)
        a=K.load(data,S)+np.einsum('n,nk,nz->kz',p,second,n,optimize=True)
        der.append((a/(len(X)*v)).ravel())
    return arr,np.array(der),probes


def finite_site_step(K,raw,H,r,g,trust,target_form=None):
    X,T,n,N=raw;G=T@T.swapaxes(1,2);eye=np.eye(3);out=[]
    data=K.data(X,g);v0=np.linalg.inv(np.linalg.cholesky(H))
    eig=np.linalg.eigvalsh(v0@G@v0.swapaxes(1,2));error=np.max(abs(eig-1.),axis=1)
    ids=[]
    for j in np.argsort(-error):
        if target_form is None and any(np.linalg.norm(X[j]-X[k])<.055*K.D for k in ids):continue
        ids.append(j)
        if len(ids)>=8:break
    A=[];B=[]
    for j in ids:
        L=np.linalg.inv(np.linalg.cholesky(G[j]));U=L@T[j]
        ev,V=np.linalg.eigh(L@H[j]@L.T);logs=.5*np.log(ev)
        eta=min(1.,.055/max(np.max(abs(logs)),1e-20))
        root=(V*np.exp(eta*logs))@V.T;J=U.T@(root-np.eye(2))@U
        old=-.5*(T[j]@N[j].T+N[j]@T[j].T);want=old if target_form is None else (1.-eta)*old+eta*target_form
        tang=T[j]@(eye+J);L1=np.linalg.cholesky(tang@tang.T);Q=np.linalg.inv(L1)
        ev,V=np.linalg.eigh(Q@want@Q.T);want=L1@(V*np.clip(ev,-.95/r,.95/r))@V.T@L1.T
        dataj=tuple(v[j:j+1] for v in data)
        A.extend(K.first(dataj,e[None])[0] for e in eye);B.extend(J)
        delta=L@(want-old)@L.T
        for a,b in ((0,0),(0,1),(1,1)):
            A.append(.03*K.second(dataj,U[a:a+1],U[b:b+1])[0]);B.append(.03*delta[a,b]*n[j])
    A=np.array(A);B=np.array(B);c=A.T@np.linalg.solve(A@A.T+.01**2*np.eye(len(A)),B)
    return c*min(1.,.055/max(abs(c).max(),1e-20),trust/max(K.budget(c,1.)[0],1e-20))
