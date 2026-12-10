"""Recover and price the radius forced by a fixed marked ray and a full two-dimensional metric."""
import json
import numpy as np
from r940_change_the_entire_attained_fixed_metric_cap_by_a_two_dimensional_height_with_its_true_darboux_and_focal_response import Vertical,sym
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import audit

def forced(X,A,L):
    pos=X[:,0];T=X[:,1:3];H=sym(X[:,3:]);T0=A[:,1:3];H0=sym(A[:,3:])
    r=np.linalg.norm(pos,axis=1);n=pos/r[:,None]
    dr=np.einsum('nia,na->ni',T,n);N=(T-dr[:,:,None]*n[:,None,:])/r[:,None,None]
    b=N@N.swapaxes(1,2)
    ddr=np.einsum('nija,na->nij',H,n)+r[:,None,None]*b
    ddn=(H-ddr[:,:,:,None]*n[:,None,None,:]-dr[:,:,None,None]*N[:,None,:,:]-dr[:,None,:,None]*N[:,:,None,:])/r[:,None,None,None]
    B=L@b@L.swapaxes(1,2)
    # Use the actual first fundamental form, rather than replacing it with a rounded identity.
    Twhite=L@T0;g=Twhite@Twhite.swapaxes(1,2)
    K=np.linalg.inv(np.linalg.cholesky(B));d,Q=np.linalg.eigh(K@g@K.swapaxes(1,2))
    q=np.einsum('nij,nj->ni',(K@L).swapaxes(1,2),Q[:,:,0]);lam=d[:,0];rho=np.sqrt(lam)
    qn=np.einsum('ni,nia->na',q,N);qt=np.einsum('ni,nia->na',q,T0)
    dl=2*(np.einsum('na,nika,ni->nk',qt,H0,q)-lam[:,None]*np.einsum('na,nika,ni->nk',qn,ddn,q))
    dlog=dl/(2*lam[:,None])-dr/r[:,None]
    dY=rho[:,None,None]*N+(dl/(2*rho[:,None]))[:,:,None]*n[:,None,:]
    w=L@dY;res=np.abs(np.linalg.eigvalsh(w@w.swapaxes(1,2))-1).max(axis=1)
    simple=(d[:,1]-lam)>3e-7*d[:,1]
    return np.log(rho/r),dlog,simple,res,d

class RayMap(Vertical):
    def pieces(self,X):
        # The second cap is its reflected first cap. Make the scalar radial factor even in z.
        return super().pieces(X)*np.sign(X[:,0,2])[:,None,None,None]
    def at(self,X,t,C):
        V=(self.pieces(X).reshape(len(X),6,-1)@(self.time(t)@C.reshape(len(C),-1)).ravel())
        scale=np.exp(V[:,0]);p=X[:,0];Y=X.copy()
        Y[:,1:3]+=V[:,1:3,None]*p[:,None,:]
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            Y[:,k]+=V[:,i,None]*X[:,j]+V[:,j,None]*X[:,i]+(V[:,k]+V[:,i]*V[:,j])[:,None]*p
        return Y*scale[:,None,None]

def radius_trial(M,H,Pfine,out,mirror):
    P=RayMap(M.oldmap.t,M.oldmap.hi);F=H;C=np.zeros(P.shape);stats=[]
    ids=np.flatnonzero(F.y<.99999)
    for t in P.t:
        j=int(np.argmin(abs(F.ts-t)))
        if abs(F.ts[j]-t)>1e-14:raise ValueError('held radius time')
        X=F.base[j][ids];A=F.base[0][ids];L=F.L[ids]
        v,dv,mask,e,d=forced(X,A,L);index=np.flatnonzero(mask)
        if not index.size:raise ArithmeticError('no simple radial eigenvalues')
        k=index[np.argmax(e[index])]
        stats.append(dict(t=float(t),radius=float(abs(v).max()),simple=int(mask.sum()),held=len(mask),
            forced_metric_peak=float(e[k]),site=[float(F.y[ids[k]]),float(F.u[ids[k]])],
            min_relative_eigengap=float(np.min(1-d[:,0]/d[:,1])),
            range_lambda=[float(d[:,0].min()),float(d[:,0].max()),float(d[:,1].min()),float(d[:,1].max())]))
        if t==P.t[0]:
            # Nearly double modes have a noisy eigenvector. The true initial nonzero gradient fixes it elsewhere.
            strict=((d[:,1]-d[:,0])>5e-5*d[:,1])
            if abs(v).max()>3e-8 or (strict.any() and e[strict].max()>1e-7):raise ArithmeticError(('initial radial self-check',stats[-1],e[strict].max()))
            continue
        sel=mask&(abs(X[:,0,2])>P.lo)&(abs(X[:,0,2])<P.hi)
        if np.count_nonzero(sel)<20:continue
        J=P.pieces(X[sel]).reshape(sum(sel),6,-1);LD=L[sel]@J[:,1:3]
        des=np.concatenate((J[:,0],.35*LD[:,0],.35*LD[:,1]))
        vel=np.einsum('nij,nj->ni',L[sel],dv[sel]);rhs=np.r_[v[sel],.35*vel[:,0],.35*vel[:,1]]
        ridge=.002*np.linalg.norm(des,axis=0).max()
        coef=np.linalg.lstsq(np.vstack((des,ridge*np.eye(des.shape[1]))),np.r_[rhs,np.zeros(des.shape[1])],rcond=1e-10)[0]
        tindex=int(np.argmin(abs(P.t-t)))-1
        C[tindex]=coef.reshape(P.shape[1:])
    W=np.stack([P.time(t) for t in P.t[1:]])
    if np.linalg.norm(P.time(P.t[0]))>1e-13 or np.linalg.cond(W)>1e9:raise ArithmeticError('time interpolation matrix')
    C=np.linalg.solve(W,C.reshape(len(C),-1)).reshape(P.shape)
    print('EXACT INITIAL SELF-CHECK AND FORCED MARKED-RAY GRAM FOR ALL REAL KNOTS',stats,flush=True)
    prior=Pfine.P;Pfine.P=P
    try:
        Z=np.zeros_like(C);base=Pfine.peak(Pfine.price(Z));records=[];choice=None
        for f in (1.,.5,.25,.125,.0625,.03125):
            val=Pfine.peak(Pfine.price(f*C));records.append([f,*val])
        for rec in sorted(records,key=lambda a:a[1]):
            f,g,k,s=rec
            if g>=base[0]-2e-8 or k>=1 or s<=0:continue
            st=audit(M,P,f*C,Pfine,list(M.hot));st['mirror']=mirror(Pfine,P,f*C)
            rec.append(st)
            if st['accepted'] and st['peak']<base[0]-2e-8 and st['mirror']>=0 and st['support']>M.r:
                choice=[f,st['peak']]
                np.savez_compressed(out/'attained-fixed-ray-whole-cap-move.npz',time=P.t,knots=P.knots,coeff=f*C,wave=P.wave,phases=P.phase)
                break
        print('SMOOTH RADIAL WORLD ON THE INDEPENDENT MATERIAL AND TIME STATIONS',base,records,choice,flush=True)
        (out/'fixed-ray-forced-radius-and-true-smooth-field.json').write_text(json.dumps(dict(forced=stats,baseline=base,records=records,choice=choice)))
    finally:Pfine.P=prior
