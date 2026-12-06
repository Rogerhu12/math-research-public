"""Locate selected true material parameters and sample physical two-dimensional rings around them."""
import numpy as np
from scipy.spatial import cKDTree
import r940_repair_both_outer_material_focal_witnesses_and_the_measured_metric_rays_of_the_spindle_with_tilted_graphs_and_new_short_chord_cuts as previous


def jets(movie,t,q):
    P=[];N=[];K=[]
    for i in range(0,len(q),256):
        s=q[i:i+256]
        f=movie.eval(t,s[:,0],s[:,1],True)
        P.append(previous.full.base.core.pack(f));N.append(f['N']);K.append(f['K'])
    return np.concatenate(P,axis=1),np.vstack(N),np.vstack(K)


def registered_rings(movie,t,targets,patch,extra):
    xx,aa=np.meshgrid(np.linspace(0.,1.,29),2*np.pi*np.arange(52)/52,indexing='ij')
    coarse=np.column_stack((xx.ravel(),aa.ravel()))
    cw,cn,ck=jets(movie,t,coarse)
    uv=np.vstack([coarse,patch['coordinate'],extra['coordinate']])
    X=np.vstack([cw[0],patch['W'][0],extra['W'][0]])
    P=np.array([q[1] for q in targets])
    tree=cKDTree(X);_,ii=tree.query(P,k=1)
    y=uv[ii].copy()
    for _ in range(12):
        W,N,K=jets(movie,t,y);diff=P-W[0];err=np.linalg.norm(diff,axis=1)
        if np.max(err)<3e-10:break
        TT=W[1:3].transpose(1,0,2)
        step=np.linalg.solve(TT@TT.transpose(0,2,1),np.einsum('nij,nj->ni',TT,diff)[:,:,None])[:,:,0]
        a=np.minimum(1.,.13/np.maximum(np.max(abs(step),axis=1),1e-15))
        y+=a[:,None]*step;y[:,0]=np.clip(y[:,0],0,1);y[:,1]%=2*np.pi
    W,N,K=jets(movie,t,y);err=np.linalg.norm(P-W[0],axis=1)
    records=[];pts=[]
    for i,(kind,p) in enumerate(targets):
        info=dict(kind=kind,upper=p.tolist(),material=y[i].tolist(),residual=err[i],bare_curvatures=K[i].tolist())
        records.append(info)
        if err[i]>3e-8:continue
        G=W[1:3,i]@W[1:3,i].T
        L=np.linalg.cholesky(G)
        pts.append(y[i])
        for j,r in enumerate((.0015,.004,.009,.018,.033,.051)):
            phase=2*np.pi*(np.arange(22)+.19*j)/22
            d=np.stack((np.cos(phase),np.sin(phase)),axis=1)
            qp=y[i]+r*np.linalg.solve(L.T,d.T).T
            keep=(qp[:,0]>0)&(qp[:,0]<1)
            qp=qp[keep];qp[:,1]%=2*np.pi
            pts.extend(qp)
    if not len(pts):raise ArithmeticError('No recovered true material location')
    pts=np.unique(np.asarray(pts),axis=0)
    w,n,k=jets(movie,t,pts)
    return dict(coordinate=pts,W=w,N=n,K=k),records
