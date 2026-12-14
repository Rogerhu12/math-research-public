"""Sampled simultaneous first-form and signed focal correction on the two full B caps."""
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_solve,cho_factor
import bend
import full
import richer
from bend import source,Space


def angular(v,odd):
    hi=np.where(np.array([True,False,False])^odd,-1,1)[:,None]
    half=np.concatenate([v,v[:,-2:0:-1]*hi],axis=1)
    fullrow=np.concatenate([half,half*np.array([-1,-1,1])[:,None]],axis=1)
    ff=np.fft.rfft(fullrow,axis=1)
    ff*=1j*np.arange(ff.shape[1])[None,:,None,None]
    return np.fft.irfft(ff,axis=1)[:,:v.shape[1]]


def second(D,first):
    ndim=first.shape[-1];shape=D['nx'].shape; nr=len(D['d'])//2
    z=first.reshape(2,3,*shape,ndim).transpose(0,2,3,1,4)
    nx=D['nx'][:,:,None,None];ny=D['ny'][:,:,None,None];k=D['k'][:,:,None,None]
    X=z[0]*nx
    Y=z[1]*ny+X*k
    XX=np.concatenate([np.gradient(x,d,axis=0,edge_order=2) for x,d in ((X[:nr],D['d'][:nr]),(X[nr:],D['d'][nr:]))])
    XY=angular(X,False);YY=angular(Y,True)
    res=np.stack([XX/(nx*nx),(XY-k*XX)/(nx*ny),(YY-2*k*XY+k*k*XX)/(ny*ny)])
    return np.ascontiguousarray(res.transpose(0,3,1,2,4).reshape(3,3,-1,ndim))


def focal_rows(first,acc,cols,acols,limit,threshold):
    u,v=first
    G=np.stack([np.sum(u*u,axis=0),np.sum(u*v,axis=0),np.sum(v*v,axis=0)],axis=1)
    normal=np.cross(u.T,v.T)
    det=np.sum(normal*normal,axis=1)
    assert det.min()>1e-8
    normal/=np.sqrt(det)[:,None]
    n=normal.T
    bf=np.einsum('hi,khi->ik',n,acc)
    # Gram Cholesky Gram=L L^T. The columns of P=L^{-T}
    # express an orthonormal frame in the original two directions.
    a,b,c=G.T
    P=np.zeros((len(a),2,2))
    P[:,0,0]=1/np.sqrt(a);P[:,0,1]=-b/np.sqrt(a*det);P[:,1,1]=np.sqrt(a/det)
    II=np.stack([bf[:,0],bf[:,1],bf[:,1],bf[:,2]],axis=1).reshape(-1,2,2)
    lam,vec=np.linalg.eigh(P.transpose(0,2,1)@II@P)
    idxs,terms=np.where(abs(lam)>threshold)
    if not len(idxs):
        return idxs,np.empty(0),None,float(np.max(abs(lam)))
    rate=lam[idxs,terms];sg=np.sign(rate);exc=np.maximum(0,abs(rate)-limit)
    if cols is None:return idxs,exc,None,float(np.max(abs(lam)))
    directions=P[idxs]@vec[idxs]
    xi=directions[np.arange(len(idxs)),:,terms].T
    i,j=xi
    nn=n[:,idxs]
    w=u[:,idxs]*i+v[:,idxs]*j
    ac=acc[0,:,idxs].T*i*i+2*acc[1,:,idxs].T*i*j+acc[2,:,idxs].T*j*j
    h1=np.sum(u[:,idxs]*ac,axis=0);h2=np.sum(v[:,idxs]*ac,axis=0)
    b0=(c[idxs]*h1-b[idxs]*h2)/det[idxs];b1=(a[idxs]*h2-b[idxs]*h1)/det[idxs]
    dot=lambda A,B:np.einsum('hi,hij->ij',A,B,optimize=True)
    jac=[]
    for F,H,sign in zip(cols,acols,[1.,1.]):
        co0=F[0][:,idxs,:];co1=F[1][:,idxs,:]
        J=dot(nn,H[0][:,idxs,:])*(i*i)[:,None]+2*dot(nn,H[1][:,idxs,:])*(i*j)[:,None]+dot(nn,H[2][:,idxs,:])*(j*j)[:,None]
        J-=dot(nn,co0)*b0[:,None]+dot(nn,co1)*b1[:,None]
        J-=2*rate[:,None]*(dot(w,co0)*i[:,None]+dot(w,co1)*j[:,None])
        jac.append(sg[:,None]*J)
    return idxs,exc,jac,float(np.max(abs(lam)))


def run(nr,modes,seed):
    material=(source.load_inputs(),source.raw_layers())
    material=[(material[0],rows) for rows in material[1]]
    D=full.sample(49+nr,41,material,1.);T=full.sample(104+nr,81,material,1.)
    S=[richer.EnrichedSpace(nr,modes,False,material[0][0]),Space(nr,modes,True)]
    B=[full.basis(s,D) for s in S]
    H=[second(D,q) for q in B]
    base=np.stack([D[k].reshape(-1,3).T for k in ('e','f')])[:,:,:,None]
    Hbase=second(D,base)[:,:,:,0]
    n=sum(s.size for s in S)
    L=np.zeros((3,n));L[0,:S[0].size]=S[0].clock(0,None,0,0)
    L[1,S[0].size:]=S[1].clock(2,None,0,0)-S[1].clock(2,None,0,np.pi/2)
    L[2,S[0].size:]=S[1].clock(2,0,0,0)
    right=L.T@np.linalg.inv(L@L.T)
    w=np.zeros(n);mass=D['area'].ravel()
    def eval_fit(w,gradient,penalty,wall):
        f=full.jets(D,*B,w)
        he=(H[0].reshape(-1,S[0].size)@w[:S[0].size]).reshape(H[0].shape[:-1])
        ho=(H[1].reshape(-1,S[1].size)@w[S[0].size:]).reshape(H[1].shape[:-1])
        rr=full.score(D,f)
        M=np.zeros((n,n)) if gradient else None;rhs=np.zeros(n) if gradient else None
        val=0.;peak=0.
        for i,sign in enumerate((1.,-1.)):
            fit=rr[i]
            val+=np.sum(mass*np.sum(fit**2,axis=1))
            idx,z,J,rate=focal_rows(f[i],Hbase+he+sign*ho,B if gradient else None,H,wall,wall)
            peak=max(peak,rate)
            if gradient:
                w0=np.sqrt(mass)[:,None,None]
                jj=np.concatenate([full.jacobian(B[0],f[i]),sign*full.jacobian(B[1],f[i])],axis=2)
                A=(w0*jj).reshape(-1,n);b=(fit*w0[:,:,0]).ravel()
                M+=A.T@A;rhs-=A.T@b
            if len(idx):
                weight=mass[idx]*penalty
                val+=np.sum(weight*z*z)
                if gradient:
                    A=np.concatenate([J[0],sign*J[1]],axis=1)*np.sqrt(weight)[:,None]
                    M+=A.T@A;rhs-=A.T@(z*np.sqrt(weight))
        return val,M,rhs,peak
    recs=[]
    for stage,shorten in enumerate((.0002,.001,.004,.012,.035,.08,.17,.33)):
        tar=np.array([-shorten,seed*shorten,0.])
        w+=right@(tar-L@w);damp=1e-6
        for it in range(30):
            penalty=.12 if it<8 else 1.5 if it<18 else 16.
            wall=3.017
            old,M,rhs,rate=eval_fit(w,True,penalty,wall)
            C=cho_factor(M+np.diag(damp*np.maximum(np.diag(M),1e-7)))
            du=cho_solve(C,rhs);cl=cho_solve(C,L.T);du-=cl@np.linalg.solve(L@cl,L@du)
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                if eval_fit(w+alpha*du,False,penalty,wall)[0]<old*(1-1e-11):
                    w+=alpha*du;damp=max(1e-10,damp*.4) if alpha>.4 else min(.1,2*damp)
                    break
            else:
                damp=min(.1,8*damp)
                if damp>=.1:break
        fields=[s.apply(T,ww) for s,ww in zip(S,(w[:S[0].size],w[S[0].size:]))]
        out=[]
        for sign in (1.,-1.):
            u=T['e']+fields[0][0]+sign*fields[1][0];v=T['f']+fields[0][1]+sign*fields[1][1]
            g=np.stack([np.sum(u*u,axis=2),np.sqrt(2)*np.sum(u*v,axis=2),np.sum(v*v,axis=2)],axis=2)-T['goal']
            out.append(bend.report(g,T)+[richer.focal(T,u,v)])
        record=dict(shortening=shorten,amplitude=seed*shorten,sampled=np.max(out,axis=0).tolist(),training_rate=eval_fit(w,False,0.,wall)[3])
        print('FOCAL_FULL_B',json.dumps(record),flush=True);recs.append(record)
        Path('B-focal-space-stages.json').write_text(json.dumps(recs,indent=2))
        np.savez_compressed('B-focal-space-stages.npz',w=w,shortening=shorten,nr=nr,modes=modes)

if __name__=='__main__':
    run(14,6,float(os.environ['SEED']))
