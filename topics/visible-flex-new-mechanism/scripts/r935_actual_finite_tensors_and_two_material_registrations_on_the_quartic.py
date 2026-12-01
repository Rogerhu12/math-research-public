"""Real finite tensors, ordered reach partners, and both material registrations on a closed cloud."""
import numpy as np
from scipy.spatial import cKDTree
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import measured_moment


def rows(C,ids,d):
    v=np.einsum('njc,njc->n',d,C.V[ids])
    return np.column_stack((v,np.einsum('njk,njc->nkc',C.P[ids],d).reshape(len(v),-1)))


def grade(C,q,tau,goal,opt,linear=False):
    Y=C.six(q);T=Y[:,1:3];H=Y[:,3:];F=Y[:,0];N=len(F)
    W=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(W,axis=1)
    if np.min(area)<1e-10:raise ValueError('singular observed immersion')
    n=W/area[:,None];I=T@T.swapaxes(1,2);iI=np.linalg.inv(I);L=np.linalg.inv(np.linalg.cholesky(I))
    B=C.L@T;G=B@B.swapaxes(1,2);s=np.linalg.eigvalsh(G);gerr=np.max(abs(s-1),axis=1)
    II=np.einsum('nd,njd->nj',n,H);II=II[:,[0,1,1,2]].reshape(-1,2,2)
    k,U=np.linalg.eigh(L@II@L.swapaxes(1,2));kt=np.argmax(np.abs(k),axis=1);ids=np.arange(N)
    m=int(np.argmax(abs(k[ids,kt])));active=list(np.argsort(gerr)[-5:][::-1])
    v=U[ids,:,kt][:,None,:]@L;v=v[:,0];kv=k[ids,kt];rawk=tau*np.abs(kv)
    KD=cKDTree(F);r=[];J=[];row_budget=opt['active']
    def push(a,d=None):
        r.append(np.ravel(a))
        if linear:J.append(d)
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
            push(wt*(rawk[idx]-opt['knee']),wt*tau*np.sign(kv[idx])[:,None]*rows(C,idx,d))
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
                push(wt*(opt['ball_margin']-rr[a]),wt*(rows(C,a,ds)+rows(C,b,dt)))
    reg=registration(C.X[:,0],F,rounds=opt['rounds'])
    if linear:
        for comp in reg['components']:
            lower=np.sqrt(max(0.,comp['lower_squared']))
            if lower<1e-11 or lower>=goal+.002:continue
            a=comp['indices'];w=comp['weights']
            e=F[a]-C.X[a,0]@comp['rotation'].T-comp['translation']
            d=np.zeros((len(a),6,3));d[:,0]=w[:,None]*e/lower
            wt=opt['amplitude_weight']
            push(np.array([wt*(lower-goal-.002)]),wt*rows(C,a,d).sum(axis=0)[None,:])
    summ=dict(eta=float(gerr.max()),rms=float(np.sqrt(np.mean((G-np.eye(2))**2))),
              curvature_ratio=float(rawk.max()),curvature_label=C.labels[m],
              min_normal_ball_squared_gap_in_tau_units=ball,ball_pair=pair,closest_distinct_sample=dup,
              registration_lower=float(reg['lower']),registration_upper=float(reg['finite_upper']),
              registrations_by_parity=[float(np.sqrt(max(0.,a['lower_squared']))) for a in reg['components']],
              worst_grams=[dict(label=C.labels[i],relative=G[i],spectrum=s[i]) for i in active],
              body_moment=measured_moment(Y,C.weights))
    if linear:return summ,np.concatenate(r),np.vstack(J)
    return summ


def time_bound(C,q0,q1,first=False):
    # The first segment retains precisely q1[0] V as its initial load velocity.
    X=C.L@C.six(q0)[:,1:3];Y=C.L@C.six(q1)[:,1:3]
    if first:
        V=q1[0]*(C.L@C.V[:,1:3]);controls=[X,X+.5*V,Y]
    else:controls=[X,Y]
    from math import comb
    k=len(controls)-1;mx=-np.inf;record=None
    for j in range(2*k+1):
        out=sum(comb(k,i)*comb(k,j-i)/comb(2*k,j)*(controls[i]@controls[j-i].swapaxes(1,2))
                for i in range(max(0,j-k),min(j,k)+1))
        ev=np.linalg.eigvalsh(out);de=np.max(np.abs(ev-1),axis=1);i=int(np.argmax(de))
        if de[i]>mx:mx=float(de[i]);record=[j,C.labels[i],ev[i]]
    return dict(all_times_at_these_material_labels=True,relative_gram_upper=mx,active=record)
