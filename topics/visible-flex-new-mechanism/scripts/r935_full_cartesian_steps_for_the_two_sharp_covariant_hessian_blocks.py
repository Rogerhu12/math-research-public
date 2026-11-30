"""Finite Cartesian steps constrained by the two sharp spectral Hessian blocks in the fixed material frame."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import operator


def nodes(grids,phases):
    parts=[]
    for g in grids:
        angles=np.unique(np.mod(np.concatenate([g.p+phase for phase in phases]),2*np.pi))
        y,p=np.meshgrid(g.y,angles,indexing='ij')
        parts.append(np.column_stack((y.ravel(),p.ravel())))
    return np.unique(np.concatenate(parts),axis=0).T


def tensors(W,y,p):
    D,Ds,Dss,m,ms=W.base.radial_data(y)
    z=W.orbit(y,p,0.)['six'].reshape(-1,6,3)
    T=np.stack((z[:,1]/m[:,None],z[:,2]/D[:,None]),axis=1)
    H=np.stack(((z[:,3]-(ms/m)[:,None]*z[:,1])/(m*m)[:,None],
                (z[:,4]-(Ds/D)[:,None]*z[:,2])/(m*D)[:,None],
                (z[:,5]+(D*Ds/m**2)[:,None]*z[:,1])/(D*D)[:,None]),axis=1)
    K=-(Dss*m-Ds*ms)/(D*m**3)
    return T,H,K


def blocks(T,H,K,tau):
    if not tau>0 or not np.isfinite(K).all():
        raise ValueError('invalid target Gauss curvature or radius')
    cp=1/tau+tau*K
    cm=1/tau-tau*K
    def block(c,extra):
        scale=np.maximum(1/tau,abs(c))
        value=np.concatenate((c[:,None,None]*T,extra),axis=1)/scale[:,None,None]
        return value,c/scale,scale
    return (block(cp,(H[:,0]+H[:,2])[:,None]),
            block(cm,np.stack((H[:,0]-H[:,2],2*H[:,1]),axis=1)))


def summary(T,H,K,tau,y,p):
    ops=blocks(T,H,K,tau)
    sv=np.linalg.svd(T,compute_uv=False)
    eta=np.max(abs(sv**2-1),axis=1)
    peaks=[]
    for B,c,scale in ops:
        sig=np.linalg.svd(B,compute_uv=False)[:,0]
        debt=sig-c;i=int(np.argmax(debt))
        peaks.append(dict(peak=float(debt[i]),y=float(y[i]),p=float(p[i]),limit=float(c[i]*scale[i]),
                          singular=float(sig[i]*scale[i])))
    a=int(np.argmax(eta))
    return dict(tau=float(tau),samples=len(y),K_range=[float(K.min()),float(K.max())],
                cap_compatible=bool(np.all(abs(K)*tau*tau<=1)),blocks=peaks,
                eta=float(eta[a]),eta_location=[float(y[a]),float(p[a])])


def actual_blocks(W,grid,phases,tau):
    y,p=nodes([grid],phases)
    return summary(*tensors(W,y,p),tau,y,p)


def smoothness(basis):
    index=np.arange(basis.raw.size).reshape(basis.raw.radial_count,basis.raw.count)
    groups=[(np.roll(index,1,axis=1),index,np.roll(index,-1,axis=1)),
            (index[:-2],index[1:-1],index[2:])]
    groups=[tuple(x.ravel() for x in t) for t in groups if t[0].size]
    left,mid,right=(np.concatenate(x) for x in zip(*groups,strict=True))
    n=len(mid)
    scalar=sparse.csr_matrix((np.repeat([1.,-2.,1.],n),(np.tile(np.arange(n),3),np.r_[left,mid,right])),
                             shape=(n,basis.raw.size))
    return sparse.kron(scalar,sparse.eye(3),format='csr')


def finite_step(W,grids,phases,basis,actual_tau,common,cfg):
    y,p=nodes(grids,phases)
    T,H,K,mats=operator(W,y,p,basis)
    tau=actual_tau if np.all(abs(K)*actual_tau**2<=1) else common
    start=summary(T,H,K,actual_tau,y,p)
    if np.any(abs(K)*tau**2>1):
        return None,dict(start=start,common_radius=common,reason='both radii violate an intrinsic Gauss cap')
    initial=blocks(T,H,K,tau)
    n=basis.raw.size;N=3*n;D0=1/tau;target=np.sqrt(1-cfg['eta'])
    u,_,vh=np.linalg.svd(T,full_matrices=False);polar=u@vh
    D=smoothness(basis);M=D.shape[0];identity=sparse.eye(M)
    T1,T2,H11,H12,H22=mats
    M0=[T1,T2,H11+H22];M1=[T1,T2,H11-H22,2*H12]
    C=[D0+tau*K,D0-tau*K]
    def scene(co):
        delta=np.stack([m@co for m in mats],axis=1)
        TT=T+delta[:,:2];HH=H+delta[:,2:]
        trace=blocks(TT,HH,K,tau);gram=TT@polar.transpose(0,2,1)
        eig,evec=np.linalg.eigh((gram+gram.transpose(0,2,1))/2)
        sv=[np.linalg.svd(b[0],full_matrices=False) for b in trace]
        debts=[z[1][:,0]-b[1] for b,z in zip(trace,sv,strict=True)]+[target-eig[:,0]]
        return debts,sv,evec,TT,HH
    rowset=[];rhs=[];groups=[];co=np.zeros((n,3));best=co.copy()
    level0=scene(co);weights=np.asarray(cfg['group_weights'],float)
    if weights.shape!=(3,) or not np.all(weights>0):raise ValueError('three positive spectral weights required')
    def peak(debts):return max(float(np.max(d))*w for d,w in zip(debts,weights,strict=True))
    best_value=peak(level0[0]);records=[]
    for iteration in range(cfg['cuts']):
        debts,sv,evec,_,_=scene(co) if iteration else level0
        for k,d in enumerate(debts):
            worst=np.argsort(d,kind='stable')[-cfg['active']:][::-1]
            for i in worst:
                if k<2:
                    left=sv[k][0][i,:,0];right=sv[k][2][i,0]
                    A,limit,scale=initial[k]
                    factors=left.copy()/scale[i];factors[:2]*=C[k][i]
                    matrices=M0 if k==0 else M1
                    intercept=float(left@A[i]@right-limit[i])
                else:
                    left=-evec[i,:,0];right=(-left)@polar[i]
                    factors=left;matrices=mats[:2];intercept=float(target+left@T[i]@right)
                scalar=sum(f*m.getrow(i) for m,f in zip(matrices,factors,strict=True))
                v=sparse.kron(scalar,sparse.csr_matrix(right[None,:]),format='csr')
                rowset.append(v*weights[k]);rhs.append(-weights[k]*intercept);groups.append(k)
        A=sparse.vstack(rowset,format='csr');b=np.asarray(rhs);R=len(b);trust=cfg['trust']
        sol=linprog(np.r_[np.zeros(N),1.],A_ub=sparse.hstack((A,-np.ones((R,1))),format='csr'),
                    b_ub=b,bounds=[(-trust,trust)]*N+[(0,None)],method='highs')
        rec=dict(status=sol.message,rows=R);records.append(rec)
        if not sol.success:break
        t=float(sol.x[-1]);candidates=[sol.x[:-1].reshape(n,3)]
        # Select inside the same measured face without leaving unconstrained controls at their box extremes.
        C1=sparse.hstack((A,-A,sparse.csr_matrix((R,M))))
        SM=sparse.vstack((C1,sparse.hstack((D,-D,-identity)),sparse.hstack((-D,D,-identity))),format='csr')
        slim=linprog(np.r_[np.ones(2*N),cfg['smooth_weight']*np.ones(M)],A_ub=SM,
                    b_ub=np.r_[b+t+cfg['tolerance'],np.zeros(2*M)],
                    bounds=[(0,trust)]*(2*N)+[(0,None)]*M,method='highs')
        if slim.success:candidates.append((slim.x[:N]-slim.x[N:2*N]).reshape(n,3))
        tested=[];next_point=None;next_value=np.inf
        for trial in candidates:
            for fraction in cfg['convex_scales']:
                q=co+fraction*(trial-co);e=scene(q)[0];score=peak(e)
                tested.append([float(fraction),float(score),*[float(v.max()) for v in e]])
                if score<next_value:next_value=score;next_point=q
                if score<best_value:best_value=score;best=q.copy()
        rec.update(epigraph=t,smoother=slim.message,sampled_actual_values=tested)
        if next_point is None:break
        if next_value<=t+2*cfg['tolerance']:break
        # Even if a relaxed cut leaves a large previously unseen debt, separate it at the offending iterate.
        co=next_point
    _,_,_,endT,endH=scene(best)
    result=dict(start=start,model_tau=tau,best_weighted_peak=float(best_value),end=summary(endT,endH,K,actual_tau,y,p),
                new_cuts=records,groups=[int(groups.count(i)) for i in range(3)],whole_surface_certified=False)
    return (best if np.any(best) else None),result
