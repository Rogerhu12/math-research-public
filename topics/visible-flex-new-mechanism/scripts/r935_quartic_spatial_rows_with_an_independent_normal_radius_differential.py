"""Quartic physical rows from the original complete-sphere solver, with an independent radius derivative."""
import numpy as np
from scipy.spatial import cKDTree
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import measured_moment


def physical(C,q,tau,opt,linear=False):
    Y=C.six(q);T=Y[:,1:3];H=Y[:,3:];F=Y[:,0];N=len(F)
    W=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(W,axis=1)
    if np.min(area)<1e-10:raise ValueError('singular observed immersion')
    n=W/area[:,None];I=T@T.swapaxes(1,2);iI=np.linalg.inv(I);L=np.linalg.inv(np.linalg.cholesky(I))
    B=C.L@T;G=B@B.swapaxes(1,2);s=np.linalg.eigvalsh(G);gerr=np.max(abs(s-1),axis=1)
    II=np.einsum('nd,njd->nj',n,H);II=II[:,[0,1,1,2]].reshape(-1,2,2)
    k,U=np.linalg.eigh(L@II@L.swapaxes(1,2));kt=np.argmax(np.abs(k),axis=1);ids=np.arange(N)
    m=int(np.argmax(abs(k[ids,kt])));active=list(np.argsort(gerr)[-5:][::-1])
    v=U[ids,:,kt][:,None,:]@L;v=v[:,0];kv=k[ids,kt];rawk=tau*np.abs(kv)
    KD=cKDTree(F);r=[];J=[];radius=[];row_budget=opt['active']
    def push(a,d=None,dtau=None):
        r.append(np.ravel(a))
        if linear:
            J.append(d);radius.append(np.zeros(np.size(a)) if dtau is None else np.ravel(dtau))
    if linear:
        # All three physical metric components have the same smooth spatial coefficients.
        for i,j,scale in ((0,0,1.),(0,1,2**.5),(1,1,1.)):
            wt=scale/np.sqrt(N);d=np.zeros((N,6,3))
            d[:,1:3]=C.L[:,i,:,None]*B[:,j,None,:]+C.L[:,j,:,None]*B[:,i,None,:]
            push(wt*(G[:,i,j]-float(i==j)),wt*rows(C,ids,d))
        idx=np.argsort(gerr)[-row_budget:]
        for i in (0,1):
            ev,vec=np.linalg.eigh(G[idx]);v0=vec[:,:,i]
            a=(v0[:,None]@C.L[idx])[:,0];p=(v0[:,None]@B[idx])[:,0]
            wt=opt['peak_weight']/np.sqrt(len(idx))
            d=np.zeros((len(idx),6,3));d[:,1:3]=2*a[:,:,None]*p[:,None]
            push(wt*(ev[:,i]-1),wt*rows(C,idx,d))
        idx=np.argsort(rawk)[-row_budget:];idx=idx[rawk[idx]>opt['knee']]
        if len(idx):
            a=v[idx];coef=np.column_stack((a[:,0]**2,2*a[:,0]*a[:,1],a[:,1]**2))
            h=np.einsum('nk,nkd->nd',coef,H[idx])
            Gamma=(iI[idx]@T[idx]@h[:,:,None])[:,:,0]
            vv=np.einsum('nj,njc->nc',a,T[idx]);d=np.zeros((len(idx),6,3))
            d[:,3:]=coef[:,:,None]*n[idx,None]
            d[:,1:3]=-Gamma[:,:,None]*n[idx,None]-2*kv[idx,None,None]*a[:,:,None]*vv[:,None]
            wt=opt['curvature_weight']/np.sqrt(len(idx))
            push(wt*(rawk[idx]-opt['knee']),wt*tau*np.sign(kv[idx])[:,None]*rows(C,idx,d),wt*np.abs(kv[idx]))
    ball=None;pair=None;dup=float(np.min(KD.query(F,k=2)[0][:,1]))
    for sign in (-1,1):
        center=F+sign*tau*n
        near,idx=KD.query(center,k=2);take=(idx[:,0]==ids).astype(int)
        partner=idx[ids,take];delta=F[partner]-center
        rr=np.einsum('ij,ij->i',delta,delta)/(tau*tau)-1
        worst=int(np.argmin(rr))
        if ball is None or rr[worst]<ball:
            ball=float(rr[worst]);pair=[int(sign),C.labels[worst].tolist(),C.labels[partner[worst]].tolist()]
        if linear:
            a=np.argsort(rr)[:row_budget];a=a[rr[a]<opt['ball_margin']]
            if len(a):
                b=partner[a];e=delta[a];proj=(iI[a]@T[a]@e[:,:,None])[:,:,0]
                ds=np.zeros((len(a),6,3));dt=np.zeros_like(ds)
                ds[:,0]=2*e/tau**2;dt[:,0]=-ds[:,0]
                ds[:,1:3]=(-2*sign/tau)*proj[:,:,None]*n[a,None]
                wt=opt['ball_weight']/np.sqrt(len(a))
                chord=F[b]-F[a]
                dtau=2*np.sum(chord*chord,axis=1)/tau**3-2*sign*np.sum(chord*n[a],axis=1)/tau**2
                push(wt*(opt['ball_margin']-rr[a]),wt*(rows(C,a,ds)+rows(C,b,dt)),wt*dtau)
    obs=dict(eta=float(gerr.max()),rms=float(np.sqrt(np.mean((G-np.eye(2))**2))),
             curvature_ratio=float(rawk.max()),curvature_label=C.labels[m],ball_gap=ball,
             ball_pair=pair,closest_distinct_sample=dup,body_moment=measured_moment(Y,C.weights),
             worst_grams=[dict(label=C.labels[i],relative=G[i],spectrum=s[i]) for i in active])
    if linear:return obs,np.concatenate(r),np.vstack(J),np.concatenate(radius)
    return obs
