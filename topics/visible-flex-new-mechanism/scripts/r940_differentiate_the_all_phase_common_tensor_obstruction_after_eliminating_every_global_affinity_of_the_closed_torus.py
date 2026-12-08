"""Eliminate all affine world matrices and the nonzero common tensor in one Hilbert-space bound."""
import numpy as np
from scipy.linalg import qr,eigh
import r940_measure_the_complete_affine_gram_response_spaces_of_two_physical_torus_phases_and_differentiate_their_principal_angle as pair


def lifts(E,w):
    Q=[];R=[]
    for T in E:
        K=pair.operator(T)*np.sqrt(w)[:,None,None]
        q,r=qr(K.reshape(-1,6),mode='economic')
        if np.linalg.svd(r,compute_uv=False)[-1]<1e-9:raise ArithmeticError('rank of whole affine response')
        Q.append(q);R.append(r)
    Z=np.column_stack(Q)
    return Z,R,Z.T@Z


def eigen(gram,wt):
    s=np.repeat(np.sqrt(wt),6)
    D=s[:,None]*gram*s[None,:]
    N=len(D)
    val,v=eigh(D,subset_by_index=[N-2,N-1])
    return float(val[-1]),float(val[-1]-val[-2]),v[:,-1],s


def solve(E,Y,times,knots,w,basis):
    w=np.asarray(w)/sum(w)
    Z,R,G=lifts(E,w)
    nt=len(E);wt=np.full(nt,1./nt);log=[]
    for k in range(9):
        lam,gap,v,s=eigen(G,wt)
        proj=(G@(s*v)).reshape(nt,6)/np.sqrt(lam)
        log.append(float(np.sqrt(max(0.,1-lam))))
        if k==8:break
        val=np.sum(proj**2,axis=1)
        poor=np.argsort(val)[:max(1,nt//8)]
        q=np.full(nt,.03/nt);q[poor]+=.97/len(poor)
        chosen=None
        for alpha in (.36,.18,.09,.045,.02,.01):
            trial=(1-alpha)*wt+alpha*q
            probe=eigen(G,trial)[0]
            if probe<lam-1e-11:chosen=trial;break
        if chosen is None:break
        wt=chosen
    f=float(np.sqrt(max(0.,1-lam)))
    if f<1e-8:
        return np.zeros((len(knots),3)),np.zeros_like(E),dict(floor=f,top_gap=gap,trace=log,skipped='below the working resolution')
    h=Z@(s*v)/np.sqrt(lam)
    grad=[];works=[];null=[]
    centers=np.mean(Y,axis=1)
    for j,T in enumerate(E):
        S=Z[:,6*j:6*j+6];p=S.T@h
        d=(h-S@p).reshape(-1,3)
        ring=np.stack([d[:,0],d[:,1]/np.sqrt(2),d[:,1]/np.sqrt(2),d[:,2]],axis=1).reshape(-1,2,2)
        X=np.einsum('i,ijk->jk',np.linalg.solve(R[j],p),pair.B)
        load=(-2*wt[j]/f)*np.sqrt(w)[:,None,None]*(ring@T@X)
        grad.append(load)
        rel=Y[j]-centers[j]
        c=-np.einsum('nia,nia,nb->b',load,T,rel,optimize=True)-np.einsum('nia,na,nib->b',load,rel,T,optimize=True)
        works.append(c);null.append(float(np.max(abs(np.einsum('pia,pib->ab',T,load)))))
    W=np.asarray(works)
    width=.14*knots[-1]
    spl=np.exp(-((times[:,None]-knots[None,:])/width)**2)
    directions=-(spl.T@W)
    directions/=max(1e-30,np.linalg.norm(directions,axis=1).max())
    # Verify the value derivative with the selected weights frozen.
    rng=np.random.default_rng(100935);V=rng.normal(size=E.shape)
    V/=np.linalg.norm(V.reshape(*V.shape[:2],-1),axis=2).max()
    exact=float(np.sum(np.asarray(grad)*V))
    checks=[]
    for step in (.0001,.00003):
        _,_,A=lifts(E+step*V,w);_,_,B=lifts(E-step*V,w)
        a=eigen(A,wt)[0];b=eigen(B,wt)[0]
        dv=(np.sqrt(1-a)-np.sqrt(1-b))/(2*step)
        checks.append([step,float(dv),float(abs(dv-exact))])
    return directions,np.array(grad),dict(floor=f,top_eigen=lam,top_gap=gap,
        time_weights=wt.tolist(),trace=log,simple_gap_observed=bool(gap>1e-10),affine_null=max(null),actual_derivative=exact,
        checks=checks,projective_work=W.tolist())
